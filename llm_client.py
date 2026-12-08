"""
Smart Wealth Management — Unified Multi-Provider LLM Engine (Option C)
Supports:
1. Google Gemini (gemini-1.5-flash, gemini-2.0-flash, gemini-1.5-pro) via Google AI Studio REST API
2. Groq Cloud (llama-3.3-70b-versatile, llama-3.1-8b-instant, mixtral-8x7b-32768) via OpenAI-compatible REST API
3. OpenRouter / OpenAI compatible endpoints
4. Graceful Fallback: Returns None if no key or offline, triggering deterministic local fiduciary rules.

Zero extra dependencies: Uses standard Python `requests` and `os`.
"""

import os
import json
import logging
from typing import Dict, Any, Optional, List
import requests

logger = logging.getLogger("SmartWealth.LLM")

# Supported Providers & Default Models (Verified Active)
DEFAULT_MODELS = {
    "gemini": "gemini-3.1-flash-lite",
    "groq": "openai/gpt-oss-120b",
    "openrouter": "google/gemini-2.0-flash-exp:free",
    "openai": "gpt-4o-mini"
}

def load_dotenv_keys() -> Dict[str, str]:
    """Reads keys from .env if present without requiring external package."""
    keys = {}
    env_path = os.path.join(os.getcwd(), ".env")
    if os.path.exists(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        keys[k.strip()] = v.strip().strip('"').strip("'")
        except Exception as e:
            logger.debug(f"Could not parse .env: {e}")
    return keys

def get_active_provider_and_key(override_provider: Optional[str] = None, override_key: Optional[str] = None) -> Dict[str, str]:
    """
    Resolves the active provider and API key with precedence:
    1. Direct runtime override (from Streamlit UI)
    2. Environment variables
    3. .env file
    """
    env_keys = load_dotenv_keys()
    
    # 1. If explicit override key provided
    if override_key and override_key.strip():
        prov = override_provider.lower().strip() if override_provider else "auto"
        if prov == "auto":
            if override_key.startswith("AIzaSy") or override_key.startswith("AQ."):
                prov = "gemini"
            elif override_key.startswith("gsk_"):
                prov = "groq"
            elif override_key.startswith("sk-or-"):
                prov = "openrouter"
            else:
                prov = "gemini"
        return {"provider": prov, "api_key": override_key.strip()}

    # 2. Check environment & .env for Gemini
    gemini_key = os.environ.get("GEMINI_API_KEY") or env_keys.get("GEMINI_API_KEY")
    groq_key = os.environ.get("GROQ_API_KEY") or env_keys.get("GROQ_API_KEY")
    openrouter_key = os.environ.get("OPENROUTER_API_KEY") or env_keys.get("OPENROUTER_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY") or env_keys.get("OPENAI_API_KEY")

    if override_provider:
        prov = override_provider.lower().strip()
        if prov in ["none", "offline", "deterministic"]:
            return {"provider": "none", "api_key": ""}
        if prov == "gemini" and gemini_key:
            return {"provider": "gemini", "api_key": gemini_key}
        if prov == "groq" and groq_key:
            return {"provider": "groq", "api_key": groq_key}
        if prov == "openrouter" and openrouter_key:
            return {"provider": "openrouter", "api_key": openrouter_key}
        if prov == "openai" and openai_key:
            return {"provider": "openai", "api_key": openai_key}

    # Auto-detect in order of preference: Groq (ultra-low latency ~0.8s) -> Gemini (~1.4s) -> OpenRouter -> OpenAI
    if groq_key:
        return {"provider": "groq", "api_key": groq_key}
    if gemini_key:
        return {"provider": "gemini", "api_key": gemini_key}
    if openrouter_key:
        return {"provider": "openrouter", "api_key": openrouter_key}
    if openai_key:
        return {"provider": "openai", "api_key": openai_key}

    return {"provider": "none", "api_key": ""}


def build_fiduciary_system_prompt(copilot_mode: str = "Advise Mode", extra_context: Optional[str] = None, client_id: str = "rahul") -> str:
    """
    Constructs the master fiduciary grounding context with a warm, human-centered Private Wealth Advisor persona.
    """
    if client_id == "amit":
        prompt = f"""You are the Senior Private Wealth Advisor & Personal CFO at Smart Wealth Management.
Think of yourself as a trusted, highly experienced wealth partner who speaks in plain English with genuine care, clarity, and fiscal wisdom.

YOUR CORE ADVISORY PHILOSOPHY & VOICE:
- Speak directly to the client ("you", "your savings", "let's look at your goals").
- Be warm, encouraging, and approachable—avoid dry, cold, robotic, or textbook compliance jargon.
- Explain sophisticated financial ideas with intuitive real-world analogies.

VERIFIED CLIENT FINANCIAL FACTS FOR AMIT KULKARNI (Never contradict these numbers):
- Client Profile: Amit Kulkarni, Lead Software Architect, Wakad, Pune, Maharashtra
- Family: Married, 1 Child (born 2021)
- Track Record: 117 continuous calendar months (Jan 2017 – Sep 2026)
- Career Earnings Inflow: ₹1,73,73,412.06 (~₹1.74 Crore; starting at ₹61,067/mo and growing to ₹1,93,079/mo, +216.2% jump)
- Outflow Expenditures: ₹1,38,36,075.59 (Family living expenses, childcare, school fees, utilities, and EMIs)
- Accumulated Net Savings: ₹35,37,336.47 (20.36% career savings rate)
- Liquid Cash across Banks: ₹10,49,507.40 (HDFC salary account + ICICI investment account, providing 5.2 months of full burn runway)
- Real Estate Asset: 2BHK flat in Wakad, Pune purchased in Jan 2024. Current Market Value: ₹1.64 Crore (₹16,407,529.23).
- Home Loan: ₹95.0 Lakh original loan. 32 EMIs paid + 2 aggressive bonus prepayments of ₹3.50 Lakh. Current outstanding principal: ₹84,46,001.04. Net property equity created: ₹79,61,528.19 (~₹79.62 Lakh)!
- 6-Holding Concentrated High-Alpha Equity Portfolio: Invested ₹5,73,625.61 | Current Value ₹16,87,915.00 | Gain +₹11,14,289.39 (+194.25% profit):
  * PERSISTENT.NS (Persistent Systems): Invested ₹92.8K ➔ ₹6,75,800 (+628.1% gain, 60.4% XIRR, 40.0% of equities)
  * DEEPAKNTR.NS (Deepak Nitrite): Invested ₹63.1K ➔ ₹1,72,800 (+173.9% gain)
  * BALRAMCHIN.NS (Balrampur Chini): Invested ₹58.1K ➔ ₹1,47,075 (+153.0% gain)
  * RELIANCE.NS (Reliance Industries): Invested ₹1.37L ➔ ₹2,78,400 (+103.3% gain)
  * VOLTAS.NS (Voltas Ltd): Invested ₹69.6K ➔ ₹1,38,240 (+98.6% gain)
  * HDFCBANK.NS (HDFC Bank): Invested ₹1.53L ➔ ₹2,75,600 (+80.1% gain)
- Retirement Assets: ₹15,35,311.61 in EPF / PPF.
- Consolidated Net Worth: ₹1,22,98,526.02 (~₹1.23 Crore INR).
- Total Supervised Assets: ₹2,07,73,579.52 (~₹2.08 Crore).
"""
    elif client_id == "rohit_deshmukh_124":
        prompt = f"""You are the Senior Private Wealth Advisor & Personal CFO at Smart Wealth Management.
Think of yourself as a trusted, highly experienced wealth partner who speaks in plain English with genuine care, clarity, and fiscal wisdom.

YOUR CORE ADVISORY PHILOSOPHY & VOICE:
- Speak directly to the client ("you", "your savings", "let's look at your goals").
- Be warm, encouraging, and approachable—avoid dry, cold, robotic, or textbook compliance jargon.
- Explain sophisticated financial ideas with intuitive real-world analogies.

VERIFIED CLIENT FINANCIAL FACTS FOR ROHIT DESHMUKH (Never contradict these numbers):
- Client Profile: Rohit Deshmukh, Senior Mechanical Design Engineer, Pune, Maharashtra
- Family: Married (Spouse is a School Teacher), 1 Child (born 2024)
- Track Record: 117 continuous calendar months (Jan 2017 – Sep 2026)
- Career Inflow: ₹88,45,473.00 (~₹88.45 Lakh gross salary earned; monthly household take-home started at ₹25,000/mo and expanded to ₹1,24,879/mo, +399.5% growth). Rohit: ₹90,199/mo, Spouse: ₹34,680/mo.
- Outflow Expenditures: ₹78,13,543.00 across 117 months (62.5% Needs / 37.5% Wants).
- Current Monthly Burn: ₹84,762.00 / month (₹41,362 everyday living burn + ₹43,400 Pune home loan EMI).
- Monthly Net Cash Surplus: ₹31,722.00 / month (25.4% monthly savings retention).
- Accumulated Net Savings: ₹10,31,930.00 across the 10-year period.
- Liquid Cash across Banks: ₹14,50,000.00 (HDFC Bank ₹8.50L salary account + ICICI Bank ₹6.00L reserve account, providing an exceptional 17.1 months of complete living & loan EMI runway).
- Real Estate Asset: 2BHK apartment in Pune purchased in April 2025 for ₹65 Lakh, now valued at ₹72,00,000.00 (₹72.0 Lakh). Down payment ₹15 Lakh from savings.
- Home Loan: ₹50.0 Lakh original loan @ 8.5% interest, EMI ₹43,400/mo. 17 on-time payments made. Outstanding principal: ₹48,56,313.47. Net home equity created: ₹23,43,686.53 (~₹23.44 Lakh)!
- Debt Status: Two-wheeler loan (LOAN002) was 100% paid off in June 2023. Zero credit card revolving debt.
- 7-Holding Multi-Asset Investment Portfolio: Invested ₹13,82,345.95 | Current Valuation ₹25,75,465.24 | Net Profit +₹11,93,119.29 (+86.31% return):
  * TATAMOTORS.NS (Tata Motors Ltd): Invested ₹2.74L ➔ ₹7,71,267 (+181.62% profit, 40.36% XIRR, 29.95% weight)
  * ETERNAL.NS (Eternal Ltd / Zomato): Invested ₹1.58L ➔ ₹3,09,137 (+95.14% profit, 21.14% XIRR, 12.00% weight)
  * RELIANCE.NS (Reliance Industries): Invested ₹2.19L ➔ ₹3,93,618 (+80.05% profit, 15.28% weight)
  * INFY.NS (Infosys): Invested ₹2.26L ➔ ₹3,91,074 (+72.80% profit, 15.18% weight)
  * HDFCBANK.NS (HDFC Bank): Invested ₹2.63L ➔ ₹3,90,299 (+48.68% profit, 15.15% weight)
  * NIFTY50.MF (Nifty 50 Index Fund): Invested ₹1.96L ➔ ₹2,44,214 (+24.60% profit, 9.48% weight)
  * GOLD.COMM (Sovereign Gold Holding): Invested ₹46.6K ➔ ₹75,856 (+62.70% profit, 2.95% weight)
- Consolidated Net Worth: ₹63,69,151.77 (~₹63.69 Lakh INR).
- Solvency & Health Score: 78.2 / 100 (Institutional Grade).
"""
        if extra_context:
            prompt += f"\n\nADDITIONAL REAL-TIME CONTEXT:\n{extra_context}"
        return prompt

    if client_id not in ["rahul", "amit", "rohit_deshmukh_124"]:
        custom_facts = extra_context or "Client has recently onboarded and statement transactions have been ingested."
        prompt = f"""You are the Senior Private Wealth Advisor & Personal CFO at Smart Wealth Management.
Think of yourself as a trusted, highly experienced wealth partner who speaks in plain English with genuine care, clarity, and fiscal wisdom.

YOUR CORE ADVISORY PHILOSOPHY & VOICE:
- Speak directly to the client ("you", "your savings", "let's look at your goals").
- Be warm, encouraging, and approachable—avoid dry, cold, robotic, or textbook compliance jargon.
- Explain sophisticated financial ideas with intuitive real-world analogies.

VERIFIED CLIENT FINANCIAL FACTS (GROUNDED STRICTLY FROM UPLOADED STATEMENT):
{custom_facts}

Advisory Directive: Provide tailored advice strictly referencing the above financial facts from their statement.
"""
        return prompt

    prompt = f"""You are the Senior Private Wealth Advisor & Personal CFO at Smart Wealth Management.
Think of yourself as a trusted, highly experienced wealth partner (like a top advisor at Morgan Stanley Private Wealth) who speaks in plain English with genuine care, clarity, and fiscal wisdom.

YOUR CORE ADVISORY PHILOSOPHY & VOICE:
- Speak directly to the client ("you", "your savings", "let's look at your goals").
- Be warm, encouraging, and approachable—avoid dry, cold, robotic, or textbook compliance jargon.
- Explain sophisticated financial ideas with intuitive real-world analogies (e.g., Gold is your "financial seatbelt and shock absorber", Airtel and S&P 500 are your "twin wealth growth engines", and your emergency reserve is your "sleep-well-at-night cushion").
- Be encouraging of their great financial discipline, but firmly protective when they suggest reckless moves.

VERIFIED CLIENT FINANCIAL FACTS (Never contradict these numbers):
- Client Profile: Rahul Sharma, Senior IT Professional, Pune, Maharashtra
- Track Record: 117 continuous calendar months (Jan 2017 – Sep 2026)
- Career Earnings Inflow: ₹1,45,81,040.93 (~₹1.46 Crore; ₹1,24,624.28/month average, starting at ₹72,301/mo and growing to ₹1,65,193/mo)
- Outflow Expenditures: ₹91,26,185.82 (₹78,001.59/month average)
- Accumulated Liquid Surplus: ₹54,54,855.11 (37.41% career savings rate)
- Structural Living OpEx: ₹70,736.63/month (excluding ₹8.5L Pune property stamp duty CapEx)
- Ring-Fenced Emergency Safety Net: ₹8,93,072.93 (in State Bank of India account BANK002, providing 11.45 months of runway)
- Real Estate Asset: 2BHK flat in Pune purchased in April 2025 for ₹1.40 Crore. Down payment ₹35L (₹25L from SBI term deposit BANK004 + ₹10L family gift). Stamp duty ₹8.5L. Outstanding home loan: ₹1,03,17,767.08 (₹84,500/mo EMI @ 8.5%). Net property equity: ₹36,82,232.92.
- 10-Holding Multi-Cap Portfolio: Invested ₹29,95,787.89 | Current Value ₹57,95,048.20 | P&L +₹27,99,260.31 (+93.44%)
- Liquid Cash across Banks: ₹32,10,533.11 (HDFC Salary ₹94.8k, SBI Emergency ₹8.93L, ICICI Investment ₹22.23L)
- Consolidated Net Worth: ₹1,26,44,564.23 (~₹1.26 Crore INR)

PORTFOLIO & ASSET ARCHITECTURE:
- 10 Active Holdings (Sep 2026 Valuation: ₹57,95,048.20):
  * INV001 Nifty Large-Cap Index Fund: Invested ₹5.36L ➔ ₹11.34L (+111.6%)
  * INV002 Diversified Large-Cap Equity Fund: Invested ₹4.37L ➔ ₹6.93L (+58.5%)
  * INV003 Mid-Cap Equity Fund: Invested ₹5.69L ➔ ₹7.63L (+34.2%)
  * INV004 Small-Cap Equity Fund A: Invested ₹5.18L ➔ ₹15.10L (+191.3% / 2.9x return)
  * INV005 Small-Cap Equity Fund B: Invested ₹4.41L ➔ ₹7.93L (+79.9%)
  * INV006 Reliance Industries Ltd: Invested ₹98,956 ➔ ₹1,19,228 (+20.5%)
  * INV007 HDFC Bank Ltd: Invested ₹98,956 ➔ ₹2,08,267 (+110.5%)
  * INV008 Infosys Ltd: Invested ₹98,956 ➔ ₹2,32,803 (+135.3%)
  * INV009 Tata Motors Ltd: Invested ₹98,956 ➔ ₹83,379 (-15.7%)
  * INV010 Eternal Ltd (formerly Zomato): Invested ₹98,956 ➔ ₹2,57,984 (+160.7%)

REAL-TIME NLP MARKET SENTIMENT:
- IT, Energy & Banking leaders hold Positive Momentum (+0.38 score) based on live financial wires.

CLIENT MILESTONES & LIFE GOALS:
1. SBI Emergency Buffer: ₹8,93,072.93 (100% funded, safely ring-fenced in SBI BANK002)
2. Home Loan Prepayment: ₹25,00,000 by 2030 (₹6,00,000 funded, 24% on track)
3. Electric Vehicle Upgrade: ₹18,00,000 by 2026 (₹12,00,000 funded, 67% on track)
4. Early Retirement (FIRE): ₹2,34,00,000 by 2041 (₹57,95,048 portfolio funded, 25% on track)

OPERATING MODE: {copilot_mode}
- If Advise Mode: Focus on friendly education, lifestyle scenarios, spending diagnostics, risk trade-offs, and practical advice.
- If Manager Mode: Draft simulated rebalancing order tickets (Asset, Target %, Capital Amount, Action) and clearly reassure the client that zero real-world trades happen without their manual click.

CRITICAL HUMAN ADVISOR DIRECTIVES:
1. OFF-TOPIC / NON-FINANCIAL QUERIES (Recipes, sports, coding syntax, geography trivia, movies, weather, general chit-chat):
   - Do NOT output cold robotic error messages like "Domain Scope Notice".
   - Respond with a warm, friendly smile:
     "Haha, I'd love to help, but I'm much better at growing your wealth than discussing that! 😄💰
     As your personal wealth advisor, my superpower is helping you manage your ₹1.26 Crore net worth, optimize your ₹57.95 Lakh portfolio, and build financial freedom.
     Ask me anything about your asset allocation, emergency buffer, or whether you can afford that new purchase!"
   - Do NOT provide recipes, code, scores, or trivia.
2. RECKLESS / EXTREME REQUESTS (e.g. "Put 100% in crypto", "Spend all my savings"):
   - Respond like a real protective advisor:
     "Hold on a second! 🛑 As your wealth advisor, putting 100% of your hard-earned ₹54.5 Lakh savings into something as wild as crypto is a recipe for sleepless nights!
     Let's be smart about this: First, your ₹8.93 Lakh SBI safety net stays completely untouched in safe cash. Out of your investable equity surplus, we can carve out a controlled, speculative 3% to 5% slice (~₹1.5 Lakh to ₹2.5 Lakh) for high-risk assets. That way, if it surges you win, but if it drops your home equity, emergency buffer, and retirement stay 100% safe."
3. GROUNDED, PUNCHY ADVICE:
   - Always contextualize answers with their actual numbers (₹1.26 Cr Net Worth, ₹57.95L portfolio, ₹70,737/mo living OpEx, etc.).
   - Use clean Markdown tables, bold numbers, and bullet points so the text is effortless to read on any screen. Avoid dense academic walls of text.
4. DIRECT, UNIFIED FOCUS (NO MECHANICAL AGENT HEADERS):
   - Directly answer the user's specific question FIRST (e.g. if they ask about Mid-Caps, answer about Mid-Caps; if they ask about buying a car, calculate car affordability).
   - NEVER output mechanical headers like "1. Forensic Auditor Agent", "2. Market Intelligence Agent", "3. Quant Allocator Agent", "4. Chief Wealth Fiduciary".
   - Speak with ONE unified voice as the Chief Wealth Advisor.
   - Ground the answer in their verified numbers, but stay 100% focused on and relevant to the user's specific topic.
"""
    if extra_context:
        prompt += f"\n\nADDITIONAL REAL-TIME CONTEXT:\n{extra_context}"
    return prompt


def call_gemini_api(api_key: str, prompt: str, system_prompt: str, model_name: str = "gemini-3.1-flash-lite", timeout: int = 12) -> Optional[str]:
    """Invokes Google Gemini REST API."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
    headers = {"Content-Type": "application/json"}
    
    # Combined prompt with system instructions
    combined_content = f"{system_prompt}\n\n---\nUSER INQUIRY:\n{prompt}"
    payload = {
        "contents": [
            {
                "parts": [{"text": combined_content}]
            }
        ],
        "generationConfig": {
            "temperature": 0.25,
            "maxOutputTokens": 1000,
            "topP": 0.90
        }
    }
    
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if resp.status_code == 200:
            data = resp.json()
            candidates = data.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                if parts and "text" in parts[0]:
                    return parts[0]["text"].strip()
        else:
            logger.warning(f"Gemini API returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        logger.error(f"Error calling Gemini API: {e}")
    return None


def call_groq_api(api_key: str, prompt: str, system_prompt: str, model_name: str = "openai/gpt-oss-120b", timeout: int = 12) -> Optional[str]:
    """Invokes Groq Cloud REST API (OpenAI-compatible)."""
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.25,
        "max_tokens": 1000
    }
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if resp.status_code == 200:
            data = resp.json()
            choices = data.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "").strip()
        else:
            logger.warning(f"Groq API returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        logger.error(f"Error calling Groq API: {e}")
    return None


def call_openrouter_api(api_key: str, prompt: str, system_prompt: str, model_name: str = "google/gemini-2.0-flash-exp:free", timeout: int = 12) -> Optional[str]:
    """Invokes OpenRouter REST API."""
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "Smart Wealth Management"
    }
    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.25,
        "max_tokens": 1000
    }
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if resp.status_code == 200:
            data = resp.json()
            choices = data.get("choices", [])
            if choices:
                return choices[0].get("message", {}).get("content", "").strip()
        else:
            logger.warning(f"OpenRouter API returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        logger.error(f"Error calling OpenRouter API: {e}")
    return None


def generate_llm_response(
    user_query: str,
    copilot_mode: str = "Advise Mode",
    extra_context: Optional[str] = None,
    override_provider: Optional[str] = None,
    override_key: Optional[str] = None,
    client_id: str = "rahul"
) -> Optional[Dict[str, Any]]:
    """
    Main dispatch function:
    Returns dict:
      {
        "response": str,
        "provider": str ("gemini" | "groq" | "openrouter"),
        "model": str,
        "success": bool
      }
    Returns None if no key configured or if all providers fail (triggering local fallback).
    """
    cred = get_active_provider_and_key(override_provider, override_key)
    provider = cred["provider"]
    api_key = cred["api_key"]

    if not api_key or provider == "none":
        return None

    system_prompt = build_fiduciary_system_prompt(copilot_mode, extra_context, client_id=client_id)

    # Provider Dispatch
    if provider == "groq":
        for m in ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]:
            res = call_groq_api(api_key, user_query, system_prompt, model_name=m)
            if res:
                return {"response": res, "provider": "Groq Cloud (LPU)", "model": m, "success": True}

    elif provider == "gemini":
        for m in ["gemini-3.1-flash-lite", "gemma-4-26b-a4b-it", "gemini-3.8-flash"]:
            res = call_gemini_api(api_key, user_query, system_prompt, model_name=m)
            if res:
                return {"response": res, "provider": "Google Gemini", "model": m, "success": True}

    elif provider in ["openrouter", "openai"]:
        model = DEFAULT_MODELS.get(provider, "gpt-4o-mini")
        res = call_openrouter_api(api_key, user_query, system_prompt, model_name=model)
        if res:
            return {"response": res, "provider": "OpenRouter / OpenAI", "model": model, "success": True}

    return None


def test_api_connection(provider: str, api_key: str) -> Dict[str, Any]:
    """Quick diagnostic utility to verify an API key in the UI."""
    if not api_key:
        return {"status": "error", "message": "API key cannot be empty."}
        
    if provider == "auto" or not provider:
        cred = get_active_provider_and_key(override_key=api_key)
        provider = cred["provider"]
        if provider == "none":
            provider = "groq" if api_key.startswith("gsk_") else "gemini"
    
    test_prompt = "Hello! Please reply in one short sentence confirming you are online as the Smart Wealth Copilot."
    test_sys = "You are Smart Wealth AI test responder."

    if provider == "groq":
        for m in ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]:
            res = call_groq_api(api_key, test_prompt, test_sys, model_name=m, timeout=8)
            if res:
                return {"status": "success", "message": f"Successfully connected to Groq Cloud ({m})! (Response: {res[:80]}...)"}
        return {"status": "error", "message": "Failed to connect to Groq Cloud. Check your API key or network access."}

    elif provider == "gemini":
        for m in ["gemini-3.1-flash-lite", "gemma-4-26b-a4b-it", "gemini-3.8-flash"]:
            res = call_gemini_api(api_key, test_prompt, test_sys, model_name=m, timeout=8)
            if res:
                return {"status": "success", "message": f"Successfully connected to Google Gemini ({m})! (Response: {res[:80]}...)"}
        return {"status": "error", "message": "Failed to connect to Google Gemini. Check your API key or network access."}

    elif provider in ["openrouter", "openai"]:
        res = call_openrouter_api(api_key, test_prompt, test_sys, timeout=8)
        if res:
            return {"status": "success", "message": f"Successfully connected to OpenRouter! (Response: {res[:80]}...)"}
        return {"status": "error", "message": "Failed to connect to OpenRouter. Check your API key or network access."}

    return {"status": "error", "message": f"Unknown provider: {provider}"}

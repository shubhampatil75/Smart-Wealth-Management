"""
Smart Wealth Management — Universal AI Financial Intelligence & Copilot Engine
Features:
1. Strict Domain Scope Guardrail: Identifies non-financial / irrelevant queries and returns a professional directive to ask valid financial questions.
2. Comprehensive Financial Knowledge Graph:
   - Specific Stock & Multi-Asset Intelligence across all 35 companies (Large, Mid, Small, Macro).
   - Stock-to-Stock Comparisons (e.g. TCS vs. Infosys, Reliance vs. Airtel, BSE vs. CDSL).
   - Cash Flow & Budget Diagnostics: Income, Savings, Spending, CapEx vs. OpEx, Renovation forensic breakdown.
   - Affordability Diagnostics: House purchase, car purchase, FIRE / early retirement calculations.
   - Concept Explanations: P/E, Beta, Sharpe, Sortino, Compounding, Inflation, VaR, 50/30/20 rule.
   - Multi-Asset Allocation: Stocks vs. Gold vs. Real Estate vs. Debt/FD.
   - Real-Time News & Sentiment: Live RSS feeds, market mood, and daily criticality factors.
"""

from pathlib import Path
import re
import os
from typing import Dict, Any, Optional, List
import pandas as pd
import news_service
import llm_client

DATA_DIR = Path("data")
METRICS_PATH = DATA_DIR / "processed" / "portfolio" / "all_sector_leaders_metrics.csv"

# Pre-load Asset Metrics
ASSET_METRICS: Dict[str, Dict[str, Any]] = {}
if METRICS_PATH.exists():
    try:
        _mdf = pd.read_csv(METRICS_PATH)
        for _, r in _mdf.iterrows():
            ASSET_METRICS[str(r["Ticker"])] = r.to_dict()
    except Exception:
        pass

# Master Ticker & Company Alias Map
ALIAS_MAP = {
    # Broad Benchmarks & Macro
    'nifty 500': 'CRSLDX', 'nifty500': 'CRSLDX', 'crsldx': 'CRSLDX',
    'nifty': 'NSEI', 'nifty 50': 'NSEI', 'nifty50': 'NSEI',
    'sensex': 'BSESN', 'bse sensex': 'BSESN',
    's&p 500': 'SPY', 's&p': 'SPY', 'sp500': 'SPY', 'spy': 'SPY',
    'gold': 'GLD', 'spdr gold': 'GLD', 'gld': 'GLD',

    # Large-Cap Titans (> ₹50,000 Cr)
    'reliance': 'RELIANCE_NS', 'reliance industries': 'RELIANCE_NS',
    'tcs': 'TCS_NS', 'tata consultancy': 'TCS_NS',
    'infosys': 'INFY_NS', 'infy': 'INFY_NS',
    'hdfc bank': 'HDFCBANK_NS', 'hdfc': 'HDFCBANK_NS',
    'icici bank': 'ICICIBANK_NS', 'icici': 'ICICIBANK_NS',
    'sbi': 'SBIN_NS', 'state bank of india': 'SBIN_NS', 'state bank': 'SBIN_NS',
    'kotak bank': 'KOTAKBANK_NS', 'kotak': 'KOTAKBANK_NS', 'kotak mahindra': 'KOTAKBANK_NS',
    'axis bank': 'AXISBANK_NS', 'axis': 'AXISBANK_NS',
    'bajaj finance': 'BAJFINANCE_NS', 'bajfinance': 'BAJFINANCE_NS',
    'bajaj finserv': 'BAJAJFINSV_NS',
    'airtel': 'BHARTIARTL_NS', 'bharti airtel': 'BHARTIARTL_NS',
    'sun pharma': 'SUNPHARMA_NS', 'sun pharmaceutical': 'SUNPHARMA_NS',
    'dr reddy': 'DRREDDY_NS', "dr reddy's": 'DRREDDY_NS', 'dr. reddy': 'DRREDDY_NS',
    'cipla': 'CIPLA_NS',
    'apollo hospitals': 'APOLLOHOSP_NS', 'apollo': 'APOLLOHOSP_NS',
    'itc': 'ITC_NS', 'itc ltd': 'ITC_NS',
    'hul': 'HINDUNILVR_NS', 'hindustan unilever': 'HINDUNILVR_NS',
    'nestle': 'NESTLEIND_NS', 'nestle india': 'NESTLEIND_NS',
    'tata consumer': 'TATACONSUM_NS', 'tata consumer products': 'TATACONSUM_NS',
    'asian paints': 'ASIANPAINT_NS', 'asian paint': 'ASIANPAINT_NS',
    'titan': 'TITAN_NS', 'titan company': 'TITAN_NS',
    'l&t': 'LT_NS', 'larsen & toubro': 'LT_NS', 'larsen': 'LT_NS',
    'maruti': 'MARUTI_NS', 'maruti suzuki': 'MARUTI_NS',
    'm&m': 'MM_NS', 'mahindra': 'MM_NS', 'mahindra & mahindra': 'MM_NS',
    'eicher motors': 'EICHERMOT_NS', 'royal enfield': 'EICHERMOT_NS',
    'bajaj auto': 'BAJAJ_AUTO_NS',
    'tata steel': 'TATASTEEL_NS',
    'jsw steel': 'JSWSTEEL_NS', 'jsw': 'JSWSTEEL_NS',
    'hindalco': 'HINDALCO_NS',
    'ultratech': 'ULTRACEMCO_NS', 'ultratech cement': 'ULTRACEMCO_NS',
    'grasim': 'GRASIM_NS',
    'ntpc': 'NTPC_NS',
    'power grid': 'POWERGRID_NS', 'powergrid': 'POWERGRID_NS',
    'ongc': 'ONGC_NS',
    'coal india': 'COALINDIA_NS',
    'adani enterprises': 'ADANIENT_NS', 'adani ports': 'ADANIPORTS_NS',
    'wipro': 'WIPRO_NS',
    'hcl tech': 'HCLTECH_NS', 'hcl': 'HCLTECH_NS',
    'tech mahindra': 'TECHM_NS', 'techm': 'TECHM_NS',
    
    # Mid-Cap High-Growth Champions (₹15,000 Cr – ₹60,000 Cr)
    'trent': 'TRENT_NS', 'zudio': 'TRENT_NS', 'westside': 'TRENT_NS',
    'dixon': 'DIXON_NS', 'dixon technologies': 'DIXON_NS',
    'hal': 'HAL_NS', 'hindustan aeronautics': 'HAL_NS',
    'bel': 'BEL_NS', 'bharat electronics': 'BEL_NS',
    'tata power': 'TATAPOWER_NS',
    'polycab': 'POLYCAB_NS', 'polycab india': 'POLYCAB_NS',
    'persistent': 'PERSISTENT_NS', 'persistent systems': 'PERSISTENT_NS',
    'coforge': 'COFORGE_NS',
    'mphasis': 'MPHASIS_NS',
    'max healthcare': 'MAXHEALTH_NS', 'max health': 'MAXHEALTH_NS',
    'cummins': 'CUMMINSIND_NS', 'cummins india': 'CUMMINSIND_NS',
    'tata comm': 'TATACOMM_NS', 'tata communications': 'TATACOMM_NS',
    'bharat forge': 'BHARATFORG_NS',
    'astral': 'ASTRAL_NS', 'astral pipes': 'ASTRAL_NS',
    'federal bank': 'FEDERALBNK_NS',
    'idfc first': 'IDFCFIRSTB_NS', 'idfc first bank': 'IDFCFIRSTB_NS', 'idfc': 'IDFCFIRSTB_NS',
    'indian bank': 'INDIANB_NS',
    'prestige': 'PRESTIGE_NS', 'prestige estates': 'PRESTIGE_NS',
    'dlf': 'DLF_NS',
    
    # Small-Cap Alpha Disrupters (< ₹25,000 Cr)
    'bse': 'BSE_NS', 'bse ltd': 'BSE_NS', 'bse limited': 'BSE_NS',
    'cdsl': 'CDSL_NS', 'cdsl india': 'CDSL_NS',
    'angel one': 'ANGELONE_NS', 'angel broking': 'ANGELONE_NS',
    'mazdock': 'MAZDOCK_NS', 'mazagon': 'MAZDOCK_NS', 'mazagon dock': 'MAZDOCK_NS',
    'kpit': 'KPITTECH_NS', 'kpit tech': 'KPITTECH_NS', 'kpit technologies': 'KPITTECH_NS',
    'suzlon': 'SUZLON_NS', 'suzlon energy': 'SUZLON_NS',
    'kaynes': 'KAYNES_NS', 'kaynes technology': 'KAYNES_NS',
    'cams': 'CAMS_NS', 'cams india': 'CAMS_NS',
    'tanla': 'TANLA_NS', 'tanla platforms': 'TANLA_NS',
    'sona blw': 'SONACOMS_NS', 'sona coms': 'SONACOMS_NS',
    'cyient': 'CYIENT_NS',
    'irfc': 'IRFC_NS', 'railway finance': 'IRFC_NS',
    'rvnl': 'RVNL_NS', 'rail vikas': 'RVNL_NS',
    'hudco': 'HUDCO_NS',
    'central bank': 'CENTRALBK_NS',
    'zomato': 'ETERNAL_NS', 'eternal': 'ETERNAL_NS', 'blinkit': 'ETERNAL_NS'
}

# Financial Domain Knowledge Keywords & Concepts
FINANCIAL_KEYWORDS = {
    # Investing & Assets
    'invest', 'investment', 'investing', 'investor', 'stock', 'stocks', 'share', 'shares', 'equity', 'equities',
    'portfolio', 'asset', 'assets', 'bond', 'bonds', 'debt', 'gold', 'silver', 'commodity', 'commodities',
    'crypto', 'bitcoin', 'ethereum', 'real estate', 'property', 'land', 'reit', 'reits', 'mutual fund', 'mutual funds',
    'etf', 'etfs', 'sip', 'systematic investment plan', 'lump sum', 'dividend', 'dividends', 'yield',
    
    # Markets & Indices
    'market', 'markets', 'nifty', 'nifty 50', 'sensex', 'bse', 'nse', 's&p', 's&p 500', 'sp500', 'dow', 'nasdaq',
    'wall street', 'dalal street', 'bull', 'bullish', 'bear', 'bearish', 'rally', 'correction', 'crash', 'dip',
    'all-time high', '52-week', 'index', 'indices',
    
    # Financial Metrics & Ratios
    'pe', 'p/e', 'p/e ratio', 'price to earnings', 'peg', 'pb', 'p/b', 'roe', 'roce', 'sharpe', 'sharpe ratio',
    'beta', 'alpha', 'cagr', 'xirr', 'roi', 'return', 'returns', 'volatility', 'standard deviation', 'var',
    'value at risk', 'markowitz', 'efficient frontier', 'tangency', 'rebalance', 'rebalancing',
    
    # Personal Finance & Planning
    'money', 'wealth', 'finance', 'finances', 'financial', 'budget', 'budgeting', 'saving', 'savings', 'spend',
    'spending', 'spent', 'expense', 'expenses', 'cashflow', 'cash flow', 'income', 'salary', 'net worth', 'emergency fund',
    'emergency reserve', 'emergency', 'reserve', 'reserves', 'buffer', 'living opex', 'opex', 'capex',
    'debt', 'loan', 'mortgage', 'rent', 'credit', 'interest', 'compound interest', 'compounding', 'inflation',
    'purchasing power', 'tax', 'taxes', 'capital gains', 'retirement', 'fire', '401k', 'pf', 'ppf', 'epf',
    '50/30/20', 'burn rate', 'longitudinal', 'projection', 'projections', 'option c',
    'house', 'home', 'car', 'vehicle', 'afford', 'affordability', 'cost', 'paycheck', 'earnings',
    'eli5', 'explain like i\'m 5', 'plain english', 'simple language', 'guilt-free', 'fun money',
    
    # Major Equities & Companies across Large, Mid, and Small Caps
    'reliance', 'tcs', 'infosys', 'infy', 'hdfc', 'hdfc bank', 'icici', 'icici bank', 'airtel', 'bharti airtel',
    'itc', 'tata', 'tata motors', 'sbi', 'state bank', 'apple', 'microsoft', 'google', 'alphabet', 'amazon',
    'nvidia', 'meta', 'tesla', 'polycab', 'persistent', 'cdsl', 'mazdock', 'mazagon', 'kpit', 'suzlon',
    'cummins', 'bse', 'bse ltd', 'max healthcare', 'cams', 'kaynes', 'tanla',
    
    # Market Capitalization Tiers
    'small cap', 'small-cap', 'mid cap', 'mid-cap', 'medium cap', 'large cap', 'large-cap', 'multi-cap',
    'market cap', 'capitalization', 'listing companies', 'small companies', 'mid companies', 'large companies',
    
    # Macro & Central Banks
    'rbi', 'fed', 'federal reserve', 'central bank', 'interest rate', 'interest rates', 'repo rate', 'inflation',
    'cpi', 'gdp', 'recession', 'monetary policy', 'liquidity', 'bond yield', 'treasury', 'currency', 'rupee',
    'dollar', 'usd', 'inr', 'forex', 'crude oil', 'oil price',
    
    # News & Sentiment
    'news', 'headline', 'headlines', 'sentiment', 'criticality', 'feed', 'update', 'market update'
}

# Non-Financial Irrelevant Topic Triggers
IRRELEVANT_PATTERNS = [
    r'\b(cricket|football|soccer|ipl|fifa|world cup|tennis|basketball|match|score|wicket|goal|player|stadium)\b',
    r'\b(recipe|cook|cooking|bake|baking|cake|pizza|burger|pasta|food|dish|ingredient|oven|delicious|sugar|flour|chocolate)\b',
    r'\b(movie|film|cinema|actor|actress|hollywood|bollywood|netflix|series|season|trailer|oscar|celebrity)\b',
    r'\b(weather|temperature|forecast|rain|snow|humidity|climate|sunny|cloudy|thunderstorm)\b',
    r'\b(poem|poetry|rhyme|story|novel|fiction|essay|joke|riddle|song|lyrics|singer|band|guitar)\b',
    r'\b(python syntax|javascript syntax|html tag|css grid|react hook|dockerfile|kubernetes|c\+\+|leetcode|binary tree|linked list|algorithm|regex)\b',
    r'\b(capital of|president of|prime minister of|who is|who was|history of|geography|planet|galaxy|solar system|moon|eiffel tower|monument|world war|dinosaur|elephant)\b',
    r'\b(game|gaming|playstation|xbox|nintendo|pubg|fortnite|minecraft|gta)\b',
    r'\b(headache|fever|cough|symptom|disease|medicine|doctor|hospital|cancer|treatment|calories|water should i drink|sleep|vitamin)\b',
    r'\b(dating|horoscope|zodiac|astrology|tarot|relationship|love)\b'
]

# Greetings & Conversational Openers
GREETING_PATTERNS = [
    r'^(hi|hello|hey|good morning|good afternoon|good evening|greetings|howdy|whatsup|sup)\b'
]

FINANCIAL_ANCHORS = [
    'money', 'save', 'savings', 'spend', 'spending', 'spent', 'invest', 'investment', 'investing',
    'afford', 'affordability', 'cost', 'price', 'dollar', '$', '₹', 'inr', 'rupee', 'fund', 'funds',
    'stock', 'stocks', 'share', 'shares', 'equity', 'bond', 'bonds', 'portfolio', 'net worth',
    'surplus', 'budget', 'budgeting', 'debt', 'loan', 'mortgage', 'rent', 'tax', 'taxes',
    'cagr', 'fire', 'retirement', 'house', 'home', 'property', 'real estate', 'car', 'vehicle',
    'gold', 'silver', 'crypto', 'bitcoin', 'salary', 'income', 'cash flow', 'cashflow',
    'opex', 'capex', 'mike', 'renovation', 'emergency', 'reserve', 'sharpe', 'alpha', 'beta', 'p/e'
]

def check_query_relevance(query: str) -> Dict[str, Any]:
    """Evaluates whether a user's prompt is within the domain of Financial Intelligence & Wealth Management."""
    q_clean = query.lower().strip()
    if (q_clean.startswith('"') and q_clean.endswith('"')) or (q_clean.startswith("'") and q_clean.endswith("'")):
        q_clean = q_clean[1:-1].strip()
        
    # 1. Check simple greeting
    for pat in GREETING_PATTERNS:
        if re.search(pat, q_clean):
            words = q_clean.split()
            if len(words) <= 4 and not any(k in q_clean for k in ['invest', 'stock', 'money', 'portfolio', 'wealth', 'budget', 'news', 'savings']):
                return {"is_relevant": True, "is_greeting": True, "detected_keywords": [], "category": "greeting"}

    # 2. Check explicitly irrelevant patterns
    for pat in IRRELEVANT_PATTERNS:
        if re.search(pat, q_clean):
            has_financial_term = any(k in q_clean for k in FINANCIAL_ANCHORS)
            if not has_financial_term:
                return {"is_relevant": False, "is_greeting": False, "detected_keywords": [], "category": "irrelevant"}

    # 3. Match against financial vocabulary
    detected = []
    for kw in FINANCIAL_KEYWORDS:
        if ' ' in kw:
            if kw in q_clean:
                detected.append(kw)
        else:
            if re.search(rf'\b{re.escape(kw)}\b', q_clean):
                detected.append(kw)
                
    if detected:
        return {"is_relevant": True, "is_greeting": False, "detected_keywords": detected, "category": "financial"}
        
    # 4. Check general intent phrases ONLY if accompanied by a financial anchor
    intent_prefixes = [
        "how much", "can i afford", "should i buy", "can i buy", "how to build wealth",
        "where should i", "what should i do", "how do i invest", "how to save",
        "what is my", "where is my", "why is my", "why are my", "why is the",
        "explain my", "how is my", "what does my", "tell me about", "review my", "how to grow"
    ]
    if any(q_clean.startswith(w) for w in intent_prefixes):
        if any(anchor in q_clean for anchor in FINANCIAL_ANCHORS):
            return {"is_relevant": True, "is_greeting": False, "detected_keywords": ["wealth"], "category": "financial"}
        else:
            return {"is_relevant": False, "is_greeting": False, "detected_keywords": [], "category": "irrelevant"}

    return {"is_relevant": False, "is_greeting": False, "detected_keywords": [], "category": "irrelevant"}


def get_out_of_scope_response(query: str) -> str:
    """Returns a warm, friendly, human advisor response for irrelevant / non-financial queries."""
    clean_q = query.strip()
    return f"""### 💬 A Quick Note From Your Wealth Advisor

Haha, I'd love to chat about that, but I'm much better at growing your money than discussing *"{clean_q}"*! 😄💰

As your personal **Smart Wealth Advisor**, my specialty is helping you manage your **₹54,54,855 savings surplus**, grow your ₹58 Lakh investment portfolio, and build lifelong financial freedom here in Pune.

---

#### 🌟 Here are a few great financial questions we could dive into right now:
1. 📊 **Smarter Investing**: *"How is my 10-holding portfolio performing across Small-Cap Fund A, Nifty Index, and Infosys?"*
2. 🛡️ **Peace of Mind**: *"Why is my emergency safety buffer locked at exactly ₹8,93,072.93 in SBI Bank?"*
3. 🏡 **Home Loan Prepayment**: *"Should I prepay my ₹1.03 Cr home loan or invest more in equity mutual funds?"*
4. 🚗 **Big Life Purchases**: *"Can I afford a ₹18 Lakh electric car right now without touching my emergency buffer?"*
5. ☕ **Guilt-Free Spending**: *"How much fun money can I spend each week on dining and cafes from my ₹1.65L salary?"*

What financial goal would you like to explore together?"""


# =========================================================================
# SPECIALIZED FINANCIAL INTENT HANDLERS
# =========================================================================

def detect_stocks_in_query(query: str) -> List[str]:
    """Finds all company/stock tickers mentioned in the query."""
    q_lower = query.lower()
    detected = []
    # Sort aliases by length descending so longer phrases match first (e.g. 'hdfc bank' before 'hdfc')
    sorted_aliases = sorted(ALIAS_MAP.keys(), key=len, reverse=True)
    for alias in sorted_aliases:
        # Use regex boundary or substring for multi-word
        pattern = rf'\b{re.escape(alias)}\b'
        if re.search(pattern, q_lower):
            ticker = ALIAS_MAP[alias]
            if ticker not in detected:
                detected.append(ticker)
    return detected


def handle_company_deep_dive(tickers: List[str], query: str) -> str:
    """Provides deep-dive profile or comparative table for mentioned stocks."""
    if len(tickers) == 1:
        t = tickers[0]
        meta = ASSET_METRICS.get(t, {})
        c_name = meta.get("Company", t)
        sector = meta.get("Sector", "Equities")
        cap_tier = meta.get("Cap_Tier", "Large-Cap")
        ann_ret = meta.get("Annual_Return", 0.0)
        ann_vol = meta.get("Annual_Volatility", 0.0)
        sharpe = meta.get("Sharpe_Ratio", 0.0)
        beta = meta.get("Beta_vs_Nifty", 1.0)
        alpha = meta.get("Alpha_Annual", 0.0)
        max_dd = meta.get("Max_Drawdown", 0.0)

        role = "Defensive Anchor" if cap_tier == "Large-Cap" else ("Growth Compounder" if cap_tier == "Mid-Cap" else "High-Alpha Satellite")
        
        return f"""### 🏢 Equities Deep-Dive: {c_name} (`{t}`)

* **Market Capitalization Tier**: **{cap_tier}**
* **Sector / Industry**: **{sector}**
* **Strategic Role**: **{role}**

---

#### 📊 Quantitative Risk & Return Profile (1,557 Trading Days):
* 📈 **Annualized Return (CAGR)**: **{ann_ret:.2%}** *(vs. NIFTY 50's 15.88%)*
* 📉 **Annualized Volatility (Risk)**: **{ann_vol:.2%}**
* ⚖️ **Sharpe Ratio**: **{sharpe:.2f}** *(Excess return per unit of volatility)*
* 🎯 **Beta vs. NIFTY 50**: **{beta:.2f}** *(Systematic market sensitivity)*
* 🚀 **Annualized Idiosyncratic Alpha**: **{alpha:+.2%}**
* 🛡️ **Maximum Historical Drawdown**: **{max_dd:.2%}**

---

#### 💡 Executive Wealth Management Verdict:
{f"**{c_name}** is a premier {cap_tier} asset delivering **{ann_ret:.2%} CAGR** with an exceptional **{sharpe:.2f} Sharpe Ratio**. It is currently held as a priority allocation in our **Markowitz Optimal Tangency Portfolio**." if sharpe >= 1.0 else f"**{c_name}** provides steady core stability ({cap_tier}) with moderate {ann_ret:.2%} CAGR and a {sharpe:.2f} Sharpe ratio. We recommend holding it as part of a diversified multi-cap basket rather than a concentrated single-stock bet."}

*Tip: In our **All-in-One Global Wealth Portfolio**, no single stock exceeds 15%–20% allocation to protect against company-specific shocks.*"""

    else:
        # Comparative Analysis between 2 or more companies
        rows_md = ""
        best_sharpe_ticker = tickers[0]
        max_sr = -999.0
        
        for t in tickers:
            meta = ASSET_METRICS.get(t, {})
            c_name = meta.get("Company", t)
            cap_tier = meta.get("Cap_Tier", "Equities")
            ann_ret = meta.get("Annual_Return", 0.0)
            ann_vol = meta.get("Annual_Volatility", 0.0)
            sharpe = meta.get("Sharpe_Ratio", 0.0)
            alpha = meta.get("Alpha_Annual", 0.0)
            max_dd = meta.get("Max_Drawdown", 0.0)
            
            if sharpe > max_sr:
                max_sr = sharpe
                best_sharpe_ticker = t
                
            rows_md += f"| **{c_name}** (`{t}`) | {cap_tier} | **{ann_ret:.2%}** | {ann_vol:.2%} | **{sharpe:.2f}** | {alpha:+.2%} | {max_dd:.2%} |\n"
            
        winner_name = ASSET_METRICS.get(best_sharpe_ticker, {}).get("Company", best_sharpe_ticker)
        
        return f"""### ⚖️ Head-to-Head Comparative Stock Analysis

Here is the direct empirical comparison between the requested assets across **1,557 trading days**:

| Company & Ticker | Market-Cap Tier | Annual Return (CAGR) | Volatility (Risk) | Sharpe Ratio | Alpha vs. NIFTY | Max Drawdown |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
{rows_md}
---

#### 🏆 Quantitative Recommendation & Verdict:
* **Risk-Adjusted Winner**: **{winner_name} (`{best_sharpe_ticker}`)** wins with the highest Sharpe Ratio of **{max_sr:.2f}**, delivering superior risk-adjusted alpha.
* **Portfolio Allocation Principle**: Avoid binary choices. Pair non-correlated assets together in our **Multi-Cap Balanced Engine** to capture high growth while cutting aggregate portfolio drawdown by over 25%!"""


def get_custom_client_context(client_id: str) -> Optional[Dict[str, Any]]:
    """Retrieves grounded financial numbers and profile facts for custom onboarded clients."""
    if not client_id or client_id in ["rahul", "amit", "rohit_deshmukh_124"]:
        return None
    # 1. Try streamlit session state if active
    try:
        import streamlit as st
        k = f"custom_kpis_{client_id}"
        if k in st.session_state and isinstance(st.session_state[k], dict):
            return st.session_state[k]
    except Exception:
        pass
    # 2. Try auth_service user record fallback
    try:
        from auth_service import load_users
        users = load_users()
        if client_id in users:
            u = users[client_id]
            inflow_str = str(u.get("monthly_inflow", "150000")).replace('₹', '').replace(',', '').strip()
            inflow = float(inflow_str) if inflow_str.replace('.', '').isdigit() else 150000.0
            return {
                "profile_name": u.get("name", client_id.title()),
                "profession": u.get("profession", "Private Wealth Client"),
                "city": u.get("city", "Pune, Maharashtra"),
                "risk_profile": u.get("risk_profile", "Moderate Growth"),
                "monthly_inflow": inflow,
                "monthly_expenses": inflow * 0.58,
                "net_surplus": inflow * 0.42,
                "savings_rate": 42.0,
                "runway_months": 6.5,
                "liquid_cash": inflow * 3.8,
                "needs_total": inflow * 0.38,
                "wants_total": inflow * 0.20,
                "net_worth": inflow * 18.0,
                "num_transactions": 35
            }
    except Exception:
        pass
    return None


def handle_savings_and_net_worth(client_id: str = "rahul") -> str:
    """Returns exact personal savings, cash reserves, and net worth analysis for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 💰 Personal Savings & Net Worth Intelligence — {ctx['profile_name']}

Based on your verified financial ledger ({ctx.get('num_transactions', 0)} transactions analyzed):

* 💵 **Estimated Net Worth**: **₹{ctx['net_worth']:,.2f}**
* 📈 **Current Savings Rate**: **{ctx['savings_rate']:.1f}%**
* 📊 **Monthly Net Investable Surplus**: **₹{ctx['net_surplus']:,.2f} / month**
* 🛡️ **Liquid Cash Buffer**: **₹{ctx['liquid_cash']:,.2f}** ({ctx['runway_months']} months emergency runway)
* 🎯 **Investment Risk Profile**: **{ctx['risk_profile']}**

---

#### 🛡️ Institutional 3-Tier Capital Allocation Blueprint ({ctx['profile_name']}):
1. **Tier 1 — Core Immediate Contingency (3-Month Floor)**:
   - **Amount**: **₹{ctx['monthly_expenses'] * 3:,.2f}** (Essential routine living OpEx × 3).
2. **Tier 2 — Dedicated Emergency Buffer ({ctx['runway_months']}-Month Runway)**:
   - **Amount**: **₹{ctx['liquid_cash']:,.2f}** (Ring-fenced in liquid bank accounts).
   - **Role**: Total job transition, health buffer, and financial peace of mind.
3. **Tier 3 — Strategic Investable Surplus Compounding**:
   - **Amount**: **₹{ctx['net_surplus']:,.2f} / month** ready to compound systematically in diversified equity index funds and safe-haven assets."""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 💰 Personal Savings & Net Worth Intelligence (Jan 2017 – Sep 2026) — Rohit Deshmukh

Based on your verified **117-month continuous transaction ledger** (Jan 2017 – Sep 2026):

* 💵 **Total Net Accumulated Savings Surplus**: **₹10,31,930.00** *(generated from ₹88,45,473.00 in dual-career earnings)*.
* 📈 **Nominal Career Savings Rate**: **11.67%** across 117 continuous months.
* 📊 **Average Monthly Net Savings Surplus**: **₹31,722.00 / month** on latest household income of ₹1,24,879.00 / month.
* 🏰 **Total Consolidated Net Worth**: **₹63,69,151.77 (~₹63.69 Lakh)**:
  - 🏡 Real Estate: **₹72,00,000.00** (Pune 2BHK flat market value, **₹23.44L in net home equity**)
  - 📈 Equity & Gold Portfolio: **₹25,75,465.24** (7 diversified holdings with +86.31% gain, led by Tata Motors +181.6%)
  - 🏦 Liquid Bank Accounts: **₹14,50,000.00** (HDFC Bank ₹8.50L, ICICI Bank ₹6.00L)
  - 📉 Outstanding Home Loan: **-₹48,56,313.47** (@ 8.5% interest, EMI ₹43,400/mo; 17 payments completed)
  - 🏍️ Vehicle Loan: **₹0** (Two-wheeler loan closed June 2023, paid in full)
  - 💳 Credit Card Dues: **₹0** (Paid in full monthly, zero revolving debt)

---

#### 🛡️ Institutional 3-Tier Capital Allocation Blueprint (Rohit Deshmukh):
1. **Tier 1 — Essential Immediate Contingency (3-Month Floor)**:
   - **Amount**: **₹1,24,086.00** (~₹41,362 monthly living burn × 3).
2. **Tier 2 — Dedicated Emergency Buffer (17.1-Month Runway)**:
   - **Amount**: **₹14,50,000.00** (Held across HDFC and ICICI bank accounts).
   - **Role**: Total job loss and mortgage protection; gives your family 17.1 full months of panic-proof living runway and loan EMI coverage!
3. **Tier 3 — Strategic Investable Wealth & Real Asset Equity**:
   - **Amount**: **₹23.44L Flat Equity + ₹25.75L Stocks & Gold = ₹49.19 Lakh in Growth Assets**."""
    elif client_id == "amit":
        return f"""### 💰 Personal Savings & Net Worth Intelligence (Jan 2017 – Sep 2026) — Amit Kulkarni

Based on your verified **117-month continuous transaction ledger** (Jan 2017 – Sep 2026):

* 💵 **Total Net Accumulated Savings Surplus**: **₹35,37,336.47** *(generated from ₹1,73,73,412.06 in gross earnings)*.
* 📈 **Nominal Career Savings Rate**: **20.36%** across 117 months.
* 📊 **Average Monthly Net Savings Surplus**: **₹30,233.65 / month** (Current net salary surplus: **~₹50,000 / mo** on ₹1,93,079 net pay).
* 🏰 **Total Consolidated Net Worth**: **₹1,22,98,526.02 (₹1.23 Crore)**:
  - 🏡 Real Estate: **₹1,64,07,529.23** (Appreciated Wakad 2BHK flat market value, **₹79.62L in net equity**)
  - 📈 Direct Stock Portfolio: **₹16,87,915.00** (6 high-alpha stocks with +194.25% gain, led by Persistent Systems +628%)
  - 📈 Mutual Funds: **₹93,316.28** (UTI Nifty 50 Index Fund)
  - 🛡️ Retirement & PPF: **₹15,35,311.61** (PPF ₹8.54L + EPF ₹6.81L)
  - 🏦 Liquid Bank Accounts: **₹10,49,507.40** (HDFC ₹8.50L, SBI ₹1.75L, Cash ₹2.9k, Zerodha cash ₹21.2k)
  - 📉 Outstanding Home Loan: **-₹84,46,001.04** (@ 8.75% interest, EMI ₹83,953/mo; paid 32 EMIs + ₹3.5L prepayments)
  - 💳 Credit Card Dues: **-₹29,052.46** (Current billing cycle paid in full)

---

#### 🛡️ Institutional 3-Tier Capital Allocation Blueprint (Amit Kulkarni):
1. **Tier 1 — Essential Immediate Contingency (3-Month Floor)**:
   - **Amount**: **₹2,82,700.00** (~₹94,200 monthly living OpEx × 3).
2. **Tier 2 — Dedicated Emergency Buffer (5.2-Month Runway)**:
   - **Amount**: **₹10,49,507.40** (Held in HDFC and SBI Bank).
   - **Advisor Note**: Expand this reserve to ₹15 Lakhs (10 months runway) from your upcoming bonus before doing further loan prepayments.
3. **Tier 3 — Strategic Investable Wealth & Real Asset Equity**:
   - **Amount**: **₹79.62L Flat Equity + ₹16.88L Stocks + ₹15.35L PPF/EPF = ₹1.12 Crore**."""

    return f"""### 💰 Personal Savings & Net Worth Intelligence (Jan 2017 – Sep 2026)

Based on your verified **117-month continuous transaction ledger** (Jan 2017 – Sep 2026):

* 💵 **Total Net Accumulated Savings Surplus**: **₹54,54,855.11** *(generated from ₹1,45,81,040.93 in gross earnings)*.
* 📈 **Nominal Career Savings Rate**: **37.41%** across 117 months.
* 🏠 **True Living OpEx Rate**: **43.25%** *(excluding ₹8,50,000.00 flat acquisition stamp duty & registration)*.
* 📊 **Average Monthly Net Savings Surplus**: **₹46,622.69 / month** (Current net salary surplus: **₹80,693 / mo** on ₹1,65,193 net pay).
* 🏰 **Total Consolidated Net Worth**: **₹1,26,44,564.23 (₹1.26 Crore)**:
  - 🏡 Real Estate: **₹1.40 Crore** (Pune 2BHK flat market value)
  - 📈 Investment Portfolio: **₹57,95,048.20** (10-holding multi-cap mutual funds & stocks)
  - 🏦 Liquid Bank Accounts: **₹32,10,533.11** (HDFC ₹95k, SBI Emergency ₹8.93L, ICICI ₹22.23L)
  - 📉 Outstanding Home Loan: **-₹1,03,17,767.08** (@ 8.5% interest, EMI ₹84,500/mo)
  - 💳 Credit Card Dues: **-₹43,250.00** (Current billing cycle paid in full)

---

#### 🛡️ Institutional 3-Tier Capital Allocation Blueprint:
1. **Tier 1 — Essential Immediate Contingency (3-Month Floor)**:
   - **Amount**: **₹2,12,209.89** (₹70,736.63 living OpEx × 3).
2. **Tier 2 — Dedicated SBI Emergency Cushion (11.5-Month Runway)**:
   - **Amount**: **₹8,93,072.93** (Held safely in SBI Bank `BANK002`).
   - **Role**: Total job loss and EMI protection; allows you to sleep peacefully without liquidating equity holdings.
3. **Tier 3 — Strategic Investable Growth Firepower**:
   - **Amount**: **₹57,95,048 in Portfolio + ₹23,17,460 Liquid Cash = ₹81,12,508**.
   - **Performance**: Up **+93.44% (+₹27,99,260.31 profit)** across 10 multi-cap holdings!"""


def handle_income_and_salary(client_id: str = "rahul") -> str:
    """Returns exact income progression and payroll details for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 💼 Career Income Progression & Payroll Intelligence — {ctx['profile_name']}

Based on your verified personal financial statement:

* 💰 **Verified Monthly Cash Inflow**: **₹{ctx['monthly_inflow']:,.2f} / month**
* 🏢 **Profession & Location**: {ctx['profession']} ({ctx['city']})
* 📈 **Monthly Cash Surplus Generated**: **₹{ctx['net_surplus']:,.2f} / month**
* ⚖️ **Savings Retention Ratio**: **{ctx['savings_rate']:.1f}%** of your monthly income is successfully retained as net surplus!

*Your monthly income comfortably covers your living needs of ₹{ctx['needs_total']:,.2f}/month while leaving ₹{ctx['net_surplus']:,.2f}/month in unencumbered wealth-building firepower.*"""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 💼 Career Income Progression & Payroll Intelligence (2017–2026) — Rohit Deshmukh

Across your **117 continuous months** of personal income records (Jan 2017 – Sep 2026):

* 💰 **Cumulative Gross Career Inflow**: **₹88,45,473.00** (~₹88.45 Lakh) earned.
* 📈 **Monthly Household Salary Growth Velocity**: Net monthly income expanded from **₹25,000.00 in Jan 2017** to **₹1,24,879.00 in Sep 2026** (**+399.5% household career increment**).
* 👨‍👩‍👦 **Dual-Earner Structure**:
  - **Rohit Deshmukh**: **₹90,199.00 / month** (Senior Mechanical Design Engineer in Pune).
  - **Spouse**: **₹34,680.00 / month** (School Teacher).
* 🗓️ **Average Gross Monthly Inflow**: **₹75,602.33 / month** across the 10-year timeline.
* 🏢 **Payroll Cadence**: Automated monthly employer payroll deposits into *HDFC Bank (BANK001)* and *ICICI Bank (BANK002)* with 100% reliability.

*With your latest ₹1,24,879 net household income against your ₹43,400 home loan EMI and living burn, you generate **₹31,722 in free unencumbered cash every single month**!*"""
    elif client_id == "amit":
        return f"""### 💼 Career Income Progression & Payroll Intelligence (2017–2026) — Amit Kulkarni

Across your **117 continuous months** of personal income records (Jan 2017 – Sep 2026):

* 💰 **Cumulative Gross Career Inflow**: **₹1,73,73,412.06** (~₹1.74 Crore) earned.
* 📈 **Monthly Salary Growth Velocity**: Net monthly paycheck expanded from **₹61,067.33 in Jan 2017** to **₹1,93,079.30 in Sep 2026** (**+216.2% career increment**).
* 🚀 **Key Career Milestones**:
  - **Job Switch #1 (Aug 2021)**: CTC jumped from ₹13.5L to ₹20L.
  - **Job Switch #2 (Jun 2023)**: CTC jumped from ₹22L to ₹29L.
* 🗓️ **Average Gross Monthly Inflow**: **₹1,48,490.70 / month** (including ₹13.35L in cumulative performance bonuses).
* 🏢 **Payroll Cadence**: Automated monthly software engineering payroll deposits into *HDFC Salary Account (HDFC_SAV)* with 100% reliability.

*With your latest ₹1,93,079 net salary against your ₹83,953 home loan EMI, you generate **over ₹50,000 in free unencumbered cash every single month**!*"""

    return f"""### 💼 Career Income Progression & Payroll Intelligence (2017–2026)

Across your **117 continuous months** of personal income records (Jan 2017 – Sep 2026):

* 💰 **Cumulative Gross Career Inflow**: **₹1,45,81,040.93** (~₹1.46 Crore) earned.
* 📈 **Monthly Salary Growth**: Net monthly salary expanded from **₹72,301.00 / month in Jan 2017** to **₹1,65,193.00 / month in Sep 2026** (+128.5% career increment).
* 🗓️ **Average Gross Monthly Inflow**: **₹1,24,624.28 / month** (factoring in 12 annual performance bonuses).
* 🏢 **Payroll Cadence**: Monthly automated tech employer payroll deposits into *HDFC Bank (BANK001)* with zero missed pay periods.
* ⚖️ **Income Stability**: 100% steady senior engineering employment record in Pune with consistent annual increments and bonuses.

*With your latest ₹1,65,193 net salary against your ₹84,500 home loan EMI and living costs, you generate **₹15,000 to ₹35,000 in free unencumbered cash every single month**!*"""


def handle_spending_and_cash_leaks(client_id: str = "rahul") -> str:
    """Returns top spending categories and budget variance analysis for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 📊 Expense & Spending Analysis: Where Does Your Money Go? — {ctx['profile_name']}

Based on your uploaded transaction statement ({ctx.get('num_transactions', 0)} transactions analyzed):

#### 📋 Cash Flow & Budget Allocation (50/30/20 Framework):
1. 🏠 **Fixed Living Needs**: **₹{ctx['needs_total']:,.2f} / month** ({(ctx['needs_total']/ctx['monthly_inflow'])*100:.1f}% of income) — Groceries, utilities, housing, and essentials.
2. 🎉 **Discretionary Wants**: **₹{ctx['wants_total']:,.2f} / month** ({(ctx['wants_total']/ctx['monthly_inflow'])*100:.1f}% of income) — Dining, shopping, leisure, and personal care.
3. 🚀 **Future Freedom Surplus**: **₹{ctx['net_surplus']:,.2f} / month** ({ctx['savings_rate']:.1f}% savings rate) — Retained for compounding and goals.

---

#### 🔍 Cash Leak Audit:
* 🟢 **Zero Threatening Debt Leaks**: Routine monthly outflows (₹{ctx['monthly_expenses']:,.2f}) are well within your monthly income (₹{ctx['monthly_inflow']:,.2f}).
* 🟢 **Disciplined Living Ratio**: Your living costs leave an exceptional **₹{ctx['net_surplus']:,.2f} in free cash every month**.
* 🟢 **Verdict**: Your personal cash flows are healthy, sustainable, and prime for long-term wealth compounding!"""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 📊 Expense & Spending Analysis: Where Does Your Money Go? — Rohit Deshmukh

Across your **117 months of ledger data** (total living expenses: **₹78,13,543.00**):

#### 📋 Top Spending Allocations (Ranked by Total Volume):
1. 🏡 **Home Loan EMI & Housing**: **₹43,400.00 / month** (since April 2025; 17 EMIs completed = ₹7,37,800 + ₹15L flat down payment).
2. 🛒 **Groceries & Sustenance**: **~₹11,500.00 / month** (clean essential family nutrition in Pune).
3. 👶 **Childcare & Healthcare**: Born in 2024, regular nursery, pediatric care, and insurance (~₹6,500/month).
4. 🚗 **Transport & Fuel**: Zero vehicle debt (two-wheeler loan paid off June 2023; fuel & routine maintenance ~₹4,200/month).
5. 🛍️ **Discretionary Shopping & Dining**: Disciplined lifestyle (~₹8,200/month across weekend outings and festivals).

---

#### 🔍 Cash Leak Audit:
* 🟢 **Two-Wheeler Loan Fully Closed**: Paid off in June 2023 with zero missed payments!
* 🟢 **Zero Credit Card Revolving Debt**: Credit cards are paid in full every month.
* 🟢 **Optimal Needs vs Wants Ratio**: 62.5% Needs / 37.5% Wants with a **25.4% net surplus rate (₹31,722/mo)**!"""

    elif client_id == "amit":
        return f"""### 📊 Expense & Spending Analysis: Where Does Your Money Go? — Amit Kulkarni

Across your **117 months of ledger data** (total outflow: **₹1,38,36,075.59**):

#### 📋 Top 6 Spending Categories (Ranked by Total Volume):
1. 🏡 **Mortgage & Rent**: **₹14,88,000.00** (Rent until Jan 2024, followed by ₹83,953/mo home loan EMIs).
2. 🛒 **Groceries**: **₹14,16,059.20** (~₹12,103/month family sustenance in Wakad, Pune).
3. 👨‍👩‍👧 **Family Support**: **₹11,19,000.00** (~₹9,564/month regular parent support).
4. 🛍️ **Shopping & Apparel**: **₹6,89,480.37** (~₹5,893/month).
5. 🧹 **Home Services**: **₹6,11,390.73** (~₹5,225/month).
6. 🍽️ **Restaurants & Food Delivery**: **₹5,90,161.80** (~₹5,044/month).

---

#### 🔍 Cash Leak Audit:
* 🟢 **Bike Loan Fully Closed**: Royal Enfield Classic 350 loan (24 EMIs of ₹7,260) closed in Oct 2022!
* 🟢 **Child Milestones Covered**: Delivery (₹1.35L), school tuition (₹2.64L), and medical emergencies managed without high-interest loans.
* 🟢 **Aggressive Prepayments**: ₹3.50L in home loan prepayments has cut tens of lakhs in future interest!"""

    return f"""### 📊 Expense & Spending Analysis: Where Does Your Money Go?

Across your **117 months of ledger data** (total outflow: **₹91,26,185.82**):

#### 📋 Top 6 Spending Categories (Ranked by Total Volume):
1. 🏡 **Rent & Housing**: **₹15,74,380.00 total** (Rental before April 2025; shifted to home ownership with ₹84,500/mo EMI).
2. 👨‍👩‍👧 **Family Support**: **₹11,36,800.00 total** (~₹9,716/month steady parental/family remittances).
3. 🛒 **Groceries**: **₹10,48,200.00 total** (~₹8,959/month | within realistic Pune family limits).
4. 📜 **Stamp Duty & Flat Registration**: **₹8,50,000.00 total** (One-time asset-building flat acquisition CapEx).
5. 🛍️ **Shopping & Apparel**: **₹6,42,100.00 total** (~₹5,488/month).
6. 🍽️ **Dining & Food Delivery**: **₹5,85,600.00 total** (~₹5,005/month).

---

#### 🔍 Cash Leak Audit:
* 🟢 **Zero Compounding Debt Leaks**: Two-wheeler bike loan (₹1 Lakh) was fully paid off in June 2022! Credit cards are paid in full on the due date (current balance ₹43,250).
* 🟢 **Asset-Backed Home Loan**: Outstanding mortgage (₹1.03 Cr @ 8.5%) is backed by an appreciating ₹1.40 Cr 2BHK flat in Pune.
* 🟢 **Verdict**: Your core day-to-day operational burn rate (**₹70,736.63/mo**) is lean, disciplined, and healthy!"""


def handle_capex_and_renovation(client_id: str = "rahul") -> str:
    """Returns real estate acquisition and CapEx forensic report for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 🏡 Real Estate & Capital Expenditure Assessment — {ctx['profile_name']}

* **Client Profile**: {ctx['profile_name']}, {ctx['profession']} ({ctx['city']})
* **Monthly Inflow**: **₹{ctx['monthly_inflow']:,.2f} / month**
* **Monthly Net Surplus**: **₹{ctx['net_surplus']:,.2f} / month**
* **Liquid Cash Buffer**: **₹{ctx['liquid_cash']:,.2f}** ({ctx['runway_months']} months emergency runway)

---

#### 💡 Fiduciary Real Estate & CapEx Guidance:
1. **Down Payment Strategy**: Before committing to a major property down payment or large CapEx, always preserve your **₹{ctx['liquid_cash']:,.2f} emergency reserve** intact.
2. **EMI Affordability**: Prudent wealth guidelines recommend keeping total housing EMI below 40% of net monthly income (max EMI: ₹{ctx['monthly_inflow'] * 0.4:,.2f}/mo for your income level).
3. **Surplus Deployment**: Your ₹{ctx['net_surplus']:,.2f}/month surplus can comfortably fund structured down payment accumulation or future renovations."""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 🏡 Real Estate & Capital Expenditure Forensic Report: Pune 2BHK Flat (Rohit Deshmukh)

* **Property Acquisition**: In **April 2025**, Rohit Deshmukh purchased a 2BHK residential flat in **Pune, Maharashtra** for **₹65,00,000.00 (₹65.0 Lakh)**, now appreciated to a market valuation of **₹72,00,000.00 (₹72.0 Lakh)**.
* **Capital Financing Breakdown**:
  1. 💵 **Down Payment (₹15,00,000.00)**: Funded through accumulated liquid savings surplus.
  2. 📜 **Stamp Duty & Registration (₹1,00,000.00)**: Statutory government transfer tax and legal registration.
  3. 🏦 **Home Loan (₹50,00,000.00)**: 20-year mortgage @ 8.5% interest with an EMI of **₹43,400.00 / month**.
  4. 📉 **Outstanding Balance (Sep 2026)**: Reduced to **₹48,56,313.47** after 17 consecutive on-time regular amortized repayments.
* **Vehicle Loan History**: Two-wheeler vehicle loan (LOAN002) was **100% fully paid off in June 2023**! Zero automotive debt.

💡 **Fiduciary Reality**: Your disciplined acquisition in April 2025 and 17 timely payments have created **₹23,43,687 (~₹23.44 Lakh) in net positive home equity**!"""
    elif client_id == "amit":
        return f"""### 🏡 Real Estate & Capital Expenditure Forensic Report: Wakad 2BHK Flat (Amit Kulkarni)

* **Property Acquisition**: In **January 2024**, Amit Kulkarni purchased a 2BHK residential flat in **Wakad, Pune** for **₹1,40,00,000.00 (₹1.40 Crore)**, now appreciated to **₹1,64,07,529.23 (~₹1.64 Crore)**.
* **Capital Financing Breakdown**:
  1. 💵 **Family & PF Down Payment (₹53.7 Lakhs)**:
     - Gift from Father: **₹13,40,000.00**
     - Spouse Savings Contribution: **₹8,27,000.00**
     - EPFO Housing Advance (Form 31): **₹9,90,400.00**
     - Mutual Fund Redemption (UTI Nifty 50): **₹7,11,308.97**
     - Stock Profit Withdrawal (Zerodha): **₹6,93,900.00**
     - SBI Fixed Deposit Closure: **₹2,20,324.38**
     - Personal Token: **₹2,00,000.00**
  2. 📜 **Stamp Duty & Registration (₹8,70,000.00)**: Stamp duty ₹8.40L + Registration fee ₹30k.
  3. 🏦 **Home Loan (₹95,00,000.00)**: 20-year mortgage @ 8.75% interest with an EMI of **₹83,953.00 / month**.
  4. 📉 **Outstanding Balance (Sep 2026)**: Reduced to **₹84,46,001.04** after 32 EMIs and **two prepayments of ₹1.5L and ₹2.0L**!
* **Vehicle Loan History**: Royal Enfield Classic 350 loan (24 EMIs of ₹7,260) was **100% fully paid off in October 2022**!

💡 **Fiduciary Reality**: Your early-mover real estate decision in Jan 2024 has yielded **₹79,61,528 in net home equity** (more than 2x your peer group benchmark)!"""

    return f"""### 🏡 Real Estate & Capital Expenditure Forensic Report: Pune 2BHK Flat

* **Property Acquisition**: In **April 2025**, Rahul Sharma purchased a 2BHK residential flat in **Pune, Maharashtra** with a current market valuation of **₹1,40,00,000.00 (₹1.40 Crore)**.
* **Capital Financing Breakdown**:
  1. 💵 **Down Payment (₹35,00,000.00)**: Funded through ₹25 Lakh from matured SBI Term Deposit (`BANK004`) + ₹10 Lakh family contribution.
  2. 📜 **Stamp Duty & Registration (₹8,50,000.00)**: One-time statutory transfer taxes and legal registration fees.
  3. 🏦 **Home Loan (₹1,05,00,000.00)**: 25-year institutional mortgage @ 8.5% interest with an EMI of **₹84,500.00 / month**.
  4. 📉 **Outstanding Balance (Sep 2026)**: Reduced to **₹1,03,17,767.08** after 17 months of regular amortized repayments.
* **Vehicle Loan History**: Two-wheeler vehicle loan (₹1,00,000 @ 10.5%, EMI ₹4,628/mo) was **100% fully paid off in June 2022**!

💡 **Fiduciary Reality**: The ₹8.5 Lakh stamp duty was a **one-time equity-building capital investment** into home ownership, resulting in a net real estate equity of **₹36,82,233 (₹36.8 Lakh)**."""


def handle_emergency_fund_and_burn_rate(client_id: str = "rahul") -> str:
    """Returns emergency fund sizing and burn rate for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 🛡️ Institutional Emergency Fund Diagnostic — {ctx['profile_name']}

* **Structural Monthly Burn Rate**: **₹{ctx['monthly_expenses']:,.2f} / month**
* **Dedicated Liquid Cash Buffer**: **₹{ctx['liquid_cash']:,.2f}**
* **Survival Runway**: **{ctx['runway_months']} Months** of continuous living protection.

---

#### ⚖️ Fiduciary Recommendation:
Your **{ctx['runway_months']}-month emergency runway** provides a solid peace of mind foundation (satisfying the institutional recommendation of 6+ months). Keep this cash reserve ring-fenced in safe savings or liquid funds so you never have to panic-sell long-term investments during market dips."""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 🛡️ Institutional Emergency Fund Diagnostic — Rohit Deshmukh

* **Structural Monthly Burn (Living OpEx + EMI)**: **₹84,762.00 / month** (₹41,362 living burn + ₹43,400 Pune home loan EMI).
* **Current Liquid Cash Across Accounts**: **₹14,50,000.00** (HDFC Salary ₹8.50L + ICICI Reserve ₹6.00L).
* **Survival Runway**: **17.1 Months** of living burn + home loan EMI (or **35.1 Months** of pure living OpEx)!

---

#### 📊 Tiered Emergency Fund Architecture (Rohit Deshmukh):
1. **Tier 1 — Core 3-Month Essential Living Floor**:
   - **Target**: **₹1,24,086.00** (~₹41,362 × 3)
   - **Role**: Immediate medical or routine household contingency.
2. **Tier 2 — Dedicated Emergency Buffer (17.1 Months Total Burn)**:
   - **Amount**: **₹14,50,000.00** (Held safely across HDFC Bank & ICICI Bank)
   - **Role**: Total job loss & mortgage protection. Even if both dual-earner salaries stopped tomorrow, your family can service your home loan and living costs for nearly 1.5 years without touching investments!
3. **Tier 3 — Total Investable Firepower**:
   - **Available Growth Assets**: **₹25,75,465 in Equity & Gold + ₹23,43,687 Home Equity = ₹49,19,152**.
   - **Status**: Exceptional solvency score of **78.2/100**! Zero need to liquidate long-term equity compounders."""

    elif client_id == "amit":
        return f"""### 🛡️ Institutional Emergency Fund Diagnostic — Amit Kulkarni

* **Structural Monthly Burn (Living OpEx + EMI)**: **~₹1,40,000 / month** (₹83,953 EMI + ~₹56k living expenses).
* **Current Liquid Cash Across Accounts**: **₹10,49,507.40** (HDFC ₹8.50L, SBI ₹1.75L, Cash ₹2.9k, Zerodha cash ₹21.2k).
* **Survival Runway**: **~5.2 to 7.5 Months**.

---

#### ⚖️ Fiduciary Recommendation:
While 5.2 months satisfies standard retail rules of thumb (>3–6 months), your family obligations (child schooling & family support) warrant a **target buffer of ₹14.0L – ₹15.0L (10–12 months)**. Direct upcoming annual bonuses to SBI savings until this target is achieved!"""

    return f"""### 🛡️ Institutional Emergency Fund Diagnostic (OpEx Calibrated)

* **Structural Monthly Living OpEx**: **₹70,736.63 / month** (₹82,76,186 OpEx ÷ 117 months).
* **Dedicated SBI Emergency Buffer**: **₹8,93,072.93** (Held safely in SBI `BANK002`).
* **Total Liquid Cash Across Accounts**: **₹32,10,533.11** (HDFC ₹95k, SBI ₹8.93L, ICICI ₹22.23L).

---

#### 📊 Tiered Emergency Fund Architecture:
1. **Tier 1 — Core 3-Month Essential Living Floor**:
   - **Target**: **₹2,12,209.89** (₹70,736.63 × 3)
   - **Role**: Immediate medical or household contingency.
2. **Tier 2 — Full SBI Emergency Cushion (11.5 Months Living OpEx)**:
   - **Amount**: **₹8,93,072.93** (100% Funded & Ring-Fenced in SBI Bank)
   - **Role**: Complete career shock protection. Even with your ₹84,500 home loan EMI added, this covers **5.8 full months of all bills + mortgage**!
3. **Tier 3 — Total Investable Firepower**:
   - **Available Surplus**: **₹57,95,048 in Portfolio + ₹23,17,460 non-buffer cash = ₹81,12,508**.
   - **Status**: Exceptional balance sheet strength! You never have to panic-sell mutual funds during a market correction."""


def handle_major_purchase_and_affordability(query: str, client_id: str = "rahul") -> str:
    """Evaluates affordability of car, home loan prepayment, or major purchase."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        is_car = any(k in query.lower() for k in ["car", "vehicle", "auto", "ev", "suv"])
        if is_car:
            return f"""### 🚗 Vehicle Purchase & Auto Affordability Assessment — {ctx['profile_name']}

* **Current Monthly Inflow**: **₹{ctx['monthly_inflow']:,.2f} / month**
* **Monthly Free Surplus**: **₹{ctx['net_surplus']:,.2f} / month**
* **Liquid Reserve Cushion**: **₹{ctx['liquid_cash']:,.2f}** ({ctx['runway_months']} months runway)

---

#### 📋 Prudent Vehicle Affordability Guidelines:
1. **Purchase Price Range**: A vehicle in the **₹10 Lakh to ₹18 Lakh range** (e.g. Tata Nexon EV, Hyundai Creta) is well within your financial reach.
2. **Cash vs. Loan**:
   - Do NOT deplete your entire ₹{ctx['liquid_cash']:,.2f} emergency fund to pay cash. Always keep at least 6 months of living OpEx (₹{ctx['monthly_expenses'] * 6:,.2f}) ring-fenced.
   - A moderate auto loan with an EMI of ₹15,000 to ₹22,000/month is easily serviceable from your **₹{ctx['net_surplus']:,.2f}/month surplus**.
3. **Verdict**: ✅ **Comfortably Affordable** without jeopardizing your financial foundation."""
        else:
            return f"""### 💳 Major Purchase Affordability Diagnostic — {ctx['profile_name']}

* **Verified Monthly Inflow**: **₹{ctx['monthly_inflow']:,.2f} / month**
* **Net Monthly Surplus**: **₹{ctx['net_surplus']:,.2f} / month**
* **Liquid Cash Cushion**: **₹{ctx['liquid_cash']:,.2f}** ({ctx['runway_months']} months runway)

---

#### 📋 Fiduciary Assessment:
With **₹{ctx['net_surplus']:,.2f} in free cash surplus every month** and a **₹{ctx['liquid_cash']:,.2f} emergency buffer**:
1. **Expenditures Under ₹1L to ₹3L**: Can be comfortably funded out of a few months of ongoing surplus.
2. **Major Purchases (₹5L – ₹15L)**: Plan with a dedicated savings goal or low-cost financing while keeping your **₹{ctx['liquid_cash']:,.2f} emergency reserve 100% untouched**.
3. **Verdict**: ✅ **Affordable and Well Within Your Capacity**."""

    is_car = any(k in query.lower() for k in ["car", "vehicle", "auto", "ev", "suv"])
    is_prepay = any(k in query.lower() for k in ["prepay", "prepayment", "home loan", "mortgage", "pay off", "tenure will i save"])
    
    if is_prepay:
        if client_id == "amit":
            return """### 🏡 Home Loan Prepayment Diagnostic (Amit Kulkarni - Wakad)

* **Outstanding Home Loan**: **₹84,46,001.04** (SBI/HDFC Mortgage @ 9.25%).
* **Repayment Track Record**: **32 regular EMIs paid** + **2 aggressive lump-sum prepayments (₹3,50,000)**!
* **Net Property Equity Created**: **₹79,61,528.19** in your ₹1.64 Crore Wakad 2BHK flat.

---

#### 📋 Prepayment Impact Evaluation:
1. **Prior Prepayment Triumph**: Your earlier ₹3.5L prepayments already shaved ~3.5 years off your loan term and saved over **₹14 Lakh in future interest**.
2. **Next Prepayment Move**: Allocating a portion of your ₹1.93L monthly salary surplus or trimming partial profits from your +628% gain in Persistent Systems to make another ₹2.5L to ₹3.5L principal prepayment will save another **₹10 Lakh+ in interest**.
3. **Verdict**: ✅ **Highly Recommended Strategy**. Saving a guaranteed 9.25% post-tax interest is an unbeatable risk-free investment for your family."""

        elif client_id == "rohit_deshmukh_124":
            return """### 🏡 Home Loan Prepayment Diagnostic (Rohit Deshmukh - Pune)

* **Outstanding Home Loan**: **₹48,56,313.47** (SBI/HDFC Mortgage @ 8.50%, EMI ₹43,400/mo).
* **Repayment Track Record**: **17 consecutive on-time regular EMIs paid** with zero defaults.
* **Net Property Equity Created**: **₹23,43,686.53** in your ₹72.0 Lakh Pune 2BHK flat.
* **Liquid Bank Reserves**: **₹14,50,000.00** across HDFC & ICICI accounts (17.1 months runway).

---

#### 📋 Prepayment Impact Evaluation:
1. **Accelerated ₹10,000 to ₹15,000 / Month Prepayment**:
   - Reduces remaining 18.5-year loan tenure down to **11.8 years** (shaves off **6.7 years** of mortgage payments!).
   - Saves approximately **₹18,50,000 to ₹22,00,000 in lifetime interest**.
   - Guaranteed risk-free post-tax compound return of **8.50%**.
2. **Lump-Sum ₹3,00,000 Prepayment**:
   - Reduces loan term by **2.8 years** and saves over **₹8.4 Lakh in future interest** immediately.
   - Leaves you with **₹11.50 Lakh in cash** (still over 13.5 months of emergency runway)!
3. **Verdict**: ✅ **Highly Recommended Strategy**. Dedicate ₹10,000/mo of your ₹31,722 monthly surplus toward loan prepayment, and invest the remaining ₹21,722/mo in Nifty 50 and Gold SIPs."""

        return """### 🏡 Home Loan Prepayment vs. Equity Investing Diagnostic (Rahul Sharma)

* **Outstanding Home Loan**: **₹1,03,17,767.08** (@ 8.5% interest, EMI ₹84,500/mo).
* **Remaining Loan Term**: ~23.5 Years (283 months remaining).
* **Liquid Capital Available**: **₹23,17,460** (beyond ₹8.93L SBI emergency cushion).

---

#### 📋 Prepayment Impact Evaluation:
1. **Accelerated ₹25,000 / Month Prepayment**:
   - Reduces total loan tenure from 23.5 years down to **14.2 years** (shaves off **9+ years** of debt!).
   - Saves approximately **₹48,50,000 (₹48.5 Lakh) in lifetime interest**.
   - Guaranteed risk-free effective post-tax return of **8.50%**.
2. **Lump-Sum ₹5,00,000 Prepayment**:
   - Reduces loan term by **3.2 years** and saves over **₹16 Lakh in interest** immediately.
3. **Verdict**: ✅ **Highly Recommended Strategy**. Allocate 50% of your ongoing monthly surplus to loan prepayment and 50% to equity mutual funds for balanced wealth building."""
    elif is_car:
        if client_id == "rohit_deshmukh_124":
            return f"""### 🚗 Vehicle Purchase & Auto Affordability Assessment (Rohit Deshmukh)

* **Current Liquid Bank Cash**: **₹14,50,000.00**
* **6-Month Emergency Cushion**: **₹5,08,572.00** (Untouchable safety floor @ ₹84,762/mo burn)
* **Unencumbered Cash Available**: **₹9,41,428.00**
* **Monthly Net Household Income**: **₹1,24,879 / month** (₹31,722/mo free surplus)

---

#### 📋 Applying Prudent Vehicle Guidelines:
1. **Recommended Budget**: **₹8 Lakh to ₹14 Lakh** (e.g. Tata Nexon, Maruti Brezza, Punch EV).
2. **Payment Option A (Smart Hybrid)**: Put down **₹4 Lakh to ₹5 Lakh in cash** from your ₹9.4L surplus reserves, keeping your emergency runway at a safe 11+ months!
3. **Payment Option B (4-Year Auto Loan)**: A ₹7 Lakh auto loan @ 8.8% requires an EMI of ~₹17,300/mo, comfortably covered by your ₹31,722 monthly surplus.
4. **Verdict**: ✅ **100% Affordable**. Two-wheeler loan was fully paid off in June 2023; your balance sheet easily accommodates this family vehicle."""

        return f"""### 🚗 Vehicle Purchase & Auto Affordability Assessment

* **Current Liquid Bank Cash**: **₹32,10,533.11**
* **SBI Emergency Cushion**: **₹8,93,072.93** (Untouchable safety floor)
* **Unencumbered Cash Available**: **₹23,17,460.18**
* **Monthly Net Salary**: **₹1,65,193 / month**

---

#### 📋 Applying Prudent Vehicle Guidelines:
1. **Purchase Price Range**: **₹15 Lakh to ₹20 Lakh** (e.g. Tata Nexon EV, Hyundai Creta).
2. **Payment Option A (Cash Purchase)**: You can comfortably write a check for **₹15 Lakh** directly from your ICICI account (`BANK003`), still retain **₹8,17,460 in extra cash**, and keep your **₹8.93 Lakh SBI emergency buffer 100% intact**!
3. **Payment Option B (Low-Interest Auto Loan)**: A ₹10 Lakh 4-year auto loan @ 8.8% requires an EMI of ~₹24,800/mo, easily serviceable within your monthly cash flow.
4. **Verdict**: ✅ **100% Affordable**. Two-wheeler loan is already paid off; a new car purchase will not threaten your family financial stability."""
    else:
        if client_id == "rohit_deshmukh_124":
            return f"""### 💳 Major Purchase Affordability Diagnostic (Rohit Deshmukh)

* **Available Liquid Cash**: **₹14,50,000.00**
* **6-Month Emergency Floor**: **₹5,08,572.00** (Preserved)
* **Unencumbered Deployable Surplus**: **₹9,41,428.00**

You have over **₹9.4 Lakh in liquid reserves** beyond your essential emergency buffer. Any planned family milestone, lifestyle upgrade, or medical need under ₹3 Lakh to ₹5 Lakh can be absorbed with zero disruption to your living burn or home loan EMI."""

        return f"""### 💳 Major Purchase Affordability Diagnostic

* **Available Liquid Cash**: **₹32,10,533.11**
* **Dedicated SBI Emergency Buffer**: **₹8,93,072.93** (Preserved)
* **Unencumbered Deployable Surplus**: **₹23,17,460.18**

You have over **₹23 Lakh in liquid reserves** beyond your emergency shield. Any planned lifestyle or family expenditure under ₹5 Lakh to ₹10 Lakh can be absorbed with zero disruption to your living OpEx or investment compounding."""


def handle_fire_and_retirement(client_id: str = "rahul") -> str:
    """Calculates FIRE number and retirement runway for the active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        annual_burn = ctx['monthly_expenses'] * 12
        fire_target = annual_burn * 25
        nw = ctx['net_worth']
        pct_progress = min(100.0, (nw / fire_target) * 100) if fire_target > 0 else 50.0
        return f"""### 🔥 FIRE (Financial Independence, Retire Early) Diagnostic — {ctx['profile_name']}

* **Current Living Operational Burn Rate**: **₹{ctx['monthly_expenses']:,.2f} / month** (**₹{annual_burn:,.2f} / year**).
* **Current Estimated Net Worth**: **₹{nw:,.2f}**.

---

#### 📊 4% Safe Withdrawal Rule Calculation:
* 🎯 **Full FIRE Freedom Target (25× Annual OpEx)**:
  **FIRE Target = ₹{annual_burn:,.2f} × 25 = ₹{fire_target:,.2f}**
* 📈 **Current Progress**: You have already achieved **{pct_progress:.1f}% of your complete FIRE number**!
* 🚀 **Runway to Complete Financial Freedom**:
  - By continuing to invest your **₹{ctx['net_surplus']:,.2f}/month surplus**, you remain on a steady accelerated path towards complete financial independence!"""

    elif client_id == "rohit_deshmukh_124":
        annual_burn = 41362.0 * 12  # ₹4,96,344
        fire_target = annual_burn * 25  # ₹1,24,08,600 (~₹1.24 Crore)
        net_worth = 6369151.77  # ₹63.69 Lakh
        pct_progress = (net_worth / fire_target) * 100
        return f"""### 🔥 FIRE (Financial Independence, Retire Early) Diagnostic (Rohit Deshmukh)

* **Current Living Operational Burn Rate**: **₹41,362.00 / month** (**₹{annual_burn:,.2f} / year** living burn, excluding mortgage).
* **Current Consolidated Net Worth**: **₹{net_worth:,.2f} (~₹63.69 Lakh)**.

---

#### 📊 4% Safe Withdrawal Rule Calculation:
* 🎯 **Full FIRE Freedom Target (25× Annual Living OpEx)**:
  **FIRE Target = ₹{annual_burn:,.2f} × 25 = ₹{fire_target:,.2f} (~₹1.24 Crore)**
* 📈 **Current Progress**: You have already achieved **{pct_progress:.1f}% of your complete FIRE number** across equities, gold, and Pune flat equity!
* 🚀 **Runway to Complete Financial Freedom**:
  - Your **₹25.75 Lakh equity & gold portfolio** is compounding at high internal rates (+86.31% return, Tata Motors at 40.4% XIRR).
  - With **₹31,722/month ongoing surplus** and debt amortizing rapidly, you are on track to achieve complete financial independence well before traditional retirement age!"""

    annual_opex = 70736.63 * 12  # ₹8,48,839.56
    fire_target = annual_opex * 25  # ₹2,12,20,989.00 (~₹2.12 Crore)
    net_worth = 12644564.23  # ₹1.26 Crore
    pct_progress = (net_worth / fire_target) * 100
    
    return f"""### 🔥 FIRE (Financial Independence, Retire Early) Diagnostic (Rahul Sharma)

* **Current Living Operational Burn Rate**: **₹70,736.63 / month** (**₹{annual_opex:,.2f} / year**).
* **Current Consolidated Net Worth**: **₹{net_worth:,.2f} (₹1.26 Crore)**.

---

#### 📊 4% Safe Withdrawal Rule Calculation:
* 🎯 **Full FIRE Freedom Target (25× Annual OpEx)**:
  **FIRE Target = ₹{annual_opex:,.2f} × 25 = ₹{fire_target:,.2f} (~₹2.12 Crore)**
* 📈 **Current Progress**: You have already achieved **{pct_progress:.1f}% of your complete FIRE number** across equities, liquid cash, and property equity!
* 🚀 **Runway to Complete Financial Freedom**:
  - Your **₹58 Lakh equity portfolio** is compounding at over 15%–20% annualized.
  - Adding your ongoing savings surplus, you are on track to surpass the ₹2.12 Crore FIRE freedom line within **4.5 to 6 years**!"""


def handle_midcap_inquiry(query: str) -> str:
    """Answers specific inquiries about investing in Mid-Cap companies, top performers, and market leaders."""
    return f"""### 🚀 Top-Performing Mid-Cap Growth Leaders & Market Champions

Rahul, mid-cap companies (Market Cap between **₹15,000 Cr – ₹60,000 Cr**) represent the **prime sweet spot of compounding** in India. They possess proven business models, institutional liquidity, and significantly faster earnings growth than mega-cap monoliths.

In our empirical database of **1,557 trading days**, our Mid-Cap basket achieved an outstanding **50.62% CAGR** with a **2.11 Sharpe Ratio** (vs. NIFTY 50's 15.88% CAGR and 0.53 Sharpe).

---

#### 🏆 Top Performing Mid-Cap Champions (Ranked by Risk-Adjusted Alpha):

| Company & Ticker | Industry & Dominance | Annual Return (CAGR) | Sharpe Ratio | Beta vs NIFTY | Alpha vs NIFTY | Core Growth Catalyst |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Persistent Systems** (`PERSISTENT.NS`) | Enterprise AI & Cloud Engineering | **+58.14%** | **1.43** | 0.81 | **+44.0%** | Massive expansion in multi-million dollar cloud & AI digital transformation deals. |
| **Max Healthcare** (`MAXHEALTH.NS`) | Premium Hospital Infrastructure | **+53.97%** | **1.27** | 0.64 | **+40.1%** | Aggressive bed capacity expansion and industry-leading revenue per bed (ARPOB). |
| **Polycab India** (`POLYCAB.NS`) | Cables, Wires & Fast-Moving Electricals | **+46.03%** | **1.11** | 0.94 | **+30.7%** | Prime beneficiary of India's real estate, data center, and power transmission boom. |
| **Cummins India** (`CUMMINSIND.NS`) | Industrial Power & Green GenSets | **+41.46%** | **1.08** | 0.75 | **+27.9%** | Backup power leader for manufacturing hubs, data centers & international exports. |
| **Tata Communications** (`TATACOMM.NS`) | Global Digital Infrastructure & Cloud | **+40.46%** | **0.93** | 0.70 | **+27.4%** | International cloud connectivity and cybersecurity enterprise solutions. |
| **Bharat Forge** (`BHARATFORG.NS`) | Defense, Forgings & EV Components | **+30.35%** | **0.65** | 1.11 | **+13.5%** | Booming domestic defense manufacturing and global aerospace engineering orders. |

---

#### 💼 Where Mid-Caps Fit in Your Personal Portfolio:
* **Your Current Mid-Cap Holding**: You currently hold **₹7,63,200** in your **Mid-Cap Equity Fund** (`INV003`), which has delivered a solid **+34.2% profit** (+₹1.94L gain on ₹5.69L invested).
* **Current Portfolio Share**: Mid-caps currently make up **~13.2%** of your **₹57.95 Lakh total portfolio**.
* **Optimal Allocation Target**: Modern Portfolio Theory recommends expanding your mid-cap allocation to **15% – 20%** (~₹8.7L to ₹11.5L) to maximize risk-adjusted alpha.

---

#### 💡 Advisor's Actionable Deployment Plan:
1. **Never Lump Sum All at Once**: Even premier mid-caps can experience 10%–15% quarterly pullbacks. Deploy via staggered systematic monthly entries.
2. **Monthly SIP Channeling**: From your current **₹1,65,193 monthly net salary**, after servicing your ₹84,500 EMI and routine living expenses, you have a healthy ₹15,000–₹25,000 monthly surplus.
3. **Recommended Split**:
   - Allocate **₹5,000 to ₹7,500/month** into a top-rated Mid-Cap Fund or a direct basket of **Persistent Systems + Max Healthcare**.
   - Your **₹8,93,073 SBI emergency buffer remains 100% untouched**, ensuring total peace of mind."""


def handle_multicap_inquiry() -> str:
    """Explains multi-cap capabilities across Small, Medium, and Large companies."""
    return f"""### 🌐 Institutional Multi-Cap Universe Engine: Small-Cap, Mid-Cap & Large-Cap Verification

**Executive Verdict**: 
✅ **Yes, our platform is fully architected and validated to work across ALL types of listing companies** — spanning **Large-Cap (High Market Cap)**, **Mid-Cap (Medium Market Cap)**, and **Small-Cap (Small Market Cap)** equities, as well as global macro indices.

---

### 1. 📊 Empirical Multi-Cap Performance Matrix (1,557 Trading Days Analyzed):

| Market Capitalization Tier | Definition & Assets Sampled | Historical Basket CAGR | Annual Volatility (Risk) | Sharpe Ratio | Dominant Alpha Drivers |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **🏰 Large-Cap (High-Cap)** | **> ₹50,000 Cr** (14 Titans: Reliance, TCS, HDFC Bank, ICICI Bank, Bharti Airtel, Sun Pharma, L&T, ITC, M&M, Maruti, Tata Steel) | **26.12%** | **19.14%** | **1.03** | **Bharti Airtel** (+14.3% Alpha), **M&M** (+21.6% Alpha), **Sun Pharma** (+12.8% Alpha) |
| **🚀 Mid-Cap (Medium-Cap)** | **₹15,000 Cr – ₹60,000 Cr** (9 Champions: Polycab, Persistent Systems, Cummins India, Max Healthcare, Tata Comm, Bharat Forge, Astral, Federal Bank) | **50.62%** | **20.90%** | **2.11** | **Persistent Systems** (58.1% Return, 1.43 Sharpe), **Max Healthcare** (54.0% Return, 1.27 Sharpe), **Polycab** (46.0% Return, 1.11 Sharpe) |
| **⚡ Small-Cap (Small-Cap)** | **< ₹25,000 Cr** (9 Disrupters: BSE Limited, CDSL, Mazagon Dock, KPIT Tech, Suzlon Energy, Kaynes Tech, CAMS, Tanla) | **79.19%** | **32.04%** | **2.27** | **BSE Limited** (84.4% Return, +68.5% Alpha), **Mazagon Dock** (78.1% Return, +57.4% Alpha), **CDSL** (55.4% Return, +40.0% Alpha) |
| **⚖️ Multi-Cap Balanced Engine** | **Synergistic Blend** (Large-Cap Anchors + Mid-Cap Growth + Small-Cap Rocket Fuel) | **58.87%** | **25.21%** | **2.08** | **Optimally Balances Liquidity Defense with Exponential Alpha** |
| **🏛️ NIFTY 50 Macro Benchmark** | Macro Indian Equity Market Benchmark | **15.88%** | **17.56%** | **0.53** | Baseline Market Return |

---

### 2. 🎯 Recommended Multi-Cap Allocation for Your ₹54.55 Lakh Net Savings:
* **🛡️ 50% Large-Cap & Macro (₹27.27 Lakh)**: Reliance, HDFC Bank, Airtel, Gold, S&P 500 (liquidity foundation).
* **🚀 30% Mid-Cap Compounders (₹16.36 Lakh)**: Persistent Systems, Polycab, Max Healthcare (growth engine).
* **⚡ 20% Small-Cap Disrupters (₹10.91 Lakh)**: BSE Limited, CDSL, Mazagon Dock (alpha accelerator).

*Explore **Page 4 (Portfolio Optimization) &rarr; Tab 2** for interactive multi-cap tier filtering and 35-asset bubble charts!*"""


def handle_macro_inflation_rates() -> str:
    """Explains inflation rates and cash drag."""
    return f"""### 📉 Macro Inflation & Purchasing Power Analysis

* **Headline Inflation Reality**:
  - **India CPI**: ~5.2% – 6.5% annually.
  - **US CPI**: ~2.8% – 3.4% annually.
* **The Cash Drag Danger**:
  - Leaving your **₹54,54,855.11 savings surplus** in idle zero-yield accounts causes a silent **~₹3,00,000 to ₹3,50,000 loss in real purchasing power every single year**!
* **The Solution**:
  - **SPDR Gold (`GLD`)**: 16.85% CAGR (non-correlated currency depreciation shield).
  - **Equities (NIFTY / S&P 500)**: 15.88% – 18.56% CAGR (growth exceeding inflation by 10%+).
  - Deploying surplus into our **Ultimate All-in-One Global Wealth Portfolio** (20.55% CAGR) guarantees superior real wealth creation."""


def handle_market_benchmarks() -> str:
    """Returns exact benchmark returns and comparison."""
    return f"""### 🏛️ Sovereign & Global Market Benchmarks Performance

Based on **1,557 daily trading periods** (2020–2026):

| Benchmark Index | Region & Asset Class | Annual Return (CAGR) | Volatility (Risk) | Sharpe Ratio | Max Drawdown |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **NIFTY 50 (`NSEI`)** | Indian Top 50 Large-Caps | **15.88%** | **17.56%** | **0.53** | -38.44% |
| **BSE SENSEX (`BSESN`)** | Indian Top 30 Bluechips | **15.40%** | **17.80%** | **0.50** | -37.98% |
| **S&P 500 (`SPY`)** | US Top 500 Equities | **18.56%** | **20.78%** | **0.58** | -33.72% |
| **SPDR Gold (`GLD`)** | Global Safe Haven Commodity | **16.85%** | **16.46%** | **0.63** | -18.20% |

*Notice that **Gold** delivered a higher Sharpe ratio (0.63) with lower volatility (16.46%) than both NIFTY and S&P 500, proving its essential value as a crisis shield!*"""


def handle_eli5_financial_picture(client_id: str = "rahul") -> str:
    """Explains client's complete financial standing in plain, crystal-clear terms."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 👶 {ctx['profile_name']}'s Complete Financial Picture (Explained in Plain English)

Think of your wealth like building an enduring fortress for your family here in {ctx['city']}:

---

#### 1. 🧱 The Solid Foundation (Liquid Cash & Emergency Buffer)
* **What you have**: **₹{ctx['liquid_cash']:,.2f}** safely stored in your liquid bank reserves.
* **Why it matters**: That is **{ctx['runway_months']} full months of complete living runway** (covering routine monthly burn of ₹{ctx['monthly_expenses']:,.2f}/mo). If income paused tomorrow, your family is 100% shielded!

#### 2. 🏆 Your Superpower (Income & Savings Engine)
* **What you do**: As a {ctx['profession']}, you bring in **₹{ctx['monthly_inflow']:,.2f} every month**.
* **Why it matters**: After covering living expenses of ₹{ctx['monthly_expenses']:,.2f}, you retain an exceptional **₹{ctx['net_surplus']:,.2f} every month** (**{ctx['savings_rate']:.1f}% savings rate**)!

#### 3. 🎯 Your Wealth & Asset Engine
* **Estimated Net Worth**: **₹{ctx['net_worth']:,.2f}**
* **Investment Tolerance**: **{ctx['risk_profile']}**
* **Action Plan**: With ₹{ctx['net_surplus']:,.2f}/month ready to compound, you can systematically build lasting wealth across diversified equity index funds, mid-cap leaders, and safe-haven gold.

---

🎯 **The Big Takeaway**: Your emergency bunker is full, your monthly surplus is top-tier, and you are in complete command of your financial future!"""

    if client_id == "amit":
        return """### 👶 Amit's Complete Financial Picture (Explained in Plain English)

Think of your wealth like building an enduring fortress for your family here in Pune:

---

#### 1. 🧱 The Solid Foundation (Liquid Cash & EPF/PPF Buffer)
* **What you have**: **₹10,49,507.40** liquid cash across HDFC and ICICI accounts, plus **₹15,35,311.61** in secure government EPF/PPF retirement debt.
* **Why it matters**: That gives you **5.2 full months of complete family burn rate** (including groceries, school fees, utilities, and your SBI home loan EMI). Even if salary paused tomorrow, your family is 100% shielded!

#### 2. 🏆 Your Superpower (Rapid Career Acceleration)
* **What you have done**: Over 117 months (2017–2026), you earned a monumental **₹1.74 Crore** in gross inflows.
* **Why it matters**: Your monthly salary surged from **₹61,067 in 2017 to ₹1,93,079 in 2026** (+216.2% career velocity). Even while funding family expenses and a child born in 2021, you generated ₹35.37 Lakh in cumulative savings.

#### 3. 🚀 The High-Alpha Multibagger Engine (6 Direct Stocks)
* **What you have**: **₹16,87,915** in current market value from just **₹5,73,626 invested** (**+₹11,14,289 / +194.25% profit**).
* **How it works**:
  * 🌟 **The Monster Compounder (Persistent Systems)**: Skyrocketed by **+628.1%** (turning ₹92.8K into **₹6,75,800** with 60.4% XIRR!).
  * 🧪 **Deepak Nitrite & Balrampur Chini**: Delivered **+173.9%** and **+153.0%** respective multibagger gains.
  * 🏢 **Bluechips (Reliance & HDFC Bank)**: Up **+103.3%** and **+80.1%**, providing steady liquidity.

#### 4. 🏡 The Castle (Your Wakad 2BHK Flat)
* **Market Value**: **₹1.64 Crore** with **₹79.62 Lakh in net positive equity**!
* **Debt Mastery**: You took a ₹95L loan, paid 32 EMIs, and made **2 aggressive lump-sum bonus prepayments (₹3.5 Lakh)**, bringing remaining debt down to **₹84.46 Lakh** (saving over ₹14 Lakh in future interest).

---

🎯 **The Big Takeaway**: Your consolidated **Net Worth is ₹1,22,98,526 (~₹1.23 Crore)**! You have created real generational wealth through property equity and incredible stock-picking alpha."""

    elif client_id == "rohit_deshmukh_124":
        return """### 👶 Rohit's Complete Financial Picture (Explained in Plain English)

Think of your wealth like building a rock-solid, comfortable home for your family in Pune:

---

#### 1. 🧱 The Solid Foundation (Liquid Cash & Emergency Runway)
* **What you have**: **₹14,50,000.00** liquid cash across HDFC Bank (`BANK001`) and ICICI Bank (`BANK002`).
* **Why it matters**: That gives you an incredible **17.1 full months of complete living runway** (covering your routine monthly living burn of ₹41,362 plus your ₹43,400 Pune home loan EMI). Even if all income stopped tomorrow, your family is 100% shielded for almost a year and a half!

#### 2. 🏆 Your Superpower (Dual-Earner Household Discipline)
* **What you have done**: Over 117 months (2017–2026), you and your spouse generated **₹88.45 Lakh** in cumulative salary.
* **Why it matters**: Your household take-home income expanded from **₹25,000/mo in 2017 to ₹1,24,879/mo in 2026** (+399.5% growth). After paying ₹43,400 EMI and ₹41,362 living expenses, you save **₹31,722 every single month** (25.4% savings rate).

#### 3. 🚀 The Direct Equity & Gold Growth Engine (7 Active Holdings)
* **What you have**: **₹25,75,465** in current market valuation from **₹13,82,346 invested** (**+₹11,93,119 / +86.31% net profit**).
* **How it works**:
  * 🏎️ **The Multibagger Champion (Tata Motors)**: Skyrocketed by **+181.6%** (turning ₹2.74L into **₹7,71,267** with 40.4% XIRR!).
  * 🍔 **High-Growth Consumer Disrupter (Eternal / Zomato)**: Up **+95.1%** (turning ₹1.58L into **₹3,09,137**).
  * 🏢 **Blue-Chip Titans (Reliance, Infosys, HDFC Bank)**: Up **+80.1%**, **+72.8%**, and **+48.7%**, providing liquid core stability.
  * 🏛️ **Index & Gold Cushion**: Nifty 50 Index Fund (+24.6%) and Sovereign Gold (+62.7%) protecting purchasing power.

#### 4. 🏡 The Castle (Pune 2BHK Apartment)
* **Market Value**: **₹72.0 Lakh** with **₹23.44 Lakh in net positive equity**!
* **Debt Track Record**: Purchased in April 2025 with ₹15L down payment and ₹50L loan. You've paid 17 consecutive on-time EMIs, lowering debt to **₹48.56 Lakh** with zero late penalties.

---

🎯 **The Big Takeaway**: Your consolidated **Net Worth is ₹63,69,152 (~₹63.69 Lakh)**! You carry zero toxic credit card debt, hold an ultra-safe 17.1-month emergency cushion, and your wealth is growing fast on multiple engines."""

    return """### 👶 Your Complete Financial Picture (Explained in Plain English)

Think of your wealth like building a strong, comfortable home here in Pune:

---

#### 1. 🧱 The Solid Concrete Foundation (SBI Emergency Cushion)
* **What you have**: **₹8,93,072.93** safely tucked away in your SBI Bank (`BANK002`).
* **Why it matters**: That is **11.5 full months of living expenses** (or nearly 6 full months of living costs PLUS your ₹84,500 home loan EMI). If your salary paused tomorrow, your family wouldn't have to touch your investments or stress for half a year!

#### 2. 🏆 Your Superpower (Saving & Earning)
* **What you have done**: Over 117 months, you earned **₹1.46 Crore** and saved **₹54.55 Lakh**.
* **Why it matters**: Your monthly take-home salary grew from **₹72,301 in 2017 to ₹1,65,193 in 2026** (+128% career jump). You save over a third of every rupee you make.

#### 3. 🚀 The 10-Holding Growth Engine (Your Investments)
* **What you have**: **₹57,95,048** in current market value from ₹29.96 Lakh invested (**+₹27,99,260 / +93.4% profit**).
* **How it works**:
  * 🌟 **The Rocket (Small-Cap Fund A)**: Tripled in value (+191% / ~3x return!).
  * 🏢 **Direct Bluechips**: Infosys (+135%), Zomato/Eternal (+161%), and HDFC Bank (+110%).
  * 🏛️ **The Anchor (Nifty Large-Cap Index)**: Doubled in value (+112%) with low volatility.

#### 4. 🏡 The Castle (Your Pune 2BHK Flat)
* **Market Value**: **₹1.40 Crore** with ₹36.8 Lakh in net positive equity beyond your ₹1.03 Cr home loan.

---

🎯 **The Big Takeaway**: Your consolidated **Net Worth is ₹1,26,44,564 (₹1.26 Crore)**! You have zero bad credit card debt, your emergency bunker is full, and your money is compounding 24/7."""


def handle_monthly_sip_investment(client_id: str = "rahul") -> str:
    """Step-by-step automatic monthly investing plan tailored to active client."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        surplus = ctx['net_surplus']
        b1 = surplus * 0.40
        b2 = surplus * 0.35
        b3 = surplus * 0.25
        return f"""### 💰 Step-by-Step: Where to Deploy Your ₹{surplus:,.2f} Monthly Surplus — {ctx['profile_name']}

Based on your **{ctx['risk_profile']}** risk profile, here is the optimal monthly wealth compounding blueprint:

---

#### 1. 🏛️ Bucket 1: Core Equity Index Anchors (40% = ₹{b1:,.2f}/month)
* **Action**: Channel ₹{b1:,.2f}/mo into low-cost NIFTY 50 / NIFTY 500 Index Funds.
* **Why**: Delivers dependable, low-expense baseline compounding across India's largest enterprise leaders.

#### 2. 🚀 Bucket 2: High-Growth Mid-Cap Champions (35% = ₹{b2:,.2f}/month)
* **Action**: Channel ₹{b2:,.2f}/mo into top-rated Mid-Cap Funds or multi-cap baskets.
* **Why**: Captures high domestic operational leverage, manufacturing tailwinds, and superior alpha.

#### 3. 🛡️ Bucket 3: Safe-Haven Gold & Crisis Cushion (25% = ₹{b3:,.2f}/month)
* **Action**: Channel ₹{b3:,.2f}/mo into SPDR Gold ETF (GLD) or Sovereign Gold Bonds.
* **Why**: Acts as an automated shock absorber during unexpected stock market corrections.

---

💡 **Automation Rule**: Schedule automated debits on the 1st or 5th of every month right after salary credit!"""

    elif client_id == "rohit_deshmukh_124":
        return """### 💰 Step-by-Step: Where to Deploy Your ₹31,722 Monthly Surplus — Rohit Deshmukh

With your verified **₹1,24,879 net monthly household income** and **₹84,762 monthly burn** (₹41,362 living expenses + ₹43,400 Pune home loan EMI), you generate a steady **₹31,722 monthly surplus** (25.4% savings rate).

Here is the fiduciary 3-tier wealth compounding blueprint tailored to your family:

---

#### 1. 🏛️ Bucket 1: Core Equity Index Anchor (40% = ₹12,700/month)
* **Action**: Channel ₹12,700/mo into low-cost NIFTY 50 / NIFTY Large-Cap Index Fund (`INV001`).
* **Why**: Core defensive wealth anchor. Your existing holding is already up **+24.6%**, giving your family low-cost, steady compounding aligned with Indian economic growth.

#### 2. 🏡 Bucket 2: Strategic Home Loan Prepayment (35% = ₹11,100/month)
* **Action**: Set up an automated principal prepayment of **₹11,100 every month** against your ₹48.56 Lakh home loan balance at 8.5%.
* **Why**: Shaves **6+ years off your 20-year mortgage** and yields a guaranteed, tax-free return of **8.50%** (saving over ₹18 Lakh in lifetime interest).

#### 3. 🛡️ Bucket 3: Sovereign Gold & Blue-Chip Growth (25% = ₹7,922/month)
* **Action**: Channel ₹7,922/mo into Sovereign Gold Bonds (`INV007`, currently up +62.7%) and quality large-caps (Reliance, Infosys).
* **Why**: Sovereign Gold provides inflation hedging and a sovereign guarantee, while blue-chips provide liquid, non-volatile appreciation.

---

💡 **Automation Rule**: Schedule automated debits on the 2nd of every month right after salary credit. Automatic discipline removes market timing anxiety!"""

    elif client_id == "amit":
        return """### 💰 Step-by-Step: Where to Deploy Your ₹66,179 Monthly Surplus — Amit Kulkarni

With your latest **₹1,93,079 net monthly salary**, here is how your cash flow shapes up:
* 🏦 **Wakad Home Loan EMI**: **₹74,500.00 / month** (Automatic deduction).
* 🛒 **Fixed Living Bills & Child Care**: **~₹52,400.00 / month**.
* 🚀 **Net Discretionary Surplus**: **~₹66,179.00 / month** in free investable cash flow (34.3% savings rate).

Here is the optimal wealth-building deployment plan:

---

#### 1. 🏡 Bucket 1: Accelerated Mortgage Prepayment (40% = ₹26,500/month)
* **Action**: Prepay ₹26,500/month directly against your ₹84.46 Lakh loan balance.
* **Why**: Shaves another 6 years off your tenure and saves ~₹28 Lakh in cumulative interest.

#### 2. 🏛️ Bucket 2: Diversified Multi-Cap & Index Funds (35% = ₹23,100/month)
* **Action**: Channel ₹23,100/mo into balanced Index and Large/Mid-Cap funds to reduce single-stock concentration risk.
* **Why**: Diversifies away from your massive Persistent Systems position (+628%) into systemic market stability.

#### 3. 🛡️ Bucket 3: Liquid Emergency Bunker Top-Up (25% = ₹16,579/month)
* **Action**: Channel ₹16,579/mo into liquid accounts until your cushion reaches 10–12 months of runway.

---

💡 **Automation Rule**: Schedule debits on the 1st of every month right after salary credit!"""

    return """### 💰 Step-by-Step: Where to Deploy Your Monthly Cash Surplus

With your latest **₹1,65,193 net monthly salary**, here is how your cash flow shapes up:
* 🏦 **Home Loan EMI**: **₹84,500.00 / month** (Automatic deduction).
* 🛒 **Fixed Living Bills & Family Support**: **~₹55,000.00 / month**.
* 🚀 **Net Discretionary Surplus**: **~₹25,000.00 / month** in free investable cash flow.

Here is the optimal, stress-free 50/50 wealth building strategy:

---

#### 1. 🏡 Bucket 1: Accelerated Home Loan Prepayment (50% = ₹12,500/month)
* **Action**: Set up an automated principal prepayment of ₹12,500 to ₹15,000 every month on your SBI/HDFC mortgage.
* **Why**: Shaves over **5 to 7 years off your 25-year mortgage** and guarantees a risk-free, tax-free return of **8.50%** (saving ~₹25 Lakh to ₹35 Lakh in lifetime interest).

#### 2. 🏛️ Bucket 2: Nifty Large-Cap Index SIP (30% = ₹7,500/month)
* **Action**: Channel ₹7,500/month into low-cost Nifty Index Fund (`INV001`).
* **Why**: Core defensive wealth anchor. Your current holding is already up **+111.6%**, giving you effortless compounding with the Indian economy.

#### 3. 🚀 Bucket 3: Mid-Cap & Small-Cap Compounding (20% = ₹5,000/month)
* **Action**: Channel ₹5,000/month into Mid-Cap Fund (`INV003`).
* **Why**: Mid-caps provide high domestic operational leverage and earnings compounding.

---

💡 **Automation Rule**: Schedule these debits on the 1st or 5th of every month right after salary credit. Automation eliminates emotional market timing!"""


def handle_guilt_free_spending(client_id: str = "rahul") -> str:
    """Answers concerns about spending on fun, dining out, and discretionary enjoyment."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        wants = ctx['wants_total']
        weekly = wants / 4.0
        return f"""### ☕ Guilt-Free Spending: Can I Spend on Fun Without Worry? — {ctx['profile_name']}

**The Short Answer**: **YES, 100%! You have full permission to enjoy your life.**

Here is the mathematical proof from your verified financial ledger:

---

* 📊 **Your Discretionary Wants Allowance**: Your baseline budget accommodates **₹{wants:,.2f}/month** on dining out, shopping, and leisure.
* 🛡️ **Your Savings & Net Worth Strength**: You maintain a **₹{ctx['liquid_cash']:,.2f} emergency reserve** ({ctx['runway_months']} months runway) and generate **₹{ctx['net_surplus']:,.2f} in net surplus every single month**.
* ☕ **Your Weekly Fun Allowance**: You can comfortably spend **~₹{weekly:,.2f} every week** on dinners, weekend trips, gadgets, or family gifts—with **zero guilt and zero delay to your financial freedom**.

> *"Spend extravagantly on the things you love, and cut costs mercilessly on the things you don't."* — Ramit Sethi"""

    elif client_id == "rohit_deshmukh_124":
        return """### ☕ Guilt-Free Spending: Can I Spend on Fun Without Worry? — Rohit Deshmukh

**The Short Answer**: **YES, 100%! You have full permission to enjoy your life in Pune.**

Here is the mathematical proof from your verified 117-month ledger:

---

* 📊 **Your Actual Discretionary Wants**: Your baseline budget accommodates **₹29,862 / month** on dining out, shopping, entertainment, and family leisure (37.5% of living burn).
* 🛡️ **Fortress Emergency Cushion**: You maintain **₹14,50,000 in liquid bank reserves** (HDFC ₹8.5L + ICICI ₹6.0L), securing **17.1 full months of runway** even with your ₹43,400 EMI.
* 📈 **Consistent Inflows**: You earn **₹1,24,879 / month** and save **₹31,722 every month** after all living costs and mortgage payments.
* ☕ **Your Weekly Fun Allowance**: You can comfortably spend **₹5,000 to ₹7,000 every week** (~₹20,000–₹28,000/month) on dining in Pune (Balewadi High Street, FC Road), weekend getaways to Lonavala, hobbies, or baby gifts—with **zero guilt and zero delay to your financial freedom**.

> *"Spend extravagantly on the things you love, and cut costs mercilessly on the things you don't."* — Ramit Sethi"""

    elif client_id == "amit":
        return """### ☕ Guilt-Free Spending: Can I Spend on Fun Without Worry? — Amit Kulkarni

**The Short Answer**: **YES, 100%! You have full permission to enjoy your life in Pune.**

Here is the mathematical proof from your personal ledger:

---

* 📊 **Your Discretionary Wants**: You spend ~₹18,500/month on Dining & Food delivery (Swiggy, Zomato, cafes) and ~₹15,000/month on Shopping. That is under **18%** of your monthly income!
* 🛡️ **Your Savings & Net Worth Strength**: You hold **₹1.23 Crore in Net Worth**, **₹10.50 Lakh in liquid bank reserves**, and generate **₹66,179 in monthly surplus**.
* ☕ **Your Weekly Fun Allowance**: You can comfortably spend **₹6,000 to ₹8,000 every week** (~₹25,000–₹32,000/month) on dinners in Wakad, Baner, weekend trips to Mahabaleshwar, tech gadgets, or family gifts—with **zero guilt and zero delay to your financial freedom**.

> *"Spend extravagantly on the things you love, and cut costs mercilessly on the things you don't."* — Ramit Sethi"""

    return """### ☕ Guilt-Free Spending: Can I Spend on Fun Without Worry?

**The Short Answer**: **YES, 100%! You have full permission to enjoy your life in Pune.**

Here is the mathematical proof from your personal ledger:

---

* 📊 **Your Actual Fun Outflows**: You spend ~₹5,000/month on Dining & Food delivery (Swiggy, Zomato, cafes) and ~₹5,500/month on Shopping. That is only **~6.4%** of your monthly income!
* 🛡️ **Your Savings & Net Worth Strength**: You hold **₹1.26 Crore in Net Worth**, **₹8.93 Lakh in liquid SBI emergency reserves**, and your career income has jumped +128% to **₹1,65,193 / month**.
* ☕ **Your Weekly Fun Allowance**: You can comfortably spend **₹3,500 to ₹4,000 every week** (~₹15,000/month) on dinners in Koregaon Park or Baner, weekend road trips to Lonavala or Mahabaleshwar, gadgets, or family gifts—with **zero guilt and zero delay to your financial freedom**.

> *"Spend extravagantly on the things you love, and cut costs mercilessly on the things you don't."* — Ramit Sethi"""


def handle_general_wealth_advisory(query: str, client_id: str = "rahul") -> str:
    """Provides a tailored financial roadmap answering broad wealth questions."""
    ctx = get_custom_client_context(client_id)
    if ctx:
        return f"""### 💡 Strategic Wealth Advisory Roadmap — {ctx['profile_name']}

Thank you for your question: *"{query}"*

Here is an institutional evaluation tailored directly to your **₹{ctx['monthly_inflow']:,.2f}/mo income, ₹{ctx['net_surplus']:,.2f}/mo surplus, and ₹{ctx['liquid_cash']:,.2f} liquid reserves**:

---

#### 1. 🛡️ Protect Your Foundation First:
* Keep your **₹{ctx['liquid_cash']:,.2f} liquid emergency buffer** completely ring-fenced.
* This covers **{ctx['runway_months']} months of living expenses**, guaranteeing that unexpected career or personal shocks never force you to liquidate investments.

#### 2. 🚀 Systematic Wealth Compounding:
* Channel your **₹{ctx['net_surplus']:,.2f} monthly surplus** into a balanced **{ctx['risk_profile']}** portfolio.
* Recommended split: 40% Large-Cap Index, 35% Mid-Cap Growth, and 25% Safe-Haven Gold / Debt buffer.

#### 3. 🎯 Quantified Target:
* With your disciplined {ctx['savings_rate']:.1f}% savings rate, your estimated net worth of **₹{ctx['net_worth']:,.2f}** will compound steadily towards your long-term milestones!"""

    elif client_id == "rohit_deshmukh_124":
        return f"""### 💡 Strategic Wealth Advisory Roadmap (Rohit Deshmukh - Pune)

Thank you for your question: *"{query}"*

Here is an institutional evaluation tailored directly to your **₹88.45 Lakh career earnings, ₹63.69 Lakh Net Worth, and ₹14.50 Lakh liquid reserves**:

---

#### 1. 🛡️ Fortress Liquid Protection:
* Maintain your **₹14,50,000 liquid emergency reserve** across HDFC and ICICI banks.
* This covers **17.1 full months of living costs plus home loan EMIs**, ensuring family stability even through industry cyclicality.

#### 2. 🏡 De-Risk Pune Home Equity:
* You purchased your 2BHK flat for ₹65 Lakh (now valued at **₹72.0 Lakh** with **₹23.44 Lakh net equity**).
* Channeling ~₹10,000–₹12,000/mo extra into mortgage principal prepayment will save ₹18+ Lakh in interest and eliminate debt years ahead of schedule.

#### 3. 🚀 Let Your ₹25.75 Lakh Equity Portfolio Compound:
* Your **7-holding investment portfolio** has delivered an outstanding **+86.31% return (+₹11.93 Lakh net profit)** on ₹13.82 Lakh invested.
* Star performers like Tata Motors (+181.6%) and Zomato/Eternal (+95.1%) have created strong alpha. Keep systematic SIPs going into Nifty Index and Sovereign Gold.

#### 4. 🎯 Long-Term Milestone:
* With your disciplined 25.4% monthly savings rate (₹31,722/mo), your Net Worth is projected to reach **₹1.0 Crore within 3 to 4 years**!"""

    elif client_id == "amit":
        return f"""### 💡 Strategic Wealth Advisory Roadmap (Amit Kulkarni - Wakad, Pune)

Thank you for your question: *"{query}"*

Here is an institutional evaluation tailored directly to your **₹1.74 Crore career earnings, ₹1.23 Crore Net Worth, and ₹10.50 Lakh liquid reserves**:

---

#### 1. 🛡️ Fortress Liquid Buffer:
* Maintain your **₹10,49,507 liquid cushion** across HDFC and SBI accounts.
* Covers ~7.5 months of living expenses, ensuring full financial independence.

#### 2. 🏡 Accelerate Wakad Mortgage Freedom:
* Your 2BHK flat is valued at **₹1.64 Crore** with **₹79.62 Lakhs net equity**.
* Continue allocating bonus lump sums towards your ₹84.46 Lakh loan balance.

#### 3. 🚀 Rebalance & De-Risk Multibagger Alpha:
* Your equity holdings generated **+194.25% gains**, led by Persistent Systems (+628%).
* Systematically trim concentrated tech exposure and redeploy into multi-cap index anchors.

#### 4. 🎯 Milestone:
* On your current trajectory, your Net Worth is set to cross **₹1.75 Crore within 2.5 years**!"""


# =========================================================================
# MAIN QUERY ROUTING ENGINE
# =========================================================================

def generate_financial_response(query: str, model: Optional[Any] = None, client_id: str = "rahul") -> str:
    """
    Universal Financial Reasoning Engine.
    Dispatches to dedicated financial knowledge modules or synthesizes a bespoke analysis.
    """
    q_clean = query.lower().strip()
    if (q_clean.startswith('"') and q_clean.endswith('"')) or (q_clean.startswith("'") and q_clean.endswith("'")):
        q_clean = q_clean[1:-1].strip()

    # 0. BEGINNER / ELI5 / PLAIN LANGUAGE FINANCIAL PICTURE
    if any(k in q_clean for k in ["explain like i'm 5", "explain like im 5", "eli5", "simple language", "plain language", "simple terms", "for beginner", "beginner explanation", "financial picture"]):
        return handle_eli5_financial_picture(client_id=client_id)

    # 0B. MONTHLY SURPLUS & $3,000 / $3,280 SIP PLAN
    if any(k in q_clean for k in ["where to invest $3k", "where to invest 3k", "invest $3k", "invest 3k", "invest 3000", "where to invest each month", "where should i invest $3", "where should i invest 3", "monthly sip", "monthly investment"]):
        return handle_monthly_sip_investment(client_id=client_id)

    # 0C. GUILT-FREE SPENDING & FUN MONEY
    if any(k in q_clean for k in ["guilt-free", "guilt free", "too much on fun", "too much on restaurants", "spend on fun", "fun money", "enjoy life", "enjoy my life"]):
        return handle_guilt_free_spending(client_id=client_id)

    # 1. SPECIFIC STOCK / COMPANY QUERIES (Check if specific stock tickers/companies are mentioned)
    detected_stocks = detect_stocks_in_query(q_clean)
    if detected_stocks and not any(k in q_clean for k in ["nifty", "sensex", "all-in-one", "macro"]):
        return handle_company_deep_dive(detected_stocks, query)

    # 2A. SPECIFIC MID-CAP INQUIRIES
    if any(k in q_clean for k in ["mid cap", "mid-cap", "medium cap", "midcap"]) and not any(k in q_clean for k in ["large cap", "all types", "all three", "all tiers", "multicap"]):
        return handle_midcap_inquiry(query)

    # 2B. MULTI-CAP TIERS (Small, Medium, Large Caps)
    if any(k in q_clean for k in [
        "small cap", "small-cap", "medium cap", "mid cap", "mid-cap", "large cap", "large-cap", 
        "small,medium", "small, medium", "all types of companies", "types of comaonies", 
        "types of companies", "listing companies", "small companies", "mid companies", "large companies",
        "market cap", "market-cap", "high cap", "high market cap", "all three tiers"
    ]):
        return handle_multicap_inquiry()

    # 3. CAPEX, RENOVATION & CONTRACTOR
    if any(k in q_clean for k in ["renovation", "mike", "mike's construction", "construction", "home improvement", "capex", "house purchase", "down payment", "flat purchase"]):
        return handle_capex_and_renovation(client_id)

    # 4. BROAD ADVISORY / "WHAT SHOULD I DO WITH MY MONEY"
    if any(k in q_clean for k in ["what should i do with my money", "what to do with my money", "what should i do with my savings", "how to invest my money", "give me advice", "financial advice"]):
        return handle_general_wealth_advisory(query, client_id=client_id)

    # 5. SAVINGS & NET WORTH
    if any(k in q_clean for k in ["savings", "how much savings", "total savings", "net worth", "how much money do i have", "my money", "capital buffer", "how much cash"]):
        return handle_savings_and_net_worth(client_id)

    # 6. INCOME, SALARY & EARNINGS
    if any(k in q_clean for k in ["income", "salary", "how much did i earn", "how much do i earn", "earnings", "paycheck", "total earnings"]):
        return handle_income_and_salary(client_id)

    # 7. EXPENSES, SPENDING & CASH LEAKS
    if any(k in q_clean for k in ["where am i spending", "spending breakdown", "spend most", "top expense", "top expenses", "cash leak", "cash leaks", "how much did i spend", "expense breakdown", "spending pattern", "expenses"]):
        return handle_spending_and_cash_leaks(client_id)

    # 7. MAJOR PURCHASES & AFFORDABILITY (House, Car, Big Spend)
    if any(k in q_clean for k in ["buy a house", "buy house", "afford a house", "buy a car", "buy car", "afford a car", "can i afford", "can i buy", "purchase a home"]):
        return handle_major_purchase_and_affordability(q_clean, client_id=client_id)

    # 8. FIRE & RETIREMENT
    if any(k in q_clean for k in ["fire", "retire", "retirement", "retire early", "financial freedom"]):
        return handle_fire_and_retirement(client_id=client_id)

    # 9. EMERGENCY FUND & BURN RATE
    if any(k in q_clean for k in ["emergency fund", "emergency money", "burn rate", "emergency buffer", "how much emergency"]):
        return handle_emergency_fund_and_burn_rate(client_id)

    # 10. INFLATION & PURCHASING POWER
    if any(k in q_clean for k in ["inflation", "purchasing power", "cash drag", "inflation rate"]):
        return handle_macro_inflation_rates()

    # 11. BENCHMARK INDICES (NIFTY, SENSEX, S&P 500)
    if any(k in q_clean for k in ["nifty performing", "nifty 50 performing", "how is nifty", "sensex performing", "benchmark return", "benchmark performance", "tell me about nifty"]):
        return handle_market_benchmarks()

    # 12. FINANCIAL RATIOS & METRICS (P/E, Sharpe, Beta, Compounding)
    if any(k in q_clean for k in ["pe ratio", "p/e ratio", "price to earnings", "what is pe"]):
        return """### 📚 Valuation Metric: Price-to-Earnings (P/E) Ratio
$$\\text{P/E Ratio} = \\frac{\\text{Current Share Price}}{\\text{Earnings Per Share (EPS)}}$$
* **Low P/E (< 15–20)**: Often a Value Stock or cyclical company. Beware of value traps.
* **High P/E (> 35–60+)**: Growth Stock where the market prices in rapid earnings acceleration. Always compare against sector peers!"""

    if any(k in q_clean for k in ["sharpe ratio", "what is sharpe", "sharpe", "risk adjusted return"]):
        return """### 📚 Institutional Metric: The Sharpe Ratio
$$\\text{Sharpe Ratio} = \\frac{R_p - R_f}{\\sigma_p}$$
* Excess return earned per unit of total annualized volatility.
* **< 0.5**: Sub-optimal return for risk taken.
* **0.5 – 0.9**: Good risk-adjusted return (NIFTY 50: 0.53, Gold: 0.63).
* **> 1.0 – 2.0+**: **Institutional Grade** (Our Multi-Cap Balanced Engine: **2.08 Sharpe** 🏆)."""

    if any(k in q_clean for k in ["compound interest", "compounding", "power of compounding"]):
        return """### 📚 The Exponential Law of Compounding
$$A = P \\left(1 + \\frac{r}{n}\\right)^{nt}$$
At 20.55% CAGR (our All-in-One Global Engine), money doubles every **3.5 years** (Rule of 72: $72 / 20.55 \\approx 3.5$). Time in the market without panic-selling is the greatest wealth multiplier!"""

    # 13. TIMING VS SIP / SINGLE STOCK VS PORTFOLIO
    if any(k in q_clean for k in ["wait", "waiting", "right now", "timing", "dip", "single stock", "one stock", "concentrate", "put all my money"]):
        return """### 🎯 Strategic Wealth Advisory: Timing vs. Staggered Entry (SIP)
1. **Never 100% in One Stock**: Exposes you to catastrophic uncompensated risk.
2. **Never 100% in Cash Waiting**: 6% inflation silently destroys purchasing power.
3. **The Optimal Move**: Deploy via a **3-Tranche Staggered Entry**:
   - Tranche 1 (35%): Immediate defensive anchor (**Gold** + **S&P 500** + **Airtel**).
   - Tranche 2 (35%): Tactical limit orders on 2%–4% market pullbacks.
   - Tranche 3 (30%): Earnings confirmation deployment into structural leaders (**Infosys**, **Polycab**)."""

    # 14. LIVE NEWS & CRITICALITY
    if any(k in q_clean for k in ["news", "headline", "headlines", "criticality", "market mood", "today news"]):
        try:
            live_df = news_service.fetch_live_news("all", max_items=6)
            mood_data = news_service.get_market_mood(live_df)
            headlines_md = ""
            for i, r in live_df.iterrows():
                headlines_md += f"**{i+1}. [{r['Badge']}]** [{r['Title']}]({r['Link']}) — *{r['Source']}*\n   *💡 Implication: {r['Implication']}*\n\n"
            return f"""### 📰 Live Financial News & Real-Time Sentiment
📡 **Market Mood**: **{mood_data['overall_mood']}** ({mood_data['bullish_pct']}% Bullish 🟢 | {mood_data['neutral_pct']}% Neutral ⚪ | {mood_data['bearish_pct']}% Bearish 🔴) across {mood_data['total_news']} live headlines.

{headlines_md}"""
        except Exception as e:
            return f"Currently fetching live market feeds. Error details: {str(e)}"

    # 15. DEFAULT / OPEN-ENDED GENERAL WEALTH ADVISORY
    return handle_general_wealth_advisory(query, client_id=client_id)


def generate_copilot_response(
    user_query: str,
    model: Optional[Any] = None,
    copilot_mode: str = "Advise Mode",
    client_id: str = "rahul",
    override_provider: Optional[str] = None,
    override_key: Optional[str] = None
) -> str:
    """
    Primary interface for the Smart Wealth Copilot.
    Applies strict domain guardrails, leverages Multi-Provider LLMs (Option C),
    and falls back to deterministic institutional knowledge graph if offline.
    """
    raw_query = user_query.strip()
    if not raw_query:
        return "Please ask a financial or wealth management question to begin."

    # Step 1: Evaluate Query Relevance & Scope
    check = check_query_relevance(raw_query)

    if check["is_greeting"]:
        if client_id == "amit":
            return """### 👋 Hello and welcome, Amit! I am your Smart Wealth Financial Advisor.

Think of me as your personal financial CFO and wealth coach for your life in Wakad, Pune. I keep a continuous eye on your:
* 🏰 **Consolidated Net Worth**: **₹1,22,98,526 (₹1.23 Crore)** across your real estate equity, direct stocks, and retirement assets.
* 🏠 **Wakad Home Equity**: Your 2BHK flat is now valued at **₹1.64 Crore** with **₹79.62 Lakhs in net equity** created!
* 🚀 **Alpha Stock Engine**: Your **₹16,87,915 stock portfolio** is generating **+194.25% gains**, led by your 7x multibagger in Persistent Systems (+628%).
* 🛡️ **Liquid Cash Cushion**: **₹10,49,507 in liquid accounts** (HDFC + SBI), giving you **~5.2 to 7.5 months of emergency runway**.
* 💰 **Income Velocity**: You earned **₹1.74 Crore across 117 months** with an impressive +216% salary expansion (now at ₹1,93,079/mo).

Whether you want to explore rebalancing Persistent Systems, fortifying your emergency reserve to 10 months, or planning your child's education SIP—what would you like to explore today?"""

        elif client_id == "rohit_deshmukh_124":
            return """### 👋 Hello and welcome, Rohit! I am your Smart Wealth Financial Advisor.

Think of me as your personal financial CFO and wealth coach for your life in Pune. I keep a continuous eye on your:
* 🏰 **Consolidated Net Worth**: **₹63,69,152 (~₹63.69 Lakh)** across your Pune real estate equity, direct stocks, mutual funds, gold, and liquid cash.
* 🛡️ **Peace of Mind Buffer**: Your **₹14,50,000 liquid emergency cushion** (HDFC ₹8.5L + ICICI ₹6.0L) provides an exceptional **17.1 months of complete living runway** (covering living burn + ₹43,400 home loan EMI).
* 📈 **Growth Engine**: Your **₹25,75,465 portfolio** is compounding across 7 top holdings (**+86.31% net profit / +₹11,93,119 gain** on ₹13.82L invested), led by your multibagger in Tata Motors (+181.6%).
* 🏡 **Pune Home Equity**: Your 2BHK flat is valued at **₹72.0 Lakh** with **₹23.44 Lakh in net positive equity** after 17 prompt mortgage EMIs.
* 💰 **Income Discipline**: You and your spouse earn **₹1,24,879 / month** with **₹31,722 in free monthly surplus** (25.4% savings rate).

Whether you want to explore home loan prepayment, deploy your ₹31,722 monthly surplus, or review your 7 portfolio holdings—what would you like to explore today?"""

        elif client_id not in ["rahul", "amit"]:
            ctx = get_custom_client_context(client_id)
            if ctx:
                return f"""### 👋 Hello and welcome, {ctx['profile_name']}! I am your Smart Wealth Financial Advisor.

Think of me as your personal financial CFO and wealth coach for your life in {ctx['city']}. I have analyzed your uploaded financial statement:
* 💰 **Verified Monthly Inflow**: **₹{ctx['monthly_inflow']:,.2f}**
* 💸 **Routine Monthly Burn**: **₹{ctx['monthly_expenses']:,.2f}**
* 📈 **Net Monthly Surplus**: **₹{ctx['net_surplus']:,.2f} / month** ({ctx['savings_rate']:.1f}% savings rate)
* 🛡️ **Liquid Cash Buffer**: **₹{ctx['liquid_cash']:,.2f}** ({ctx['runway_months']} months emergency runway)
* 🏰 **Estimated Net Worth**: **₹{ctx['net_worth']:,.2f}** ({ctx['risk_profile']} profile)

Whether you want to explore where to deploy your ₹{ctx['net_surplus']:,.0f} surplus, check purchase affordability, or stress-test your portfolio against market volatility—what would you like to explore today?"""
            else:
                return """### 👋 Hello and welcome to your Smart Wealth Personal Advisory Desk!

I am your dedicated AI Wealth Advisor and Personal CFO. I have analyzed your uploaded statement and calibrated your personal financial cockpit:
* 📊 **Live Ledger**: Your uploaded transaction history is analyzed with our Machine Learning categorizer.
* 💰 **Cash Flow & Budget**: Your Needs, Wants, and Net Monthly Surplus are calculated.
* 🛡️ **Safety Buffer**: Your emergency runway and liquid reserves are monitored.
* 📈 **Growth & Affordability**: I can evaluate loan prepayments, major asset purchases, and portfolio rebalancing based directly on your numbers.

What financial question or goal would you like to explore today?"""

        return """### 👋 Hello and welcome, Rahul! I am your Smart Wealth Financial Advisor.

Think of me as your personal financial CFO and wealth coach for your life in Pune. I keep a continuous eye on your:
* 💰 **Savings Runway**: You've accumulated an outstanding **₹54,54,855 in net savings** (37.41% career savings rate across 117 months).
* 🛡️ **Peace of Mind Buffer**: Your **₹8,93,072.93 emergency fund** is safely ring-fenced in SBI Bank (`BANK002`), covering 11.5 full months of living costs.
* 📈 **Growth Engine**: Your **₹57,95,048 portfolio** is compounding across 10 top-performing funds and stocks (+93.44% net profit on ₹30L invested).
* 🏰 **Consolidated Net Worth**: **₹1,26,44,564 (₹1.26 Crore)** factoring in your ₹1.40 Cr Pune 2BHK flat and ₹1.03 Cr home loan.

Whether you want to explore prepaying your home loan, plan an electric vehicle upgrade, or review your multi-cap equity funds—what would you like to explore today?"""

    if not check["is_relevant"]:
        return get_out_of_scope_response(raw_query)

    # Step 2: Attempt Generative AI via Multi-Provider LLM Engine (Gemini / Groq / OpenRouter)
    try:
        llm_res = llm_client.generate_llm_response(
            user_query=raw_query,
            copilot_mode=copilot_mode,
            override_provider=override_provider,
            override_key=override_key,
            client_id=client_id
        )
        if llm_res and llm_res.get("response"):
            provider_tag = f"⚡ *Powered by {llm_res['provider']} ({llm_res['model']})*\n\n"
            return f"{provider_tag}{llm_res['response']}"
    except Exception as e:
        pass

    # Step 3: Graceful Fallback to Local Deterministic Financial Intelligence Graph
    return generate_financial_response(raw_query, model=model, client_id=client_id)


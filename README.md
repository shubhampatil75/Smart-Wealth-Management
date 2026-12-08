# Smart Wealth Management & AI Financial Intelligence Platform

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-LinearSVC%2093.38%25-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![SciPy](https://img.shields.io/badge/SciPy-SLSQP%20MPT-8CAAE6?logo=scipy&logoColor=white)](https://scipy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An institutional-grade **B2B2C Wealth Advisory & Financial Intelligence Platform** built with **Streamlit, Quantitative Finance (Markowitz MPT), Machine Learning, Deep Learning, NLP Sentiment Analysis, and a 4-Agent ReAct AI Swarm**.

Designed to eliminate the retail investor's informational disadvantage, the platform unifies **117 months of longitudinal personal banking ledgers (83,757 transactions across 3 client archetypes)** with live market data, constrained portfolio optimization, and role-based wealth supervision.

---

## Table of Contents

- [Key Capabilities](#key-capabilities)
- [System Architecture](#system-architecture)
- [Client Profiles & Longitudinal Dataset](#client-profiles--longitudinal-dataset)
- [Login Credentials (Manual Sign-In)](#login-credentials-manual-sign-in)
- [Application Desks & UI Showcase](#application-desks--ui-showcase)
- [NLP & Quantitative Benchmarks](#nlp--quantitative-benchmarks)
- [Quick Start & Installation](#quick-start--installation)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Author & License](#author--license)

---

## Key Capabilities

1. **Cash Flow Forensics & the "CapEx Illusion" (`expense_analysis.py`)**
   - Ingests 117 consecutive months (Jan 2017 – Sep 2026) of personal transactions and separates routine living burn (**OpEx**) from asset-creating capital outlays (**CapEx**, such as property downpayments and stamp duty).
   - Computes true emergency runways, 50/30/20 budget allocation, category variance, interactive Sankey cashflow maps, and 365-day anomaly isolation.
2. **Quantitative Portfolio Optimization (`portfolio_optimization.py`)**
   - Implements **Markowitz Modern Portfolio Theory (MPT)** via `scipy.optimize` (`SLSQP`) and **10,000-path Monte Carlo simulations** across 14 curated Sector & Market-Cap baskets (Large-Cap, Mid-Cap, Small-Cap, Multi-Cap, Defense, Green Energy, Healthcare, Global Macro).
   - Evaluates CAGR, Volatility, Sharpe Ratio ($R_f = 6.5\%$), Sortino Ratio, VaR, CVaR, Alpha, and Beta against **NIFTY 50** and **NIFTY 500** benchmarks.
3. **Financial News NLP Sentiment Engine (`sentiment_model.py`, `news_service.py`)**
   - Trained and evaluated on the **Financial PhraseBank** corpus with strict train/test separation and 5-fold stratified cross-validation.
   - Production **Linear SVC (Balanced)** pipeline (`models/sentiment_pipeline.joblib`) achieves **93.38% test accuracy** and **0.9072 Macro F1**, scoring live RSS headlines across Indian and US indices.
4. **Deep Learning Neural Networks (`deep_learning_models.py`)**
   - **Dense Bottleneck Autoencoder (`DeepCapExAutoencoder`)** for unsupervised CapEx expenditure anomaly detection via reconstruction MSE.
   - **Deep Sharpe Neural Allocator** and transformer-based financial sentiment benchmarking.
5. **4-Agent ReAct Advisory Swarm & AI Copilot (`agentic_ai_service.py`, `copilot_service.py`, `llm_client.py`)**
   - **Forensic Auditor** $\rightarrow$ **Market Intelligence Analyst** $\rightarrow$ **Quantitative Allocator** $\rightarrow$ **Chief Fiduciary Supervisor** operating under deterministic emergency-buffer ring-fencing.
   - Multi-provider LLM engine supporting **Google Gemini**, **Groq Cloud**, and **OpenRouter/OpenAI**, with automatic fallback to local deterministic fiduciary rules when offline.
6. **Role-Based Access Control (RBAC) & Multi-Account Ingestion (`auth_service.py`, `app.py`)**
   - Strict isolation between **Firm Supervisory Admin** and **Private Client Portals**, supporting custom client registration and multi-file `.csv` / `.xlsx` bank statement ingestion.

---

## System Architecture

```mermaid
graph TD
    subgraph DataLayer["Data & Ingestion Layer"]
        A1["117-Month Banking Ledgers<br/>83,757 Transactions (3 Clients)"]
        A2["Multi-Cap Market Universe<br/>NSE / BSE / S&P 500 / Gold"]
        A3["Financial PhraseBank + Live RSS<br/>Economic Times / Livemint"]
    end

    subgraph AnalyticsCore["Analytical & ML/DL Engines"]
        B1["Cash Flow Forensics<br/>OpEx vs CapEx & 50/30/20"]
        B2["NLP Sentiment Classifier<br/>TF-IDF + Linear SVC (93.38%)"]
        B3["Markowitz MPT Optimizer<br/>SciPy SLSQP + 10k Monte Carlo"]
        B4["Deep Learning Engine<br/>CapEx Autoencoder & Deep Sharpe"]
    end

    subgraph AgenticMesh["4-Agent ReAct Swarm & Copilot"]
        C1["Forensic Auditor Agent"]
        C2["Market Intelligence Agent"]
        C3["Quantitative Allocator Agent"]
        C4["Master Fiduciary Supervisor<br/>Deterministic Ring-Fencing"]
    end

    subgraph UI["Streamlit Web Application (app.py)"]
        D1["Supervisory Admin Suite<br/>Firm AUM & 26-Metric Peer Comparison"]
        D2["5-Page Private Client Portal<br/>Overview, Expenses, Sentiment, MPT, Copilot"]
    end

    A1 --> B1
    A3 --> B2
    A2 --> B3
    A1 & A2 --> B4

    B1 --> C1
    B2 --> C2
    B3 & B4 --> C3
    C1 & C2 & C3 --> C4

    C4 --> D1
    C4 --> D2
```

---

## Client Profiles & Longitudinal Dataset

The platform models **three complete 117-month career trajectories (Jan 2017 – Sep 2026)** across **83,757 transactions**:

| Metric / Dimension | Rahul Sharma (`rahul`) | Amit Kulkarni (`amit`) | Rohit Deshmukh (`rohit_deshmukh_124`) |
| :--- | :--- | :--- | :--- |
| **Archetype** | Disciplined High-Saver | High-Earner Discretionary Spender | Tech Lead & Family Fortress |
| **Life Stage & Location** | Single IT Pro (Pune) | Married, 1 Child (Wakad, Pune) | Married, 1 Toddler (Pune) |
| **Transactions** | 31,887 | 24,845 | 27,025 |
| **Gross Career Income** | ₹1,45,80,684 (₹1.46 Cr) | ₹1,73,73,000 (₹1.74 Cr) | ₹88,45,473 (₹88.45 Lakh) |
| **Career Salary Growth** | +128.5% | +216.5% | **+399.5%** (Fastest Multiplier) |
| **Career Savings Rate** | **37.41%** (₹54.55L saved) | 20.36% (₹35.37L saved) | 11.67% (Capitalized into home) |
| **Liquid Bank Reserves** | ₹32,10,533 (11.5-mo runway) | ₹10,49,507 (7.5-mo runway) | ₹14,50,000 (**17.1-mo runway**) |
| **Equity Portfolio Gain** | ₹57.95L (**+93.44%**) | ₹16.88L (**+194.25%**) | ₹25.75L (**+86.31%**) |
| **Net Home Equity** | ₹36.82L (26.3% of ₹1.40 Cr) | **₹79.62L** (48.5% of ₹1.64 Cr) | ₹23.44L (32.6% of ₹72.0L) |
| **Consolidated Net Worth** | **₹1,26,44,564 (~₹1.26 Cr)** | ₹1,22,98,526 (~₹1.23 Cr) | ₹63,69,152 (~₹63.69 Lakh) |
| **Financial Health Grade** | **85.0 / 100 (AAA)** | **80.4 / 100 (AA)** | **78.2 / 100 (AA)** |

---

## Login Credentials (Manual Sign-In)

The authentication gateway enforces manual credential login (`auth_service.py`). Self-service client registration is also available on the **Register New Client Profile** tab.

| Role / Persona | Profile Name | Username (Supported Aliases) | Password | Access Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Supervisory Admin** | Senior Advisor Desk | `admin` | `admin123` *(or `password123`)* | Firm AUM Desk, Tri-Client Peer Comparison, Directives Dispatcher, Audit Logs, Client Drill-Down |
| **Private Client 1** | **Rahul Sharma** | `rahul` *(or `rahul_sharma_98`)* | `password123` | 5-Page Personal Wealth Portal (Isolated to Rahul's Ledger & Portfolio) |
| **Private Client 2** | **Amit Kulkarni** | `amit` *(or `amit_kulkarni_45`)* | `password123` | 5-Page Personal Wealth Portal (Isolated to Amit's Ledger & Portfolio) |
| **Private Client 3** | **Rohit Deshmukh** | `rohit_deshmukh_124` | `password123` *(or `rohit_deshmukh@123`)* | 5-Page Personal Wealth Portal (Isolated to Rohit's Ledger & Portfolio) |

---

## Application Desks & UI Showcase

### Role-Based Authentication & Admin Supervisory Suite
| Login Gateway (Manual RBAC Sign-In) | Firm AUM Surveillance Desk |
| :---: | :---: |
| ![Login Gateway](screenshots/01_login_gateway.png) | ![Firm AUM Desk](screenshots/02_firm_aum_desk.png) |

| Tri-Archetype Longitudinal Peer Comparison (26 Metrics) |
| :---: |
| ![Tri-Client Peer Comparison](screenshots/12_tri_client_peer_comparison.png) |

### 5-Page Private Client Advisory Portal
1. **Overview Dashboard**: Net Worth, Financial Health Grade, 3-Second Traffic Light, 3-Step Action Plan, Home Equity & Multi-Account Balances.
2. **Personal Expenses & Budget**: 50/30/20 Guilt-Free Spending Compass, Sankey Flow, Budget Variance, and 365-Day CapEx Anomaly Scatter.
3. **AI Financial Sentiment**: Live RSS Market News Scanner, Sector Sentiment, and Interactive Headline Classifier (`Linear SVC`).
4. **Portfolio Optimization**: 14 Market-Cap/Sector Baskets, Markowitz Efficient Frontier, 10,000-Path Monte Carlo Cloud, Rebalancing & Live Technicals.
5. **AI Wealth Advisor Copilot**: Fiduciary Ring-Fenced Chat, 4-Agent ReAct Deliberation, and What-If Simulation Prompts.

| Client Net Worth Overview | Cashflow & Budget Forensics |
| :---: | :---: |
| ![Rahul Overview](screenshots/04_rahul_overview.png) | ![Personal Expenses](screenshots/06_personal_expenses.png) |

| NLP Market Sentiment Radar | Markowitz MPT & Efficient Frontier |
| :---: | :---: |
| ![Financial Sentiment](screenshots/07_financial_sentiment.png) | ![Portfolio Optimization](screenshots/08_portfolio_optimization.png) |

| AI Wealth Advisor Copilot & 4-Agent Swarm |
| :---: |
| ![Copilot Chat](screenshots/09_copilot_chat.png) |

---

## NLP & Quantitative Benchmarks

Evaluated on a 20% stratified held-out split of the Financial PhraseBank dataset (`data/processed/sentiment/sentiment_evaluation.json`):

| NLP Model | 5-Fold CV F1 (Macro) | Test Accuracy | Test F1 (Macro) | Test F1 (Weighted) |
| :--- | :---: | :---: | :---: | :---: |
| **Linear SVC (Balanced)** *(Production)* | **0.8282** | **93.38%** | **0.9072** | **0.9332** |
| Logistic Regression (Balanced) | 0.8182 | 91.61% | 0.8813 | 0.9161 |
| Complement Naive Bayes | 0.7631 | 88.08% | 0.8360 | 0.8814 |
| Multinomial Naive Bayes | 0.6837 | 83.89% | 0.7531 | 0.8314 |
| Majority Baseline | 0.2538 | 61.37% | 0.2535 | 0.4668 |

---

## Quick Start & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/smart-wealth-management.git
cd smart-wealth-management
```

### 2. Create & Activate a Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables (Optional for Live LLM Reasoning)
Copy `.env.example` to `.env` and add any free API key (if omitted, the Copilot automatically runs using deterministic local fiduciary rules):
```powershell
copy .env.example .env
```
Inside `.env`:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### 5. Launch the Application
```bash
streamlit run app.py --server.port 8501
```
Open **`http://localhost:8501`** in your browser and sign in using the [Login Credentials](#login-credentials-manual-sign-in) above.

---

## Project Structure

```text
Smart Wealth Management/
├── app.py                                       # Main Streamlit UI, RBAC routing & interactive desks
├── auth_service.py                              # Multi-client authentication, registration & audit logging
├── expense_analysis.py                          # Cashflow forensics, CapEx vs OpEx & 50/30/20 analytics
├── portfolio_optimization.py                    # Markowitz MPT (SciPy SLSQP), Monte Carlo & risk metrics
├── news_service.py                              # Live financial RSS parser & market mood aggregator
├── sentiment_model.py                           # NLP training, benchmarking & Linear SVC export
├── deep_learning_models.py                      # CapEx Deep Autoencoder & Deep Sharpe neural allocator
├── agentic_ai_service.py                        # 4-Agent ReAct advisory swarm & fiduciary ring-fencing
├── copilot_service.py                           # Structured RAG context builder & advisory dispatch
├── llm_client.py                                # Multi-provider LLM REST engine (Gemini / Groq / OpenRouter)
├── institutional_analytics.py                   # Firm-level AUM & cross-client comparative calculations
├── live_market_service.py                       # Live market ticker & price feed utilities
├── projection_service.py                        # Multi-year wealth & Monte Carlo projection engine
├── Smart_Wealth_Management_Master_Analytics.ipynb # End-to-end analytical research notebook
├── models/
│   └── sentiment_pipeline.joblib                # Trained Linear SVC sentiment pipeline (93.38% Acc)
├── data/
│   ├── transactions/                            # Longitudinal client ledgers
│   ├── processed/                               # Pre-computed KPIs, cashflows, sentiment & portfolio caches
│   ├── market_prices/                           # Historical multi-asset market prices
│   ├── financial_news/                          # Financial PhraseBank corpus
│   ├── three_clients_comparison.json            # 26-dimension tri-archetype audit dataset
│   └── users.json                               # Registered client profile store
├── screenshots/                                 # UI screenshots across Login, Admin & Client desks
├── .env.example                                 # Environment variable template
├── .gitignore                                   # Excludes .env, venv/, and local caches
├── requirements.txt                             # Python package dependencies
└── LICENSE                                      # MIT License
```

---

## Tech Stack

- **Frontend & Visualization:** Streamlit, Plotly, Matplotlib, Seaborn
- **Data Engineering:** Pandas, NumPy, OpenPyXL
- **Quantitative Finance & ML:** SciPy (`SLSQP`), Scikit-Learn (`LinearSVC`, `TfidfVectorizer`), Joblib
- **Deep Learning:** TensorFlow / Keras (Bottleneck Autoencoder & Deep Sharpe Network)
- **Live Data & APIs:** Yahoo Finance (`yfinance`), Requests, RSS Feeds, Google Gemini / Groq / OpenRouter REST APIs

---

## Author & License

- **Author:** Shubham Dinkar Patil
- **Program:** Post Graduate Program in Data Science & Analytics (PGA 45 WD), Imarticus Learning
- **Project Guide:** Ms. Jagruti Pawshe
- **License:** Licensed under the [MIT License](LICENSE).

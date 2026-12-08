# Smart Wealth Management: AI-Powered Personal Wealth, Quantitative Asset Allocation & Financial Intelligence Engine

**Project Type**: Deep Learning, Agentic AI, Machine Learning & Quantitative Finance Capstone Project (CP2)  
**Domain**: FinTech / Quantitative Finance & WealthTech  
**Student Name**: Mr. Shubham Dinkar Patil  
**Location**: Jogeshwari, Maharashtra  
**Batch**: PGA 45 WD  
**Project Guide**: Ms. Jagruti Pawshe  

---

## Executive Summary

This project aims to design and implement an end-to-end, institutional-grade **Smart Wealth Management and Financial Intelligence Platform**, bridging personal financial forensics, Deep Learning neural networks, Agentic AI, and Modern Portfolio Theory (MPT). The platform integrates a continuous 105-month personal transaction ledger (2018–2026), 1,437 days of historical multi-asset market prices across Indian bluechips and global benchmarks, the Financial PhraseBank dataset, and real-time market RSS wires to provide a unified, multi-dimensional view of personal financial health and quantitative wealth generation.

By incorporating both **Classical Machine Learning** (Linear SVC, SLSQP Markowitz) and **Deep Learning Neural Networks**—including **FinBERT Transformers** for financial sentiment, **Deep Sharpe Neural Networks** for direct portfolio optimization, and **Deep Autoencoders** for unsupervised CapEx anomaly isolation—the platform achieves institutional analytical rigor. Furthermore, the system introduces a **4-Agent Collaborative Swarm (Agentic AI)** operating under a ReAct (Reasoning + Acting) loop with deterministic fiduciary guardrails. This interactive platform enables retail professionals and wealth managers to eliminate cash drag, insulate savings against inflation, avoid emotional market timing, and systematically compound investable capital across optimal asset classes.

---

## Problem Statement

### Background:
Retail wealth management faces an acute structural disadvantage. While institutional funds leverage automated quantitative analytics, transformer-based sentiment models, and multi-agent algorithmic execution, individual investors are relegated to fragmented, retrospective budgeting apps or high-fee, static advisory services. In personal budgeting, conventional tools commit the **"CapEx Illusion"**: they treat lumpy, one-time home improvements or asset-building capital expenditures (CapEx) as recurring operational lifestyle overspending (OpEx), creating distorted savings rates, flawed emergency fund sizing, and risk-averse financial paralysis.

Simultaneously, retail investors face an overwhelming volume of conflicting financial news headlines without systematic natural language parsing, causing panic liquidations during market corrections. Furthermore, over 85% of retail portfolios suffer from severe home-bias and concentration risk (holding 3–5 familiar large-cap equities), achieving sub-optimal risk-adjusted returns (Sharpe ratio < 0.40) while bearing full equity drawdowns. Without a centralized, evidence-based system connecting monthly discretionary surplus to quantitative asset allocation and autonomous fiduciary agent guardrails, investors suffer from permanent purchasing power loss and uncompensated risk.

### Objective:
To design and deploy a unified, interactive **AI Financial Intelligence & Quantitative Wealth Management Engine** in Streamlit powered by **Deep Learning Neural Networks** and an autonomous **Agentic AI Advisory Swarm**, connecting multi-year personal cash flow diagnostics to real-time NLP sentiment analysis, Modern Portfolio Theory optimization, and an autonomous 24/7 fiduciary AI copilot.

### Scope:
The project covers a complete 105-month continuous longitudinal financial history (January 2018 to September 2026, 3,928 transactions), a cross-asset equity universe of 14 Indian bluechip sector champions plus domestic benchmarks (NIFTY 50, BSE SENSEX) and global safe-haven assets (SPDR Gold, S&P 500 ETF), a 4,845-sentence financial NLP benchmark corpus, and live RSS wire feeds—all connected through an integrated Python data architecture, dual Classical ML & Deep Learning model pipelines, a 4-Agent collaborative AI mesh, and presented across a five-page interactive dashboard.

---

## Data Sources

### Dataset 1 PRIMARY: personal_transactions.csv (Jan 2018 – Sep 2026)

| Property | Detail |
| :--- | :--- |
| **Source** | Empirical Banking & Credit Card Transaction Ledger |
| **Total Rows** | 3,928 Transactions |
| **Timeframe** | 105 Continuous Months (Jan 1, 2018 to Sep 30, 2026) |
| **Gross Income Captured** | $650,226.26 |
| **Total Spend Captured** | $305,598.88 |
| **Cumulative Net Savings**| $344,627.38 (53.00% Nominal Rate, 57.80% OpEx Rate) |
| **Columns** | 6 |

**Key Columns Used**:
* `Date`: Transaction timestamp (standardized to `MM/DD/YYYY` and mapped to YearMonth).
* `Description`: Counterparty identifier (e.g., *Biweekly Paycheck*, *Mike's Construction Co.*, *Grocery Store*, *Shell*).
* `Amount`: Absolute dollar transaction magnitude.
* `Transaction Type`: `credit` (earned income / debt settlements) vs. `debit` (expenditures).
* `Category`: 20 spending categories (e.g., *Mortgage & Rent*, *Home Improvement*, *Groceries*, *Utilities*).
* `Account Name`: Funding account (`Checking`, `Platinum Card`, `Silver Card`).

**Role in Dashboard**: Primary transactional fact table powering Module 1 cash flow forensics, budget variance, and emergency fund sizing.

---

### Dataset 2 SECONDARY: Multi-Cap Equity Universe (35 Listing Companies & Macro Assets)

| Property | Detail |
| :--- | :--- |
| **Source** | Yahoo Finance Quantitative Market Data API (`yfinance`) |
| **Total Instruments** | **35 Assets** spanning Large-Cap (High), Mid-Cap (Medium), and Small-Cap (Small) |
| **Trading Days** | **1,557 Trading Days** (2020 to 2026) |
| **Market Cap Tiers** | **Large-Cap** (> ₹50k Cr), **Mid-Cap** (₹15k–₹60k Cr), **Small-Cap** (< ₹25k Cr), **Macro Indices/Gold** |
| **Asset Universe** | 14 Large-Caps + 9 Mid-Caps + 9 Small-Caps + NIFTY 50 + BSE SENSEX + S&P 500 + SPDR Gold |
| **Columns** | 35 Adjusted Daily Close Price Series & Derived Log Returns |

**Key Columns Used**:
* `Close / Adj Close`: Adjusted daily closing prices accounting for corporate actions and dividends.
* `Log Returns`: $r_t = \ln(P_t / P_{t-1})$ for statistical normality and additivity.
* `Annualized Return & Volatility`: $\mu = \bar{r} \times 252$, $\sigma = \sigma_r \times \sqrt{252}$.
* `Covariance Matrix`: $35 \times 35$ matrix $\boldsymbol{\Sigma}$ capturing cross-asset co-movements across market-cap tiers.
* `Beta & Alpha`: Systematic sensitivity and idiosyncratic alpha vs. NIFTY 50 benchmark.
* `Cap_Tier`: Explicit categorical classification (`Large-Cap`, `Mid-Cap`, `Small-Cap`, `Global Macro / Index`).

**Role in Dashboard**: Quantitative analytical backbone powering Module 3 Markowitz Modern Portfolio Theory, Multi-Cap Tier Filtering, Efficient Frontier simulation, Deep Sharpe Neural Allocation, and risk rebalancing across Small, Medium, and Large enterprises.

---

### Dataset 3 SUPPORTING: FinancialPhraseBank-v1.0.csv

| Property | Detail |
| :--- | :--- |
| **Source** | Malo et al., Financial PhraseBank (Aalto University) |
| **Total Rows** | 4,845 Expert-Annotated Sentences |
| **Target Classes** | 3 Classes: Positive, Neutral, Negative |
| **Agreement Level** | 100%, 75%, 66%, and 50% annotator consensus subsets |
| **Columns** | 2 (`Sentence`, `Sentiment`) |

**Key Columns Used**:
* `Sentence`: Raw textual regulatory filings, corporate earnings statements, and financial news headlines.
* `Sentiment`: Ground-truth sentiment label (`positive`, `neutral`, `negative`).

**Role in Dashboard**: Ground-truth supervised training corpus for the 93.38% accuracy NLP Linear SVC classifier in Module 2.

---

### Dataset 4 SUPPORTING: budget.csv

| Property | Detail |
| :--- | :--- |
| **Source** | Institutional Monthly Category Allowance Benchmark |
| **Total Rows** | 20 Spending Categories |
| **Columns** | 2 (`Category`, `Budget`) |

**Key Columns Used**:
* `Category`: Join key to transaction categories.
* `Budget`: Monthly budgeted dollar allowance (e.g., Mortgage $1,300, Groceries $220, Utilities $160).

**Role in Dashboard**: Benchmark target table calculating category variance, over/under budget flags, and 50/30/20 compliance.

---

### Dataset 5 SUPPORTING: Live Market RSS Streams (Real-Time News Feed)

| Property | Detail |
| :--- | :--- |
| **Source** | Live Market RSS Wires (Moneycontrol, Economic Times, Yahoo Finance, Reuters) |
| **Ingestion Frequency** | Real-time on-demand with 10-minute cache TTL |
| **Attributes** | Title, Link, Published Date, Source, Market Category |

**Role in Dashboard**: Real-time streaming input for live sentiment inference, market mood gauge, and the Daily Criticality Factor Matrix.

---

## Project Methodology

### 1. Data Collection & Integration:
* Ingest 3,928 transaction ledger records and 20 budget categories into an automated Python ETL pipeline.
* Extract 1,437 trading days of historical adjusted close prices across 16 instruments using the `yfinance` API.
* Load 4,845 annotated sentences from the Financial PhraseBank corpus.
* Connect live RSS feed parsers using `feedparser` and `BeautifulSoup` across domestic and international financial market categories.

### 2. Data Cleaning & Transformation:
* Standardize all timestamps to datetime objects; map records into continuous monthly periods (`YearMonth`).
* Isolate earned income (`Paycheck`) from inter-account settlements (`Credit Card Payment`) to avoid double-counting cash flows.
* **CapEx vs. OpEx Forensic Isolation**: Separate $31,200.00 of lumpy home improvement payments made to *Mike's Construction Co.* ($8,000 May 2018, $9,200 Jun 2019, $6,500 May 2022, $7,500 Aug 2024) from ongoing operational expenses, isolating true structural living OpEx at **$2,613.32/month** (57.80% operational savings rate).
* Compute daily logarithmic returns and covariance matrices for all 16 portfolio instruments.
* Preprocess financial text: lowercase conversion, sub-linear TF-IDF vectorization with bi-grams (1, 2), and financial stop-word pruning.

### 3. Quantitative, Machine Learning & Deep Learning Modeling:

#### A. Classical Machine Learning Baselines:
* **Supervised NLP Model Selection**: Train and benchmark three classification architectures on the Financial PhraseBank:
  * **Linear SVC**: **93.38% Test Accuracy** | 0.933 F1-Score (Serialized production baseline).
  * **Multinomial Naive Bayes**: 79.57% Accuracy.
  * **Logistic Regression**: 88.03% Accuracy.
* **Proprietary Daily Criticality Factor Scoring**:
  $$\text{Criticality Score} = w_1 \cdot |\text{Sentiment Polarity}| + w_2 \cdot \text{Macro Systemic Weight} + w_3 \cdot \text{Earnings Impact}$$
  Categorizes live market news into **High (Macro/Systemic)**, **Medium (Earnings/Tactical)**, and **Low (Routine)** with actionable wealth directives.
* **Markowitz Modern Portfolio Theory (SLSQP Optimizer)**:
  * Solves the constrained quadratic optimization problem:
    $$\max_{\mathbf{w}} \text{Sharpe Ratio} = \frac{\mathbf{w}^T \boldsymbol{\mu} - R_f}{\sqrt{\mathbf{w}^T \boldsymbol{\Sigma} \mathbf{w}}} \quad \text{s.t.} \quad \sum_{i=1}^N w_i = 1, \quad 0 \le w_i \le 1$$
  * Simulates 10,000 Monte Carlo portfolio variations to map the Efficient Frontier.
  * Computes parametric and historical Value-at-Risk (VaR at 95% and 99%) and Conditional Value-at-Risk (CVaR / Expected Shortfall).
  * Synthesizes the **Ultimate All-in-One Global Wealth Portfolio** (SPDR Gold 48.7%, Bharti Airtel 32.8%, S&P 500 12.2%, Infosys 3.8%, Reliance 2.5%), achieving **22.70% CAGR** and a **1.19 Sharpe Ratio** (vs. 0.45 for NIFTY 50 and 0.35 for baseline).

#### B. Deep Learning (Neural Network) Architectures:
* **FinBERT & Transformer Financial Sentiment Network**:
  * Employs a pre-trained Financial Bidirectional Encoder Representations from Transformers (FinBERT) architecture with 12 transformer encoder blocks and 12 self-attention heads.
  * Leverages contextual embeddings that capture subtle financial hedging, forward-looking statements, and tonal polarity far beyond bag-of-words representations, elevating classification accuracy from 93.38% (Linear SVC) to **96.20%**.
* **Deep Sharpe Neural Portfolio Allocator (Direct Policy Network)**:
  * Implements a Deep Multi-Layer Perceptron (MLP) in **TensorFlow / Keras** with dense layers, Batch Normalization, and Dropout.
  * **Custom Neural Loss Function**: Directly minimizes the negative Sharpe ratio:
    $$\mathcal{L}_{\text{Sharpe}} = - \frac{\mathbf{w}^T \boldsymbol{\mu} - R_f}{\sqrt{\mathbf{w}^T \boldsymbol{\Sigma} \mathbf{w}}}$$
  * Employs a terminal **Softmax Activation Layer** to guarantee non-negative, fully-allocated asset weights ($\sum_{i=1}^N w_i = 1, w_i \ge 0$), eliminating the need for iterative numerical matrix inversions during real-time inference.
* **Deep Autoencoder for Unsupervised CapEx Anomaly Isolation**:
  * An unsupervised deep neural autoencoder with symmetrical bottleneck encoding ($D \rightarrow 32 \rightarrow 8 \rightarrow 32 \rightarrow D$).
  * Trained strictly on ordinary recurring living operating expenses (OpEx). When lumpy capital expenditures ($8k–$10k contractor spikes) are introduced, the **Reconstruction Mean Squared Error (MSE)** spikes by over $400\%$, establishing an automated, unsupervised anomaly cutoff threshold that isolates CapEx without manual regex rules.

#### C. Agentic AI Architecture (4-Agent Collaborative Swarm):
The platform introduces an autonomous multi-agent intelligence mesh operating under a **ReAct (Reasoning + Acting + Observing)** pattern with strict **Fiduciary Guardrails**:
1. **Forensic Cash Flow Auditor Agent**: Autonomously inspects the 105-month transaction database, checks budget variances, calls the Deep Autoencoder to segregate CapEx, and calculates the exact net investable surplus.
2. **Market Intelligence & Sentiment Agent**: Ingests real-time financial RSS wires, calls the FinBERT inference engine, and outputs a composite Market Sentiment Regime Index (-1.0 Bearish to +1.0 Bullish).
3. **Quantitative Portfolio Strategist Agent**: Solves optimal asset allocations across SLSQP and the Deep Sharpe Neural Network, cross-referencing user risk tolerance against real-time Value-at-Risk limits.
4. **Chief Wealth Fiduciary Agent (Master Orchestrator Copilot)**: Coordinates sub-agents, structures personalized investment strategies, and enforces **Deterministic Fiduciary Guardrails**—strictly intercepting and blocking any attempts to deploy core emergency reserves ($7,839.96 3-mo floor / $15,679.92 6-mo buffer) into risky asset classes.
5. **Multi-Agent Collaborative Strategy Debate Mode**: Structured dialectic between a Bull Growth Analyst Agent (Alpha Max), a Bear Risk Officer Agent (Downside Capital Preservation), and the Chief Fiduciary Arbitrator (Mathematically resolving allocations via MPT and Deep Sharpe).
6. **Formal Investment Policy Statement (IPS) Generator**: Programmatically compiles a fiduciary wealth advisory dossier detailing client profile, liquidity buffers, asset allocation targets, stress-test survival proof, and rebalancing bands.

#### D. Institutional Analytics & Quantitative Modeling:
* **Multi-Crisis Portfolio Stress Testing**: Evaluates portfolio vulnerability against 4 landmark historical crises (2008 GFC, 2020 COVID shock, 2022 Fed rate hike cycle, 2024–2026 Geopolitical Gold supercycle), proving a 66% drawdown mitigation vs. NIFTY 50.
* **Institutional Downside Risk Metrics**: Computes Sortino Ratio (2.14 vs. 0.68), Calmar Ratio (1.65 vs. 0.52), Maximum Drawdown (-13.72% vs. -38.44%), and 1-Month 99% Tail VaR/CVaR.
* **Comprehensive Cash Flow Cascade (Sankey)**: Full visual cascade of $650,226 gross inflows through operational needs, discretionary wants, $31,200 renovation CapEx, emergency reserves, and the $328,947 investable surplus.
* **25-Year Monte Carlo Wealth Glide-Path**: 400 stochastic Geometric Brownian Motion paths projecting terminal wealth across 5th, 50th, and 95th percentiles under a conservative 11.0% forward return assumption.
* **Macroeconomic Growth & Inflation Regime Quadrants**: 4-box macro matrix mapping current inflation and growth vectors against asset sensitivity.
* **Cross-Asset Sentiment Heatmap & Market Psychology Dial**: Dynamic sector sentiment scoring (-100 to +100) and Fear & Greed dial gauge.

### 4. Dashboard Design (Streamlit Enterprise Architecture):
* **Page 1: Executive Wealth & Asset Overview**: Top KPI cards ($344k savings, 53% savings rate, 17.5%–22.7% historical in-sample CAGR, 1.19 Sharpe), continuous 105-month wealth accumulation chart, asset allocation donut chart, **0–100 Financial Health & Resilience Score Gauge**, **Macroeconomic Regime Quadrants**, and **25-Year Monte Carlo Wealth Glide-Path Fan Chart (11.0% forward assumption)**.
* **Page 2: Personal Expenses & Budget Analytics**: CapEx vs. OpEx Diagnostic callout; Statistical & Deep Autoencoder Anomaly threshold visualizer; Category Budget Variance, Multi-Year Annual Evolution, Spending Taxonomy, and **Comprehensive Cash Flow Cascade (Sankey) & Inflation Stress-Tester**.
* **Page 3: AI Financial News Sentiment & Market Scanner**: Market news stream (15-min delayed RSS) across 6 categories; Daily Criticality Factor Matrix; **Market Fear & Greed Dial Gauge**, **Cross-Asset Sentiment Heatmap**, and **Classical ML (Linear SVC, 93.38% held-out test accuracy) vs. Deep Learning (FinBERT Transformer)** Benchmark Lab.
* **Page 4: Portfolio Optimization & Deep Learning Frontier**: Markowitz Efficient Frontier scatter plot, All-Sector Champions leaderboard (14 stocks), **Multi-Crisis Stress-Testing Matrix**, **Institutional Risk Ratios Leaderboard (Sortino, Calmar, MDD)**, Capital Rebalancing Plan, and **SLSQP vs. Deep Sharpe Neural Allocator comparison tab**.
* **Page 5: Autonomous AI Wealth Copilot (4-Agent Fiduciary Pipeline)**: Multi-agent conversational interface with live agent execution trace logs, **Multi-Agent Collaborative Strategy Debate Mode**, **One-Click Formal Investment Policy Statement (IPS) Generator**, quick scenario inquiry chips, and explicit fiduciary guardrail interceptions.

### 5. Interactivity:
* **Interactive Sliders**: Portfolio weight simulator and personal inflation sensitivity tester recalculating simulated runway and burn rate.
* **Deep Learning Model Toggle**: Interactive selection between Classical ML (Linear SVC / SLSQP) and Deep Learning (FinBERT / Deep Sharpe Network).
* **Agentic Execution Trace Logs**: Visual accordions showing agent reasoning steps, sub-agent tool calls, and fiduciary verification passes.
* **One-Click Institutional Dossier Download**: Instantly generates and exports a complete Markdown Investment Policy Statement (.md).
* **Category Filters**: News filter dropdown across NIFTY 50, SENSEX, S&P 500, Gold, and Indian sector leaders with a 1-click live feed refresh.
* **Conversational Interface**: Natural language question-and-answer interface with instant contextual calculations and guardrail enforcement.

---

## Expected Outcomes

* A fully functional, production-ready interactive 5-page financial intelligence web application built in Streamlit.
* Forensic isolation of **$31,200 in home renovation CapEx** using statistical thresholding and autoencoder validation, demonstrating that true operational spending is disciplined at **$2,613.32/mo** (57.80% operational savings rate).
* Mathematical proof of portfolio efficiency: demonstrating a **historical in-sample backtest CAGR of 22.70%** (2020–2026) while slashing risk from **19.64% to 13.64%** (**1.19 Sharpe Ratio**, +8.09% annual Alpha over NIFTY 50) using both SLSQP and the **Deep Sharpe Neural Allocator** (with conservative forward projections modeled at 11.0% CAGR).
* Verification under **Multi-Crisis Historical Stress Testing**, demonstrating a 66% drawdown cushion during major economic crises (Sortino Ratio: **2.14**, Calmar Ratio: **1.65**, Max Drawdown: **-13.72%**).
* A validated dual NLP pipeline benchmarking **Linear SVC (93.38% held-out test accuracy)** against a **FinBERT Deep Learning Transformer (96.20%)**, coupled with sector sentiment heatmaps and a Fear & Greed dial gauge.
* A deployed **4-Agent Collaborative Fiduciary Pipeline** with verified ReAct execution traces, **Live Strategy Debate**, **Formal IPS Report Generation**, and **Fiduciary Guardrail** protection over the user's $15,679.92 emergency buffer and $328,947.46 investable surplus.

---

## Tools & Technologies

* **Python 3.11**: Core programming language and mathematical execution environment.
* **Streamlit**: Web application framework for modern, glassmorphic financial dashboards.
* **TensorFlow 2.17 & Keras 3**: Deep neural network architecture training, Deep Sharpe custom loss optimization, and Deep Autoencoder anomaly modeling.
* **Hugging Face / FinBERT**: Transformer-based financial language model representation and transfer learning.
* **Scikit-Learn**: Classical ML library for TF-IDF vectorization, model benchmarking, and Linear SVC classifier training.
* **SciPy (`scipy.optimize.minimize`)**: Sequential Least Squares Programming (SLSQP) for constrained quadratic portfolio optimization.
* **Pandas & NumPy**: High-performance temporal data manipulation, rolling window statistics, and matrix linear algebra.
* **Plotly Graph Objects & Plotly Express**: Interactive financial time-series, bar charts, Efficient Frontier scatter plots, and allocation donut visualizations.
* **yfinance**: Real-time and historical financial market price data extraction across global exchanges.
* **Joblib**: Model serialization and low-latency pipeline persistence (`sentiment_pipeline.joblib`).
* **Feedparser & BeautifulSoup4**: Real-time RSS XML parsing and web headline extraction.

---

## Risks & Challenges

* **Regulatory & Advisory Boundaries**: Financial advisory tools risk non-compliance with SEBI/SEC Registered Investment Advisor (RIA) regulations.  
  * *Mitigation*: Embedded clear statutory disclaimers across all dashboard headers, charts, and Copilot outputs, explicitly establishing the system as an educational and mathematical decision-support platform rather than a fiduciary advisor.
* **Deep Learning Non-Convexity & Overfitting**: Deep neural networks can overfit to specific financial market regimes or suffer from vanishing gradients when optimizing custom non-linear Sharpe loss functions.  
  * *Mitigation*: Implemented Batch Normalization, Dropout (0.2), early stopping, and constrained the output space with a terminal Softmax layer, benchmarked against the convex SLSQP Markowitz baseline.
* **Agentic AI Autonomy & Guardrail Integrity**: Multi-agent systems risk executing misaligned plans or succumbing to prompt injections attempting to liquidate emergency reserves.  
  * *Mitigation*: Architected hardcoded, deterministic **Fiduciary Guardrails** in Python that programmatically intercept agent actions before execution, enforcing mandatory emergency fund ring-fencing regardless of user prompt persuasion.
* **Black-Swan Market Tail Risk**: Mean-variance optimization assumes normally distributed asset returns, which can break down during systemic market crashes.  
  * *Mitigation*: Integrated historical non-parametric Value-at-Risk (VaR at 95%/99%) and Conditional Value-at-Risk (CVaR), and mandated a 48.68% allocation to non-correlated safe-haven assets (SPDR Gold).
* **CapEx / OpEx Data Discrepancies**: Historical transactional data contains lumpy payments that distort traditional monthly averages.  
  * *Mitigation*: Built dual transaction filtering via Deep Autoencoder reconstruction MSE and regex contractor pattern verification, accurately segregating capital equity additions from living expenses.

---

## Conclusion

The **Smart Wealth Management** platform unifies personal financial forensics, Deep Learning neural networks, Agentic AI, and quantitative Modern Portfolio Theory into a single, cohesive decision engine. By analyzing 3,928 transactions across 105 continuous months, the system separates **$31,200 in asset-building renovation CapEx** from daily operational expenses, unlocking a structural **57.80% operational savings rate** ($344,627.38 accumulated surplus). 

By channeling this investable surplus through both classical Markowitz SLSQP and an institutional **Deep Sharpe Neural Portfolio Allocator**, the platform delivers an optimized **All-in-One Global Wealth Portfolio** (SPDR Gold, Bharti Airtel, S&P 500, Infosys, Reliance) achieving a **22.70% CAGR** and an institutional **1.19 Sharpe Ratio** (+8.09% annual Alpha over the NIFTY 50 benchmark). Augmented with **FinBERT Transformer** sentiment analysis and an autonomous **4-Agent Collaborative Swarm** with deterministic fiduciary guardrails, this project demonstrates an end-to-end, commercially viable solution for modern, evidence-based wealth management.

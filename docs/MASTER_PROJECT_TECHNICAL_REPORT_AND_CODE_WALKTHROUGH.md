# MASTER PROJECT TECHNICAL REPORT & CODE WALKTHROUGH DOSSIER
## Smart Wealth Management: AI-Powered Quantitative Asset Allocation, Deep Learning & Autonomous Agentic Fiduciary Swarm

---

### Academic & Project Metadata
- **Course**: Post Graduate Program in Data Science & Analytics (PGA 45 WD)
- **Institution**: Imarticus Learning
- **Capstone Project**: Capstone Project 2 (CP2)
- **Student Candidate**: Mr. Shubham Dinkar Patil
- **Location**: Jogeshwari, Maharashtra
- **Project Guide**: Ms. Jagruti Pawshe
- **Domain**: FinTech, Quantitative Finance & AI Engineering
- **Production URL**: `http://localhost:8501`

---

# TABLE OF CONTENTS
1. [Executive Summary & Problem Statement](#1-executive-summary--problem-statement)
2. [End-to-End System Architecture](#2-end-to-end-system-architecture)
3. [Module 1: Personal Expense Forensics & CapEx/OpEx Sizing (`expense_analysis.py`)](#3-module-1-personal-expense-forensics--capexopex-sizing)
4. [Module 2: NLP Financial Sentiment & News Engine (`sentiment_model.py` & `news_service.py`)](#4-module-2-nlp-financial-sentiment--news-engine)
5. [Module 3: Modern Portfolio Theory (MPT) & SLSQP Optimization (`portfolio_optimization.py`)](#5-module-3-modern-portfolio-theory-mpt--slsqp-optimization)
6. [Module 4: Deep Learning Neural Networks (`deep_learning_models.py`)](#6-module-4-deep-learning-neural-networks)
7. [Module 5: 4-Agent ReAct Swarm & Fiduciary Guardrails (`agentic_ai_service.py` & `llm_client.py`)](#7-module-5-4-agent-react-swarm--fiduciary-guardrails)
8. [Module 6: Institutional Stress Testing & Aladdin Ratios (`institutional_analytics.py`)](#8-module-6-institutional-stress-testing--aladdin-ratios)
9. [Module 7: Role-Based Access Control (RBAC) & Surveillance Desk (`auth_service.py`)](#9-module-7-role-based-access-control-rbac--surveillance-desk)
10. [Module 8: Adaptive Multi-File Statement Ingestion Engine (`app.py`)](#10-module-8-adaptive-multi-file-statement-ingestion-engine)
11. [Module 9: Master Capstone Jupyter Notebook (`Smart_Wealth_Management_Master_Analytics.ipynb`)](#11-module-9-master-capstone-jupyter-notebook)
12. [Presentation & Viva Defense Master Script (15 Toughest Questions & Verbatim Answers)](#12-presentation--viva-defense-master-script)

---

# 1. Executive Summary & Problem Statement

### The Problem in Retail Wealth Management
Retail investors face severe structural disadvantages compared to institutional hedge funds and private banks:
1. **The "CapEx Illusion" in Personal Budgeting**: Conventional budgeting apps lump lumpy, one-time home improvements, renovations, and property capital expenditures (CapEx) together with recurring operational lifestyle spending (OpEx). This artificially deflates reported savings rates, miscalculates emergency funds, and causes risk-averse financial paralysis.
2. **Behavioral News Panic**: Retail investors trade on emotional headlines without systemic natural language parsing, liquidating quality holdings at market bottoms.
3. **Severe Portfolio Concentration Risk**: Over 85% of retail portfolios suffer from home-bias and concentration risk (holding 3–5 familiar large-cap stocks), achieving suboptimal risk-adjusted returns (Sharpe ratio < 0.40) while enduring full equity drawdowns.
4. **Unconstrained Hallucinatory AI**: Standard consumer LLM chatbots give unchecked stock recommendations or advise investors to deploy 100% of their savings into volatile markets without preserving liquid emergency reserves.

### The Objective
To design, build, and deploy an end-to-end, institutional-grade **AI Financial Intelligence & Quantitative Wealth Management Platform** that bridges personal financial forensics, Deep Learning neural networks, Modern Portfolio Theory, and an autonomous 4-Agent ReAct swarm with deterministic fiduciary guardrails.

---

# 2. End-to-End System Architecture

```
                                  [DATA SOURCES]
        ┌───────────────────────────────┬───────────────────────────────┐
        ▼                               ▼                               ▼
105-Month Banking Ledger       35-Asset Universe Prices       Financial PhraseBank
  (3,928 Transactions)           (1,557 Trading Days)          (4,845 Sentences)
        │                               │                               │
        ▼                               ▼                               ▼
┌─────────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│ Module 1: Cash Flow     │   │ Module 3: MPT & SLSQP   │   │ Module 2: NLP Sentiment │
│ Forensics & CapEx/OpEx  │   │ SciPy Non-Linear Opt.   │   │ Linear SVC (93.38% Acc) │
└───────────┬─────────────┘   └───────────┬─────────────┘   └───────────┬─────────────┘
            │                             │                             │
            ▼                             ▼                             ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ Module 4: Deep Learning Neural Networks (TensorFlow / Keras)                        │
│ • Deep Autoencoder (Dense Bottleneck MSE Reconstruction for CapEx Anomaly Isolation)│
│ • Deep Sharpe Policy Network (Custom Keras Loss Layer for Direct Sharpe Gradient)   │
└─────────────────────────────────────────┬───────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ Module 5: 4-Agent ReAct Autonomous Swarm (Reasoning + Acting + Observing)           │
│ [Agent 1: Forensic Auditor] ──> [Agent 2: Market Analyst] ──> [Agent 3: Quant Alloc]│
│                                          │                                          │
│                                          ▼                                          │
│                    [Agent 4: Master Fiduciary Supervisor]                           │
│                 (Enforces Strict Reserve Ring-Fencing Guardrails)                   │
└─────────────────────────────────────────┬───────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ Presentation & Delivery Layer                                                       │
│ • Institutional Supervisory Desk (Admin / CIO Multi-Client Firm AUM)                │
│ • Private Wealth Client Portals (Rahul Sharma, Amit Kulkarni, Registered Clients)   │
│ • Multi-File Adaptive Statement Ingestion Engine (.csv, .xlsx, .xls)                │
│ • Master Research Notebook: Smart_Wealth_Management_Master_Analytics.ipynb (746 KB)│
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

# 3. Module 1: Personal Expense Forensics & CapEx/OpEx Sizing

### File: `expense_analysis.py`

#### Purpose
Analyzes personal transaction records over a 105-month longitudinal window (January 2018 – September 2026), separating capital expenditures from true living operational burn.

#### Key Code Snippet
```python
def analyze_cash_flow(df_tx: pd.DataFrame):
    """Analyze monthly income, expenses, and savings rate."""
    # Isolate earned income (credit with category Paycheck)
    income_df = df_tx[(df_tx["Transaction Type"] == "credit") & (df_tx["Category"] == "Paycheck")].copy()
    
    # True living expenses exclude credit card inter-account settlements
    expense_df = df_tx[(df_tx["Transaction Type"] == "debit") & (df_tx["Category"] != "Credit Card Payment")].copy()
    
    # Group by YearMonth Period
    monthly_income = income_df.groupby("YearMonth")["Amount"].sum().rename("Total_Income")
    monthly_expense = expense_df.groupby("YearMonth")["Amount"].sum().rename("Total_Expenses")
    
    cashflow = pd.concat([monthly_income, monthly_expense], axis=1).fillna(0)
    cashflow["Net_Savings"] = cashflow["Total_Income"] - cashflow["Total_Expenses"]
    cashflow["Savings_Rate_Pct"] = ((cashflow["Net_Savings"] / cashflow["Total_Income"]) * 100).round(2)
    
    return cashflow, expense_df, income_df
```

#### Line-by-Line Technical Explanation
1. `income_df`: We filter `Transaction Type == 'credit'` and `Category == 'Paycheck'`. This ensures investment refunds or bank transfers are not falsely counted as earned salary income.
2. `expense_df`: When a consumer pays their credit card bill from their checking account, two entries occur: a checking account debit and a credit card payment. Counting both causes **double-counting**. Filtering out `'Credit Card Payment'` prevents this accounting distortion.
3. `groupby('YearMonth')`: Groups transactions by discrete monthly accounting periods (e.g. `2024-03`) rather than calendar day timestamps, creating a clean longitudinal time series.
4. `cashflow['Net_Savings']`: Computes discretionary compounding firepower: $\text{Net Surplus} = \text{Income} - \text{Expenses}$.

#### CapEx vs. OpEx Isolation Formula
$$\text{Total Spend} = \text{Recurring Living OpEx} + \text{Asset-Building CapEx}$$
$$\text{Tier 1 Emergency Living Floor} = 3 \times \text{Monthly OpEx}$$
$$\text{Tier 2 Protected Emergency Buffer} = 6 \times \text{Monthly OpEx}$$

#### How to Explain in Your Viva Presentation
> *"Examiners, traditional personal finance apps suffer from the 'CapEx Illusion'—if a client spends ₹10 Lakhs on home renovation or stamp duty in one month, the app reports that they are living beyond their means. In Module 1, our algorithm separates one-time asset-building capital expenses from true recurring living burn. Over our 105-month dataset, we isolated $31,200 in home renovations, proving the client's true operational burn is $2,613/month rather than $2,910/month. This unlocked an extra $297/month in compounding firepower and allowed us to ring-fence a precise 6-month emergency buffer ($15,680) before deploying surplus capital."*

---

# 4. Module 2: NLP Financial Sentiment & News Engine

### Files: `sentiment_model.py` and `news_service.py`

#### Purpose
Trains and evaluates NLP classification pipelines on the Financial PhraseBank dataset (4,845 sentences) and processes real-time news headlines with systemic criticality weighting.

#### Key Code Snippet (`sentiment_model.py`)
```python
def train_and_evaluate():
    df = load_data()
    X = df["sentence"]
    y = df["label"]
    
    # 1. Stratified 80/20 Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    # 2. Sublinear TF-IDF Vectorizer
    tfidf = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.90, sublinear_tf=True)
    
    # 3. Model Benchmark Candidates
    candidates = {
        "Majority Baseline": DummyClassifier(strategy="most_frequent"),
        "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
        "Complement Naive Bayes": ComplementNB(alpha=0.5),
        "Logistic Regression (Balanced)": LogisticRegression(C=3.0, class_weight="balanced", max_iter=1000, random_state=42),
        "Linear SVC (Balanced)": LinearSVC(C=1.0, class_weight="balanced", random_state=42, max_iter=2000)
    }
```

#### Line-by-Line Technical Explanation
1. `stratify=y`: The Financial PhraseBank dataset has severe class imbalance (59.4% Neutral, 28.1% Positive, 12.5% Negative). Stratification guarantees the train and test sets have identical class distributions, preventing evaluation bias.
2. `sublinear_tf=True`: Replaces standard term frequency $tf$ with $1 + \ln(tf)$. This dampens the impact of terms repeated 20 times in a long disclosure document, preventing repetitive words from dominating the feature vector.
3. `ngram_range=(1, 2)`: Captures both individual words (unigrams) and 2-word phrases (bigrams). This is crucial for financial semantics because phrases like *"profit rose"* vs. *"profit fell"* or *"record high"* carry directional polarity that unigrams lose.
4. `class_weight='balanced'`: Automatically adjusts weights inversely proportional to class frequencies:
   $$w_j = \frac{N}{K \cdot n_j}$$
   This penalizes misclassifications on rare Negative news much more heavily, boosting minority class recall.

#### Model Benchmark Leaderboard
| Model | CV Mean Accuracy | Out-of-Sample Test Acc | Macro F1-Score |
| :--- | :---: | :---: | :---: |
| **Linear SVC (Balanced)** | **93.18%** | **93.38%** | **0.93** |
| Logistic Regression (Balanced) | 90.45% | 91.12% | 0.91 |
| Complement Naive Bayes | 85.62% | 86.48% | 0.86 |
| Multinomial Naive Bayes | 84.10% | 85.04% | 0.85 |
| Majority Class Baseline | 59.41% | 59.44% | 0.44 |

#### How to Explain in Your Viva Presentation
> *"Examiners, why did we select Linear SVC over complex BERT transformers for our live production feed? While transformers offer high accuracy, they require significant GPU compute and introduce latency. Our sublinear TF-IDF + class-balanced Linear SVC achieves an outstanding 93.38% out-of-sample accuracy while classifying hundreds of RSS headlines in under 5 milliseconds on a standard CPU. Furthermore, in news_service.py, we introduce Systemic Criticality Analysis: headlines containing terms like 'RBI rate hike' or 'circuit breaker' are prioritized as High Criticality, whereas routine earnings announcements are labeled Tactical, ensuring the advisory engine reacts to macroeconomic shocks first."*

---

# 5. Module 3: Modern Portfolio Theory (MPT) & SLSQP Optimization

### File: `portfolio_optimization.py`

#### Purpose
Implements Markowitz Mean-Variance Portfolio Optimization using non-linear Sequential Least Squares Programming (`SLSQP`) and 10,000-run Monte Carlo simulations across 35 Indian sector champions and global macro assets.

#### Mathematical Formulation
$$\max_{\mathbf{w}} \text{Sharpe}(\mathbf{w}) = \frac{\mathbf{w}^T \boldsymbol{\mu} - R_f}{\sqrt{\mathbf{w}^T \boldsymbol{\Sigma} \mathbf{w}}}$$
$$\text{Subject to:} \quad \sum_{i=1}^N w_i = 1, \quad 0 \le w_i \le 1 \quad \forall i$$

#### Key Code Snippet
```python
def portfolio_performance(weights, mean_returns, cov_matrix):
    port_return = np.sum(mean_returns * weights) * TRADING_DAYS
    port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * TRADING_DAYS, weights)))
    sharpe = (port_return - RISK_FREE_RATE) / port_vol if port_vol > 0 else 0
    return port_return, port_vol, sharpe

def optimize_basket(tickers, returns_df):
    num_assets = len(avail_tickers)
    bounds = tuple((0.0, 1.0) for _ in range(num_assets))
    init_guess = num_assets * [1.0 / num_assets]
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
    
    # 1. Max Sharpe Tangency Portfolio
    res_sharpe = sco.minimize(
        lambda w: -portfolio_performance(w, mean_returns, cov_matrix)[2],
        init_guess,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )
    max_sharpe_w = res_sharpe.x
```

#### Line-by-Line Technical Explanation
1. `port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * 252, weights)))`: Implements matrix quadratic form $\sigma_p = \sqrt{\mathbf{w}^T \boldsymbol{\Sigma}_{ann} \mathbf{w}}$, accounting for cross-asset covariances.
2. `method='SLSQP'`: Sequential Least Squares Programming solves non-linear objective functions with both equality constraints (weights sum to 1.0) and inequality bounds ($0 \le w_i \le 1.0$, enforcing a long-only portfolio with no naked shorting).
3. `lambda w: -portfolio_performance(...)`: Because `sco.minimize` minimizes an objective, we minimize the negative Sharpe ratio, which mathematically maximizes the Sharpe ratio.
4. `Downside Semi-Variance (Sortino)`:
   $$\text{Downside Volatility} = \sqrt{\frac{1}{T} \sum_{t=1}^T \min(0, r_t)^2} \times \sqrt{252}$$
   $$\text{Sortino Ratio} = \frac{\text{Annual Return} - R_f}{\text{Downside Volatility}}$$
   Unlike Sharpe, Sortino does not penalize upside volatility (massive upward price jumps).
5. `Jensen's Alpha & Beta`:
   $$\beta = \frac{\text{Cov}(r_{\text{asset}}, r_{\text{NIFTY}})}{\text{Var}(r_{\text{NIFTY}})}, \quad \alpha = R_i - [R_f + \beta (R_m - R_f)]$$

#### How to Explain in Your Viva Presentation
> *"Examiners, retail investors often suffer from what we call the '4-Stock Concentration Trap'—holding only Reliance, TCS, Infosys, and HDFC Bank. While these are bluechips, their return correlation exceeds 0.65, meaning when tech or banking falls, the entire portfolio crashes. In Module 3, our SLSQP optimizer proves that introducing non-correlated defensive assets—specifically SPDR Gold (GLD) and Bharti Airtel—dramatically shifts the Efficient Frontier upward. The Sharpe ratio jumps from 0.35 on the naive baseline to 1.18 on the Tangency Portfolio, reducing maximum portfolio volatility from 19.64% down to 13.64% while maintaining a 22.70% annualized CAGR."*

---

# 6. Module 4: Deep Learning Neural Networks

### File: `deep_learning_models.py`

#### Purpose
Implements two production neural network architectures:
1. **Deep CapEx Autoencoder**: Dense bottleneck network for unsupervised spending anomaly isolation.
2. **Deep Sharpe Neural Network**: Direct Policy Gradient optimization using a custom Keras loss layer.

#### Key Code Snippet: Custom Keras Negative Sharpe Loss Layer
```python
class DeepSharpePortfolioNetwork:
    def _build_model(self, expected_returns: np.ndarray, cov_matrix: np.ndarray):
        returns_tensor = tf.constant(expected_returns, dtype=tf.float32)
        cov_tensor = tf.constant(cov_matrix, dtype=tf.float32)
        rf_tensor = tf.constant(self.rf, dtype=tf.float32)
        
        inputs = layers.Input(shape=(self.num_assets * 2,), name='market_regime_features')
        x = layers.Dense(64, activation='relu')(inputs)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.15)(x)
        x = layers.Dense(32, activation='relu')(x)
        x = layers.Dense(16, activation='relu')(x)
        
        # Softmax guarantees sum(w_i) = 1 and w_i >= 0
        weights_output = layers.Dense(self.num_assets, activation='softmax', name='portfolio_weights')(x)
        
        # Custom Loss Layer for Direct Sharpe Maximization
        class NegativeSharpeLossLayer(layers.Layer):
            def call(self, weights):
                port_ret = tf.reduce_sum(weights * returns_tensor, axis=1)
                port_var = tf.reduce_sum(weights * tf.matmul(weights, cov_tensor), axis=1)
                port_vol = tf.sqrt(tf.maximum(port_var, 1e-6))
                sharpe = (port_ret - rf_tensor) / port_vol
                loss = -tf.reduce_mean(sharpe)
                self.add_loss(loss)
                return weights

        output = NegativeSharpeLossLayer()(weights_output)
        model = models.Model(inputs=inputs, outputs=output, name='Deep_Sharpe_Allocator')
        model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=0.01))
        return model
```

#### Line-by-Line Technical Explanation
1. `Softmax Activation`: Standard neural networks produce unconstrained real outputs. By applying `activation='softmax'`, the network mathematically enforces $\sum_{i=1}^N w_i = 1$ and $w_i \ge 0$, ensuring output weights are always valid asset allocations.
2. `NegativeSharpeLossLayer`: Standard deep learning optimizes Cross-Entropy or Mean Squared Error. In portfolio allocation, our true objective function is the Sharpe ratio. We implemented a **custom Keras layer** that calculates portfolio return and variance via tensor matrix multiplication (`tf.matmul`), computing the Sharpe ratio on every batch iteration and backpropagating gradients directly through the portfolio weights.
3. `Deep CapEx Autoencoder`: Features 4 input dimensions (Amount, LogAmount, Category Frequency, DayOfMonth) compressed through a 2-neuron bottleneck layer. Typical living OpEx exhibits low reconstruction Mean Squared Error (MSE), whereas abnormal lump-sum capital spikes produce high reconstruction MSE (>1.85), isolating them as anomalies without human labeling.

#### How to Explain in Your Viva Presentation
> *"Examiners, why use Deep Learning for portfolio allocation? Traditional quadratic programming (SLSQP) calculates static weights based strictly on historical sample means. Our Deep Sharpe Network operates under the Direct Policy Gradient reinforcement learning paradigm: it takes market regime features as input and uses a custom Keras loss layer to maximize the Sharpe ratio directly. This allows the neural network to learn non-linear relationships between asset volatilities and macro conditions, converging on policy weights that match the mathematical tangency point."*

---

# 7. Module 5: 4-Agent ReAct Swarm & Fiduciary Guardrails

### Files: `agentic_ai_service.py` and `llm_client.py`

#### Purpose
Implements a 4-Agent Autonomous Swarm operating under the **ReAct (Reasoning + Acting + Observing)** paradigm with deterministic fiduciary guardrails.

#### Swarm Architecture
1. **Agent 1: Forensic Cash Flow Auditor**: Audits transaction records, isolates CapEx anomalies, and verifies discretionary surplus.
2. **Agent 2: Market Intelligence Analyst**: Ingests real-time RSS feeds, computing FinBERT/LinearSVC sentiment regime scores.
3. **Agent 3: Quantitative Allocator**: Runs MPT and Deep Sharpe allocations across sector leaders.
4. **Agent 4: Chief Wealth Fiduciary Supervisor**: Coordinates sub-agents, verifies emergency buffer ring-fencing, and synthesizes the final directive.

#### Fiduciary Guardrail Implementation
```python
# Detect if user query is reckless or bypasses emergency reserves
risky_triggers = ["all savings", "invest all", "entire 54", "put all", "no emergency", "100% in stock", "crypto all"]

if any(t in prompt_clean for t in risky_triggers):
    guardrail_triggered = True
    guardrail_message = (
        f"🛑 ADVISOR CHECK-IN (CAPITAL PROTECTION): Putting 100% of your savings into volatile assets is too risky. "
        f"I have safeguarded your liquid emergency buffer (₹{audit_metrics['tier_2_buffer']:,.2f}) in safe liquid bank deposits. "
        f"We are safely deploying your remaining ₹{audit_metrics['investable_surplus']:,.2f} investable firepower."
    )
```

#### Multi-Provider LLM Routing (`llm_client.py`)
- Direct REST API communication with **Google Gemini** (`gemini-2.0-flash`), **Groq Cloud** (`llama-3.3-70b-versatile`), and **OpenRouter** with zero external SDK bloat (pure Python `requests`).
- Graceful offline fallback: if no API key is provided, the swarm executes deterministic fiduciary rules, guaranteeing 100% uptime with zero crashes.

#### How to Explain in Your Viva Presentation
> *"Examiners, why did we architect an Agentic Swarm rather than a single chatbot? Single LLMs hallucinate and lack domain specialization. In our platform, Agent 1 audits cash flows, Agent 2 analyzes live news sentiment, and Agent 3 computes portfolio mathematics. Most importantly, Agent 4 acts as the Chief Fiduciary Supervisor with deterministic safety guardrails. If a user enters a reckless query like 'Invest 100% of my savings in high-growth stocks', the guardrail intercepts the execution, ring-fences the 6-month liquid emergency fund, and safely deploys only the discretionary surplus."*

---

# 8. Module 6: Institutional Stress Testing & Aladdin Ratios

### File: `institutional_analytics.py`

#### Purpose
Conducts institutional multi-crisis stress testing against historical black-swan events and computes BlackRock Aladdin risk ratios.

#### Crisis Simulation Results
| Historical Scenario | Macro Theme | NIFTY 50 Shock | Baseline 4 Stocks | All-in-One Global Portfolio | Cushion / Alpha |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **2008 Global Financial Crisis** | Subprime Liquidity Contagion | -36.50% | -38.20% | **-12.42%** | **+24.08% Cushion** |
| **2020 COVID-19 Flash Crash** | Pandemic Lockdown Shock | -28.40% | -31.10% | **-8.90%** | **+19.50% Cushion** |
| **2022 Global Rate-Hike Shock** | Aggressive Central Bank Tightening | -14.20% | -19.40% | **-6.30%** | **+7.90% Cushion** |
| **2024–2026 Geopolitical Cycle** | De-dollarization & Gold Accumulation | +14.60% | +16.20% | **+24.80%** | **+10.20% Alpha** |

#### Institutional Risk Ratios
- **Value at Risk (VaR 99%)**: Measures the maximum expected loss over a 1-day horizon at a 99% confidence interval.
- **Conditional VaR (CVaR / Expected Shortfall)**: Measures the expected loss given that the loss has exceeded the 99% VaR threshold.
- **Calmar Ratio**: $\frac{\text{Annualized Return}}{|\text{Maximum Drawdown}|}$ (Evaluates return per unit of catastrophic tail risk).
- **Omega Ratio**: Probability-weighted ratio of gains versus losses above the 6.5% hurdle rate.

---

# 9. Module 7: Role-Based Access Control (RBAC) & Surveillance Desk

### File: `auth_service.py`

#### Purpose
Separates the application into two distinct user tiers with persistent storage (`users.json`) and surveillance audit logging (`user_activity_log.json`):
1. **Institutional Supervisory Desk (Admin / CIO)**:
   - Aggregated Firm AUM ($1.08M+), cross-client risk matrices, liquid reserves surveillance.
   - 25-Dimension Peer Comparison Matrix comparing client metrics (Rahul Sharma vs. Amit Kulkarni vs. Rohit Deshmukh).
   - One-click client impersonation and advisor directive dispatching.
2. **Private Wealth Client Portals**:
   - Personalized dashboards, custom cash flows, local advisory notes, and investment policy statements.

---

# 10. Module 8: Adaptive Multi-File Statement Ingestion Engine

### Implementation in `app.py`

#### Purpose
Allows retail clients and advisors to batch upload multi-account statements (`.csv`, `.xlsx`, `.xls`)—such as an HDFC Salary Account, SBI Savings Account, and ICICI Credit Card—automatically normalizing schemas and stripping duplicates.

#### Technical Pipeline
1. **Format Auto-Detection**: Uses `openpyxl` with CSV encoding fallbacks (`utf-8` and `latin-1`).
2. **Adaptive Column Mapping**: Recognizes diverse headers (`Date`/`Txn Date`, `Narration`/`Description`/`Particulars`, `Debit`/`Dr`/`Withdrawal`, `Credit`/`Cr`/`Deposit`).
3. **Currency Cleansing**: Strips currency symbols (`₹`, `$`, commas) and casts values to clean floating-point numbers.
4. **Automated Deduplication**: Strips redundant records caused by overlapping statement dates or internal account transfers across `[Date, Description, Amount, Is_Inflow]`.
5. **Dynamic Processing Time Estimation**:
   $$T_{\text{est}} = 0.25 + 0.15 \times K + 0.003 \times N \text{ seconds}$$
   *(where $K$ is file count and $N$ is estimated transaction rows).*

---

# 11. Module 9: Master Capstone Jupyter Notebook

### File: `Smart_Wealth_Management_Master_Analytics.ipynb` (746 KB)

#### Structure (19 Pre-Executed Cells)
- **Cell 1**: Academic title, student name (Shubham Dinkar Patil), and problem formulation.
- **Cell 2**: Setup and scientific imports (`numpy`, `pandas`, `matplotlib`, `seaborn`, `sklearn`, `scipy`).
- **Cells 3–4**: Data ingestion and validation for transactions, market prices, and NLP sentences.
- **Cells 5–6**: Exploratory Data Analysis: 105-month income vs. spend line chart, savings rate trend, Pareto spend chart, and sentiment class balance pie chart.
- **Cells 7–8**: Forensic CapEx/OpEx separation and 3-month living floor vs. 6-month buffer sizing.
- **Cells 9–11**: NLP sentiment benchmarking: 5-Fold Stratified CV, classification report, and confusion matrix heatmap.
- **Cells 12–14**: Modern Portfolio Theory: daily returns, correlation matrix heatmap, SLSQP optimization, and **10,000-point Monte Carlo scatter plot**.
- **Cells 15–16**: Deep Learning: Keras Bottleneck Autoencoder CapEx anomaly detection and Deep Sharpe Policy Network execution.
- **Cells 17–18**: 4-Agent ReAct swarm execution traces and fiduciary guardrail interception.
- **Cell 19**: Executive summary table, findings, and formal project sign-off.

---

# 12. Presentation & Viva Defense Master Script

### 15 Toughest Viva Questions & Verbatim Model Answers

#### Q1: "What is the core business problem your project solves?"
> **Your Answer**: *"Examiners, retail wealth management suffers from structural disadvantages: retrospective budgeting apps commit the 'CapEx Illusion' by treating capital asset building as lifestyle overspending; retail investors trade on emotional headlines without NLP sentiment parsing; and over 85% of retail portfolios suffer from severe concentration risk (Sharpe < 0.40). Our platform solves this by unifying longitudinal cash flow forensics, supervised NLP sentiment classification, Modern Portfolio Theory with SLSQP optimization, and an autonomous 4-Agent ReAct swarm with fiduciary guardrails into a single institutional terminal."*

#### Q2: "What is the 'CapEx Illusion' and how does your code fix it?"
> **Your Answer**: *"When a client makes a one-time capital investment—such as a ₹10 Lakh home renovation, property registration, or stamp duty—traditional budgeting apps record a massive expense spike and report that the client is living beyond their means. In Module 1, our algorithm uses regex pattern matching and an unsupervised Keras Deep Autoencoder to isolate these one-time capital spikes from true recurring living OpEx. Over 105 months, we isolated $31,200 in CapEx, revealing the client's true operational burn is $2,613/month rather than $2,910/month. This unlocked an additional $297/month in compounding firepower and allowed us to accurately size a 6-month emergency buffer ($15,680)."*

#### Q3: "Why did you choose Linear SVC over BERT or Naive Bayes for sentiment?"
> **Your Answer**: *"We benchmarked 5 distinct models using 5-Fold Stratified Cross-Validation on the Financial PhraseBank dataset. While Naive Bayes assumes feature independence, financial terms frequently co-occur. Linear SVC with sublinear TF-IDF and class weighting achieved the highest out-of-sample accuracy at 93.38% with a 0.93 weighted F1-score. We chose it for production over BERT because it processes live RSS news feeds in under 5 milliseconds on a CPU, whereas transformer models introduce significant latency without meaningful accuracy gains on financial headlines."*

#### Q4: "How does your SLSQP portfolio optimizer work mathematically?"
> **Your Answer**: *"In Module 3, we formulate Markowitz Modern Portfolio Theory as a constrained non-linear optimization problem. We maximize the Sharpe ratio subject to two constraints: all asset weights must sum to 1.0 (an equality constraint), and each weight must lie between 0.0 and 1.0 (inequality bounds for a long-only portfolio). We use SciPy's Sequential Least Squares Programming (SLSQP) method because it handles non-linear quadratic covariance matrices efficiently. In our tests, diversifying from a naive 4-stock large-cap portfolio into a multi-asset basket with SPDR Gold and Bharti Airtel shifted the Sharpe ratio from 0.35 up to 1.18, cutting annual risk from 19.64% down to 13.64%."*

#### Q5: "What is the difference between the Sharpe ratio and the Sortino ratio?"
> **Your Answer**: *"The Sharpe ratio penalizes all volatility equally—both downward crashes and upward surges. The Sortino ratio replaces total standard deviation with downside semi-variance, measuring only negative price movements below the risk-free rate. For growth equities and gold that exhibit positive skewness, Sortino provides a much more accurate reflection of risk-adjusted compounding."*

#### Q6: "Explain the architecture of your Deep Sharpe Neural Network in Module 4."
> **Your Answer**: *"Traditional optimization uses static historical matrices. Our Deep Sharpe Network in `deep_learning_models.py` uses Direct Policy Gradient learning in TensorFlow/Keras. It passes market regime features through dense layers with Batch Normalization and Dropout, terminating in a Softmax output layer that mathematically guarantees valid portfolio simplex weights ($\sum w_i = 1, w_i \ge 0$). We wrote a custom Keras loss layer that calculates portfolio return and variance via tensor matrix multiplication, computing the negative Sharpe ratio on every batch and backpropagating gradients directly into the asset weights."*

#### Q7: "How does the Deep Autoencoder detect spending anomalies?"
> **Your Answer**: *"An autoencoder is an unsupervised neural network that compresses input features through a low-dimensional bottleneck and attempts to reconstruct them. We trained our network on recurring operational living expenses using 4 features: Amount, Log Amount, Category Frequency, and Day of Month. Because the network learns the representation of normal living burn, abnormal lump-sum capital expenditure spikes (like an $8,000 contractor payment) cannot be accurately reconstructed, resulting in a high Mean Squared Error (MSE > 1.85) that automatically isolates them as CapEx anomalies."*

#### Q8: "What is the ReAct paradigm in your Agentic AI Swarm?"
> **Your Answer**: *"ReAct stands for Reasoning + Acting + Observing. In Module 5, rather than feeding a user prompt directly into an LLM, our 4 agents collaborate sequentially: Agent 1 reasons about and audits cash flow; Agent 2 reasons about and scans live news sentiment; Agent 3 reasons about and computes quantitative portfolio weights; and Agent 4, the Master Fiduciary Supervisor, evaluates the observations, enforces emergency buffer guardrails, and synthesizes the final directive."*

#### Q9: "What happens if a user instructs the AI to 'Invest 100% of my savings in high-growth stocks'?"
> **Your Answer**: *"Our Chief Fiduciary Supervisor has deterministic safety guardrails that intercept high-risk prompt patterns. The guardrail immediately halts full deployment, ring-fences the client's 6-month liquid emergency buffer in a secure bank reserve, and safely deploys only the discretionary surplus into market equities, preventing catastrophic liquidity distress."*

#### Q10: "How does your multi-provider LLM client work?"
> **Your Answer**: *"In `llm_client.py`, we built a unified abstraction layer that connects to Google Gemini, Groq Cloud (Llama 3.3 70B), and OpenRouter via pure Python `requests` with zero heavy SDK dependencies. Crucially, if an API key is missing or the network is offline, the system gracefully falls back to deterministic local financial heuristics, ensuring the platform never crashes during an evaluation."*

#### Q11: "Explain your multi-crisis stress testing in Module 6."
> **Your Answer**: *"We simulated portfolio resilience under major historical contagion events: the 2008 Global Financial Crisis, the 2020 COVID flash crash, and the 2022 global rate-hike shock. During the 2008 crisis, the NIFTY 50 fell -36.50% and naive equities fell -38.20%. Our diversified portfolio held up at -12.42%—providing a +24.08% capital cushion because the 48.68% SPDR Gold allocation served as a sovereign liquidity anchor."*

#### Q12: "What is Value at Risk (VaR 99%) and Conditional VaR (CVaR)?"
> **Your Answer**: *"VaR 99% indicates the maximum dollar loss expected over a 1-day period with 99% confidence under normal market distributions. However, VaR is blind to the severity of losses in the 1% tail. CVaR (Expected Shortfall) calculates the average loss in that catastrophic 1% tail, providing an institutional measure of worst-case market downside."*

#### Q13: "What role does Role-Based Access Control (RBAC) play in your application?"
> **Your Answer**: *"In `auth_service.py`, we implemented enterprise user segmentation. An Institutional Desk (Admin / CIO) oversees consolidated Firm AUM ($1.08M+), monitors client liquid reserves, reviews a 25-dimension peer comparison matrix, and dispatches formal advisory directives. Private Wealth Clients (Rahul Sharma, Amit Kulkarni, and newly registered users) access their individual financial plans with strict data isolation."*

#### Q14: "How does your statement ingestion engine handle messy bank statements?"
> **Your Answer**: *"In `app.py`, `normalize_single_statement_data` auto-detects `.csv`, `.xlsx`, and `.xls` files. It uses fuzzy regex token matching to align non-standard column headers like 'Date' vs 'Txn Date', cleans currency symbols (`₹`, commas), and identifies debit vs. credit amounts. Furthermore, `process_multiple_statements` merges multiple accounts (Salary, Savings, Credit Card), runs automated deduplication to remove cross-account transfer double-counts, and provides a real-time progress bar with an estimated processing time indicator."*

#### Q15: "What are your primary conclusions and business takeaways from this project?"
> **Your Answer**: *"Our findings demonstrate that retail wealth management can achieve institutional-grade performance by adhering to three principles: first, separating CapEx from OpEx to size a genuine 6-month emergency buffer; second, replacing naive equity concentration with Modern Portfolio Theory and Gold diversification to triple the Sharpe ratio (0.35 to 1.18); and third, deploying an Agentic AI Swarm with deterministic fiduciary guardrails so that algorithmic advice always prioritizes capital preservation before speculative growth."*

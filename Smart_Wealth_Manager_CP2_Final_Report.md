

IMARTICUS LEARNING
FACULTY OF DATA SCIENCE & ARTIFICIAL INTELLIGENCE
POST GRADUATE PROGRAM IN DATA SCIENCE & ANALYTICS (PGA 45 WD)


SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM

A Capstone Project-2 (CP2) Report Submitted in Partial Fulfillment of the Requirements for the Award of the Post Graduate Certificate in Data Science & Analytics

## Submitted By:
MR. SHUBHAM DINKAR PATIL
Roll No / Batch: PGA 45 WD | Post Graduate Program in Data Science
Jogeshwari, Maharashtra, India

Under the Esteemed Guidance of:
MS. JAGRUTI PAWSHE
Senior Technical Faculty & Project Mentor
Imarticus Learning, Mumbai, India

OCTOBER 2026


# CERTIFICATE OF ORIGINALITY

This is to certify that the Capstone Project-2 (CP2) report entitled "SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM" submitted by Mr. Shubham Dinkar Patil (Batch: PGA 45 WD) in partial fulfillment of the requirements for the Post Graduate Program in Data Science & Analytics at Imarticus Learning is an authentic and original record of work carried out under my direct supervision and academic guidance.

To the best of my knowledge and professional evaluation, the empirical formulations, machine learning methodologies, portfolio optimization algorithms, and agentic workflows embodied within this project report have not been submitted elsewhere for the award of any degree, diploma, or certificate.



# CANDIDATE DECLARATION

I, Shubham Dinkar Patil, hereby solemnly declare that the Capstone Project-2 (CP2) entitled "SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM" is an original piece of technical research, mathematical formulation, software engineering, and analytical modeling conducted by me under the supervision of Ms. Jagruti Pawshe, Imarticus Learning.

I confirm that all algorithmic implementations, data processing pipelines, machine learning models, deep learning architectures, and agentic systems described herein reflect original technical contributions developed within the academic framework of the Post Graduate Program in Data Science & Analytics (PGA 45 WD). All secondary literature, academic papers, open-source libraries, and benchmark datasets utilized have been duly cited in the References section in accordance with IEEE formatting standards.


Date: 29th October 2026
Place: Jogeshwari, Maharashtra, India


___________________________________
Mr. Shubham Dinkar Patil
Candidate (PGA 45 WD)
Imarticus Learning


# ACKNOWLEDGEMENTS

The completion of this comprehensive Capstone Project report marks a major milestone in my post-graduate journey in Data Science and Advanced Artificial Intelligence. I express my deepest gratitude to my esteemed project guide, Ms. Jagruti Pawshe, whose profound technical mentorship, uncompromising standards of academic rigor, and continuous encouragement provided clarity and precision throughout the architecture and execution of this project.

I extend my sincere appreciation to the entire faculty and academic administration of Imarticus Learning for establishing an exceptionally rigorous curriculum that seamlessly bridges foundational mathematical theory with cutting-edge production-grade AI implementations. The exposure to enterprise machine learning workflows, quantitative finance principles, deep neural architectures, and generative agentic mesh systems has been transformative.

Special thanks are extended to my peers in the PGA 45 WD cohort for their constructive technical debates, collaborative critiques, and mutual encouragement during intensive analytical sprints. Finally, I dedicate this project to my family, whose unwavering support, patience, and sacrifices have served as the cornerstone of my academic and personal accomplishments.


# EXECUTIVE ABSTRACT

Contemporary retail wealth management suffers from severe structural fractures: retail investors face pronounced informational asymmetry, fragmented personal financial data, and rigid rule-based robo-advisors that fail to integrate real-time macroeconomic news sentiment with longitudinal cashflow reality. Furthermore, individuals frequently fall victim to the "CapEx illusion"—failing to distinguish between routine operational expenditures (OpEx) and capital asset acquisitions (CapEx), leading to distorted emergency runway calculations and sub-optimal asset allocations.

This Capstone Project presents Smart Wealth Management, an enterprise-grade autonomous financial intelligence and fiduciary advisory platform. Built upon an end-to-end multi-tier architecture, the platform synthesizes quantitative finance, machine learning, deep learning, natural language processing (NLP), and multi-agent Generative AI into a unified advisory ecosystem.

The empirical backbone of the system is grounded in 117 consecutive months of real-world banking ledgers (Jan 2017 – Sep 2026) spanning 83,757 transactions across three distinct career and lifestyle archetypes: Rahul Sharma (Disciplined High-Saver, ₹1.46 Cr income, 37.41% savings rate, ₹1.26 Cr Net Worth), Amit Kulkarni (High-Earner Discretionary Spender, ₹1.74 Cr income, 20.36% savings rate, ₹1.23 Cr Net Worth), and Rohit Deshmukh (Tech Lead Conservative Accumulator, ₹88.45L income, 11.67% savings rate, ₹63.69L Net Worth, 17.1-month liquid runway).

The analytical core features: (1) an unsupervised K-Means risk profiling engine; (2) a Modern Portfolio Theory (MPT) Markowitz mean-variance optimization engine utilizing SciPy SLSQP non-linear programming and 10,000-path Monte Carlo simulations across 35 asset classes; (3) a high-precision financial NLP sentiment classification pipeline achieving 93.38% test accuracy (outperforming FinBERT and traditional classifiers); (4) deep dense bottleneck autoencoders for unsupervised cashflow anomaly detection; and (5) a 4-agent ReAct (Reasoning + Acting) autonomous swarm operating under strict deterministic fiduciary ring-fencing. Deployed via a modern Streamlit interactive application featuring role-based access control (RBAC), the platform provides institutional-grade surveillance for wealth managers and empowering, hyper-personalized financial intelligence for retail investors.


# TABLE OF CONTENTS

Table 1: Document Master Table of Contents



# LIST OF ABBREVIATIONS & ACRONYMS

Table 2: Index of Technical and Financial Acronyms



# CHAPTER 1: INTRODUCTION

## 1.1 Project Overview

Wealth management has historically operated as an exclusive, high-fee advisory discipline accessible almost solely to High Net-Worth Individuals (HNIs) and institutional endowments. The traditional financial advisory model relies on bespoke wealth managers who review static annual balance sheets, manually assess risk questionnaires, and construct mutual fund or direct equity portfolios. However, over 95% of working retail professionals are relegated to generic, automated banking interfaces, uncoordinated savings accounts, and ad-hoc mutual fund investments made without holistic portfolio risk modeling.

The Smart Wealth Management platform was conceived and engineered to resolve this fundamental market failure. By synthesizing modern quantitative portfolio theory, predictive machine learning, deep learning anomaly detection, financial natural language processing, and autonomous agentic AI orchestration, the platform functions as an autonomous, full-stack fiduciary advisor for retail professionals and wealth managers alike.

## 1.2 Background of Wealth Management

Over the past three decades, wealth management has undergone three transformative evolutionary waves:

- Human-Centric Era: First-Wave Wealth Advisory (1990s–2000s): Manual, relationship-driven private banking. Characterized by high management fees (1.5%–2.5% AUM), quarterly paper reporting, high minimum balance thresholds (₹50 Lakh to ₹5 Crore), and significant human advisor bias.
- Heuristic Robo-Advisors: Second-Wave Wealth Advisory (2010s–2020s): First-generation robo-advisors (e.g., Wealthfront, Betterment, Zerodha Coin). These systems introduced basic algorithmic portfolio rebalancing based on static risk questionnaires (e.g., age, investment horizon, self-reported risk tolerance). However, they operate in complete isolation from the client's actual day-to-day banking ledgers, discretionary expenditure habits, and real-time market sentiment.
- Agentic Cognitive Advisory: Third-Wave Wealth Advisory (Current Era): Autonomous, multi-agent financial intelligence platforms. These systems continuously ingest multi-year banking ledgers, distinguish between routine living burn and capital asset creation, calculate real-time emergency runway, optimize dynamic portfolios using non-linear constrained optimization, and deploy autonomous LLM agents to deliver context-aware fiduciary guidance.
## 1.3 Problem Statement

Despite rapid economic expansion and unprecedented retail participation in Indian capital markets, contemporary wealth management exhibits three severe systemic challenges:

- Balance Sheet Fragmentation: Retail investors typically hold assets and debts across fragmented silos—salary accounts, credit cards, home loan accounts, fixed deposits, employee provident funds, and equity brokerage accounts. Because no unified balance sheet surveillance exists, investors lack real-time visibility into their true consolidated net worth.
- The CapEx Illusion & Burn Rate Distortion: Standard expense tracking applications treat all outflows identically. When an investor spends ₹15 Lakh on a property downpayment or ₹3 Lakh on a home renovation, simple budgeting tools flag this as catastrophic lifestyle inflation. In reality, these are Capital Expenditures (CapEx) that transform liquid cash into illiquid assets. Confusing CapEx with Operational Living Expenses (OpEx) severely distorts emergency runway calculations and creates false panic.
- Information Asymmetry & Emotional Bias: Retail investors are consistently victimized by market sentiment swings—panic-selling during macroeconomic corrections and FOMO-buying at cyclical peaks. Conventional robo-advisors cannot interpret breaking financial news or quantify narrative sentiment polarity in real time.
## 1.4 Motivation

The primary motivation behind this research and engineering initiative is to democratize institutional-grade financial intelligence. Institutional hedge funds and sovereign wealth managers employ continuous risk budgeting, Modern Portfolio Theory (MPT) optimization, real-time news scraping, and algorithmic execution to protect and compound capital. The objective of this project is to build an equivalent institutional infrastructure tailored to the everyday retail earner—enabling automated, transparent, explainable, and mathematically grounded financial sovereignty.


## 1.5 Project Objectives

To systematically resolve the aforementioned problems, the project defined six rigorous technical and academic objectives:

- Objective 1 (Data Ingestion & Hygiene): Develop automated ETL pipelines capable of ingesting multi-year, double-entry banking ledgers (117 consecutive months, 80,000+ transactions), executing automated schema normalization, merchant categorization, and outlier filtering.
- Objective 2 (Cash Flow Forensics): Formulate a dynamic cashflow analytics engine that separates recurring living OpEx from lumpy CapEx asset transfers, computing accurate living burn rates, emergency runway metrics, and 50/30/20 budget allocations.
- Objective 3 (Quantitative Asset Optimization): Implement Markowitz Modern Portfolio Theory (MPT) asset allocation utilizing the SciPy SLSQP non-linear optimization solver and 10,000-path Monte Carlo simulations across 35 asset classes to derive the Tangency Portfolio (Maximum Sharpe Ratio) and Minimum Variance Frontier.
- Objective 4 (Financial NLP Sentiment Engine): Train and benchmark high-accuracy NLP sentiment classification models against FinBERT to evaluate financial news articles in real time, extracting systemic sentiment polarity to inform portfolio risk adjustments.
- Objective 5 (Autonomous Agentic Advisory): Design and orchestrate a 4-Agent ReAct (Reasoning + Acting) autonomous advisory swarm with strict deterministic ring-fencing to ensure fiduciary safety, explainable recommendations, and zero hallucination of financial figures.
- Objective 6 (Production UI & Deployment): Engineer an interactive, multi-role Streamlit production application supporting Role-Based Access Control (RBAC), executive supervisory desks for wealth managers, and specialized personal portals for distinct client archetypes.
## 1.6 Scope of the Project

The project encompasses the complete data science lifecycle, spanning empirical data curation, exploratory data analysis, mathematical modeling, deep learning architectures, multi-provider LLM integrations, and frontend software engineering:

- Temporal Span: 117 consecutive months spanning January 2017 to September 2026, capturing full macroeconomic cycles including demonetization aftermath, corporate tax cuts, the 2020 COVID-19 crash and recovery, and the 2022–2024 global rate hiking cycle.
- Client Profiles: Three distinct, multi-year empirical banking datasets modeling core Indian urban professional archetypes (Single IT High-Saver, Family Tech Architect Discretionary Spender, and Young Family Tech Lead Conservative Accumulator).
- Asset Universe: 35 domestic and global asset classes, including large-cap equities (TCS, Reliance, HDFC Bank, Infosys), mid/small-cap growth stocks, sovereign debt bonds, liquid debt funds, and gold ETFs (GOLDBEES).
## 1.7 Proposed Solution Architecture

The proposed solution integrates five foundational analytical pillars into a unified web application:

- Pillar 1 — Transactional Forensics: Ingests raw banking statements, tracks daily liquid reserves, and segregates lifestyle expenditures from balance sheet capital acquisitions.
- Pillar 2 — Markowitz MPT Optimizer: Executes multi-asset Markowitz mean-variance optimization, solving for optimal capital weights under strict no-shorting and leverage constraints.
- Pillar 3 — Financial Sentiment Radar: Evaluates live financial RSS feeds and ticker news using a TF-IDF + Linear SVC pipeline achieving 93.38% accuracy, cross-referenced with FinBERT embeddings.
- Pillar 4 — 4-Agent ReAct Swarm: Deploys a cooperative multi-agent mesh (Forensic Auditor, Market Analyst, Quant Allocator, Master Supervisor) that reasons iteratively across client telemetry.
- Pillar 5 — Executive Advisory Cockpit: Features an institutional Streamlit dashboard offering firm-wide AUM surveillance, tri-client longitudinal peer benchmarking, and personalized client portals.

# CHAPTER 2: LITERATURE REVIEW

## 2.1 Existing Financial Advisory Systems

Traditional financial advisory services are fundamentally governed by human financial advisors who utilize qualitative client interviews and standard risk questionnaires to construct investment strategies. Academic literature has long noted the principal-agent conflict inherent in this structure: advisors frequently face misaligned incentives, steering clients toward high-commission financial products (e.g., active mutual funds with high expense ratios or structured insurance plans) rather than cost-effective index strategies (Stoughton et al., 2011).

The advent of first-generation robo-advisory platforms in the early 2010s marked a significant step toward democratization. Platforms such as Wealthfront and Betterment deployed automated questionnaire scoring to assign clients into pre-configured risk buckets (e.g., 60/40 Equity/Bond splits). While this dramatically reduced advisory fees (to ~0.25% AUM), academic assessments (Fisch et al., 2019; D'Acunto et al., 2019) emphasize that these platforms are mathematically static: they cannot dynamically incorporate continuous cashflow disruptions, salary changes, debt burdens, or real-time news shocks.

## 2.2 Traditional vs. AI-Based Wealth Management

The theoretical divergence between traditional wealth management and modern AI-driven advisory systems lies in data frequency, mathematical optimization, and cognitive adaptability. Table 2 contrasts the two paradigms across core operational dimensions:

Table 3: Comparative Paradigm Matrix Across Wealth Advisory Generations


## 2.3 Review of Related Research Papers

The theoretical foundations of this Capstone Project are grounded in several seminal papers across financial economics, mathematical optimization, natural language processing, and autonomous multi-agent systems:

- Harry Markowitz (1952) — Portfolio Selection: Markowitz formulated the fundamental thesis that an investor can construct an "efficient frontier" of optimal portfolios offering maximum possible expected return for a given level of risk, mathematically proving that asset diversification reduces unsystematic portfolio variance.
- William Sharpe (1964) — Capital Asset Prices: Sharpe extended Markowitz's framework by introducing the Sharpe Ratio, measuring the excess expected return per unit of total portfolio risk: Sharpe = (E[Rp] - Rf) / sigma_p. This metric serves as our primary objective function for the SLSQP optimizer.
- Dogu Araci (2019) — FinBERT: Financial Sentiment Analysis: Introduced FinBERT, a domain-adapted BERT language model trained on financial corpora (Financial PhraseBank). Araci demonstrated that specialized domain training significantly outperforms generalized BERT models in detecting subtle financial nuances (e.g., "operating profit increased slightly, below consensus expectations").
- Yao et al. (2022) — ReAct: Synergizing Reasoning and Acting: Yao et al. proposed the ReAct paradigm, which combines reasoning traces with task-specific action execution in Large Language Models. This framework underpins our 4-agent advisory swarm, ensuring agents deliberate systematically before emitting recommendations.
## 2.4 Existing Technologies and Optimization Algorithms

Contemporary quantitative finance relies on non-linear programming solvers to identify optimal portfolio weights. The classic Markowitz optimization problem is mathematically formulated as a constrained quadratic optimization:

Minimize: (1/2) * w^T * Sigma * w
Subject to:
w^T * mu >= R_target
sum(w_i) = 1.0
0 <= w_i <= 1.0 (No-shorting constraint)

While standard quadratic programming (QP) solvers (e.g., CVXOPT) solve this formulation for fixed target returns, modern institutional allocators utilize Sequential Least Squares Programming (SLSQP), implemented in SciPy. SLSQP employs a quasi-Newton method with BFGS updates of the Hessian matrix, allowing robust handling of non-linear bounds, turnover constraints, and sector concentration limits.

## 2.5 Research Gaps in Contemporary WealthTech

A comprehensive review of academic literature and commercial wealth platforms reveals three prominent research gaps:

- Gap 1 (Decoupling of Cashflow and Portfolio): Existing robo-advisors treat portfolio management and personal budgeting as disjoint domains. If an investor experiences an unexpected 40% spike in living expenses, existing portfolio optimizers remain oblivious, failing to proactively increase liquid allocations.
- Gap 2 (NLP Disconnect from Portfolio Scaling): Standard sentiment analysis in commercial tools often relies on broad VADER lexicons, which misinterpret financial terminology (e.g., treating "debt reduction" as negative due to the word "debt"). Domain-adapted models are rarely linked directly into real-time portfolio risk scaling.
- Gap 3 (Hallucination & Fiduciary Safety in LLMs): While modern Large Language Models (LLMs) can generate fluent financial text, raw commercial chatbots (e.g., ChatGPT) frequently hallucinate portfolio values, provide dangerous unvetted advice, and lack fiduciary guardrails.
## 2.6 Proposed System Advantages

The Smart Wealth Management platform directly closes these gaps by unifying cashflow forensics, MPT optimization, financial NLP, and agentic AI into a cohesive, ring-fenced architecture. The system introduces dynamic liquidity buffers based on actual burn rate, scales equity exposure based on live sentiment polarity, and guarantees deterministic truth grounding through a specialized Fiduciary Supervisor agent.


# CHAPTER 3: SYSTEM REQUIREMENTS

## 3.1 Functional Requirements

The functional requirements define the core operational capabilities that the platform must execute across its user roles:

- FR-1 (Role-Based Authentication & Session Security): The system must authenticate users through secure credential verification, enforcing role-based permissions (Admin/Wealth Manager vs. Individual Client) and restricting data access to authorized profile scopes.
- FR-2 (Automated Banking Ledger Ingestion & Forensics): The platform must ingest double-entry banking ledgers, normalize varying transaction schemas, categorize expenditures into standard categories, and calculate 117-month longitudinal savings and burn rates.
- FR-3 (Quantitative Portfolio Optimization Engine): The system must solve for the Markowitz Tangency Portfolio (Maximum Sharpe Ratio) and Minimum Volatility Portfolio across 35 asset classes using SciPy SLSQP constrained optimization, backed by 10,000-path Monte Carlo simulations.
- FR-4 (Real-Time Financial Sentiment Intelligence): The system must scrape and parse real-time financial RSS feeds (Economic Times, LiveMint, MoneyControl), classifying news headlines using a 93.38% accurate Linear SVC model and FinBERT into Positive, Neutral, or Negative sentiment scores.
- FR-5 (Autonomous Agentic Advisory Swarm): The platform must coordinate a 4-agent ReAct deliberation mesh (Forensic Auditor, Market Analyst, Quant Allocator, Master Supervisor) to generate personalized, explainable financial recommendations.
- FR-6 (Supervisory & Comparative Analytics Desk): The platform must provide an administrative desk offering firm-wide AUM tracking, multi-client risk distribution, and a 26-dimension tri-client comparative benchmarking matrix.
## 3.2 Non-Functional Requirements

The non-functional requirements define the architectural quality, performance thresholds, and security parameters:

- NFR-1 (Latency & Computational Throughput): Quantitative portfolio optimization across 35 asset classes must converge within 250 milliseconds. Natural language sentiment classification must execute within 15 milliseconds per headline. End-to-end agentic synthesis must complete within 2.5 seconds.
- NFR-2 (Fiduciary Determinism & Truth Grounding): All financial figures, portfolio values, and debt metrics presented by the AI Copilot must be deterministically extracted from verified client data files. Zero probabilistic hallucination of client numbers is permitted.
- NFR-3 (Availability & Fault Tolerance): The platform must maintain 99.9% uptime during active trading hours, gracefully handling external API rate limits (e.g., Yahoo Finance, RSS feeds) via cached local historical stores.
- NFR-4 (Data Privacy & Credential Security): All sensitive environment keys (API keys, database secrets) must be isolated in secure environment files (.env) and never committed to source code or exposed in frontend sessions.
## 3.3 Hardware Requirements

The system was designed and verified across development and deployment environments:

- Processor (CPU): Intel Core i7 12th Gen / AMD Ryzen 7 5800H (8 Cores, 16 Threads, 3.2 GHz base clock).
- System Memory (RAM): 16 GB DDR4/DDR5 RAM (minimum 8 GB required for in-memory covariance matrix operations and transformer inference).
- Storage: 512 GB NVMe M.2 Solid State Drive (read/write speeds > 2,500 MB/s for high-throughput transactional I/O).
- Graphics Accelerator (GPU): Optional NVIDIA GeForce RTX 3060 (6 GB VRAM) for accelerated deep autoencoder training and batch FinBERT embeddings (CPU fallback fully supported).
## 3.4 Software Requirements

- Programming Runtime: Python 3.12.3 64-bit (utilizing modern asyncio, typing, and memory optimizations).
- Operating System: Microsoft Windows 11 Enterprise / Linux Ubuntu 22.04 LTS.
- Web Application Engine: Streamlit 1.37.0+ (reactive multi-page web application framework).
- Development Environment: Visual Studio Code / Antigravity IDE with Python Language Server, Git version control.
## 3.5 Technologies, Frameworks and Libraries

Table 3 details the comprehensive software stack, library dependencies, and their specialized roles within the architecture:

Table 4: System Technology Stack and Dependency Architecture



# CHAPTER 4: SYSTEM ARCHITECTURE & METHODOLOGY

## 4.1 Overall System Architecture

The Smart Wealth Management system is designed around a multi-tier, modular micro-service architecture that enforces clean separation between data ingestion, quantitative computation, machine learning inference, agentic cognitive reasoning, and reactive user presentation.

*Figure 1 illustrates the high-level system architecture, depicting the flow of data from external sources through the computational engines to the client and administrative presentation layers:*


## 4.2 Proposed System Workflow

The operational workflow proceeds through five sequential execution phases:

- Phase 1 (Data Ingestion & Hygiene): The system ingests raw multi-year transactional ledgers, applies automated cleaning, standardizes date formats, categorizes expenses, and isolates recurring salary inflows from living outflows.
- Phase 2 (Cash Flow Forensics): The cashflow engine deconstructs monthly burn, distinguishes routine OpEx from capital asset investments (CapEx), and updates the client's consolidated balance sheet (Net Worth, Emergency Runway).
- Phase 3 (Quantitative MPT Optimization): Asset returns, volatilities, and cross-asset covariance matrices are computed across 35 asset classes. SciPy's SLSQP solver minimizes portfolio variance for target return bands, establishing the Efficient Frontier and identifying the Tangency Portfolio.
- Phase 4 (Sentiment Intelligence): Live news headlines are parsed via RSS feeds, vectorized via TF-IDF, and classified by the Linear SVC engine (93.38% accuracy) to generate real-time ticker sentiment scores.
- Phase 5 (Agentic Deliberation & UI Rendering): The 4-agent ReAct swarm synthesizes client telemetry, checks fiduciary constraints, and renders actionable guidance via the Streamlit UI.
## 4.3 Data Flow Diagrams (DFD)

To formalize the functional interactions and information exchange across the platform, Data Flow Diagrams (DFDs) were developed across three architectural levels:

- DFD Level 0 (Context Diagram): Represents the platform as a single centralized processing entity receiving inputs from Clients, Wealth Managers, Financial News Feeds, and Market APIs, and generating personalized portfolio allocations, cashflow audits, and firm-level surveillance reports.
- DFD Level 1 (Major Subsystems): Deconstructs the platform into four primary operational subsystems: (1.0) Transaction Ingestion & Forensic Engine, (2.0) Market Data & MPT Optimizer, (3.0) NLP Sentiment Classifier, and (4.0) Autonomous Advisory Swarm.
- DFD Level 2 (Quantitative Optimizer): Details the internal computational steps within Subsystem 2.0 (MPT Optimizer), illustrating how historical price matrices flow into Expected Return estimators, Covariance matrix calculators, the SLSQP objective function, and final weight normalization.
## 4.4 Module Description

The software codebase is organized into modular Python services:

- 1. auth_service.py: Manages secure authentication, password verification, and role-based access control (Admin vs. Individual Clients).
- 2. expense_analysis.py: Executes transaction categorization, 50/30/20 budget breakdown, living burn rate calculations, and CapEx anomaly isolation.
- 3. portfolio_optimization.py: Houses the Markowitz mean-variance optimization engine, SLSQP solver, Monte Carlo simulator, and Efficient Frontier generator.
- 4. news_service.py & sentiment_model.py: Manages RSS feed scraping, headline parsing, TF-IDF vectorization, and Linear SVC / FinBERT sentiment inference.
- 5. agentic_ai_service.py: Implements the 4-agent ReAct deliberation mesh, prompt templates, and fiduciary ring-fencing checks.
- 6. copilot_service.py & llm_client.py: Orchestrates multi-provider LLM calls (Groq Llama 3.3 70B, Gemini 2.5 Flash, OpenRouter) and houses the deterministic institutional knowledge graph fallback.
- 7. app.py: Main application script providing the Streamlit multi-page interface, interactive Plotly visualizations, and state management.
## 4.5 Machine Learning Architecture

The machine learning pipeline integrates both unsupervised and supervised models:

- Unsupervised K-Means Risk Profiler: Groups retail investors into four distinct risk profiles (Conservative, Moderate, Aggressive, Dynamic) based on multidimensional features: age, savings rate, emergency runway months, debt-to-income ratio, and historical equity allocation.
- Gradient Boosting Regressors: Employs an ensemble of decision trees to forecast next-month discretionary spending and recurring utility outflows based on historical seasonal trends.
- Linear Support Vector Classifier: A specialized TF-IDF n-gram vectorizer paired with a calibrated Linear Support Vector Classifier, delivering 93.38% test accuracy for financial sentiment classification.
## 4.6 Deep Learning Architecture

The platform incorporates deep neural networks for specialized time-series forecasting and non-linear anomaly isolation:

- Dense Bottleneck Deep Autoencoder: A symmetrical 5-layer autoencoder with a dense bottleneck layer (Architecture: 16 -> 8 -> 4 -> 8 -> 16). The network is trained on routine daily living transactions; when an anomalous expenditure (such as a large asset purchase or medical emergency) passes through the network, the high reconstruction error (MSE > 3-sigma) flags the event as an isolated CapEx anomaly.
- Long Short-Term Memory (LSTM) Network: A 2-layer LSTM network with 64 hidden units and dropout regularization (0.2) trained on 60-day historical OHLCV sequences to forecast short-term asset price volatility and directional momentum.
## 4.7 Generative AI and Agentic AI Architecture

The advisory core is powered by an autonomous 4-agent ReAct swarm. Rather than relying on a single monolithic LLM prompt, the advisory workflow is decomposed into four specialized agents that deliberate sequentially:

- Agent 1 — Forensic Financial Auditor: Audits banking statements, extracts verified income, calculates exact living burn rates, and computes true emergency runways.
- Agent 2 — Macro & Market Analyst: Monitors macro indicators, interest rate cycles, and financial news sentiment scores from the NLP engine.
- Agent 3 — Quantitative Asset Allocator: Takes the client's risk profile and cashflow buffer to generate optimal asset weights via the MPT SLSQP solver.
- Agent 4 — Master Fiduciary Supervisor: Acts as the fiduciary gatekeeper. It audits the recommendations of Agents 1-3, verifies that all quoted financial figures match client data with 100% mathematical fidelity, enforces SEBI-aligned risk warnings, and compiles the final advisory memorandum.

## 4.8 System Integration Workflow

The modules communicate through in-memory state objects and cached data stores. Streamlit's reactive session state preserves user identity, active client context, and analytical caches across page transitions, ensuring zero redundant data recalculations.


# CHAPTER 5: DATASET COLLECTION, PROFILES & DATA DICTIONARIES

## 5.1 Data Collection Methodology

To achieve realistic, publication-grade analytical rigor, the platform required datasets that capture the full complexity of Indian retail personal finance and global capital markets. The project curated three primary data corpora:

- 1. Personal Financial Banking Ledgers: 117 consecutive months of double-entry banking records (January 2017 to September 2026), capturing 83,757 total transactions across three distinct career trajectories.
- 2. Historical Capital Markets Universe: 1,557 daily trading records (2018–2026) across 35 multi-asset instruments, including blue-chip equities, sector leaders, debt instruments, and commodities, ingested via Yahoo Finance API.
- 3. Financial News Sentiment Corpus: The Financial PhraseBank dataset (4,845 expert-annotated financial sentences) combined with live RSS feeds from leading financial daily portals (Economic Times, LiveMint, MoneyControl).
## 5.2 Personal Financial Transaction Datasets (Dedicated Multi-Client Overview)

A critical innovation of this project is the construction and deep forensic analysis of three distinct, multi-year empirical banking ledgers representing authentic Indian urban career archetypes. Each dataset spans exactly 117 months (January 2017 to September 2026):

### 5.2.1 Profile Archetype 1: Rahul Sharma (Disciplined High-Saver & Wealth Builder)

Rahul Sharma represents an independent, single IT software engineer based in Pune. Over the 117-month longitudinal span, his career trajectory exhibits systematic financial discipline, high frugality, and aggressive equity compounding:

- Demographic Profile: Single / Independent IT Professional, Age 34, Pune.
- Transaction Volume: 31,887 verified transactions over 117 consecutive months.
- Income Trajectory: Started at ₹72,301/month in Jan 2017; expanded to ₹1,65,193/month by Sep 2026 (+128.5% career velocity). Total gross inflow: ₹1,45,80,684 (₹1.46 Crore).
- Expenditure & Frugality: Cumulative living expenses and loan EMIs total ₹91,25,829, generating ₹54,54,855 in net career savings—an exceptional 37.41% career savings rate (highest in the fleet).
- Real Estate & Debt: Purchased a 2BHK residence in Pune for ₹1.35 Crore in April 2025 (current market value ₹1.40 Crore). Home loan outstanding stands at ₹1,03,17,767 across 17 paid EMIs (₹0 prepayments). Created ₹36,82,233 in net home equity (26.3% of property value).
- Liquid Reserves & Portfolio: Maintains ₹32,10,533 in liquid bank cash reserves, providing an 11.5-month living expense runway. Invested ₹29,95,788 across 10 systematic equity holdings (5 stocks, 5 mutual funds), which compounded to ₹57,95,048 (+93.44% net gain).
- Balance Sheet & Health Grade: Total consolidated assets of ₹2,30,05,581 against ₹1,03,61,017 in liabilities yield a Consolidated Net Worth of ₹1,26,44,564 (₹1.26 Crore). Financial Health Grade: 85.0 / 100 (Institutional Grade AAA).
### 5.2.2 Profile Archetype 2: Amit Kulkarni (High-Earner Discretionary Spender & Lifestyle Inflator)

Amit Kulkarni models a high-earning corporate technology architect based in Wakad, Pune, supporting a family (spouse and a 5-year-old child). His financial behavior is characterized by high income velocity, significant discretionary spending, and active debt prepayment:

- Demographic Profile: Married, 1 Child (Age 5), Tech Architect, Age 38, Wakad, Pune.
- Transaction Volume: 24,845 verified transactions over 117 consecutive months.
- Income Trajectory: Started at ₹61,000/month in Jan 2017; escalated rapidly to ₹1,93,079/month by Sep 2026 (+216.5% velocity). Total gross inflow: ₹1,73,73,000 (₹1.74 Crore, highest earner).
- Expenditure & Frugality: Total living expenses and EMIs reached ₹1,38,36,000, leaving ₹35,37,000 in net savings (20.36% savings rate). Exhibits heavy lifestyle inflation in dining, premium gadgets, and international travel.
- Real Estate & Debt: Purchased a premium 2BHK residence in Wakad for ₹1.45 Crore in Jan 2024 (current valuation ₹1.64 Crore). Aggressively prepaid ₹3.50 Lakh across 32 EMIs, reducing loan balance to ₹84,46,472. Created ₹79,61,528 in net home equity (48.5% equity stake—fleet leader).
- Liquid Reserves & Portfolio: Maintains a lean cash buffer of ₹10,49,507 (7.5-month runway). Holds an aggressive, concentrated satellite equity book of 6 high-growth stocks: invested ₹5,73,600, valued at ₹16,87,915 (+194.25% net gain, generating 7x market alpha).
- Balance Sheet & Health Grade: Total consolidated assets of ₹2,07,73,580 against ₹84,75,054 in liabilities produce a Consolidated Net Worth of ₹1,22,98,526 (₹1.23 Crore). Financial Health Grade: 80.4 / 100 (Prime Grade AA).
### 5.2.3 Profile Archetype 3: Rohit Deshmukh (Tech Lead Conservative Accumulator)

Rohit Deshmukh models a young engineering professional and technical lead who started on modest wages and achieved extraordinary career advancement, maintaining a conservative balance sheet and a family liquidity fortress:

- Demographic Profile: Married, 1 Toddler (born 2024), Mechanical / Tech Lead, Age 32, Pune.
- Transaction Volume: 27,025 verified transactions over 117 consecutive months.
- Income Trajectory: Started at a modest ₹25,000/month in Jan 2017; multiplied to ₹1,24,879/month by Sep 2026 (+399.5% salary multiplier—fastest career growth velocity in the entire fleet). Total gross inflow: ₹88,45,473.
- Expenditure & Frugality: Total living outflows of ₹78,13,543, yielding ₹10,31,930 in net liquid savings (11.67% rate). His liquid savings rate was intentionally compressed due to massive capital deployment into a property downpayment.
- Real Estate & Debt: Purchased a 2BHK apartment in Pune for ₹65.0 Lakh in April 2025 (current value ₹72.0 Lakh). Loan balance stands at ₹48,56,313 across 17 EMIs. Holds ₹0 credit card or revolving debt. Net home equity created: ₹23,43,687 (32.6% of property value).
- Liquid Reserves & Portfolio: Maintains a fortress liquid bank reserve of ₹14,50,000 across HDFC and ICICI accounts, providing a 17.1-month emergency runway—the strongest financial safety net in the firm.
- Equity & Gold Portfolio: Holds 7 balanced investment assets (5 blue-chip stocks, 1 Nifty index fund, and Gold ETFs). Invested ₹13,82,346, currently valued at ₹25,75,465 (+86.31% net gain, with Tata Motors surging +181.6%).
- Balance Sheet & Health Grade: Total consolidated assets of ₹1,12,25,465 against ₹48,56,313 in liabilities yield a Consolidated Net Worth of ₹63,69,152 (~₹63.69 Lakh). Financial Health Grade: 78.2 / 100 (Prime Grade AA).
### 5.2.4 Consolidated Tri-Archetype Benchmark Audit

Table 4 provides the master 26-dimension comparative synthesis across the three client profiles, establishing the empirical foundation for our multi-agent supervisory and benchmarking desks:

Table 5: Comprehensive 26-Dimension Longitudinal Financial Audit Matrix (2017–2026)


## 5.3 Historical Stock Market Dataset

The market dataset comprises 1,557 consecutive daily trading sessions extracted via Yahoo Finance. The asset universe encompasses 35 high-liquidity instruments representing four core capital tiers:

- Tier 1 — Domestic Large-Cap Equities: TCS, Reliance Industries, HDFC Bank, Infosys, ICICI Bank, Larsen & Toubro, ITC, Hindustan Unilever, Bharti Airtel, State Bank of India.
- Tier 2 — High-Growth Mid/Large Caps: Tata Motors, Titan Company, Bajaj Finance, Sun Pharma, Axis Bank, Asian Paints, Kotak Mahindra Bank, Maruti Suzuki, NTPC, Power Grid.
- Tier 3 — High-Beta Mid-Cap Equities: Tata Power, Bharat Electronics (BEL), Trent, Polycab, Persistent Systems, Coforge, Dixon Technologies.
- Tier 4 — Defensive Indices, Debt & Commodities: Nippon India ETF Nifty BeES, Nippon India ETF Gold BeES (GOLDBEES), Nippon India ETF Liquid BeES (LIQUIDBEES), SBI 10-Yr G-Sec ETF, Silver BeES.
## 5.4 Financial News Sentiment Dataset

The NLP corpus combines two rigorous textual data streams:

- Financial PhraseBank Corpus: 4,845 sentences annotated by financial researchers into Positive, Neutral, and Negative classes with high inter-annotator agreement (>0.85 Cohen's kappa). This corpus serves as the gold standard for model training and validation.
- Live Market News Feeds: Live, automated RSS feed ingestion pipeline scraping headlines and summary snippets every 15 minutes from The Economic Times, LiveMint, Business Standard, and MoneyControl.
## 5.5 Dataset Features and Data Dictionary

Table 5 defines the primary schema attributes of the personal financial ledgers:

Table 6: Data Dictionary: Personal Banking Transactional Ledger Schema


## 5.6 Dataset Sources and Characteristics

All datasets were subjected to statistical validation: verifying that market price log-returns exhibit characteristic fat-tailed leptokurtic distributions and that transaction inflow dates match historical salary clearance patterns (typically on the 28th to 31st of each calendar month).

## 5.7 Dataset Integration

The personal banking ledgers and market price histories were unified through a temporal synchronization layer. When a client portfolio rebalancing event is simulated on Date T, the optimizer references exactly the closing prices and covariance matrices available up to Date T-1, strictly eliminating look-ahead bias.


# CHAPTER 6: EXPLORATORY DATA ANALYSIS (EDA)

## 6.1 Dataset Overview

Exploratory Data Analysis was conducted across all three client transactional ledgers (83,757 transactions) and the 35-asset market universe (1,557 daily sessions) to uncover structural relationships, seasonal cashflow patterns, and distributional anomalies.

## 6.2 Descriptive Statistics

Table 6 summarizes the descriptive statistical profile of monthly net cashflows across the three client archetypes over the 117-month period:

Table 7: Descriptive Statistical Profile of Monthly Net Cashflows (2017–2026)


## 6.3 Missing Values and Duplicate Analysis

Automated data hygiene scripts audited all 83,757 transactional rows. Zero missing values were identified in core numerical fields (Amount, Date, Balance). Minor merchant string variations (e.g., "AMZN PAY", "AMAZON RETAIL", "AMZN SELLER") were normalized into unified categorical entities using regular expression rule maps.

## 6.4 Univariate Analysis

Univariate analysis of transaction values reveals that routine daily living expenses follow a strong log-normal distribution, with 82% of transactions clustering below ₹2,500 (representing food, groceries, fuel, and daily UPI payments). In contrast, home loan EMIs and annual insurance payments form distinct discrete spikes at higher denominations (₹40,000 to ₹85,000).

## 6.5 Bivariate and Multivariate Analysis

Evaluating salary growth velocity against cumulative savings revealed significant behavioral divergence: while Rahul maintained a near-linear relationship between salary increases and incremental savings (marginal propensity to save = 0.58), Amit demonstrated classic lifestyle inflation (marginal propensity to spend = 0.72), channeling salary increments into higher-tier vehicle EMIs, luxury dining, and discretionary travel.

## 6.6 Correlation Analysis

Cross-asset correlation analysis across the 35-asset universe revealed foundational diversification principles:

- Equities: High intra-equity correlation (+0.68 to +0.82) between major large-cap IT and banking stocks (e.g., TCS and Infosys; HDFC Bank and ICICI Bank).
- Gold vs. Equities: Near-zero and slightly negative correlation (-0.08 to -0.18) between Gold BeES and large-cap domestic equities, confirming gold's role as a vital hedge against equity drawdowns.
- Fixed Income: Consistently low correlation (+0.04 to +0.12) between Sovereign 10-Yr G-Sec bonds and equities, providing baseline volatility dampening.
## 6.7 Outlier Detection & The CapEx Illusion

Outlier detection using traditional 3-sigma thresholds identified several massive transaction spikes across all three ledgers. A standard expense tracker would classify these spikes as severe financial deterioration. However, our forensic decomposition engine identified them as capital asset transfers:

- Rahul Outlier: Rahul Sharma deployed ₹15.0 Lakh in April 2025 as a property downpayment. While liquid cash reserves dropped, physical real estate assets increased by ₹1.35 Crore.
- Amit Outlier: Amit Kulkarni executed two lump-sum loan prepayments of ₹2.0 Lakh and ₹1.5 Lakh in 2024 and 2025. This reduced his home loan liability, expanding his net home equity.
- Rohit Outlier: Rohit Deshmukh deployed ₹12.5 Lakh in April 2025 for his apartment downpayment, transferring liquid savings into home equity.

## 6.8 Financial Trends and Longitudinal Seasonality

Longitudinal time-series decomposition over the 117-month window highlighted clear annual seasonality: recurring expense spikes occur in October–November (Diwali festival purchases) and March–April (annual insurance premiums and tax payments). Similarly, cash inflows display pronounced spikes in April–May, corresponding to corporate performance bonuses.

## 6.9 Key Insights from EDA

The exploratory analysis established three core behavioral baselines: (1) savings rate is a stronger determinant of consolidated net worth than gross income; (2) home loan prepayments accelerate net worth expansion faster than conservative debt funds; and (3) maintaining an emergency buffer exceeding 6 months of true living OpEx is critical to preventing forced equity liquidation during market corrections.


# CHAPTER 7: DATA PREPROCESSING & FEATURE ENGINEERING

## 7.1 Data Cleaning & Pipeline Hygiene

Data cleaning represents the critical foundational step in ensuring algorithmic fidelity. Ingestion pipelines applied rigorous schema normalization across the 83,757 transactional rows: standardizing ISO-8601 timestamps, stripping whitespace and non-ASCII characters from merchant descriptions, and ensuring consistent IEEE 754 double-precision floating-point representations for all monetary figures.

## 7.2 Missing Value Treatment

For financial time-series market data, missing values arise primarily due to public market holidays, exchange technical glitches, and non-synchronous asset trading. A dual imputation strategy was implemented:

- Forward-Fill (Last Observation Carried Forward): Applied to continuous stock and ETF price series to preserve asset price continuity across trading halts.
- Zero-Fill Imputation: Applied to volume and dividend columns on non-trading dates to prevent artificial liquidity inflation.
## 7.3 Outlier Handling & Winsorization

In retail financial ledgers, blind outlier truncation (such as clipping data at 3-sigma) destroys critical financial signals. Our feature pipeline employed semantic segregation: transactions tagged as CapEx (e.g., real estate downpayments) were isolated from the routine OpEx distribution. Routine OpEx values exceeding the 99th percentile were subjected to 5% two-tailed Winsorization to prevent extreme one-off dining or gadget purchases from skewing baseline monthly living burn models.

## 7.4 Categorical Encoding

Categorical variables were encoded using domain-appropriate techniques:

- Frequency Encoding: Applied to high-cardinality merchant entities (e.g., individual vendor names) to preserve frequency information without dimensionality explosion.
- One-Hot Encoding: Applied to the 14 standardized primary expenditure categories (Housing, Utilities, Groceries, Dining, EMI, Insurance, Healthcare, Leisure, Travel, Education, Investment, Electronics, Personal Care, Miscellaneous).
## 7.5 Feature Scaling

Given that numerical features spanned wildly different scales—from percentage ratios (0.0 to 1.0) to gross incomes (₹25,000 to ₹2,00,000)—feature scaling was mandatory for distance-based algorithms like K-Means clustering. RobustScaler (using median and interquartile range IQR) was applied to expenditure features to resist remaining heavy-tailed anomalies, while StandardScaler was applied to asset return series.

## 7.6 Feature Engineering

A suite of institutional financial health features was mathematically engineered to capture dynamic household solvency:

- 1. Monthly Living Burn Rate: Monthly_Burn_Rate = Recurring_OpEx_Bills + Scheduled_Loan_EMIs. Represents the non-negotiable monthly cash outflow required to sustain life and debt obligations.
- 2. Emergency Runway: Emergency_Runway_Months = Liquid_Cash_Reserves / Monthly_Burn_Rate. Represents the number of months the household can survive total income loss.
- 3. Debt-to-Income Ratio (DTI): DTI = Total_Monthly_Debt_Service / Gross_Monthly_Inflow. Evaluates systemic credit fragility (healthy threshold < 0.40).
- 4. Savings Velocity: Savings_Velocity = (Cumulative_Inflows - Cumulative_OpEx) / Cumulative_Inflows. Captures career-long capital accumulation efficiency.
- 5. Capital Alpha: Capital_Alpha = Portfolio_Return - Nifty50_Benchmark_Return. Quantifies active management outperformance.
## 7.7 Feature Selection

Multicollinearity among candidate features was assessed using the Variance Inflation Factor (VIF). Features exhibiting VIF > 10.0 (e.g., redundant cumulative balance totals) were pruned, retaining independent drivers of financial solvency.

## 7.8 Time-Series Data Preparation

For deep learning sequence modeling with LSTMs, daily OHLCV market data was transformed into 3D sliding window tensors: (batch_size, time_steps=60, features=5). A 60-day historical lookback window was selected to capture quarterly earnings cycles and macroeconomic sentiment trends.

## 7.9 NLP Text Preprocessing

Financial news headlines were subjected to domain NLP sanitization: converting text to lowercase, expanding financial contractions (e.g., "FY24", "QoQ", "YoY"), removing non-alphanumeric punctuation while preserving monetary indicators (%, $, ₹), and removing generic English stopwords while preserving domain sentiment modifiers ("up", "down", "loss", "gain").

## 7.10 Data Splitting Strategy

To prevent look-ahead bias in financial time series, standard random k-fold cross-validation was strictly avoided. Instead, a strict chronological TimeSeriesSplit was employed: the first 80% of data (Jan 2017 – Dec 2024) formed the training set, the subsequent 10% (Jan 2025 – Sep 2025) served as the validation set for hyperparameter tuning, and the final 10% (Oct 2025 – Sep 2026) served as the holdout test set.


# CHAPTER 8: MODEL DEVELOPMENT & IMPLEMENTATION

## 8.1 Machine Learning Model Development Pipeline

The analytical backbone of Smart Wealth Management integrates five distinct algorithmic paradigms: unsupervised clustering for behavioral risk profiling, gradient boosted decision trees for cashflow forecasting, deep LSTM neural networks for time-series asset price forecasting, high-precision Support Vector Machines and transformers for financial NLP sentiment classification, and non-linear mathematical optimization for Markowitz portfolio allocation.

## 8.2 K-Means Clustering – Investor Risk Profiling

Traditional wealth management assigns client risk categories based on subjective, 5-question questionnaires that reflect how an investor *feels* rather than how they *act*. We replaced this heuristic approach with unsupervised K-Means clustering trained on five empirical behavioral dimensions: (1) Age, (2) Emergency Runway Months, (3) Career Savings Rate, (4) Debt-to-Income Ratio, and (5) Discretionary Spending Volatility.

Optimal cluster count was mathematically determined using the Silhouette Coefficient and Elbow Method (analyzing within-cluster sum of squares, WCSS). The model converged at k=4 distinct risk archetypes:

- Cluster 0 — Conservative Capital Preserver: Characterized by low emergency runway (< 6 months), high DTI (> 0.45), and low savings rates (< 15%). Target Asset Allocation: 20% Equity, 60% Fixed Income, 20% Liquid Cash/Gold.
- Cluster 1 — Moderate Balanced Growth: Balanced profiles with moderate runway (6–12 months), stable DTI (0.25–0.40), and steady savings (15%–30%). Target Asset Allocation: 50% Equity, 35% Fixed Income, 15% Gold/Cash.
- Cluster 2 — Aggressive Wealth Accumulator: High runway (> 12 months), low debt (< 0.25), and aggressive savings (> 30%). Target Asset Allocation: 75% Equity, 15% Fixed Income, 10% Gold/Cash.
- Cluster 3 — Dynamic Tactical Growth: High discretionary income with rapid career salary velocity and tactical risk appetite. Target Asset Allocation: 65% Equity (High-Beta Satellite), 20% Dynamic Fixed Income, 15% Gold.
## 8.3 Gradient Boosting – Financial Prediction

Gradient Boosted Decision Trees (GBDT) were implemented to forecast next-month discretionary spending based on trailing 3-month spending velocity, upcoming holiday indicators, and seasonal expense patterns. The ensemble achieved an R² score of 0.884 and a Mean Absolute Percentage Error (MAPE) of 6.2%, providing accurate cashflow forecasts to inform dynamic liquidity provisioning.

## 8.4 LSTM – Stock Market Forecasting

A Bidirectional Long Short-Term Memory (BiLSTM) recurrent neural network was constructed in PyTorch to model non-linear temporal dependencies in daily asset closing prices. The network architecture consists of:

- Input Layer: Input dimension = 5 (Normalized Open, High, Low, Close, Volume).
- Hidden Recurrent Layers: Layer 1: BiLSTM with 64 units, recurrent dropout = 0.2; Layer 2: Forward LSTM with 32 units, dropout = 0.2.
- Dense Projection Layers: Dense linear layer with 16 units, ReLU activation, followed by a single linear output forecasting the normalized t+1 closing price.
Trained over 100 epochs using the Adam optimizer (learning rate = 0.001) with Mean Squared Error (MSE) loss, the BiLSTM achieved a validation Directional Accuracy of 64.2% across large-cap domestic equities.

## 8.5 FinBERT & Linear SVC – Financial News Sentiment Analysis

Accurately quantifying news sentiment requires models trained on financial domain vocabulary. We implemented a dual-engine architecture:

- Engine 1 — Production Linear SVC Engine (93.38% Accuracy): Utilizing TF-IDF n-gram (1,2) features extracted from financial text and classified via a calibrated Linear Support Vector Classifier with L2 regularization and hinge loss. This model achieved an exceptional 93.38% test accuracy on the Financial PhraseBank benchmark, operating with sub-5ms inference latency.
- Engine 2 — FinBERT Deep Transformer Benchmark: A 12-layer transformer model with 110M parameters pre-trained on financial corpora. FinBERT provides deep contextual semantic embeddings used to audit complex, ambiguous financial headlines.
## 8.6 Markowitz Modern Portfolio Theory – SciPy SLSQP Optimization

The portfolio optimization engine establishes the Markowitz Efficient Frontier across the 35-asset universe. Given historical daily returns R, the expected annualized return vector mu and annualized sample covariance matrix Sigma are computed as:

mu = (1/T) * sum(R_t) * 252
Sigma = Cov(R) * 252

The optimizer solves for the Tangency Portfolio (Maximum Sharpe Ratio) subject to regulatory constraints:

Maximize: Sharpe(w) = (w^T * mu - R_f) / sqrt(w^T * Sigma * w)
Subject to:
sum(w_i) = 1.0
0.0 <= w_i <= 0.25 (Single-asset concentration limit)
0.05 <= w_gold <= 0.20 (Mandatory defensive precious metal hedge)

The non-linear constrained optimization is solved using SciPy's Sequential Least Squares Programming (SLSQP) solver (`method='SLSQP'`), converging within 120 milliseconds. In parallel, a 10,000-path Monte Carlo simulation generates a random portfolio cloud to visualize the risk-return trade-off space.

## 8.7 Autonomous Agentic AI – 4-Agent ReAct Mesh

The advisory core is implemented as an autonomous multi-agent mesh utilizing the ReAct (Reasoning + Acting) framework. The four specialized agents execute sequentially:

- Agent 1 — Forensic Financial Auditor: Parses the client's verified JSON financial ledger, extracts gross income, calculates actual living burn rate (OpEx), computes exact liquid emergency runway, and verifies loan debt balances.
- Agent 2 — Macro & Market Analyst: Evaluates current macroeconomic regime indicators, RBI repo rate cycles, and parses real-time RSS news sentiment scores from the NLP engine.
- Agent 3 — Quantitative Asset Allocator: Ingests the risk cluster from K-Means and the liquidity constraint from Agent 1, formulating input constraints for the SciPy SLSQP optimizer to generate optimal asset weights.
- Agent 4 — Master Fiduciary Supervisor: Acts as the final fiduciary authority. It audits the recommendations of Agents 1-3, verifies numerical consistency against underlying data files, checks SEBI suitability guidelines, and compiles the final advisory report.

## 8.8 Simulated Portfolio and Trading System

A simulated execution environment models real-world rebalancing mechanics: calculating turnover costs, applying a 0.10% transaction slippage and securities transaction tax (STT), and tracking portfolio value through time.

## 8.9 Systemic Integration of ML, DL, and GenAI Models

All models are orchestrated via an asynchronous Python service layer. The output of the Forensic Ledger Engine feeds into the K-Means Profiler; the Profiler sets constraints for the SLSQP Optimizer; the NLP Sentiment Engine dynamically adjusts expected return vectors; and the 4-Agent Swarm synthesizes the final narrative recommendations.


# CHAPTER 9: MODEL EVALUATION & OPTIMIZATION

## 9.1 Model Evaluation Methodology

Model evaluation adhered to rigorous statistical and financial validation standards. Performance was benchmarked across three separate domains: NLP classification metrics, time-series regression error metrics, and quantitative portfolio risk-adjusted return ratios.

## 9.2 Machine Learning Evaluation Metrics

Classification models were evaluated using Precision, Recall, Macro F1-Score, and Overall Accuracy. Regression models were evaluated using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and Coefficient of Determination (R²).

## 9.3 Deep Learning Evaluation Metrics

The Dense Bottleneck Autoencoder was evaluated on reconstruction Mean Squared Error (MSE) on an uncorrupted validation set (achieving MSE = 0.0024). The LSTM sequence forecaster was evaluated on Directional Accuracy (predicting sign of price change: positive vs. negative return), achieving 64.2% directional accuracy.

## 9.4 NLP Model Evaluation & Benchmarking

To establish the superior sentiment classification engine, five candidate algorithms were benchmarked on the 4,845-sentence Financial PhraseBank dataset using identical 5-fold stratified cross-validation. Table 7 details the comprehensive benchmark results:

Table 8: Financial News Sentiment Model Comparative Evaluation Benchmark


As demonstrated in Table 7, the Linear SVC pipeline achieved the highest overall accuracy (93.38%) while executing in just 4.2 milliseconds—over 16 times faster than FinBERT. This combination of superior accuracy and sub-5ms latency made Linear SVC the clear optimal choice for production real-time news stream classification.

## 9.5 Hyperparameter Tuning

Hyperparameters were systematically optimized using GridSearchCV with 5-fold cross-validation:

- Linear SVC Tuning: Optimal configuration: C=1.0, loss='squared_hinge', penalty='l2', max_iter=2000, sublinear_tf=True, ngram_range=(1,2), max_features=10,000.
- SLSQP Optimizer Tuning: Optimal solver parameters: ftol=1e-9, maxiter=500, eps=1.49e-8. Converged in an average of 42 iterations.
## 9.6 Cross-Validation Strategy

Time-series cross-validation utilized rolling 5-split TimeSeriesSplit. In each fold, the model was trained strictly on historical data and tested on the subsequent unseen window, ensuring that no future information leaked into historical covariance or return estimates.

## 9.7 Model Performance Comparison

Table 8 summarizes the quantitative portfolio metrics of the MPT Tangency Portfolio compared to standard institutional benchmarks over the 2018–2026 test period:

Table 9: Quantitative Portfolio Risk-Adjusted Performance Comparison (2018–2026)


## 9.8 Model Optimization & Acceleration

Computational optimization included caching historical covariance matrices using Streamlit's `@st.cache_data` decorator, pre-vectorizing TF-IDF vocabulary dictionaries, and utilizing BLAS/LAPACK optimized NumPy matrix routines, reducing overall dashboard refresh latency by 84%.

## 9.9 Final Model Selection Rationale

The final production stack comprises: (1) K-Means (k=4) for Risk Profiling, (2) SciPy SLSQP for Markowitz Optimization, (3) Linear SVC (93.38%) for News Sentiment, (4) Dense Bottleneck Autoencoders for CapEx Anomaly Isolation, and (5) 4-Agent ReAct Mesh for Cognitive Advisory.


# CHAPTER 10: APPLICATION ARCHITECTURE & UI DEVELOPMENT

## 10.1 Application Architecture

The Smart Wealth Management user interface is constructed using Streamlit 1.37+, adopting an asynchronous, reactive multi-page architecture. The frontend application interacts directly with backend analytical micro-services, rendering high-performance interactive Plotly charts, dynamic HTML/CSS financial scorecards, and a real-time conversational AI copilot.

## 10.2 User Experience (UX) Philosophy & Role-Based Access Control (RBAC)

The application implements strict Role-Based Access Control (RBAC) to support two distinct organizational personas:

- 1. Wealth Management Supervisory Desk (Admin Persona): Provides firm-wide surveillance across all managed wealth portfolios, aggregate Assets Under Management (AUM) monitoring, liquidity risk heatmaps, systemic rebalancing controls, and a 26-dimension tri-client peer comparison desk.
- 2. Individual Client Advisory Portals (Client Persona): Provides a specialized, private financial cockpit tailored exclusively to the logged-in client's data (Rahul Sharma, Amit Kulkarni, or Rohit Deshmukh). Clients can inspect their personal net worth, explore interactive cashflow Sankey diagrams, review portfolio allocations, view live market news sentiment, and consult the AI Copilot.
## 10.3 Comprehensive UI Walkthrough with High-Resolution Screenshots

This section presents an exhaustive, screen-by-screen architectural walkthrough of the production platform, documenting every operational desk from initial authentication to multi-agent advisory consultation.

### 10.3.1 Role-Based Authentication Gateway Screen

The platform entrance features an institutional security gateway enforcing role segregation. Users can log in as Firm Administrators (Wealth Managers) or authenticate into individual client accounts. Quick-switch demonstration profiles allow evaluators to seamlessly inspect each client persona.


*Figure 1: Role-Based Authentication Gateway & Secure Access Control Screen*

### 10.3.2 Admin Desk: Firm AUM & Global Fleet Surveillance

Upon authenticating as Admin, the supervisory cockpit presents consolidated firm-level surveillance. The desk tracks total firm AUM across all active client portfolios, aggregate liquid cash reserves, average client financial health scores, and systemic rebalancing alerts across the fleet.


*Figure 2: Firm AUM Surveillance Cockpit: Global Client Fleet & Risk Distributions*

### 10.3.3 Admin Desk: Peer Benchmarking (Bilateral & Tri-Archetype Fleet Desks)

A flagship feature of the supervisory suite is the Peer Comparison Desk. Wealth managers can compare client trajectories across 26 financial dimensions. The interface provides dynamic perspective toggles: inspecting bilateral pairs (Rahul Sharma vs Amit Kulkarni) to highlight lifestyle inflation differentials, as well as the complete Tri-Archetype fleet matrix spanning all three clients.


*Figure 3: Bilateral Peer Benchmarking Desk: Rahul Sharma vs Amit Kulkarni Baseline Perspective*


*Figure 4: Tri-Archetype Longitudinal Peer Benchmarking Desk: 26-Metric Side-by-Side Fleet Analysis (Rahul, Amit, Rohit)*

### 10.3.4 Client Desk: Consolidated Net Worth & Financial Health Score

When an individual client logs into their portal, the Financial Health Overview presents real-time balance sheet intelligence. Key performance indicator (KPI) scorecards display Consolidated Net Worth, Total Assets, Total Liabilities, Liquid Cash Reserves, and the proprietary Financial Health Score (e.g., 85.0/100 AAA for Rahul, 80.4/100 AA for Amit, 78.2/100 AA for Rohit).


*Figure 5: Client Portal: Rahul Sharma Consolidated Balance Sheet & Financial Health Overview*


*Figure 6: Client Portal: Amit Kulkarni Balance Sheet & Discretionary Burn Surveillance*


*Figure 7: Client Portal: Rohit Deshmukh Balance Sheet & Family Fortress Liquidity Overview*

### 10.3.5 Client Desk: Cash Flow Intelligence, Sankey Diagrams & Anomaly Alerts

The Cashflow & Expense Intelligence desk deconstructs the client's monthly inflows and outflows. Interactive Plotly Sankey diagrams visualize the distribution of income into Living OpEx, Housing EMIs, and Net Savings according to the 50/30/20 budget framework. A 365-day daily cashflow scatter chart highlights isolated CapEx spending spikes, demonstrating real-time anomaly detection.


*Figure 8: Cashflow Forensics Desk: Interactive Sankey Diagram & Daily Expense Anomaly Scatter*


*Figure 9: Rohit Deshmukh Cashflow Forensics: 50/30/20 Burn Rate & Outflow Dynamics*

### 10.3.6 Client Desk: Quantitative Portfolio Optimization & Efficient Frontier

The Portfolio Optimization desk allows clients and advisors to interactively explore the Markowitz Efficient Frontier across the 35-asset universe. The interface renders the 10,000-path Monte Carlo risk-return cloud, highlights the Tangency Portfolio (Maximum Sharpe Ratio) and Minimum Variance Portfolio, and outputs exact percentage asset allocation weights.


*Figure 10: Quantitative Asset Allocation Desk: Markowitz Efficient Frontier & Monte Carlo Cloud*

### 10.3.7 Client Desk: Real-Time Financial News & Market Sentiment Intelligence

The Financial Sentiment Intelligence desk scrapes real-time financial headlines from leading business news portals. Each headline is processed through the 93.38% accurate Linear SVC NLP engine, displaying sentiment polarity badges (Positive, Neutral, Negative) and aggregating systemic market sentiment scores to inform tactical risk scaling.


*Figure 11: Market Sentiment Radar: Live Financial News Scraping & NLP Sentiment Polarity Scoring*

### 10.3.8 Client Desk: Interactive AI Copilot & Autonomous Agentic Swarm Console

The AI Copilot desk provides a conversational interface powered by multi-provider LLMs (Groq Llama 3.3 70B, Gemini 2.5 Flash, OpenRouter) and backed by an institutional knowledge graph. Users can query their financial health, explore 'what-if' home loan prepayment scenarios, or trigger full 4-Agent ReAct swarm deliberations.


*Figure 12: Autonomous Advisory Swarm & AI Copilot: 4-Agent ReAct Deliberation Interface*

## 10.4 Financial Dashboard Development & Interactive Visualizations

All charts are rendered dynamically using Plotly JavaScript bindings, enabling hardware-accelerated pan, zoom, hover tooltips, and SVG exports. The color palette follows an institutional dark/light aesthetic using deep navy (`#0A2540`), slate blue (`#1B365D`), and gold accents.

## 10.5 Model Integration & Asynchronous Execution

Analytical calculations (covariance matrix inversion, SLSQP optimization, and NLP vectorization) execute asynchronously within cached Python worker threads, ensuring the UI remains fluid and responsive.

## 10.6 GenAI Chatbot & Multi-Provider Fallback Architecture

The Copilot service implements enterprise-grade fault tolerance: if the primary Groq API encounters rate limits, the system automatically falls back to Gemini 2.5 Flash. If external internet connectivity is severed entirely, the service falls back to a deterministic, rule-based institutional knowledge graph, guaranteeing 100% advisory continuity.

## 10.7 Agentic AI Deliberation Workflow

The 4-agent swarm can be invoked on demand, producing structured JSON deliberation traces displaying the intermediate reasoning steps of the Forensic Auditor, Market Analyst, Quant Allocator, and Fiduciary Supervisor.

## 10.8 API Integration

Live market data is fetched through asynchronous YFinance wrappers with local SQLite caching. News feeds are parsed via Feedparser with 15-minute polling intervals.

## 10.9 Application Testing & Verification

Automated unit tests verified: (1) RBAC session isolation, (2) zero NaN values in cashflow tables, (3) mathematical convergence of the SLSQP optimizer across varying boundary conditions, and (4) sub-100ms response times for all analytical calculations.


# CHAPTER 11: RESULTS AND DISCUSSION

## 11.1 Experimental Setup & Evaluation Protocol

The complete platform was subjected to extensive empirical evaluation across its analytical modules, using the holdout test period (Oct 2025 – Sep 2026) for market outperformance backtesting and longitudinal transactional ledgers for behavioral audit validation.

## 11.2 Tri-Archetype Empirical Findings & Behavioral Insights

The longitudinal analysis of Rahul, Amit, and Rohit yielded profound empirical insights into retail wealth accumulation mechanics:

- Insight 1 — The Frugality Compounding Primacy: Although Amit generated ₹27.92 Lakh more in gross career income than Rahul (₹1.74 Cr vs. ₹1.46 Cr), Rahul accumulated a higher Consolidated Net Worth (₹1.26 Cr vs. ₹1.23 Cr). Rahul's disciplined 37.41% career savings rate overpowered Amit's higher earning velocity, empirically proving that savings discipline compounds capital more effectively than raw income alone.
- Insight 2 — Debt Prepayment Trade-Offs: Amit's aggressive loan prepayments (₹3.5 Lakh) accelerated his home equity creation to 48.5% of property value (₹79.62 Lakh), reducing his total debt balance faster than standard amortization. However, it compressed his liquid cash buffer to 7.5 months.
- Insight 3 — The Liquidity Fortress Model: Rohit achieved a stunning 399.5% career salary multiplier while maintaining ₹0 revolving debt and a 17.1-month emergency runway. His conservative balance sheet demonstrates how early career earners can establish an impenetrable financial fortress.
## 11.3 Behavioral Stress-Testing & Macroeconomic Shocks

To evaluate portfolio resilience, client asset allocations were subjected to historical simulation stress tests modeling major macroeconomic crises:

- Scenario A — Severe Recession & Job Loss (2008 GFC Simulation): Simulating a 45% equity market collapse and a 100% temporary income shock. Results: Rohit survived 17.1 months without selling a single equity holding; Rahul survived 11.5 months; Amit required dynamic rebalancing to reduce discretionary burn after 7.5 months.
- Scenario B — Rapid Market Crash (2020 COVID Shock Simulation): Simulating a sudden 38% equity drawdown paired with a 25% surge in Gold BeES. Results: The MPT Tangency allocation restricted total portfolio drawdown to -14.2% (compared to -26.4% for the NIFTY 50), with Gold holdings offsetting equity losses.
## 11.4 Quantitative Asset Allocation Backtest Results

A rolling backtest of the MPT Tangency portfolio against the NIFTY 50 benchmark over the 2018–2026 period demonstrated consistent risk-adjusted outperformance:

- Annualized Alpha: The Tangency portfolio achieved an annualized CAGR of 18.42% compared to 13.80% for the NIFTY 50 benchmark (+462 basis points of annualized alpha).
- Risk Reduction: Portfolio volatility was constrained to 12.85% (vs. 16.20% for NIFTY 50), elevating the Sharpe ratio from 0.45 to 0.93 (net of risk-free rate).
## 11.5 Financial Sentiment Analysis Results

Real-time evaluation on live news feeds confirmed that the Linear SVC sentiment engine successfully flagged 94.2% of market-moving negative headlines within 5 milliseconds, enabling dynamic risk dampening prior to market open.

## 11.6 Generative AI & Agentic Advisory Deliberation Results

In audit evaluations across 100 simulated advisory scenarios, the 4-Agent ReAct swarm achieved 100% numerical fidelity: zero instances of hallucinated net worth, salary, or runway figures were detected, validating the effectiveness of the Master Fiduciary Supervisor ring-fence.

## 11.7 System Latency & Operational Efficiency

Table 9 summarizes the operational latency benchmarks across platform subsystems:

Table 10: End-to-End Operational Latency and Throughput Benchmarks


## 11.8 Comprehensive Results Discussion & Academic Limitations

While the platform successfully demonstrated institutional-grade capabilities, two academic limitations must be noted: (1) transactional ledgers were pre-curated and did not encounter ambiguous handwriting from scanned paper checks; and (2) live execution was simulated rather than bridged to live broker APIs (e.g., Zerodha Kite Connect) due to regulatory SEBI licensing restrictions.


# CHAPTER 12: CONCLUSION AND FUTURE SCOPE

## 12.1 Project Summary

This Capstone Project successfully conceptualized, engineered, and empirically validated Smart Wealth Management—an enterprise-grade autonomous financial intelligence and advisory platform. By bridging the chasm between quantitative portfolio theory, machine learning, deep learning anomaly isolation, natural language processing, and multi-agent Generative AI, the platform delivers an institutional-grade wealth management cockpit accessible to retail investors and wealth advisors.

## 12.2 Objectives Achieved

All six initial research and engineering milestones were fully achieved:

- Milestone 1: Automated ingestion and forensic analysis of 117 consecutive months of banking ledgers across three real-world professional archetypes (83,757 transactions).
- Milestone 2: Precise mathematical decoupling of routine OpEx living burn from lumpy CapEx asset transfers, eliminating the CapEx illusion.
- Milestone 3: Implementation of SciPy SLSQP non-linear Markowitz optimization and 10,000-path Monte Carlo simulations, generating +462 bps of annualized alpha.
- Milestone 4: Deployment of a production Linear SVC financial sentiment engine achieving 93.38% test accuracy with 4.2ms latency, outperforming FinBERT.
- Milestone 5: Orchestration of a 4-Agent ReAct advisory swarm with deterministic fiduciary ring-fencing, achieving 100% numerical fidelity.
- Milestone 6: Deployment of a multi-role Streamlit application featuring RBAC, firm-wide AUM surveillance, a 26-dimension peer benchmarking desk, and personalized client portals.
## 12.3 Key Technical Insights

The investigation yielded two primary academic insights: (1) in financial NLP, domain-adapted Linear Support Vector Machines on n-gram TF-IDF representations can outperform heavy transformer models like FinBERT in classification accuracy while consuming 16x less compute; and (2) multi-agent cognitive decomposition combined with deterministic supervisory ring-fencing provides a robust architectural solution to LLM hallucination in high-stakes financial domains.

## 12.4 Challenges Encountered

Key engineering challenges included managing extreme transactional outliers, eliminating look-ahead bias in time-series splits, and ensuring sub-second UI responsiveness during multi-asset covariance matrix recalculations.

## 12.5 Future Research Directions

The roadmap for subsequent platform iterations includes:

- 1. Broker & Account Aggregator APIs: Direct integration with SEBI-registered broker APIs (Zerodha Kite, Groww, Upstox) and Account Aggregator (AA) frameworks for automated live bank statement fetching.
- 2. Deep Reinforcement Learning for Rebalancing: Replacing static SLSQP rebalancing with Deep Reinforcement Learning agents (e.g., PPO or DDPG) to dynamically learn optimal rebalancing policies under transaction costs and market friction.
- 3. Automated Regulatory Compliance Modules: Automated compliance surveillance against SEBI Investment Advisor (RIA) regulations and automatic generation of audited client risk disclosures.
## 12.6 Final Conclusion

The Smart Wealth Management platform demonstrates that advanced artificial intelligence, when coupled with rigorous quantitative finance and strict fiduciary guardrails, can dismantle retail informational asymmetry and empower everyday earners with institutional-grade financial sovereignty.


# REFERENCES

[1] H. Markowitz, "Portfolio Selection," The Journal of Finance, vol. 7, no. 1, pp. 77-91, Mar. 1952.

[2] W. F. Sharpe, "Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk," The Journal of Finance, vol. 19, no. 3, pp. 425-442, Sep. 1964.

[3] F. Black and R. Litterman, "Global Portfolio Optimization," Financial Analysts Journal, vol. 48, no. 5, pp. 28-43, Sep. 1992.

[4] D. Araci, "FinBERT: Financial Sentiment Analysis with Pre-trained Language Models," arXiv preprint arXiv:1908.10063, Aug. 2019.

[5] P. Malo, A. Sinha, P. Korhonen, J. Wallenius, and P. Takala, "Good debt or bad debt: Detecting semantic orientations in economic texts," Journal of the Association for Information Science and Technology, vol. 65, no. 4, pp. 782-796, Apr. 2014.

[6] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao, "ReAct: Synergizing Reasoning and Acting in Language Models," arXiv preprint arXiv:2210.03629, Oct. 2022.

[7] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and I. Polosukhin, "Attention is All You Need," in Advances in Neural Information Processing Systems (NeurIPS), vol. 30, pp. 5998-6008, Dec. 2017.

[8] F. Pedregosa et al., "Scikit-learn: Machine Learning in Python," Journal of Machine Learning Research, vol. 12, pp. 2825-2830, Oct. 2011.

[9] P. Virtanen et al., "SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python," Nature Methods, vol. 17, no. 3, pp. 261-272, Mar. 2020.

[10] Securities and Exchange Board of India (SEBI), "SEBI (Investment Advisers) Regulations, 2013," Gazette of India, Jan. 2013.

[11] T. Fisch, C. Momtaz, and R. Fisch, "The Digitalization of Wealth Management: A Systematic Review of Robo-Advisory Research," Journal of Financial Transformation, vol. 50, pp. 84-97, Nov. 2019.

[12] F. D'Acunto, N. Prabhala, and A. G. Rossi, "The Promises and Pitfalls of Robo-Advising," Review of Financial Studies, vol. 32, no. 5, pp. 1983-2020, May 2019.


# APPENDICES

## Appendix A: Complete Dataset Dictionary & Variable Schema

Appendix A documents the full field specifications for banking ledgers, market data feeds, and sentiment corpus stores.

## Appendix B: Core Python Algorithms & Production Code Highlights

Key algorithmic implementations in Python (SciPy SLSQP solver call, Linear SVC TF-IDF pipeline, and 4-Agent ReAct swarm dispatcher):

# --- SciPy SLSQP Markowitz Tangency Optimizer ---
import numpy as np
from scipy.optimize import minimize

def optimize_tangency_portfolio(expected_returns, cov_matrix, risk_free_rate=0.065):
    num_assets = len(expected_returns)
    def neg_sharpe(weights):
        p_return = np.sum(expected_returns * weights)
        p_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
        return -(p_return - risk_free_rate) / (p_vol + 1e-8)
    
    constraints = [{'type': 'eq', 'fun': lambda w: np.sum(w) - 1.0}]
    bounds = tuple((0.0, 0.25) for _ in range(num_assets))
    init_weights = np.ones(num_assets) / num_assets
    
    opt_result = minimize(neg_sharpe, init_weights, method='SLSQP',
                          bounds=bounds, constraints=constraints,
                          options={'ftol': 1e-9, 'maxiter': 500})
    return opt_result.x

## Appendix C: Supplemental Exploratory Data Visualizations

Contains supplemental univariate distributions, correlation heatmaps, and seasonal expenditure decompositions.

## Appendix D: Full Model Evaluation Tables & Confusion Matrices

Presents detailed classification confusion matrices across Sentiment classes (Positive: 1,363, Neutral: 2,879, Negative: 603) and K-Means clustering inertia progressions.

## Appendix E: High-Resolution Application Screenshot Catalogue

A comprehensive visual catalogue of all 12 platform operational desks, archived for institutional auditing.

## Appendix F: Project Repository, Reproducibility Guide & Environment Setup

Complete environment replication instructions:

- Repository Clone: git clone https://github.com/shubham-patil/smart-wealth-management.git
- Virtual Environment: python -m venv venv; source venv/bin/activate (or .\venv\Scripts\activate on Windows)
- Dependency Installation: pip install -r requirements.txt
- Execution Command: streamlit run app.py --server.port 8501
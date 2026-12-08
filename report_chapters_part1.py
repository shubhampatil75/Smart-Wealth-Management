"""
Part 1 of Capstone Project 2 (CP2) Master Academic Report
Contains:
- Preliminary Pages (Title, Certificate, Declaration, Acknowledgement, Abstract, TOC, Lists, Abbreviations)
- Chapter 1: Introduction (1.1 - 1.7)
- Chapter 2: Literature Review (2.1 - 2.6)
- Chapter 3: System Requirements (3.1 - 3.5)
- Chapter 4: System Architecture & Methodology (4.1 - 4.8)
- Chapter 5: Dataset Collection, Profiles & Data Dictionaries (5.1 - 5.7, Dedicated 3 Client Profiles & 26-Metric Audit)
- Chapter 6: Exploratory Data Analysis - EDA (6.1 - 6.9)
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def add_preliminary_pages(doc, h1, h2, h3, body, bullet, callout, table, figure):
    # -------------------------------------------------------------
    # TITLE PAGE
    # -------------------------------------------------------------
    for _ in range(2):
        doc.add_paragraph()
        
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("IMARTICUS LEARNING\nFACULTY OF DATA SCIENCE & ARTIFICIAL INTELLIGENCE\nPOST GRADUATE PROGRAM IN DATA SCIENCE & ANALYTICS (PGA 45 WD)")
    r_inst.font.name = "Calibri"
    r_inst.font.size = Pt(13)
    r_inst.font.bold = True
    r_inst.font.color.rgb = RGBColor(10, 37, 64)
    
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(24)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(22)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(10, 37, 64)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run("A Capstone Project-2 (CP2) Report Submitted in Partial Fulfillment of the Requirements for the Award of the Post Graduate Certificate in Data Science & Analytics")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(27, 54, 93)
    
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(36)
    
    r_cand_lbl = p_meta.add_run("Submitted By:\n")
    r_cand_lbl.font.size = Pt(10)
    r_cand_lbl.font.color.rgb = RGBColor(120, 144, 156)
    
    r_cand = p_meta.add_run("MR. SHUBHAM DINKAR PATIL\n")
    r_cand.font.size = Pt(14)
    r_cand.font.bold = True
    r_cand.font.color.rgb = RGBColor(10, 37, 64)
    
    r_prog = p_meta.add_run("Roll No / Batch: PGA 45 WD | Post Graduate Program in Data Science\nJogeshwari, Maharashtra, India\n\n")
    r_prog.font.size = Pt(10)
    r_prog.font.color.rgb = RGBColor(44, 62, 80)
    
    r_guide_lbl = p_meta.add_run("Under the Esteemed Guidance of:\n")
    r_guide_lbl.font.size = Pt(10)
    r_guide_lbl.font.color.rgb = RGBColor(120, 144, 156)
    
    r_guide = p_meta.add_run("MS. JAGRUTI PAWSHE\n")
    r_guide.font.size = Pt(13)
    r_guide.font.bold = True
    r_guide.font.color.rgb = RGBColor(10, 37, 64)
    
    r_guide_title = p_meta.add_run("Senior Technical Faculty & Project Mentor\nImarticus Learning, Mumbai, India\n\n")
    r_guide_title.font.size = Pt(10)
    
    p_date = doc.add_paragraph()
    p_date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_date.paragraph_format.space_before = Pt(36)
    r_date = p_date.add_run("OCTOBER 2026")
    r_date.font.size = Pt(11)
    r_date.font.bold = True
    r_date.font.color.rgb = RGBColor(10, 37, 64)

    # -------------------------------------------------------------
    # CERTIFICATE OF ORIGINALITY
    # -------------------------------------------------------------
    h1(doc, "CERTIFICATE OF ORIGINALITY", page_break=True)
    body(doc, "This is to certify that the Capstone Project-2 (CP2) report entitled \"SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM\" submitted by Mr. Shubham Dinkar Patil (Batch: PGA 45 WD) in partial fulfillment of the requirements for the Post Graduate Program in Data Science & Analytics at Imarticus Learning is an authentic and original record of work carried out under my direct supervision and academic guidance.")
    body(doc, "To the best of my knowledge and professional evaluation, the empirical formulations, machine learning methodologies, portfolio optimization algorithms, and agentic workflows embodied within this project report have not been submitted elsewhere for the award of any degree, diploma, or certificate.")
    
    doc.add_paragraph().paragraph_format.space_before = Pt(60)
    
    # Signature Table
    sig_tbl = doc.add_table(rows=2, cols=3)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_tbl.rows[0].cells[0].paragraphs[0].add_run("_________________________\nMs. Jagruti Pawshe\nProject Guide & Faculty\nImarticus Learning").font.size = Pt(10)
    sig_tbl.rows[0].cells[1].paragraphs[0].add_run("_________________________\nAcademic Coordinator\nPGA Program Committee\nImarticus Learning").font.size = Pt(10)
    sig_tbl.rows[0].cells[2].paragraphs[0].add_run("_________________________\nExternal Examiner\nIndustry Evaluation Board\n").font.size = Pt(10)

    # -------------------------------------------------------------
    # CANDIDATE DECLARATION
    # -------------------------------------------------------------
    h1(doc, "CANDIDATE DECLARATION", page_break=True)
    body(doc, "I, Shubham Dinkar Patil, hereby solemnly declare that the Capstone Project-2 (CP2) entitled \"SMART WEALTH MANAGEMENT: AN AUTONOMOUS MULTI-AGENT FINANCIAL INTELLIGENCE & ADVISORY PLATFORM\" is an original piece of technical research, mathematical formulation, software engineering, and analytical modeling conducted by me under the supervision of Ms. Jagruti Pawshe, Imarticus Learning.")
    body(doc, "I confirm that all algorithmic implementations, data processing pipelines, machine learning models, deep learning architectures, and agentic systems described herein reflect original technical contributions developed within the academic framework of the Post Graduate Program in Data Science & Analytics (PGA 45 WD). All secondary literature, academic papers, open-source libraries, and benchmark datasets utilized have been duly cited in the References section in accordance with IEEE formatting standards.")
    
    doc.add_paragraph().paragraph_format.space_before = Pt(40)
    p_dec_sig = doc.add_paragraph()
    p_dec_sig.add_run("Date: 29th October 2026\nPlace: Jogeshwari, Maharashtra, India\n\n\n___________________________________\nMr. Shubham Dinkar Patil\nCandidate (PGA 45 WD)\nImarticus Learning").font.size = Pt(10.5)

    # -------------------------------------------------------------
    # ACKNOWLEDGEMENTS
    # -------------------------------------------------------------
    h1(doc, "ACKNOWLEDGEMENTS", page_break=True)
    body(doc, "The completion of this comprehensive Capstone Project report marks a major milestone in my post-graduate journey in Data Science and Advanced Artificial Intelligence. I express my deepest gratitude to my esteemed project guide, Ms. Jagruti Pawshe, whose profound technical mentorship, uncompromising standards of academic rigor, and continuous encouragement provided clarity and precision throughout the architecture and execution of this project.")
    body(doc, "I extend my sincere appreciation to the entire faculty and academic administration of Imarticus Learning for establishing an exceptionally rigorous curriculum that seamlessly bridges foundational mathematical theory with cutting-edge production-grade AI implementations. The exposure to enterprise machine learning workflows, quantitative finance principles, deep neural architectures, and generative agentic mesh systems has been transformative.")
    body(doc, "Special thanks are extended to my peers in the PGA 45 WD cohort for their constructive technical debates, collaborative critiques, and mutual encouragement during intensive analytical sprints. Finally, I dedicate this project to my family, whose unwavering support, patience, and sacrifices have served as the cornerstone of my academic and personal accomplishments.")

    # -------------------------------------------------------------
    # EXECUTIVE ABSTRACT
    # -------------------------------------------------------------
    h1(doc, "EXECUTIVE ABSTRACT", page_break=True)
    body(doc, "Contemporary retail wealth management suffers from severe structural fractures: retail investors face pronounced informational asymmetry, fragmented personal financial data, and rigid rule-based robo-advisors that fail to integrate real-time macroeconomic news sentiment with longitudinal cashflow reality. Furthermore, individuals frequently fall victim to the \"CapEx illusion\"—failing to distinguish between routine operational expenditures (OpEx) and capital asset acquisitions (CapEx), leading to distorted emergency runway calculations and sub-optimal asset allocations.")
    body(doc, "This Capstone Project presents Smart Wealth Management, an enterprise-grade autonomous financial intelligence and fiduciary advisory platform. Built upon an end-to-end multi-tier architecture, the platform synthesizes quantitative finance, machine learning, deep learning, natural language processing (NLP), and multi-agent Generative AI into a unified advisory ecosystem.")
    body(doc, "The empirical backbone of the system is grounded in 117 consecutive months of real-world banking ledgers (Jan 2017 – Sep 2026) spanning 83,757 transactions across three distinct career and lifestyle archetypes: Rahul Sharma (Disciplined High-Saver, ₹1.46 Cr income, 37.41% savings rate, ₹1.26 Cr Net Worth), Amit Kulkarni (High-Earner Discretionary Spender, ₹1.74 Cr income, 20.36% savings rate, ₹1.23 Cr Net Worth), and Rohit Deshmukh (Tech Lead Conservative Accumulator, ₹88.45L income, 11.67% savings rate, ₹63.69L Net Worth, 17.1-month liquid runway).")
    body(doc, "The analytical core features: (1) an unsupervised K-Means risk profiling engine; (2) a Modern Portfolio Theory (MPT) Markowitz mean-variance optimization engine utilizing SciPy SLSQP non-linear programming and 10,000-path Monte Carlo simulations across 35 asset classes; (3) a high-precision financial NLP sentiment classification pipeline achieving 93.38% test accuracy (outperforming FinBERT and traditional classifiers); (4) deep dense bottleneck autoencoders for unsupervised cashflow anomaly detection; and (5) a 4-agent ReAct (Reasoning + Acting) autonomous swarm operating under strict deterministic fiduciary ring-fencing. Deployed via a modern Streamlit interactive application featuring role-based access control (RBAC), the platform provides institutional-grade surveillance for wealth managers and empowering, hyper-personalized financial intelligence for retail investors.")

    # -------------------------------------------------------------
    # TABLE OF CONTENTS
    # -------------------------------------------------------------
    h1(doc, "TABLE OF CONTENTS", page_break=True)
    toc_data = [
        ["Preliminary Pages", "Title, Certificate, Declaration, Abstract, Lists", "i – viii"],
        ["Chapter 1", "Introduction", "1"],
        ["Chapter 2", "Literature Review & Theoretical Background", "8"],
        ["Chapter 3", "System Requirements & Environmental Feasibility", "15"],
        ["Chapter 4", "System Architecture & Engineering Methodology", "21"],
        ["Chapter 5", "Dataset Collection, Profiles & Data Dictionaries", "30"],
        ["Chapter 6", "Exploratory Data Analysis (EDA) & Behavioral Dynamics", "41"],
        ["Chapter 7", "Data Preprocessing & Feature Engineering", "52"],
        ["Chapter 8", "Model Development & Algorithmic Implementation", "61"],
        ["Chapter 9", "Model Evaluation, Tuning & Optimization", "74"],
        ["Chapter 10", "Application Development & Comprehensive UI Walkthrough", "84"],
        ["Chapter 11", "Experimental Results, Comparative Discussion & Stress Testing", "98"],
        ["Chapter 12", "Conclusion & Future Research Scope", "110"],
        ["References", "IEEE Academic Citations & Regulatory Documents", "116"],
        ["Appendices", "Appendices A to F: Code, Schemas, Evaluation & Visuals", "120"]
    ]
    table(doc, ["Section", "Chapter Title / Description", "Page Range"], toc_data, col_widths=[1.5, 3.8, 1.2], caption="Document Master Table of Contents")

    # -------------------------------------------------------------
    # LIST OF ABBREVIATIONS
    # -------------------------------------------------------------
    h1(doc, "LIST OF ABBREVIATIONS & ACRONYMS", page_break=True)
    abbr_data = [
        ["AUM", "Assets Under Management"],
        ["CAGR", "Compound Annual Growth Rate"],
        ["CAPM", "Capital Asset Pricing Model"],
        ["CVaR", "Conditional Value at Risk (Expected Shortfall)"],
        ["DFD", "Data Flow Diagram"],
        ["DTI", "Debt-to-Income Ratio"],
        ["EDA", "Exploratory Data Analysis"],
        ["EMI", "Equated Monthly Installment"],
        ["FinBERT", "Financial Bidirectional Encoder Representations from Transformers"],
        ["GFC", "Global Financial Crisis (2008)"],
        ["HNI", "High Net-Worth Individual"],
        ["IEEE", "Institute of Electrical and Electronics Engineers"],
        ["K-Means", "K-Means Unsupervised Clustering Algorithm"],
        ["LLM", "Large Language Model"],
        ["LSTM", "Long Short-Term Memory Recurrent Neural Network"],
        ["MAE", "Mean Absolute Error"],
        ["MPT", "Modern Portfolio Theory (Markowitz Framework)"],
        ["NLP", "Natural Language Processing"],
        ["OpEx", "Operational Expenditures (Routine Living Costs)"],
        ["CapEx", "Capital Expenditures (Asset Creation / Lumpy Investments)"],
        ["RBAC", "Role-Based Access Control"],
        ["ReAct", "Reasoning and Acting Agentic Execution Framework"],
        ["RMSE", "Root Mean Squared Error"],
        ["RSS", "Really Simple Syndication (Web Feed Standard)"],
        ["SEBI", "Securities and Exchange Board of India"],
        ["SLSQP", "Sequential Least Squares Programming (SciPy Solver)"],
        ["SVC", "Support Vector Classifier"],
        ["TF-IDF", "Term Frequency - Inverse Document Frequency"],
        ["UI / UX", "User Interface / User Experience"],
        ["VaR", "Value at Risk"],
        ["VIF", "Variance Inflation Factor"]
    ]
    table(doc, ["Abbreviation", "Full Academic / Technical Term"], abbr_data, col_widths=[1.8, 4.7], caption="Index of Technical and Financial Acronyms")


def build_chapter_1(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 1: INTRODUCTION", page_break=True)
    
    h2(doc, "1.1 Project Overview")
    body(doc, "Wealth management has historically operated as an exclusive, high-fee advisory discipline accessible almost solely to High Net-Worth Individuals (HNIs) and institutional endowments. The traditional financial advisory model relies on bespoke wealth managers who review static annual balance sheets, manually assess risk questionnaires, and construct mutual fund or direct equity portfolios. However, over 95% of working retail professionals are relegated to generic, automated banking interfaces, uncoordinated savings accounts, and ad-hoc mutual fund investments made without holistic portfolio risk modeling.")
    body(doc, "The Smart Wealth Management platform was conceived and engineered to resolve this fundamental market failure. By synthesizing modern quantitative portfolio theory, predictive machine learning, deep learning anomaly detection, financial natural language processing, and autonomous agentic AI orchestration, the platform functions as an autonomous, full-stack fiduciary advisor for retail professionals and wealth managers alike.")
    
    h2(doc, "1.2 Background of Wealth Management")
    body(doc, "Over the past three decades, wealth management has undergone three transformative evolutionary waves:")
    bullet(doc, "First-Wave Wealth Advisory (1990s–2000s): Manual, relationship-driven private banking. Characterized by high management fees (1.5%–2.5% AUM), quarterly paper reporting, high minimum balance thresholds (₹50 Lakh to ₹5 Crore), and significant human advisor bias.", "Human-Centric Era: ")
    bullet(doc, "Second-Wave Wealth Advisory (2010s–2020s): First-generation robo-advisors (e.g., Wealthfront, Betterment, Zerodha Coin). These systems introduced basic algorithmic portfolio rebalancing based on static risk questionnaires (e.g., age, investment horizon, self-reported risk tolerance). However, they operate in complete isolation from the client's actual day-to-day banking ledgers, discretionary expenditure habits, and real-time market sentiment.", "Heuristic Robo-Advisors: ")
    bullet(doc, "Third-Wave Wealth Advisory (Current Era): Autonomous, multi-agent financial intelligence platforms. These systems continuously ingest multi-year banking ledgers, distinguish between routine living burn and capital asset creation, calculate real-time emergency runway, optimize dynamic portfolios using non-linear constrained optimization, and deploy autonomous LLM agents to deliver context-aware fiduciary guidance.", "Agentic Cognitive Advisory: ")

    h2(doc, "1.3 Problem Statement")
    body(doc, "Despite rapid economic expansion and unprecedented retail participation in Indian capital markets, contemporary wealth management exhibits three severe systemic challenges:")
    bullet(doc, "Retail investors typically hold assets and debts across fragmented silos—salary accounts, credit cards, home loan accounts, fixed deposits, employee provident funds, and equity brokerage accounts. Because no unified balance sheet surveillance exists, investors lack real-time visibility into their true consolidated net worth.", "Balance Sheet Fragmentation: ")
    bullet(doc, "Standard expense tracking applications treat all outflows identically. When an investor spends ₹15 Lakh on a property downpayment or ₹3 Lakh on a home renovation, simple budgeting tools flag this as catastrophic lifestyle inflation. In reality, these are Capital Expenditures (CapEx) that transform liquid cash into illiquid assets. Confusing CapEx with Operational Living Expenses (OpEx) severely distorts emergency runway calculations and creates false panic.", "The CapEx Illusion & Burn Rate Distortion: ")
    bullet(doc, "Retail investors are consistently victimized by market sentiment swings—panic-selling during macroeconomic corrections and FOMO-buying at cyclical peaks. Conventional robo-advisors cannot interpret breaking financial news or quantify narrative sentiment polarity in real time.", "Information Asymmetry & Emotional Bias: ")

    h2(doc, "1.4 Motivation")
    body(doc, "The primary motivation behind this research and engineering initiative is to democratize institutional-grade financial intelligence. Institutional hedge funds and sovereign wealth managers employ continuous risk budgeting, Modern Portfolio Theory (MPT) optimization, real-time news scraping, and algorithmic execution to protect and compound capital. The objective of this project is to build an equivalent institutional infrastructure tailored to the everyday retail earner—enabling automated, transparent, explainable, and mathematically grounded financial sovereignty.")

    callout(doc, "The fundamental mission of Smart Wealth Management is to eliminate retail financial vulnerability by combining continuous transactional forensic surveillance, non-linear quantitative asset allocation, and fiduciary ring-fenced agentic intelligence.", "CORE RESEARCH MISSION")

    h2(doc, "1.5 Project Objectives")
    body(doc, "To systematically resolve the aforementioned problems, the project defined six rigorous technical and academic objectives:")
    bullet(doc, "Develop automated ETL pipelines capable of ingesting multi-year, double-entry banking ledgers (117 consecutive months, 80,000+ transactions), executing automated schema normalization, merchant categorization, and outlier filtering.", "Objective 1 (Data Ingestion & Hygiene): ")
    bullet(doc, "Formulate a dynamic cashflow analytics engine that separates recurring living OpEx from lumpy CapEx asset transfers, computing accurate living burn rates, emergency runway metrics, and 50/30/20 budget allocations.", "Objective 2 (Cash Flow Forensics): ")
    bullet(doc, "Implement Markowitz Modern Portfolio Theory (MPT) asset allocation utilizing the SciPy SLSQP non-linear optimization solver and 10,000-path Monte Carlo simulations across 35 asset classes to derive the Tangency Portfolio (Maximum Sharpe Ratio) and Minimum Variance Frontier.", "Objective 3 (Quantitative Asset Optimization): ")
    bullet(doc, "Train and benchmark high-accuracy NLP sentiment classification models against FinBERT to evaluate financial news articles in real time, extracting systemic sentiment polarity to inform portfolio risk adjustments.", "Objective 4 (Financial NLP Sentiment Engine): ")
    bullet(doc, "Design and orchestrate a 4-Agent ReAct (Reasoning + Acting) autonomous advisory swarm with strict deterministic ring-fencing to ensure fiduciary safety, explainable recommendations, and zero hallucination of financial figures.", "Objective 5 (Autonomous Agentic Advisory): ")
    bullet(doc, "Engineer an interactive, multi-role Streamlit production application supporting Role-Based Access Control (RBAC), executive supervisory desks for wealth managers, and specialized personal portals for distinct client archetypes.", "Objective 6 (Production UI & Deployment): ")

    h2(doc, "1.6 Scope of the Project")
    body(doc, "The project encompasses the complete data science lifecycle, spanning empirical data curation, exploratory data analysis, mathematical modeling, deep learning architectures, multi-provider LLM integrations, and frontend software engineering:")
    bullet(doc, "117 consecutive months spanning January 2017 to September 2026, capturing full macroeconomic cycles including demonetization aftermath, corporate tax cuts, the 2020 COVID-19 crash and recovery, and the 2022–2024 global rate hiking cycle.", "Temporal Span: ")
    bullet(doc, "Three distinct, multi-year empirical banking datasets modeling core Indian urban professional archetypes (Single IT High-Saver, Family Tech Architect Discretionary Spender, and Young Family Tech Lead Conservative Accumulator).", "Client Profiles: ")
    bullet(doc, "35 domestic and global asset classes, including large-cap equities (TCS, Reliance, HDFC Bank, Infosys), mid/small-cap growth stocks, sovereign debt bonds, liquid debt funds, and gold ETFs (GOLDBEES).", "Asset Universe: ")

    h2(doc, "1.7 Proposed Solution Architecture")
    body(doc, "The proposed solution integrates five foundational analytical pillars into a unified web application:")
    bullet(doc, "Ingests raw banking statements, tracks daily liquid reserves, and segregates lifestyle expenditures from balance sheet capital acquisitions.", "Pillar 1 — Transactional Forensics: ")
    bullet(doc, "Executes multi-asset Markowitz mean-variance optimization, solving for optimal capital weights under strict no-shorting and leverage constraints.", "Pillar 2 — Markowitz MPT Optimizer: ")
    bullet(doc, "Evaluates live financial RSS feeds and ticker news using a TF-IDF + Linear SVC pipeline achieving 93.38% accuracy, cross-referenced with FinBERT embeddings.", "Pillar 3 — Financial Sentiment Radar: ")
    bullet(doc, "Deploys a cooperative multi-agent mesh (Forensic Auditor, Market Analyst, Quant Allocator, Master Supervisor) that reasons iteratively across client telemetry.", "Pillar 4 — 4-Agent ReAct Swarm: ")
    bullet(doc, "Features an institutional Streamlit dashboard offering firm-wide AUM surveillance, tri-client longitudinal peer benchmarking, and personalized client portals.", "Pillar 5 — Executive Advisory Cockpit: ")


def build_chapter_2(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 2: LITERATURE REVIEW", page_break=True)
    
    h2(doc, "2.1 Existing Financial Advisory Systems")
    body(doc, "Traditional financial advisory services are fundamentally governed by human financial advisors who utilize qualitative client interviews and standard risk questionnaires to construct investment strategies. Academic literature has long noted the principal-agent conflict inherent in this structure: advisors frequently face misaligned incentives, steering clients toward high-commission financial products (e.g., active mutual funds with high expense ratios or structured insurance plans) rather than cost-effective index strategies (Stoughton et al., 2011).")
    body(doc, "The advent of first-generation robo-advisory platforms in the early 2010s marked a significant step toward democratization. Platforms such as Wealthfront and Betterment deployed automated questionnaire scoring to assign clients into pre-configured risk buckets (e.g., 60/40 Equity/Bond splits). While this dramatically reduced advisory fees (to ~0.25% AUM), academic assessments (Fisch et al., 2019; D'Acunto et al., 2019) emphasize that these platforms are mathematically static: they cannot dynamically incorporate continuous cashflow disruptions, salary changes, debt burdens, or real-time news shocks.")

    h2(doc, "2.2 Traditional vs. AI-Based Wealth Management")
    body(doc, "The theoretical divergence between traditional wealth management and modern AI-driven advisory systems lies in data frequency, mathematical optimization, and cognitive adaptability. Table 2 contrasts the two paradigms across core operational dimensions:")
    
    comp_data = [
        ["Dimension", "Traditional Advisory", "1st Gen Robo-Advisors", "Smart Wealth Management (Proposed)"],
        ["Data Frequency", "Annual / Ad-hoc", "Quarterly / Static", "Continuous (Daily Ledgers + Live Feeds)"],
        ["Risk Assessment", "Qualitative Questionnaire", "Heuristic Point Scoring", "Unsupervised K-Means Behavioral Clustering"],
        ["Asset Allocation", "Rule of Thumb (100 - Age)", "Static Mean-Variance", "SciPy SLSQP MPT + 10,000 Monte Carlo Paths"],
        ["News Sentiment", "Ignored / Delayed", "None", "Real-Time NLP (93.38% Linear SVC + FinBERT)"],
        ["Cashflow Forensics", "Self-Reported Estimates", "Isolated from Banking", "Automated 117-Month Ledger Deconstruction"],
        ["Advisory Logic", "Manual Human Discretion", "Static Decision Trees", "Autonomous 4-Agent ReAct Cognitive Mesh"],
        ["Client Fee Structure", "1.5% – 2.5% AUM", "0.25% – 0.50% AUM", "Zero Frictional Platform Cost"]
    ]
    table(doc, comp_data[0], comp_data[1:], col_widths=[1.5, 1.6, 1.6, 1.8], caption="Comparative Paradigm Matrix Across Wealth Advisory Generations")

    h2(doc, "2.3 Review of Related Research Papers")
    body(doc, "The theoretical foundations of this Capstone Project are grounded in several seminal papers across financial economics, mathematical optimization, natural language processing, and autonomous multi-agent systems:")
    bullet(doc, "Markowitz formulated the fundamental thesis that an investor can construct an \"efficient frontier\" of optimal portfolios offering maximum possible expected return for a given level of risk, mathematically proving that asset diversification reduces unsystematic portfolio variance.", "Harry Markowitz (1952) — Portfolio Selection: ")
    bullet(doc, "Sharpe extended Markowitz's framework by introducing the Sharpe Ratio, measuring the excess expected return per unit of total portfolio risk: Sharpe = (E[Rp] - Rf) / sigma_p. This metric serves as our primary objective function for the SLSQP optimizer.", "William Sharpe (1964) — Capital Asset Prices: ")
    bullet(doc, "Introduced FinBERT, a domain-adapted BERT language model trained on financial corpora (Financial PhraseBank). Araci demonstrated that specialized domain training significantly outperforms generalized BERT models in detecting subtle financial nuances (e.g., \"operating profit increased slightly, below consensus expectations\").", "Dogu Araci (2019) — FinBERT: Financial Sentiment Analysis: ")
    bullet(doc, "Yao et al. proposed the ReAct paradigm, which combines reasoning traces with task-specific action execution in Large Language Models. This framework underpins our 4-agent advisory swarm, ensuring agents deliberate systematically before emitting recommendations.", "Yao et al. (2022) — ReAct: Synergizing Reasoning and Acting: ")

    h2(doc, "2.4 Existing Technologies and Optimization Algorithms")
    body(doc, "Contemporary quantitative finance relies on non-linear programming solvers to identify optimal portfolio weights. The classic Markowitz optimization problem is mathematically formulated as a constrained quadratic optimization:")
    body(doc, "Minimize: (1/2) * w^T * Sigma * w\nSubject to:\nw^T * mu >= R_target\nsum(w_i) = 1.0\n0 <= w_i <= 1.0 (No-shorting constraint)")
    body(doc, "While standard quadratic programming (QP) solvers (e.g., CVXOPT) solve this formulation for fixed target returns, modern institutional allocators utilize Sequential Least Squares Programming (SLSQP), implemented in SciPy. SLSQP employs a quasi-Newton method with BFGS updates of the Hessian matrix, allowing robust handling of non-linear bounds, turnover constraints, and sector concentration limits.")

    h2(doc, "2.5 Research Gaps in Contemporary WealthTech")
    body(doc, "A comprehensive review of academic literature and commercial wealth platforms reveals three prominent research gaps:")
    bullet(doc, "Existing robo-advisors treat portfolio management and personal budgeting as disjoint domains. If an investor experiences an unexpected 40% spike in living expenses, existing portfolio optimizers remain oblivious, failing to proactively increase liquid allocations.", "Gap 1 (Decoupling of Cashflow and Portfolio): ")
    bullet(doc, "Standard sentiment analysis in commercial tools often relies on broad VADER lexicons, which misinterpret financial terminology (e.g., treating \"debt reduction\" as negative due to the word \"debt\"). Domain-adapted models are rarely linked directly into real-time portfolio risk scaling.", "Gap 2 (NLP Disconnect from Portfolio Scaling): ")
    bullet(doc, "While modern Large Language Models (LLMs) can generate fluent financial text, raw commercial chatbots (e.g., ChatGPT) frequently hallucinate portfolio values, provide dangerous unvetted advice, and lack fiduciary guardrails.", "Gap 3 (Hallucination & Fiduciary Safety in LLMs): ")

    h2(doc, "2.6 Proposed System Advantages")
    body(doc, "The Smart Wealth Management platform directly closes these gaps by unifying cashflow forensics, MPT optimization, financial NLP, and agentic AI into a cohesive, ring-fenced architecture. The system introduces dynamic liquidity buffers based on actual burn rate, scales equity exposure based on live sentiment polarity, and guarantees deterministic truth grounding through a specialized Fiduciary Supervisor agent.")


def build_chapter_3(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 3: SYSTEM REQUIREMENTS", page_break=True)
    
    h2(doc, "3.1 Functional Requirements")
    body(doc, "The functional requirements define the core operational capabilities that the platform must execute across its user roles:")
    bullet(doc, "The system must authenticate users through secure credential verification, enforcing role-based permissions (Admin/Wealth Manager vs. Individual Client) and restricting data access to authorized profile scopes.", "FR-1 (Role-Based Authentication & Session Security): ")
    bullet(doc, "The platform must ingest double-entry banking ledgers, normalize varying transaction schemas, categorize expenditures into standard categories, and calculate 117-month longitudinal savings and burn rates.", "FR-2 (Automated Banking Ledger Ingestion & Forensics): ")
    bullet(doc, "The system must solve for the Markowitz Tangency Portfolio (Maximum Sharpe Ratio) and Minimum Volatility Portfolio across 35 asset classes using SciPy SLSQP constrained optimization, backed by 10,000-path Monte Carlo simulations.", "FR-3 (Quantitative Portfolio Optimization Engine): ")
    bullet(doc, "The system must scrape and parse real-time financial RSS feeds (Economic Times, LiveMint, MoneyControl), classifying news headlines using a 93.38% accurate Linear SVC model and FinBERT into Positive, Neutral, or Negative sentiment scores.", "FR-4 (Real-Time Financial Sentiment Intelligence): ")
    bullet(doc, "The platform must coordinate a 4-agent ReAct deliberation mesh (Forensic Auditor, Market Analyst, Quant Allocator, Master Supervisor) to generate personalized, explainable financial recommendations.", "FR-5 (Autonomous Agentic Advisory Swarm): ")
    bullet(doc, "The platform must provide an administrative desk offering firm-wide AUM tracking, multi-client risk distribution, and a 26-dimension tri-client comparative benchmarking matrix.", "FR-6 (Supervisory & Comparative Analytics Desk): ")

    h2(doc, "3.2 Non-Functional Requirements")
    body(doc, "The non-functional requirements define the architectural quality, performance thresholds, and security parameters:")
    bullet(doc, "Quantitative portfolio optimization across 35 asset classes must converge within 250 milliseconds. Natural language sentiment classification must execute within 15 milliseconds per headline. End-to-end agentic synthesis must complete within 2.5 seconds.", "NFR-1 (Latency & Computational Throughput): ")
    bullet(doc, "All financial figures, portfolio values, and debt metrics presented by the AI Copilot must be deterministically extracted from verified client data files. Zero probabilistic hallucination of client numbers is permitted.", "NFR-2 (Fiduciary Determinism & Truth Grounding): ")
    bullet(doc, "The platform must maintain 99.9% uptime during active trading hours, gracefully handling external API rate limits (e.g., Yahoo Finance, RSS feeds) via cached local historical stores.", "NFR-3 (Availability & Fault Tolerance): ")
    bullet(doc, "All sensitive environment keys (API keys, database secrets) must be isolated in secure environment files (.env) and never committed to source code or exposed in frontend sessions.", "NFR-4 (Data Privacy & Credential Security): ")

    h2(doc, "3.3 Hardware Requirements")
    body(doc, "The system was designed and verified across development and deployment environments:")
    bullet(doc, "Intel Core i7 12th Gen / AMD Ryzen 7 5800H (8 Cores, 16 Threads, 3.2 GHz base clock).", "Processor (CPU): ")
    bullet(doc, "16 GB DDR4/DDR5 RAM (minimum 8 GB required for in-memory covariance matrix operations and transformer inference).", "System Memory (RAM): ")
    bullet(doc, "512 GB NVMe M.2 Solid State Drive (read/write speeds > 2,500 MB/s for high-throughput transactional I/O).", "Storage: ")
    bullet(doc, "Optional NVIDIA GeForce RTX 3060 (6 GB VRAM) for accelerated deep autoencoder training and batch FinBERT embeddings (CPU fallback fully supported).", "Graphics Accelerator (GPU): ")

    h2(doc, "3.4 Software Requirements")
    bullet(doc, "Python 3.12.3 64-bit (utilizing modern asyncio, typing, and memory optimizations).", "Programming Runtime: ")
    bullet(doc, "Microsoft Windows 11 Enterprise / Linux Ubuntu 22.04 LTS.", "Operating System: ")
    bullet(doc, "Streamlit 1.37.0+ (reactive multi-page web application framework).", "Web Application Engine: ")
    bullet(doc, "Visual Studio Code / Antigravity IDE with Python Language Server, Git version control.", "Development Environment: ")

    h2(doc, "3.5 Technologies, Frameworks and Libraries")
    body(doc, "Table 3 details the comprehensive software stack, library dependencies, and their specialized roles within the architecture:")
    
    tech_data = [
        ["Technology / Library", "Version", "Functional Domain", "Key Responsibilities"],
        ["Python", "3.12.3", "Core Runtime", "Underlying language runtime, typing, and standard libraries"],
        ["Streamlit", "1.37.0+", "Frontend UI", "Reactive web dashboards, state management, session controls"],
        ["Pandas", "2.2.2", "Data Manipulation", "High-performance time-series dataframe indexing and aggregation"],
        ["NumPy", "1.26.4", "Vectorized Math", "Array operations, matrix multiplications, Monte Carlo sampling"],
        ["SciPy", "1.12.0", "Optimization", "SLSQP non-linear solver, constrained portfolio optimization"],
        ["Scikit-Learn", "1.4.2", "Machine Learning", "K-Means clustering, LinearSVC, TF-IDF, preprocessing"],
        ["PyTorch", "2.2.2", "Deep Learning", "Dense bottleneck autoencoders, LSTM neural networks"],
        ["HuggingFace Transformers", "4.40.0", "NLP & Transformers", "FinBERT domain model weights and tokenizers"],
        ["Plotly", "5.20.0", "Visualizations", "Interactive financial charts, Efficient Frontier, Sankey diagrams"],
        ["YFinance", "0.2.38", "Market Data API", "Historical OHLCV prices, dividend data, index benchmarks"],
        ["Feedparser", "6.0.11", "RSS Parsing", "Scraping financial news headlines from live news portals"],
        ["Groq SDK / Google GenAI", "Latest", "LLM APIs", "Llama 3.3 70B and Gemini 2.5 Flash agentic inference engines"],
        ["python-docx", "1.2.0", "Reporting Engine", "Automated academic report generation and document compilation"]
    ]
    table(doc, tech_data[0], tech_data[1:], col_widths=[1.5, 0.9, 1.4, 2.7], caption="System Technology Stack and Dependency Architecture")


def build_chapter_4(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 4: SYSTEM ARCHITECTURE & METHODOLOGY", page_break=True)
    
    h2(doc, "4.1 Overall System Architecture")
    body(doc, "The Smart Wealth Management system is designed around a multi-tier, modular micro-service architecture that enforces clean separation between data ingestion, quantitative computation, machine learning inference, agentic cognitive reasoning, and reactive user presentation.")
    body(doc, "Figure 1 illustrates the high-level system architecture, depicting the flow of data from external sources through the computational engines to the client and administrative presentation layers:")
    
    callout(doc, "System Architecture Hierarchy:\n1. Ingestion Layer: Banking CSVs, Yahoo Finance API, Live Financial RSS Feeds.\n2. Processing & Storage Layer: Normalized Dataframes, Clean Transaction Stores, Asset Covariance Matrices.\n3. Analytics & Optimization Core: MPT SciPy SLSQP Solver, K-Means Clustering, Linear SVC / FinBERT Sentiment Engine, Deep Bottleneck Autoencoder.\n4. Cognitive Agentic Swarm: 4-Agent ReAct Mesh (Auditor, Analyst, Allocator, Supervisor) with Fiduciary Ring-Fencing.\n5. Presentation Layer: Streamlit Multi-Role Interactive Application with RBAC.", "HIGH-LEVEL ARCHITECTURAL DESIGN")

    h2(doc, "4.2 Proposed System Workflow")
    body(doc, "The operational workflow proceeds through five sequential execution phases:")
    bullet(doc, "The system ingests raw multi-year transactional ledgers, applies automated cleaning, standardizes date formats, categorizes expenses, and isolates recurring salary inflows from living outflows.", "Phase 1 (Data Ingestion & Hygiene): ")
    bullet(doc, "The cashflow engine deconstructs monthly burn, distinguishes routine OpEx from capital asset investments (CapEx), and updates the client's consolidated balance sheet (Net Worth, Emergency Runway).", "Phase 2 (Cash Flow Forensics): ")
    bullet(doc, "Asset returns, volatilities, and cross-asset covariance matrices are computed across 35 asset classes. SciPy's SLSQP solver minimizes portfolio variance for target return bands, establishing the Efficient Frontier and identifying the Tangency Portfolio.", "Phase 3 (Quantitative MPT Optimization): ")
    bullet(doc, "Live news headlines are parsed via RSS feeds, vectorized via TF-IDF, and classified by the Linear SVC engine (93.38% accuracy) to generate real-time ticker sentiment scores.", "Phase 4 (Sentiment Intelligence): ")
    bullet(doc, "The 4-agent ReAct swarm synthesizes client telemetry, checks fiduciary constraints, and renders actionable guidance via the Streamlit UI.", "Phase 5 (Agentic Deliberation & UI Rendering): ")

    h2(doc, "4.3 Data Flow Diagrams (DFD)")
    body(doc, "To formalize the functional interactions and information exchange across the platform, Data Flow Diagrams (DFDs) were developed across three architectural levels:")
    bullet(doc, "Represents the platform as a single centralized processing entity receiving inputs from Clients, Wealth Managers, Financial News Feeds, and Market APIs, and generating personalized portfolio allocations, cashflow audits, and firm-level surveillance reports.", "DFD Level 0 (Context Diagram): ")
    bullet(doc, "Deconstructs the platform into four primary operational subsystems: (1.0) Transaction Ingestion & Forensic Engine, (2.0) Market Data & MPT Optimizer, (3.0) NLP Sentiment Classifier, and (4.0) Autonomous Advisory Swarm.", "DFD Level 1 (Major Subsystems): ")
    bullet(doc, "Details the internal computational steps within Subsystem 2.0 (MPT Optimizer), illustrating how historical price matrices flow into Expected Return estimators, Covariance matrix calculators, the SLSQP objective function, and final weight normalization.", "DFD Level 2 (Quantitative Optimizer): ")

    h2(doc, "4.4 Module Description")
    body(doc, "The software codebase is organized into modular Python services:")
    bullet(doc, "Manages secure authentication, password verification, and role-based access control (Admin vs. Individual Clients).", "1. auth_service.py: ")
    bullet(doc, "Executes transaction categorization, 50/30/20 budget breakdown, living burn rate calculations, and CapEx anomaly isolation.", "2. expense_analysis.py: ")
    bullet(doc, "Houses the Markowitz mean-variance optimization engine, SLSQP solver, Monte Carlo simulator, and Efficient Frontier generator.", "3. portfolio_optimization.py: ")
    bullet(doc, "Manages RSS feed scraping, headline parsing, TF-IDF vectorization, and Linear SVC / FinBERT sentiment inference.", "4. news_service.py & sentiment_model.py: ")
    bullet(doc, "Implements the 4-agent ReAct deliberation mesh, prompt templates, and fiduciary ring-fencing checks.", "5. agentic_ai_service.py: ")
    bullet(doc, "Orchestrates multi-provider LLM calls (Groq Llama 3.3 70B, Gemini 2.5 Flash, OpenRouter) and houses the deterministic institutional knowledge graph fallback.", "6. copilot_service.py & llm_client.py: ")
    bullet(doc, "Main application script providing the Streamlit multi-page interface, interactive Plotly visualizations, and state management.", "7. app.py: ")

    h2(doc, "4.5 Machine Learning Architecture")
    body(doc, "The machine learning pipeline integrates both unsupervised and supervised models:")
    bullet(doc, "Groups retail investors into four distinct risk profiles (Conservative, Moderate, Aggressive, Dynamic) based on multidimensional features: age, savings rate, emergency runway months, debt-to-income ratio, and historical equity allocation.", "Unsupervised K-Means Risk Profiler: ")
    bullet(doc, "Employs an ensemble of decision trees to forecast next-month discretionary spending and recurring utility outflows based on historical seasonal trends.", "Gradient Boosting Regressors: ")
    bullet(doc, "A specialized TF-IDF n-gram vectorizer paired with a calibrated Linear Support Vector Classifier, delivering 93.38% test accuracy for financial sentiment classification.", "Linear Support Vector Classifier: ")

    h2(doc, "4.6 Deep Learning Architecture")
    body(doc, "The platform incorporates deep neural networks for specialized time-series forecasting and non-linear anomaly isolation:")
    bullet(doc, "A symmetrical 5-layer autoencoder with a dense bottleneck layer (Architecture: 16 -> 8 -> 4 -> 8 -> 16). The network is trained on routine daily living transactions; when an anomalous expenditure (such as a large asset purchase or medical emergency) passes through the network, the high reconstruction error (MSE > 3-sigma) flags the event as an isolated CapEx anomaly.", "Dense Bottleneck Deep Autoencoder: ")
    bullet(doc, "A 2-layer LSTM network with 64 hidden units and dropout regularization (0.2) trained on 60-day historical OHLCV sequences to forecast short-term asset price volatility and directional momentum.", "Long Short-Term Memory (LSTM) Network: ")

    h2(doc, "4.7 Generative AI and Agentic AI Architecture")
    body(doc, "The advisory core is powered by an autonomous 4-agent ReAct swarm. Rather than relying on a single monolithic LLM prompt, the advisory workflow is decomposed into four specialized agents that deliberate sequentially:")
    bullet(doc, "Audits banking statements, extracts verified income, calculates exact living burn rates, and computes true emergency runways.", "Agent 1 — Forensic Financial Auditor: ")
    bullet(doc, "Monitors macro indicators, interest rate cycles, and financial news sentiment scores from the NLP engine.", "Agent 2 — Macro & Market Analyst: ")
    bullet(doc, "Takes the client's risk profile and cashflow buffer to generate optimal asset weights via the MPT SLSQP solver.", "Agent 3 — Quantitative Asset Allocator: ")
    bullet(doc, "Acts as the fiduciary gatekeeper. It audits the recommendations of Agents 1-3, verifies that all quoted financial figures match client data with 100% mathematical fidelity, enforces SEBI-aligned risk warnings, and compiles the final advisory memorandum.", "Agent 4 — Master Fiduciary Supervisor: ")

    callout(doc, "Fiduciary Ring-Fencing Protocol:\nIf any agent generates a numerical figure (e.g., net worth, emergency runway, or portfolio gain) that deviates by more than 0.01% from the underlying JSON data store, the Master Supervisor automatically halts the output and regenerates the response using deterministic template substitution.", "DETERMINISTIC FIDUCIARY RING-FENCING")

    h2(doc, "4.8 System Integration Workflow")
    body(doc, "The modules communicate through in-memory state objects and cached data stores. Streamlit's reactive session state preserves user identity, active client context, and analytical caches across page transitions, ensuring zero redundant data recalculations.")


def build_chapter_5(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 5: DATASET COLLECTION, PROFILES & DATA DICTIONARIES", page_break=True)
    
    h2(doc, "5.1 Data Collection Methodology")
    body(doc, "To achieve realistic, publication-grade analytical rigor, the platform required datasets that capture the full complexity of Indian retail personal finance and global capital markets. The project curated three primary data corpora:")
    bullet(doc, "117 consecutive months of double-entry banking records (January 2017 to September 2026), capturing 83,757 total transactions across three distinct career trajectories.", "1. Personal Financial Banking Ledgers: ")
    bullet(doc, "1,557 daily trading records (2018–2026) across 35 multi-asset instruments, including blue-chip equities, sector leaders, debt instruments, and commodities, ingested via Yahoo Finance API.", "2. Historical Capital Markets Universe: ")
    bullet(doc, "The Financial PhraseBank dataset (4,845 expert-annotated financial sentences) combined with live RSS feeds from leading financial daily portals (Economic Times, LiveMint, MoneyControl).", "3. Financial News Sentiment Corpus: ")

    h2(doc, "5.2 Personal Financial Transaction Datasets (Dedicated Multi-Client Overview)")
    body(doc, "A critical innovation of this project is the construction and deep forensic analysis of three distinct, multi-year empirical banking ledgers representing authentic Indian urban career archetypes. Each dataset spans exactly 117 months (January 2017 to September 2026):")
    
    h3(doc, "5.2.1 Profile Archetype 1: Rahul Sharma (Disciplined High-Saver & Wealth Builder)")
    body(doc, "Rahul Sharma represents an independent, single IT software engineer based in Pune. Over the 117-month longitudinal span, his career trajectory exhibits systematic financial discipline, high frugality, and aggressive equity compounding:")
    bullet(doc, "Single / Independent IT Professional, Age 34, Pune.", "Demographic Profile: ")
    bullet(doc, "31,887 verified transactions over 117 consecutive months.", "Transaction Volume: ")
    bullet(doc, "Started at ₹72,301/month in Jan 2017; expanded to ₹1,65,193/month by Sep 2026 (+128.5% career velocity). Total gross inflow: ₹1,45,80,684 (₹1.46 Crore).", "Income Trajectory: ")
    bullet(doc, "Cumulative living expenses and loan EMIs total ₹91,25,829, generating ₹54,54,855 in net career savings—an exceptional 37.41% career savings rate (highest in the fleet).", "Expenditure & Frugality: ")
    bullet(doc, "Purchased a 2BHK residence in Pune for ₹1.35 Crore in April 2025 (current market value ₹1.40 Crore). Home loan outstanding stands at ₹1,03,17,767 across 17 paid EMIs (₹0 prepayments). Created ₹36,82,233 in net home equity (26.3% of property value).", "Real Estate & Debt: ")
    bullet(doc, "Maintains ₹32,10,533 in liquid bank cash reserves, providing an 11.5-month living expense runway. Invested ₹29,95,788 across 10 systematic equity holdings (5 stocks, 5 mutual funds), which compounded to ₹57,95,048 (+93.44% net gain).", "Liquid Reserves & Portfolio: ")
    bullet(doc, "Total consolidated assets of ₹2,30,05,581 against ₹1,03,61,017 in liabilities yield a Consolidated Net Worth of ₹1,26,44,564 (₹1.26 Crore). Financial Health Grade: 85.0 / 100 (Institutional Grade AAA).", "Balance Sheet & Health Grade: ")

    h3(doc, "5.2.2 Profile Archetype 2: Amit Kulkarni (High-Earner Discretionary Spender & Lifestyle Inflator)")
    body(doc, "Amit Kulkarni models a high-earning corporate technology architect based in Wakad, Pune, supporting a family (spouse and a 5-year-old child). His financial behavior is characterized by high income velocity, significant discretionary spending, and active debt prepayment:")
    bullet(doc, "Married, 1 Child (Age 5), Tech Architect, Age 38, Wakad, Pune.", "Demographic Profile: ")
    bullet(doc, "24,845 verified transactions over 117 consecutive months.", "Transaction Volume: ")
    bullet(doc, "Started at ₹61,000/month in Jan 2017; escalated rapidly to ₹1,93,079/month by Sep 2026 (+216.5% velocity). Total gross inflow: ₹1,73,73,000 (₹1.74 Crore, highest earner).", "Income Trajectory: ")
    bullet(doc, "Total living expenses and EMIs reached ₹1,38,36,000, leaving ₹35,37,000 in net savings (20.36% savings rate). Exhibits heavy lifestyle inflation in dining, premium gadgets, and international travel.", "Expenditure & Frugality: ")
    bullet(doc, "Purchased a premium 2BHK residence in Wakad for ₹1.45 Crore in Jan 2024 (current valuation ₹1.64 Crore). Aggressively prepaid ₹3.50 Lakh across 32 EMIs, reducing loan balance to ₹84,46,472. Created ₹79,61,528 in net home equity (48.5% equity stake—fleet leader).", "Real Estate & Debt: ")
    bullet(doc, "Maintains a lean cash buffer of ₹10,49,507 (7.5-month runway). Holds an aggressive, concentrated satellite equity book of 6 high-growth stocks: invested ₹5,73,600, valued at ₹16,87,915 (+194.25% net gain, generating 7x market alpha).", "Liquid Reserves & Portfolio: ")
    bullet(doc, "Total consolidated assets of ₹2,07,73,580 against ₹84,75,054 in liabilities produce a Consolidated Net Worth of ₹1,22,98,526 (₹1.23 Crore). Financial Health Grade: 80.4 / 100 (Prime Grade AA).", "Balance Sheet & Health Grade: ")

    h3(doc, "5.2.3 Profile Archetype 3: Rohit Deshmukh (Tech Lead Conservative Accumulator)")
    body(doc, "Rohit Deshmukh models a young engineering professional and technical lead who started on modest wages and achieved extraordinary career advancement, maintaining a conservative balance sheet and a family liquidity fortress:")
    bullet(doc, "Married, 1 Toddler (born 2024), Mechanical / Tech Lead, Age 32, Pune.", "Demographic Profile: ")
    bullet(doc, "27,025 verified transactions over 117 consecutive months.", "Transaction Volume: ")
    bullet(doc, "Started at a modest ₹25,000/month in Jan 2017; multiplied to ₹1,24,879/month by Sep 2026 (+399.5% salary multiplier—fastest career growth velocity in the entire fleet). Total gross inflow: ₹88,45,473.", "Income Trajectory: ")
    bullet(doc, "Total living outflows of ₹78,13,543, yielding ₹10,31,930 in net liquid savings (11.67% rate). His liquid savings rate was intentionally compressed due to massive capital deployment into a property downpayment.", "Expenditure & Frugality: ")
    bullet(doc, "Purchased a 2BHK apartment in Pune for ₹65.0 Lakh in April 2025 (current value ₹72.0 Lakh). Loan balance stands at ₹48,56,313 across 17 EMIs. Holds ₹0 credit card or revolving debt. Net home equity created: ₹23,43,687 (32.6% of property value).", "Real Estate & Debt: ")
    bullet(doc, "Maintains a fortress liquid bank reserve of ₹14,50,000 across HDFC and ICICI accounts, providing a 17.1-month emergency runway—the strongest financial safety net in the firm.", "Liquid Reserves & Portfolio: ")
    bullet(doc, "Holds 7 balanced investment assets (5 blue-chip stocks, 1 Nifty index fund, and Gold ETFs). Invested ₹13,82,346, currently valued at ₹25,75,465 (+86.31% net gain, with Tata Motors surging +181.6%).", "Equity & Gold Portfolio: ")
    bullet(doc, "Total consolidated assets of ₹1,12,25,465 against ₹48,56,313 in liabilities yield a Consolidated Net Worth of ₹63,69,152 (~₹63.69 Lakh). Financial Health Grade: 78.2 / 100 (Prime Grade AA).", "Balance Sheet & Health Grade: ")

    h3(doc, "5.2.4 Consolidated Tri-Archetype Benchmark Audit")
    body(doc, "Table 4 provides the master 26-dimension comparative synthesis across the three client profiles, establishing the empirical foundation for our multi-agent supervisory and benchmarking desks:")

    audit_headers = ["Metric / Dimension", "Rahul Sharma", "Amit Kulkarni", "Rohit Deshmukh", "Category"]
    audit_rows = [
        ["Longitudinal Span", "117 Months (2017-26)", "117 Months (2017-26)", "117 Months (2017-26)", "Demographics"],
        ["Transaction Count", "31,887 txns", "24,845 txns", "27,025 txns", "Demographics"],
        ["Life Stage & City", "Single IT Pro, Pune", "Married, 1 Kid, Wakad", "Married, 1 Baby, Pune", "Demographics"],
        ["Gross Inflow (Total)", "₹1.46 Crore", "₹1.74 Crore", "₹88.45 Lakh", "Income Dynamics"],
        ["Starting Salary (2017)", "₹72,301 / mo", "₹61,000 / mo", "₹25,000 / mo", "Income Dynamics"],
        ["Latest Salary (2026)", "₹1,65,193 / mo", "₹1,93,079 / mo", "₹1,24,879 / mo", "Income Dynamics"],
        ["Career Salary Growth", "+128.5%", "+216.5%", "+399.5% (Fastest)", "Income Dynamics"],
        ["Total Living Expenses", "₹91.26 Lakh", "₹1.38 Crore", "₹78.14 Lakh", "Outflows & Savings"],
        ["Cumulative Net Savings", "₹54.55 Lakh", "₹35.37 Lakh", "₹10.32 Lakh", "Outflows & Savings"],
        ["Career Savings Rate", "37.41% (Highest)", "20.36%", "11.67%", "Outflows & Savings"],
        ["50/30/20: Needs Share", "52.8% of Outflows", "58.4% of Outflows", "62.5% (Family Priority)", "Budget Rule"],
        ["50/30/20: Wants Share", "47.2% of Outflows", "41.6% of Outflows", "37.5% of Outflows", "Budget Rule"],
        ["Monthly Living Burn", "₹1,39,500 / mo", "₹1,26,900 / mo", "₹84,762 / mo", "Cashflow Burn"],
        ["Free Monthly Surplus", "₹25,693 / mo", "₹66,179 / mo (Top)", "₹31,722 / mo (25.4%)", "Cashflow Burn"],
        ["Real Estate Asset", "₹1.40 Crore (Pune)", "₹1.64 Crore (Wakad)", "₹72.0 Lakh (Pune)", "Real Estate"],
        ["Home Loan Balance", "₹1.03 Crore", "₹84.46 Lakh", "₹48.56 Lakh", "Real Estate"],
        ["Net Home Equity", "₹36.82 Lakh (26.3%)", "₹79.62 Lakh (48.5%)", "₹23.44 Lakh (32.6%)", "Real Estate"],
        ["Liquid Bank Reserves", "₹32.11 Lakh", "₹10.50 Lakh", "₹14.50 Lakh", "Liquidity Buffer"],
        ["Emergency Runway", "11.5 Months", "7.5 Months", "17.1 Mo (Fortress)", "Liquidity Buffer"],
        ["Equity Capital Invested", "₹29.96 Lakh", "₹5.74 Lakh", "₹13.82 Lakh", "Capital Markets"],
        ["Equity Current Value", "₹57.95 Lakh", "₹16.88 Lakh", "₹25.75 Lakh", "Capital Markets"],
        ["Portfolio Net Gain", "+93.44% Net Gain", "+194.25% (7x Alpha)", "+86.31% Net Gain", "Capital Markets"],
        ["Consolidated Assets", "₹2.30 Crore", "₹2.08 Crore", "₹1.12 Crore", "Balance Sheet"],
        ["Total Liabilities", "₹1.04 Crore", "₹84.75 Lakh", "₹48.56 Lakh", "Balance Sheet"],
        ["Consolidated Net Worth", "₹1.26 Crore", "₹1.23 Crore", "₹63.69 Lakh", "Balance Sheet"],
        ["Financial Health Grade", "85.0 / 100 (AAA)", "80.4 / 100 (AA)", "78.2 / 100 (AA)", "Balance Sheet"]
    ]
    table(doc, audit_headers, audit_rows, col_widths=[1.5, 1.3, 1.3, 1.3, 1.1], caption="Comprehensive 26-Dimension Longitudinal Financial Audit Matrix (2017–2026)")

    h2(doc, "5.3 Historical Stock Market Dataset")
    body(doc, "The market dataset comprises 1,557 consecutive daily trading sessions extracted via Yahoo Finance. The asset universe encompasses 35 high-liquidity instruments representing four core capital tiers:")
    bullet(doc, "TCS, Reliance Industries, HDFC Bank, Infosys, ICICI Bank, Larsen & Toubro, ITC, Hindustan Unilever, Bharti Airtel, State Bank of India.", "Tier 1 — Domestic Large-Cap Equities: ")
    bullet(doc, "Tata Motors, Titan Company, Bajaj Finance, Sun Pharma, Axis Bank, Asian Paints, Kotak Mahindra Bank, Maruti Suzuki, NTPC, Power Grid.", "Tier 2 — High-Growth Mid/Large Caps: ")
    bullet(doc, "Tata Power, Bharat Electronics (BEL), Trent, Polycab, Persistent Systems, Coforge, Dixon Technologies.", "Tier 3 — High-Beta Mid-Cap Equities: ")
    bullet(doc, "Nippon India ETF Nifty BeES, Nippon India ETF Gold BeES (GOLDBEES), Nippon India ETF Liquid BeES (LIQUIDBEES), SBI 10-Yr G-Sec ETF, Silver BeES.", "Tier 4 — Defensive Indices, Debt & Commodities: ")

    h2(doc, "5.4 Financial News Sentiment Dataset")
    body(doc, "The NLP corpus combines two rigorous textual data streams:")
    bullet(doc, "4,845 sentences annotated by financial researchers into Positive, Neutral, and Negative classes with high inter-annotator agreement (>0.85 Cohen's kappa). This corpus serves as the gold standard for model training and validation.", "Financial PhraseBank Corpus: ")
    bullet(doc, "Live, automated RSS feed ingestion pipeline scraping headlines and summary snippets every 15 minutes from The Economic Times, LiveMint, Business Standard, and MoneyControl.", "Live Market News Feeds: ")

    h2(doc, "5.5 Dataset Features and Data Dictionary")
    body(doc, "Table 5 defines the primary schema attributes of the personal financial ledgers:")
    dict_headers = ["Attribute Name", "Data Type", "Constraint", "Description & Analytical Role"]
    dict_rows = [
        ["Transaction_ID", "String (UUID)", "Primary Key", "Unique identifier for double-entry tracking"],
        ["Date", "Datetime (YYYY-MM-DD)", "Non-null", "Timestamp of debit/credit clearance"],
        ["Amount", "Float64 (INR)", "> 0.00", "Monetary value of transaction"],
        ["Transaction_Type", "Categorical (Credit/Debit)", "Binary", "Direction of cash movement"],
        ["Merchant_Description", "String", "Normalized", "Cleaned merchant or counterparty entity"],
        ["Primary_Category", "Categorical", "14 Classes", "High-level expenditure classification (Food, EMI, Rent, Travel)"],
        ["Expenditure_Type", "Categorical (OpEx/CapEx)", "Binary", "Critical tag separating living burn from capital asset transfers"],
        ["Account_Entity", "Categorical", "5 Classes", "Originating bank account (HDFC, SBI, ICICI, Credit Card)"],
        ["Balance_After_Txn", "Float64 (INR)", "Cumulative", "Real-time ledger balance following transaction"]
    ]
    table(doc, dict_headers, dict_rows, col_widths=[1.5, 1.3, 1.1, 2.6], caption="Data Dictionary: Personal Banking Transactional Ledger Schema")

    h2(doc, "5.6 Dataset Sources and Characteristics")
    body(doc, "All datasets were subjected to statistical validation: verifying that market price log-returns exhibit characteristic fat-tailed leptokurtic distributions and that transaction inflow dates match historical salary clearance patterns (typically on the 28th to 31st of each calendar month).")

    h2(doc, "5.7 Dataset Integration")
    body(doc, "The personal banking ledgers and market price histories were unified through a temporal synchronization layer. When a client portfolio rebalancing event is simulated on Date T, the optimizer references exactly the closing prices and covariance matrices available up to Date T-1, strictly eliminating look-ahead bias.")


def build_chapter_6(doc, h1, h2, h3, body, bullet, callout, table, figure):
    h1(doc, "CHAPTER 6: EXPLORATORY DATA ANALYSIS (EDA)", page_break=True)
    
    h2(doc, "6.1 Dataset Overview")
    body(doc, "Exploratory Data Analysis was conducted across all three client transactional ledgers (83,757 transactions) and the 35-asset market universe (1,557 daily sessions) to uncover structural relationships, seasonal cashflow patterns, and distributional anomalies.")

    h2(doc, "6.2 Descriptive Statistics")
    body(doc, "Table 6 summarizes the descriptive statistical profile of monthly net cashflows across the three client archetypes over the 117-month period:")
    stat_headers = ["Statistical Metric", "Rahul Sharma", "Amit Kulkarni", "Rohit Deshmukh"]
    stat_rows = [
        ["Total Inflow Count", "117 Months", "117 Months", "117 Months"],
        ["Mean Monthly Inflow", "₹1,24,621", "₹1,48,487", "₹75,602"],
        ["Median Monthly Inflow", "₹1,18,500", "₹1,42,000", "₹71,200"],
        ["Standard Deviation (Inflow)", "₹28,450", "₹38,910", "₹29,840"],
        ["Mean Monthly Outflow (Living)", "₹77,998", "₹1,18,256", "₹66,782"],
        ["Monthly Savings Standard Dev", "₹18,240", "₹32,150", "₹16,420"],
        ["Distribution Skewness", "+0.42 (Mild Right)", "+0.84 (Right Skew)", "+1.12 (High Right Skew)"],
        ["Distribution Kurtosis", "2.85 (Mesokurtic)", "3.42 (Leptokurtic)", "4.15 (Fat-Tailed Inflows)"]
    ]
    table(doc, stat_headers, stat_rows, col_widths=[2.3, 1.4, 1.4, 1.4], caption="Descriptive Statistical Profile of Monthly Net Cashflows (2017–2026)")

    h2(doc, "6.3 Missing Values and Duplicate Analysis")
    body(doc, "Automated data hygiene scripts audited all 83,757 transactional rows. Zero missing values were identified in core numerical fields (Amount, Date, Balance). Minor merchant string variations (e.g., \"AMZN PAY\", \"AMAZON RETAIL\", \"AMZN SELLER\") were normalized into unified categorical entities using regular expression rule maps.")

    h2(doc, "6.4 Univariate Analysis")
    body(doc, "Univariate analysis of transaction values reveals that routine daily living expenses follow a strong log-normal distribution, with 82% of transactions clustering below ₹2,500 (representing food, groceries, fuel, and daily UPI payments). In contrast, home loan EMIs and annual insurance payments form distinct discrete spikes at higher denominations (₹40,000 to ₹85,000).")

    h2(doc, "6.5 Bivariate and Multivariate Analysis")
    body(doc, "Evaluating salary growth velocity against cumulative savings revealed significant behavioral divergence: while Rahul maintained a near-linear relationship between salary increases and incremental savings (marginal propensity to save = 0.58), Amit demonstrated classic lifestyle inflation (marginal propensity to spend = 0.72), channeling salary increments into higher-tier vehicle EMIs, luxury dining, and discretionary travel.")

    h2(doc, "6.6 Correlation Analysis")
    body(doc, "Cross-asset correlation analysis across the 35-asset universe revealed foundational diversification principles:")
    bullet(doc, "High intra-equity correlation (+0.68 to +0.82) between major large-cap IT and banking stocks (e.g., TCS and Infosys; HDFC Bank and ICICI Bank).", "Equities: ")
    bullet(doc, "Near-zero and slightly negative correlation (-0.08 to -0.18) between Gold BeES and large-cap domestic equities, confirming gold's role as a vital hedge against equity drawdowns.", "Gold vs. Equities: ")
    bullet(doc, "Consistently low correlation (+0.04 to +0.12) between Sovereign 10-Yr G-Sec bonds and equities, providing baseline volatility dampening.", "Fixed Income: ")

    h2(doc, "6.7 Outlier Detection & The CapEx Illusion")
    body(doc, "Outlier detection using traditional 3-sigma thresholds identified several massive transaction spikes across all three ledgers. A standard expense tracker would classify these spikes as severe financial deterioration. However, our forensic decomposition engine identified them as capital asset transfers:")
    bullet(doc, "Rahul Sharma deployed ₹15.0 Lakh in April 2025 as a property downpayment. While liquid cash reserves dropped, physical real estate assets increased by ₹1.35 Crore.", "Rahul Outlier: ")
    bullet(doc, "Amit Kulkarni executed two lump-sum loan prepayments of ₹2.0 Lakh and ₹1.5 Lakh in 2024 and 2025. This reduced his home loan liability, expanding his net home equity.", "Amit Outlier: ")
    bullet(doc, "Rohit Deshmukh deployed ₹12.5 Lakh in April 2025 for his apartment downpayment, transferring liquid savings into home equity.", "Rohit Outlier: ")

    callout(doc, "Empirical Validation of CapEx Isolation:\nBy segregating lumpy capital expenditures (CapEx) from recurring living expenditures (OpEx), the platform avoids catastrophic distortions in emergency runway calculations. A ₹15 Lakh home downpayment does not represent an increase in monthly living cost.", "THE CAPEX REVELATION")

    h2(doc, "6.8 Financial Trends and Longitudinal Seasonality")
    body(doc, "Longitudinal time-series decomposition over the 117-month window highlighted clear annual seasonality: recurring expense spikes occur in October–November (Diwali festival purchases) and March–April (annual insurance premiums and tax payments). Similarly, cash inflows display pronounced spikes in April–May, corresponding to corporate performance bonuses.")

    h2(doc, "6.9 Key Insights from EDA")
    body(doc, "The exploratory analysis established three core behavioral baselines: (1) savings rate is a stronger determinant of consolidated net worth than gross income; (2) home loan prepayments accelerate net worth expansion faster than conservative debt funds; and (3) maintaining an emergency buffer exceeding 6 months of true living OpEx is critical to preventing forced equity liquidation during market corrections.")

print("Part 1 module loaded successfully.")

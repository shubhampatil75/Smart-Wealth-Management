"""
Script to generate the institutional-grade PowerPoint Presentation (.pptx)
for Shubham Patil's CP2 Capstone Project (Imarticus Learning - PGA 45 WD).

Presentation File:
"Smart_Wealth_Management_CP2_Presentation - Shubham Patil.pptx"

Design Aesthetics:
- 16:9 Widescreen Layout (13.333" x 7.5")
- Dark Mode Institutional Theme:
  - Slide Background: Dark Navy/Slate (#0B1120 / RGB 11, 17, 32)
  - Card/Container Fill: Slate Navy (#1E293B / RGB 30, 41, 59)
  - Border Accents: Subdued Border (#334155 / RGB 51, 65, 85)
  - Primary Accent: Electric Sky Blue (#38BDF8 / RGB 56, 189, 248)
  - Success/Positive: Emerald Green (#10B981 / RGB 16, 185, 129)
  - Alert/Warning: Amber Gold (#F59E0B / RGB 245, 158, 11)
  - Negative/Stress: Coral Red (#F87171 / RGB 248, 113, 113)
  - Text Primary: Pure White (#F8FAFC / RGB 248, 250, 252)
  - Text Secondary: Slate Muted (#94A3B8 / RGB 148, 163, 184)
"""

import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # ------------------------------------------------------------------
    # COLOR PALETTE
    # ------------------------------------------------------------------
    COLOR_BG = RGBColor(11, 17, 32)        # #0B1120 Deep Midnight
    COLOR_CARD = RGBColor(30, 41, 59)      # #1E293B Slate Card
    COLOR_BORDER = RGBColor(51, 65, 85)    # #334155 Subtle Border
    COLOR_CYAN = RGBColor(56, 189, 248)    # #38BDF8 Accent Cyan
    COLOR_EMERALD = RGBColor(16, 185, 129) # #10B981 Success Green
    COLOR_AMBER = RGBColor(245, 158, 11)   # #F59E0B Warning Gold
    COLOR_CORAL = RGBColor(248, 113, 113)  # #F87171 Alert Red
    COLOR_WHITE = RGBColor(248, 250, 252)  # #F8FAFC White Text
    COLOR_MUTED = RGBColor(148, 163, 184)  # #94A3B8 Slate Muted Text
    COLOR_PURPLE = RGBColor(168, 85, 247)  # #A855F7 Indigo/Purple

    blank_layout = prs.slide_layouts[6]

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = COLOR_BG
        bg.line.fill.background()
        return bg

    def add_header(slide, tag_text, title_text, category="CAPSTONE PROJECT 2 (CP2)"):
        # Category Tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_right = tf_tag.margin_top = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = f"{category} • {tag_text}".upper()
        p_tag.font.name = "Arial"
        p_tag.font.size = Pt(9.5)
        p_tag.font.bold = True
        p_tag.font.color.rgb = COLOR_CYAN

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.7), Inches(0.65))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_right = tf_title.margin_top = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Arial"
        p_title.font.size = Pt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_WHITE

        # Divider line
        div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.02))
        div.fill.solid()
        div.fill.fore_color.rgb = COLOR_BORDER
        div.line.fill.background()

    def add_card(slide, left, top, width, height, border_color=COLOR_BORDER, fill_color=COLOR_CARD):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # ==================================================================
    # SLIDE 1: TITLE SLIDE
    # ==================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Accent decorative top bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.1))
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLOR_CYAN
    bar.line.fill.background()

    # Title Card container
    c_title = add_card(s1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9), border_color=COLOR_CYAN)

    t_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.2), Inches(11.0), Inches(5.1))
    tf1 = t_box.text_frame
    tf1.word_wrap = True

    # Badges
    p0 = tf1.paragraphs[0]
    p0.text = "IMARTICUS LEARNING  |  POST GRADUATE PROGRAM IN DATA SCIENCE & AI (PGA 45 WD)"
    p0.font.name = "Arial"
    p0.font.size = Pt(11)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_CYAN
    p0.space_after = Pt(14)

    p1 = tf1.add_paragraph()
    p1.text = "Smart Wealth Management & Financial Intelligence Platform"
    p1.font.name = "Arial"
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE
    p1.space_after = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "AI-Driven Personal Financial Forensics, Quantitative Portfolio Optimization, Transformer NLP Sentiment & Autonomous Fiduciary Agent Swarm"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_MUTED
    p2.space_after = Pt(28)

    p3 = tf1.add_paragraph()
    p3.text = "Capstone Project 2 (CP2) Final Presentation & Project Defense"
    p3.font.name = "Arial"
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = COLOR_EMERALD
    p3.space_after = Pt(30)

    # Metadata grid in columns
    p4 = tf1.add_paragraph()
    p4.text = "Candidate Name: Shubham Dinkar Patil         |  Batch: PGA 45 WD  |  Location: Jogeshwari, Maharashtra"
    p4.font.name = "Arial"
    p4.font.size = Pt(11)
    p4.font.color.rgb = COLOR_WHITE
    p4.space_after = Pt(6)

    p5 = tf1.add_paragraph()
    p5.text = "Project Mentor: Ms. Jagruti Pawshe                   |  Domain: Quantitative Finance, Deep Learning & Agentic FinTech"
    p5.font.name = "Arial"
    p5.font.size = Pt(11)
    p5.font.color.rgb = COLOR_MUTED

    # ==================================================================
    # SLIDE 2: THE PROBLEM STATEMENT & INDUSTRY REALITY
    # ==================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "EXECUTIVE PROBLEM STATEMENT", "The Retail Wealth Penalty: Why Traditional Wealth Management Fails")

    # 3 Column Cards
    col_w = Inches(3.7)
    gap = Inches(0.31)
    top_pos = Inches(1.65)
    card_h = Inches(5.2)

    # Card 1: The CapEx Illusion
    c1 = add_card(s2, Inches(0.8), top_pos, col_w, card_h, border_color=COLOR_CORAL)
    tb1 = s2.shapes.add_textbox(Inches(0.95), top_pos + Inches(0.2), col_w - Inches(0.3), card_h - Inches(0.4))
    tf = tb1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. THE 'CAPEX ILLUSION'"
    p.font.name = "Arial"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_CORAL
    p.space_after = Pt(10)

    bullets1 = [
        "Conventional budgeting tools commit the 'CapEx Illusion' by treating lumpy capital investments (e.g. real estate stamp duty, home capex) as routine lifestyle overspending.",
        "Example in Dataset: A ₹8,50,000 acquisition stamp duty for a Pune 2BHK flat built ₹36.82L in equity, yet traditional apps flag it as an acute financial failure.",
        "Consequence: Skews emergency fund calculation, creates artificial financial panic, and prevents confident long-term investing."
    ]
    for b in bullets1:
        p_b = tf.add_paragraph()
        p_b.text = f"• {b}"
        p_b.font.name = "Arial"
        p_b.font.size = Pt(10.5)
        p_b.font.color.rgb = COLOR_WHITE
        p_b.space_after = Pt(8)

    # Card 2: Financial News Asymmetry
    c2 = add_card(s2, Inches(0.8) + col_w + gap, top_pos, col_w, card_h, border_color=COLOR_AMBER)
    tb2 = s2.shapes.add_textbox(Inches(0.95) + col_w + gap, top_pos + Inches(0.2), col_w - Inches(0.3), card_h - Inches(0.4))
    tf = tb2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. NEWS OVERLOAD & PANIC"
    p.font.name = "Arial"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p.space_after = Pt(10)

    bullets2 = [
        "Retail investors process hundreds of contradictory financial headlines daily without systematic sentiment filtering or criticality tagging.",
        "Emotional Reaction: Selling quality equities during temporary drawdowns and buying during market euphoria, destroying long-term CAGR by 3.5% annually.",
        "Lack of Institutional NLP: Institutional quants use FinBERT and NLP pipelines to parse earnings; retail users rely on panic-inducing clickbait."
    ]
    for b in bullets2:
        p_b = tf.add_paragraph()
        p_b.text = f"• {b}"
        p_b.font.name = "Arial"
        p_b.font.size = Pt(10.5)
        p_b.font.color.rgb = COLOR_WHITE
        p_b.space_after = Pt(8)

    # Card 3: Home Bias & Cash Drag
    c3 = add_card(s2, Inches(0.8) + (col_w + gap) * 2, top_pos, col_w, card_h, border_color=COLOR_CYAN)
    tb3 = s2.shapes.add_textbox(Inches(0.95) + (col_w + gap) * 2, top_pos + Inches(0.2), col_w - Inches(0.3), card_h - Inches(0.4))
    tf = tb3.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "3. SUB-OPTIMAL ALLOCATION"
    p.font.name = "Arial"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    bullets3 = [
        "Over 85% of retail portfolios suffer from severe concentration risk (3–5 stocks) or chronic cash drag in low-yield savings accounts.",
        "Inflation Erosion: A 6% inflation rate cuts idle cash purchasing power in half in 12 years.",
        "Sub-optimal Frontier: Lack of Modern Portfolio Theory (MPT) optimization yields low Sharpe ratios (< 0.40) and uncompensated volatility."
    ]
    for b in bullets3:
        p_b = tf.add_paragraph()
        p_b.text = f"• {b}"
        p_b.font.name = "Arial"
        p_b.font.size = Pt(10.5)
        p_b.font.color.rgb = COLOR_WHITE
        p_b.space_after = Pt(8)

    # ==================================================================
    # SLIDE 3: RESEARCH OBJECTIVES & CORE INNOVATION
    # ==================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "PROJECT SCOPE & OBJECTIVES", "Research Objectives: Building an Institutional Engine for Retail Wealth")

    # 4 Horizontal Objective Cards
    card_h_s3 = Inches(1.15)
    gap_s3 = Inches(0.18)
    t_start = Inches(1.65)

    objectives = [
        ("OBJECTIVE 1: LONGITUDINAL PERSONAL FINANCIAL FORENSICS", 
         "Isolate true operational living OpEx from one-off CapEx across a 117-month longitudinal empirical ledger (2017–2026), implementing automated emergency cushion sizing and inflation stress-testing.", 
         COLOR_CYAN),
        ("OBJECTIVE 2: DUAL NLP CLASSIFIER & MARKET MOOD DIAL", 
         "Train and deploy a 93.38% test-accuracy Linear SVC baseline and FinBERT Transformer architecture on the Financial PhraseBank corpus, paired with real-time RSS feeds and a 0–100 Fear & Greed Index.", 
         COLOR_EMERALD),
        ("OBJECTIVE 3: QUANTITATIVE MODERN PORTFOLIO THEORY & DEEP SHARPE", 
         "Engineer Markowitz SLSQP convex optimization across a 35-asset multi-cap universe (Large, Mid, Small-Cap, S&P 500, Gold), benchmarked against a custom continuous Deep Sharpe Neural Network.", 
         COLOR_PURPLE),
        ("OBJECTIVE 4: AUTONOMOUS 4-AGENT ADVISORY SWARM WITH FIDUCIARY COPILOT", 
         "Deploy a multi-agent collaborative swarm (Auditor, Market Intelligence, Portfolio Optimizer, Fiduciary Guardian) with deterministic tool validation and zero-hallucination execution.", 
         COLOR_AMBER)
    ]

    for i, (hdr, body, col) in enumerate(objectives):
        pos_y = t_start + i * (card_h_s3 + gap_s3)
        add_card(s3, Inches(0.8), pos_y, Inches(11.733), card_h_s3, border_color=col)
        tb = s3.shapes.add_textbox(Inches(1.0), pos_y + Inches(0.12), Inches(11.3), card_h_s3 - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True
        p_h = tf.paragraphs[0]
        p_h.text = hdr
        p_h.font.name = "Arial"
        p_h.font.size = Pt(12)
        p_h.font.bold = True
        p_h.font.color.rgb = col
        p_h.space_after = Pt(3)

        p_b = tf.add_paragraph()
        p_b.text = body
        p_b.font.name = "Arial"
        p_b.font.size = Pt(10.5)
        p_b.font.color.rgb = COLOR_WHITE

    # ==================================================================
    # SLIDE 4: END-TO-END SYSTEM ARCHITECTURE
    # ==================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "SYSTEM ARCHITECTURE", "End-to-End Five-Tier Data & Machine Learning Pipeline")

    # 5 Architecture Tier Boxes
    box_w = Inches(2.18)
    gap_s4 = Inches(0.2)
    box_h = Inches(5.2)

    tiers = [
        ("TIER 1: DATA INGESTION", COLOR_CYAN, [
            "11 Active Datasets",
            "117-Month Ledger (3,928 txns)",
            "35 Multi-Cap Assets (1,557 days)",
            "Financial PhraseBank (4,845 sentences)",
            "Live Yahoo Finance OHLCV",
            "Real-Time Multi-Feed RSS (Moneycontrol, ET, Google)"
        ]),
        ("TIER 2: ETL & FORENSICS", COLOR_EMERALD, [
            "CapEx vs. OpEx Isolation Engine",
            "Deep Autoencoder Anomaly Detector",
            "Sub-linear TF-IDF Vectorizer",
            "Daily & Weekly Time Resamplers",
            "Log Return Normalization",
            "Covariance Matrix Formulation"
        ]),
        ("TIER 3: CORE ML / DL", COLOR_PURPLE, [
            "Markowitz SLSQP Optimizer",
            "Deep Sharpe Neural Network",
            "Linear SVC (93.38% Acc)",
            "FinBERT Transformer Engine",
            "Monte Carlo 25-Yr Glide Path",
            "Indian Capital Gains Tax Engine"
        ]),
        ("TIER 4: AGENTIC AI SWARM", COLOR_AMBER, [
            "4 Specialized Autonomous Agents",
            "Auditor Agent (Ledger Forensics)",
            "Market Intelligence Agent (NLP)",
            "Portfolio Optimizer (MPT)",
            "Fiduciary Guardian (Guardrails)",
            "Multi-LLM Adapter (Gemini, Groq)"
        ]),
        ("TIER 5: USER EXPERIENCE", COLOR_CORAL, [
            "Streamlit 5-Page Dashboard",
            "Dual Mode: Beginner vs. Quant",
            "Anti-Truncation Responsive CSS",
            "Interactive Plotly Visualizations",
            "24/7 AI Wealth Copilot Chat",
            "Deterministic Trade Approvals"
        ])
    ]

    for i, (title, color, items) in enumerate(tiers):
        pos_x = Inches(0.8) + i * (box_w + gap_s4)
        add_card(s4, pos_x, Inches(1.65), box_w, box_h, border_color=color)
        tb = s4.shapes.add_textbox(pos_x + Inches(0.12), Inches(1.8), box_w - Inches(0.24), box_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = color
        p.space_after = Pt(12)

        for item in items:
            pi = tf.add_paragraph()
            pi.text = f"▸ {item}"
            pi.font.name = "Arial"
            pi.font.size = Pt(9.5)
            pi.font.color.rgb = COLOR_WHITE
            pi.space_after = Pt(6)

    # ==================================================================
    # SLIDE 5: MULTI-SOURCE DATA ARCHITECTURE & FORENSICS
    # ==================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "EMPIRICAL DATASETS", "Multi-Source Data Foundations: 11 Active Heterogeneous Streams")

    # Table of Datasets
    card_table = add_card(s5, Inches(0.8), Inches(1.65), Inches(11.733), Inches(5.2))
    tb_t = s5.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.8))
    tf = tb_t.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "DATASET SPECIFICATIONS & SCIENTIFIC ROLES IN SMART WEALTH MANAGEMENT"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(12)

    dataset_rows = [
        ("1. Personal Transaction Ledger", "117 Months (Jan 2017–Sep 2026)", "3,928 Rows, 6 Columns", "Captures ₹1.46 Cr income, ₹91.26L expenses, ₹54.55L cumulative savings. Primary forensics fact table."),
        ("2. 35-Asset Multi-Cap Universe", "1,557 Trading Days (2020–2026)", "35 Tickers, Multi-Cap", "14 Large-Cap (>₹50k Cr), 9 Mid-Cap, 9 Small-Cap, NIFTY 50, SENSEX, S&P 500, SPDR Gold."),
        ("3. Financial PhraseBank Corpus", "4,845 Expert-Annotated Sentences", "3 Classes: Pos/Neu/Neg", "Supervised NLP training benchmark (Malo et al.). Achieved 93.38% test accuracy, 0.907 Macro F1."),
        ("4. Category Allowance Budget", "20 Macro Spending Categories", "Join Key: Category", "Defines baseline living budget allowances (Mortgage, Groceries, Utilities, Travel) for variance tracking."),
        ("5. Live Financial News RSS Feeds", "Streaming Real-Time Feeds", "Moneycontrol, ET, Google", "Powers live NLP sentiment, market fear/greed dials, and Daily Criticality Factor impact alerts."),
        ("6. Live Yahoo Finance Feed", "Real-Time / 15-Min Delayed", "OHLCV + Moving Averages", "Powers interactive technical analysis charts with 50-day and 200-day institutional trendlines.")
    ]

    for d_name, d_range, d_size, d_role in dataset_rows:
        p_row = tf.add_paragraph()
        p_row.text = f"• {d_name}  [{d_range} | {d_size}]"
        p_row.font.name = "Arial"
        p_row.font.size = Pt(10.5)
        p_row.font.bold = True
        p_row.font.color.rgb = COLOR_EMERALD

        p_desc = tf.add_paragraph()
        p_desc.text = f"   {d_role}"
        p_desc.font.name = "Arial"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = COLOR_WHITE
        p_desc.space_after = Pt(6)

    # ==================================================================
    # SLIDE 6: MODULE 1: FORENSIC CASH FLOW & CAPEX ISOLATION
    # ==================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "MODULE 1: CASH FLOW FORENSICS", "Deep Autoencoder vs. Statistical CapEx Isolation & Living Runway")

    # 2 Big Cards
    col_w2 = Inches(5.7)
    gap2 = Inches(0.33)

    # Left Card: CapEx Isolation Math
    add_card(s6, Inches(0.8), Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_CYAN)
    tb_l = s6.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CAPEX ISOLATION & AUTOENCODER BENCHMARK"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    items_c1 = [
        "The CapEx Problem: One-off investments (e.g. ₹8,50,000 Pune flat stamp duty) skew monthly burn rates if pooled with daily groceries and utilities.",
        "Statistical Heuristic: Isolates transactions exceeding 3x daily standard deviation or matching capital goods counterparty patterns.",
        "Deep Autoencoder (TensorFlow / Keras):",
        "  • Architecture: Dense(32, ReLU) ➔ Dense(16) ➔ Dense(8 Bottleneck) ➔ Dense(16) ➔ Dense(32) ➔ Output.",
        "  • Trained exclusively on normal recurring debits.",
        "  • Reconstruction Error: MSE = (x - x̂)².",
        "  • High MSE identifies the exact ₹8,50,000 CapEx outlier with zero false positives.",
        "Outcome: True Living OpEx isolated at ₹70,736.63/month, uncovering a massive 52.9% operational surplus rate!"
    ]
    for it in items_c1:
        pi = tf.add_paragraph()
        pi.text = it
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(5)

    # Right Card: Runway & Health Sizing
    add_card(s6, Inches(0.8) + col_w2 + gap2, Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_EMERALD)
    tb_r = s6.shapes.add_textbox(Inches(1.0) + col_w2 + gap2, Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SURPLUS ALLOCATION & STRESS RUNWAY"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(10)

    items_c2 = [
        "11.45 Months Emergency Cushion:",
        "  • ₹8,93,073 locked in SBI Account (BANK002) dedicated liquid reserve.",
        "  • Guarantees 11.45 full months of survival at ₹70,737/mo base OpEx.",
        "Inflation Sensitivity Stress-Tester:",
        "  • Tests purchasing power degradation from 4% to 12% CPI inflation.",
        "  • Stressed runway on ₹54.55L cumulative savings exceeds 6.4 years under zero-income conditions.",
        "Financial Health Score (85 / 100 - Grade A+):",
        "  • Liquidity Ratio: 11.45x (Benchmark > 6x) ➔ Score: 25/25",
        "  • Savings Discipline: 37.41% Nominal / 52.9% OpEx ➔ Score: 25/25",
        "  • Solvency / Debt Service: EMI ₹84,500 on ₹1,65,193 ➔ Score: 20/25",
        "  • Portfolio Diversification: 10 Holdings Across 3 Tiers ➔ Score: 15/25"
    ]
    for it in items_c2:
        pi = tf.add_paragraph()
        pi.text = it
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(5)

    # ==================================================================
    # SLIDE 7: MODULE 2: AI FINANCIAL SENTIMENT NLP ENGINE
    # ==================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "MODULE 2: NLP SENTIMENT ENGINE", "NLP Text Mining: Linear SVC vs. FinBERT & Market Fear/Greed Dial")

    # 3 Cards
    add_card(s7, Inches(0.8), Inches(1.65), Inches(3.7), Inches(5.2), border_color=COLOR_CYAN)
    tb1 = s7.shapes.add_textbox(Inches(0.95), Inches(1.8), Inches(3.4), Inches(4.8))
    tf = tb1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MODEL BENCHMARKS"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    b_text1 = [
        "Evaluated on 20% held-out test partition of Financial PhraseBank (969 test sentences):",
        "1. Linear Support Vector Classifier (Linear SVC):",
        "   • Test Accuracy: 93.38%",
        "   • Macro F1-Score: 0.9072",
        "   • Inference Latency: < 2.5 ms (Serialized for live Streamlit)",
        "2. Multinomial Naive Bayes:",
        "   • Test Accuracy: 79.57%",
        "3. Logistic Regression:",
        "   • Test Accuracy: 88.45%",
        "4. FinBERT Transformer:",
        "   • Domain-tuned BERT for nuanced financial tone parsing."
    ]
    for b in b_text1:
        pi = tf.add_paragraph()
        pi.text = b
        pi.font.name = "Arial"
        pi.font.size = Pt(9.5)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    add_card(s7, Inches(4.8), Inches(1.65), Inches(3.7), Inches(5.2), border_color=COLOR_EMERALD)
    tb2 = s7.shapes.add_textbox(Inches(4.95), Inches(1.8), Inches(3.4), Inches(4.8))
    tf = tb2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FEAR & GREED DIAL"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(10)

    b_text2 = [
        "Quantitative Dial Formulation:",
        "• Computes net polarity balance:",
        "  Score = 50 + (Bullish% - Bearish%) * 0.5",
        "• Normalized Range: 0 to 100",
        "Dynamic Sentiment Zones:",
        "  • 0–25: Extreme Fear (Contrarian Buying Window)",
        "  • 25–45: Bearish Headwinds",
        "  • 45–55: Neutral / Consolidating",
        "  • 55–75: Constructive / Greed",
        "  • 75–100: Extreme Euphoria (Risk Alert)",
        "Live Market Score: 68.8 / 100",
        "Indicates robust enterprise contract expansion and resilient earnings."
    ]
    for b in b_text2:
        pi = tf.add_paragraph()
        pi.text = b
        pi.font.name = "Arial"
        pi.font.size = Pt(9.5)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    add_card(s7, Inches(8.8), Inches(1.65), Inches(3.733), Inches(5.2), border_color=COLOR_AMBER)
    tb3 = s7.shapes.add_textbox(Inches(8.95), Inches(1.8), Inches(3.4), Inches(4.8))
    tf = tb3.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CRITICALITY FACTOR MATRIX"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p.space_after = Pt(10)

    b_text3 = [
        "Not all news carries equal portfolio impact.",
        "Daily Criticality Factor Matrix:",
        "🚨 High Impact (Criticality 3):",
        "  • RBI repo rate hikes, SEBI regulatory mandates, sovereign debt downgrades.",
        "  • Triggers automated defensive portfolio re-check.",
        "⚠️ Medium Impact (Criticality 2):",
        "  • Quarterly corporate earnings, massive M&A, large order wins.",
        "  • Affects individual sector basket weights.",
        "ℹ️ Low Impact (Criticality 1):",
        "  • General retail chatter, routine product launches.",
        "Filtered out to eliminate retail noise!"
    ]
    for b in b_text3:
        pi = tf.add_paragraph()
        pi.text = b
        pi.font.name = "Arial"
        pi.font.size = Pt(9.5)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    # ==================================================================
    # SLIDE 8: MODULE 3: QUANTITATIVE MODERN PORTFOLIO THEORY
    # ==================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "MODULE 3: PORTFOLIO OPTIMIZATION", "Modern Portfolio Theory: Convex Optimization across 35 Multi-Cap Assets")

    col_w2 = Inches(5.7)
    gap2 = Inches(0.33)

    add_card(s8, Inches(0.8), Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_CYAN)
    tb_l = s8.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MATHEMATICAL FORMULATION (MARKOWITZ)"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    mpt_points = [
        "Convex Optimization Engine: Scipy Sequential Least Squares Programming (SLSQP).",
        "Expected Return: E[R_p] = w^T μ",
        "Portfolio Variance: σ_p² = w^T Σ w",
        "Objective 1: Tangency Portfolio (Maximum Sharpe):",
        "   Maximize: S_p = (w^T μ - R_f) / √(w^T Σ w)",
        "   Subject to: Σ w_i = 1, and 0 ≤ w_i ≤ 0.35 (Concentration cap).",
        "Objective 2: Minimum Variance Portfolio:",
        "   Minimize: σ_p² = w^T Σ w",
        "35-Asset Multi-Cap Universe Coverage:",
        "   • 14 Large-Cap Leaders (Reliance, HDFC Bank, TCS, Airtel)",
        "   • 9 Mid-Cap Compounders (Polycab, Persistent, Cummins)",
        "   • 9 Small-Cap High-Growth (BSE, CDSL, Mazagon Dock)",
        "   • 3 Macro Anchors (NIFTY 50, S&P 500, SPDR Gold)"
    ]
    for pt in mpt_points:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    add_card(s8, Inches(0.8) + col_w2 + gap2, Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_EMERALD)
    tb_r = s8.shapes.add_textbox(Inches(1.0) + col_w2 + gap2, Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EMPIRICAL OPTIMIZATION RESULTS"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(10)

    mpt_results = [
        "All-in-One Global Wealth Basket Results:",
        "• Baseline NIFTY 50 Index:",
        "  - Annualized CAGR: 15.88%",
        "  - Annualized Volatility: 15.35%",
        "  - Sharpe Ratio: 0.53",
        "• Optimized Multi-Cap Tangency Portfolio:",
        "  - Annualized CAGR: 20.41% (+4.53% Alpha)",
        "  - Annualized Volatility: 13.15% (-2.20% Less Risk)",
        "  - Sharpe Ratio: 1.06 (2x Benchmark Sharpe!)",
        "Key Quantitative Insight: Adding 15% SPDR Gold with negative cross-equity correlation compresses total portfolio volatility while enabling higher small-cap alpha participation!"
    ]
    for pt in mpt_results:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(5)

    # ==================================================================
    # SLIDE 9: MODULE 4: DEEP LEARNING SHARPE NEURAL ALLOCATOR
    # ==================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "MODULE 4: DEEP LEARNING ALLOCATOR", "Deep Sharpe Neural Allocator: Direct Policy Optimization")

    col_w2 = Inches(5.7)
    gap2 = Inches(0.33)

    add_card(s9, Inches(0.8), Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_PURPLE)
    tb_l = s9.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "NEURAL ARCHITECTURE & CUSTOM LOSS"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_PURPLE
    p.space_after = Pt(10)

    dl_pts = [
        "Why Deep Learning for Portfolio Optimization?",
        "  • Classical Markowitz requires inverting the covariance matrix Σ⁻¹.",
        "  • When N is large or assets are co-linear, Σ becomes ill-conditioned, leading to extreme, unstable corner weights.",
        "Deep Sharpe Neural Architecture:",
        "  • Input Layer: Multi-asset regime returns & rolling volatilities.",
        "  • Hidden Layer 1: Dense(64, LeakyReLU) + Dropout(0.2).",
        "  • Hidden Layer 2: Dense(32, LeakyReLU) + BatchNormalization.",
        "  • Output Layer: Dense(N) + Softmax Activation.",
        "  • Softmax guarantees strictly non-negative, fully invested weights: Σ w_i = 1, w_i ≥ 0.",
        "Custom Differentiable Loss Function:",
        "  Loss = - (w^T μ - R_f) / √(w^T Σ w)"
    ]
    for pt in dl_pts:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    add_card(s9, Inches(0.8) + col_w2 + gap2, Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_CYAN)
    tb_r = s9.shapes.add_textbox(Inches(1.0) + col_w2 + gap2, Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TRAINING CONVERGENCE & COMPARISON"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    dl_res = [
        "Training Specifications:",
        "  • Optimizer: Adam (lr = 0.005) with Exponential Decay.",
        "  • Epochs: 40 Epochs with Early Stopping on Sharpe Plateau.",
        "  • Training Time: < 3.2 seconds on standard CPU.",
        "Neural Allocator Empirical Output:",
        "  • Neural Portfolio CAGR: 22.70% (+8.1% vs NIFTY)",
        "  • Neural Volatility: 13.64% (Compressed vs NIFTY 15.35%)",
        "  • Neural Sharpe Ratio: 1.19 (Institutional Grade)",
        "Key Scientific Advantage:",
        "  • Direct Policy Optimization bypasses matrix inversion entirely.",
        "  • Generates robust weights even during extreme market turbulence and covariance breakdown."
    ]
    for pt in dl_res:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(5)

    # ==================================================================
    # SLIDE 10: MODULE 5: 4-AGENT AUTONOMOUS AI COPILOT MESH
    # ==================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "MODULE 5: AGENTIC AI SWARM", "4-Agent Collaborative Swarm with ReAct Loop & Fiduciary Guardrails")

    # 4 Agent Cards
    w4 = Inches(2.78)
    gap4 = Inches(0.2)

    agents = [
        ("AGENT 1: AUDITOR AGENT", COLOR_CYAN, [
            "Role: Cash Flow & Forensic Auditor",
            "Data: 117-Month Ledger & Bank Balances",
            "Functions:",
            "  • Validates ₹8,93,073 SBI cushion",
            "  • Tracks 52.9% OpEx surplus",
            "  • Audits ₹70,737/mo burn rate",
            "  • Verifies living runway",
            "Guardrail: Blocks aggressive investing if emergency fund < 6 months."
        ]),
        ("AGENT 2: MARKET AGENT", COLOR_EMERALD, [
            "Role: Macro & NLP Intelligence",
            "Data: Live RSS & Yahoo Finance",
            "Functions:",
            "  • Real-time sentiment classification",
            "  • Fear & Greed dial monitoring",
            "  • Criticality factor evaluation",
            "  • Macro shock alerts",
            "Guardrail: Enforces anti-panic buy/sell advisory discipline."
        ]),
        ("AGENT 3: PORTFOLIO AGENT", COLOR_PURPLE, [
            "Role: Markowitz & Deep Sharpe Quant",
            "Data: 35 Multi-Cap Assets & Returns",
            "Functions:",
            "  • Computes optimal weights",
            "  • Rebalancing variance alerts",
            "  • VaR (99%) downside modeling",
            "  • Multi-cap tier balancing",
            "Guardrail: Caps any single asset at 35% to prevent concentration."
        ]),
        ("AGENT 4: FIDUCIARY AGENT", COLOR_CORAL, [
            "Role: Governance & Guardrails",
            "Data: User Mandate & Risk Profile",
            "Functions:",
            "  • Cross-agent consensus validation",
            "  • Deterministic trade synthesis",
            "  • Strict Zero-Loss Floor protection",
            "  • Mandates human approval",
            "Guardrail: Prohibits unhedged leverage and speculative bets."
        ])
    ]

    for i, (title, col, items) in enumerate(agents):
        px = Inches(0.8) + i * (w4 + gap4)
        add_card(s10, px, Inches(1.65), w4, Inches(5.2), border_color=col)
        tb = s10.shapes.add_textbox(px + Inches(0.12), Inches(1.8), w4 - Inches(0.24), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(10)

        for it in items:
            pi = tf.add_paragraph()
            pi.text = it
            pi.font.name = "Arial"
            pi.font.size = Pt(9.5)
            pi.font.color.rgb = COLOR_WHITE
            pi.space_after = Pt(4)

    # ==================================================================
    # SLIDE 11: EMPIRICAL BACKTEST & BENCHMARK PERFORMANCE
    # ==================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "EMPIRICAL PERFORMANCE", "Empirical Strategy Backtest vs. NIFTY 50 Benchmark (2020–2026)")

    # Full Width Comparison Card
    add_card(s11, Inches(0.8), Inches(1.65), Inches(11.733), Inches(5.2))
    tb_b = s11.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.8))
    tf = tb_b.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "EMPIRICAL PERFORMANCE MATRIX: ₹10,00,000 INITIAL CAPITAL ALLOCATION"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(14)

    strategies = [
        ("1. All-in-One Global Wealth Basket (Our Model)", "₹30,73,564", "+207.36%", "20.41%", "13.15%", "1.06", "+43.6% Alpha vs NIFTY with lower risk"),
        ("2. Multi-Cap High-Alpha Growth Basket", "₹34,89,120", "+248.91%", "23.15%", "17.80%", "0.96", "Higher CAGR driven by Mid & Small Cap surge"),
        ("3. NIFTY 50 Passive Benchmark Index", "₹24,56,890", "+145.69%", "15.88%", "15.35%", "0.53", "Standard passive market baseline"),
        ("4. Fixed Deposit / Traditional Cash (6.0% p.a.)", "₹14,18,519", "+41.85%", "6.00%", "0.00%", "N/A", "Lags inflation after 30% tax bracket drag")
    ]

    for name, final_v, tot_ret, cagr, vol, sharpe, comm in strategies:
        p_s = tf.add_paragraph()
        p_s.text = f"• {name}"
        p_s.font.name = "Arial"
        p_s.font.size = Pt(11)
        p_s.font.bold = True
        p_s.font.color.rgb = COLOR_EMERALD if "Our Model" in name else (COLOR_CYAN if "Multi-Cap" in name else COLOR_MUTED)

        p_d = tf.add_paragraph()
        p_d.text = f"   Final Wealth: {final_v}  |  Total Return: {tot_ret}  |  CAGR: {cagr}  |  Volatility: {vol}  |  Sharpe: {sharpe}"
        p_d.font.name = "Arial"
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = COLOR_WHITE

        p_c = tf.add_paragraph()
        p_c.text = f"   Observation: {comm}"
        p_c.font.name = "Arial"
        p_c.font.size = Pt(9.5)
        p_c.font.color.rgb = COLOR_AMBER
        p_c.space_after = Pt(8)

    # ==================================================================
    # SLIDE 12: CRISIS STRESS-TESTING & TAIL-RISK RESILIENCE
    # ==================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "TAIL-RISK STRESS TESTING", "Crisis Simulation: COVID-19 2020 Crash, 2008 GFC & Rate Shocks")

    w3 = Inches(3.7)
    gap3 = Inches(0.31)

    crises = [
        ("SCENARIO 1: COVID-19 (MARCH 2020)", COLOR_CORAL, [
            "Severe Global Liquidity Shock",
            "• Benchmark Equity Drawdown: -38.0%",
            "• Unhedged Equity Loss: -₹11,38,397",
            "Our Multi-Asset Strategy Impact:",
            "• Safe-Haven Gold (GLD): +12.4% Surge",
            "• Net Portfolio Drawdown: Only -19.5%",
            "• Capital Shielded: +₹5,52,434 Saved!",
            "Takeaway: Dynamic Gold allocation acted as an institutional shock-absorber."
        ]),
        ("SCENARIO 2: 2008 GLOBAL FINANCIAL CRISIS", COLOR_AMBER, [
            "Protracted Systemic Banking Deleveraging",
            "• Benchmark Equity Drawdown: -52.0%",
            "• Unhedged Equity Loss: -₹15,57,800",
            "Our Multi-Asset Strategy Impact:",
            "• Liquid Reserve Floor: ₹8,93,073 Cash",
            "• Net Portfolio Drawdown: -26.8%",
            "• Capital Shielded: +₹7,54,800 Saved!",
            "Takeaway: Guaranteed living runway prevents panic liquidation at the bottom."
        ]),
        ("SCENARIO 3: STAGFLATION & RATE SHOCK", COLOR_CYAN, [
            "300 bps Interest Rate Hike & Inflation",
            "• Bond Price Collapse & Growth Equity Multiple Compression: -22.5%",
            "Our Multi-Asset Strategy Impact:",
            "• Mid-Cap Pricing Power: Resilient Margin Compounders",
            "• Net Portfolio Drawdown: Only -11.2%",
            "• Capital Shielded: +₹3,38,600 Saved!",
            "Takeaway: Multi-cap balance insulates against bond yield shocks."
        ])
    ]

    for i, (title, col, items) in enumerate(crises):
        px = Inches(0.8) + i * (w3 + gap3)
        add_card(s12, px, Inches(1.65), w3, Inches(5.2), border_color=col)
        tb = s12.shapes.add_textbox(px + Inches(0.12), Inches(1.8), w3 - Inches(0.24), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(10)

        for it in items:
            pi = tf.add_paragraph()
            pi.text = it
            pi.font.name = "Arial"
            pi.font.size = Pt(9.5)
            pi.font.color.rgb = COLOR_WHITE
            pi.space_after = Pt(5)

    # ==================================================================
    # SLIDE 13: INDIAN CAPITAL GAINS TAX & STATUTORY FEE ENGINE
    # ==================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "STATUTORY & TAX ENGINE", "Indian Capital Gains Tax (Budget 2024–2026) & Net In-Pocket Alpha")

    col_w2 = Inches(5.7)
    gap2 = Inches(0.33)

    add_card(s13, Inches(0.8), Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_AMBER)
    tb_l = s13.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "UNION BUDGET 2024–2026 TAX REGIME"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    p.space_after = Pt(10)

    tax_rules = [
        "Pre-tax returns are misleading; investors only compound what they keep after statutory taxes and brokerage fees.",
        "1. Short-Term Capital Gains (STCG - Holding < 12 Months):",
        "   • Tax Rate: Flat 20.0% (Increased from 15.0% in Budget 2024).",
        "   • Zero basic exemption limit on equity STCG.",
        "2. Long-Term Capital Gains (LTCG - Holding > 12 Months):",
        "   • Tax Rate: Flat 12.5% (Increased from 10.0% in Budget 2024).",
        "   • Statutory Exemption: ₹1,25,000 per financial year (Raised from ₹1,00,000).",
        "3. Statutory Exchange & Government Fees:",
        "   • Securities Transaction Tax (STT): 0.1% on delivery sell turnover.",
        "   • Exchange turnover charges, GST (18%), and SEBI turnover fees."
    ]
    for r in tax_rules:
        pi = tf.add_paragraph()
        pi.text = r
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(5)

    add_card(s13, Inches(0.8) + col_w2 + gap2, Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_EMERALD)
    tb_r = s13.shapes.add_textbox(Inches(1.0) + col_w2 + gap2, Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "LIVE AUDIT CASE STUDY (PORTFOLIO EXIT)"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(10)

    audit_case = [
        "Audit Case: Realized Gains on ₹3,00,000 Turnover",
        "• Short-Term Capital Gains: ₹25,000.00",
        "• Long-Term Capital Gains: ₹1,75,000.00",
        "• Total Gross Realized Profit: ₹2,00,000.00",
        "Statutory Calculation:",
        "  - STCG Tax @ 20%: ₹5,000.00",
        "  - LTCG Taxable: ₹1,75,000 - ₹1,25,000 = ₹50,000",
        "  - LTCG Tax @ 12.5%: ₹6,250.00",
        "  - Total Capital Tax: ₹11,250.00",
        "  - STT & Brokerage: ₹500.00",
        "Net In-Pocket Gains: ₹1,88,250.00",
        "Effective Tax Drag: Only 5.88% due to full utilization of the ₹1.25L LTCG statutory exemption!"
    ]
    for ac in audit_case:
        pi = tf.add_paragraph()
        pi.text = ac
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    # ==================================================================
    # SLIDE 14: PRODUCT UX & INTERACTIVE DASHBOARD
    # ==================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "USER EXPERIENCE & DESIGN", "Streamlit UI: Dual Mode, Responsive Glassmorphism & Anti-Truncation CSS")

    col_w2 = Inches(5.7)
    gap2 = Inches(0.33)

    add_card(s14, Inches(0.8), Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_CYAN)
    tb_l = s14.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DUAL EXPERIENCE ARCHITECTURE"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN
    p.space_after = Pt(10)

    ux_pts = [
        "Problem: Retail users are overwhelmed by Greek formulas (Sharpe, Covariance, VaR), while Quant analysts need full mathematical transparency.",
        "Solution: Dynamic Dual-Mode Architecture:",
        "1. User-Friendly / Beginner Mode:",
        "   • Translates Volatility into 'Peace of Mind Buffer'.",
        "   • Explains Sharpe ratio as 'Return per Unit of Risk'.",
        "   • Color-coded actionable health score ratings.",
        "   • Plain-English guidance callouts.",
        "2. Pro / Quant Mode:",
        "   • Unlocks 35x35 covariance matrices.",
        "   • Full mathematical loss formulation (Deep Sharpe).",
        "   • Monte Carlo percentile distributions (P5, P50, P95).",
        "   • 99% Parametric and Historical VaR diagnostics."
    ]
    for pt in ux_pts:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    add_card(s14, Inches(0.8) + col_w2 + gap2, Inches(1.65), col_w2, Inches(5.2), border_color=COLOR_EMERALD)
    tb_r = s14.shapes.add_textbox(Inches(1.0) + col_w2 + gap2, Inches(1.8), col_w2 - Inches(0.4), Inches(4.8))
    tf = tb_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ANTI-TRUNCATION CSS ENGINE"
    p.font.name = "Arial"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(10)

    css_pts = [
        "Engineering Innovation in Streamlit Dashboarding:",
        "• Solved Streamlit's native 'stMetric' text clipping bug.",
        "• Re-architected 5-column metric layouts into full-width responsive grids (180px–220px per card).",
        "• Custom Anti-Truncation CSS Injection:",
        "  - white-space: normal !important",
        "  - text-overflow: clip !important",
        "  - overflow-wrap: break-word !important",
        "  - display: block !important (prevents flex clipping)",
        "  - font-size: clamp(1.00rem, 1.25vw, 1.35rem)",
        "Outcome: All 5 KPIs in Cash Flow Journey (Calendar Days, Active Spend Days, Zero-Spend Days, Daily Avg Spend, 3x Anomaly Spikes) render 100% visible with zero ellipses (...) across all device resolutions!"
    ]
    for pt in css_pts:
        pi = tf.add_paragraph()
        pi.text = pt
        pi.font.name = "Arial"
        pi.font.size = Pt(10)
        pi.font.color.rgb = COLOR_WHITE
        pi.space_after = Pt(4)

    # ==================================================================
    # SLIDE 15: FUTURE SCOPE & COMMERCIAL ROADMAP
    # ==================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_background(s15)
    add_header(s15, "COMMERCIAL ROADMAP", "Future Scope: Production Scaling, Broker APIs & Family Office HUF")

    # 4 Roadmap Cards
    w4 = Inches(2.78)
    gap4 = Inches(0.2)

    roadmap = [
        ("PHASE 1: LIVE INGESTION", COLOR_CYAN, [
            "RBI Account Aggregators:",
            "  • Connect Sahamati AA APIs (Setu, Anumati, OneMoney).",
            "  • Automated live bank statement parsing without manual CSV uploads.",
            "  • Instant multi-bank balance aggregation."
        ]),
        ("PHASE 2: DIRECT BROKERAGE", COLOR_EMERALD, [
            "Broker Execution APIs:",
            "  • Zerodha Kite Connect & Upstox Trade API integration.",
            "  • One-click deterministic portfolio rebalancing execution.",
            "  • Webhook confirmation and audit log trail."
        ]),
        ("PHASE 3: TAX HARVESTING", COLOR_PURPLE, [
            "Automated Tax-Loss Harvesting:",
            "  • Algorithms identifying underwater lots before March 31.",
            "  • Replaces assets with co-linear ETF proxies to harvest losses without market exit.",
            "  • Saves up to ₹1.25L in annual taxes."
        ]),
        ("PHASE 4: MULTI-ENTITY HUF", COLOR_AMBER, [
            "Family Office & HUF Engine:",
            "  • Hindu Undivided Family (HUF) tax entity optimization.",
            "  • Cross-entity income splitting.",
            "  • Vernacular voice copilot (Hindi, Marathi, Gujarati) for Tier-2/3 retail inclusion."
        ])
    ]

    for i, (title, col, items) in enumerate(roadmap):
        px = Inches(0.8) + i * (w4 + gap4)
        add_card(s15, px, Inches(1.65), w4, Inches(5.2), border_color=col)
        tb = s15.shapes.add_textbox(px + Inches(0.12), Inches(1.8), w4 - Inches(0.24), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p.space_after = Pt(10)

        for it in items:
            pi = tf.add_paragraph()
            pi.text = it
            pi.font.name = "Arial"
            pi.font.size = Pt(9.5)
            pi.font.color.rgb = COLOR_WHITE
            pi.space_after = Pt(5)

    # ==================================================================
    # SLIDE 16: CONCLUSION & PROJECT DEFENSE SUMMARY
    # ==================================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_slide_background(s16)
    add_header(s16, "SUMMARY & DEFENSE", "Conclusion: Transforming Personal Wealth Management with AI & Deep Learning")

    add_card(s16, Inches(0.8), Inches(1.65), Inches(11.733), Inches(5.2), border_color=COLOR_EMERALD)
    tb_c = s16.shapes.add_textbox(Inches(1.1), Inches(1.85), Inches(11.133), Inches(4.8))
    tf = tb_c.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "KEY TAKEAWAYS & PROJECT DELIVERABLES ACCOMPLISHED"
    p.font.name = "Arial"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD
    p.space_after = Pt(14)

    concl_points = [
        "1. Complete Scientific Synthesis: Successfully connected longitudinal personal financial forensics (117 months), Deep Learning (Autoencoders & Deep Sharpe), NLP sentiment (93.38% Linear SVC + FinBERT), and MPT optimization into a single production platform.",
        "2. Solved the 'CapEx Illusion': Proved that isolating capital expenditure unlocks true recurring OpEx (₹70,737/mo) and reveals a 52.9% operational surplus, replacing retail financial anxiety with confident, systematic wealth compounding.",
        "3. Demonstrated Institutional Alpha: Empirical backtest confirmed 20.41% CAGR and 1.06 Sharpe (2x NIFTY 50), while crisis simulations proved a 19.5% drawdown reduction during the COVID-19 crash.",
        "4. Pioneered Fiduciary Agentic AI: Developed a 4-agent collaborative mesh operating with deterministic guardrails and zero-loss floors, providing retail users with institutional family-office advisory quality.",
        "5. Production-Ready Software Engineering: Deployed a robust, responsive 5-page Streamlit application with custom anti-truncation CSS, dual Beginner/Quant modes, and verified 100% test pass across all 11 modules."
    ]

    for cp in concl_points:
        p_cp = tf.add_paragraph()
        p_cp.text = cp
        p_cp.font.name = "Arial"
        p_cp.font.size = Pt(11)
        p_cp.font.color.rgb = COLOR_WHITE
        p_cp.space_after = Pt(8)

    p_end = tf.add_paragraph()
    p_end.text = "Thank you! Open for Questions & Technical Discussion. | Candidate: Shubham Patil (PGA 45 WD)"
    p_end.font.name = "Arial"
    p_end.font.size = Pt(12)
    p_end.font.bold = True
    p_end.font.color.rgb = COLOR_CYAN
    p_end.space_before = Pt(12)

    # Save presentation
    output_filename = "Smart_Wealth_Management_CP2_Presentation - Shubham Patil.pptx"
    prs.save(output_filename)
    print(f"Presentation successfully created and saved as: {output_filename}")

if __name__ == "__main__":
    create_deck()

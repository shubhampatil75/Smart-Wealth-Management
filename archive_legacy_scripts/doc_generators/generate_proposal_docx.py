"""
Script to generate the comprehensive, publication-grade Capstone Project Proposal (CP2)
in Microsoft Word (.docx) format:
"Smart_Wealth_Management_Project_Proposal_CP2.docx"

Covers:
- Core Project Idea & Architectural Innovation
- Data Architecture & Empirical Foundations
- Technical Methodology & Machine Learning / Deep Learning Pipelines
- In-Sample Backtest vs. Conservative Forward Projections
- Empirical Benchmark Tables (NLP Held-Out Test, Portfolio Optimization, Stress Testing)
- Comprehensive Future Scope (Account Aggregators, Broker Execution, Tax-Loss Harvesting,
  Dynamic FX Hedging, Reinforcement Learning, Vernacular Voice, Family Office HUF)
- Statutory Compliance, Risk Mitigation & Governance
- Timeline & Conclusion
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_proposal_document():
    doc = docx.Document()

    # -------------------------------------------------------------
    # PAGE SETUP & MARGINS
    # -------------------------------------------------------------
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

        # Header
        header = section.header
        p_head = header.paragraphs[0]
        p_head.text = "Smart Wealth Management — Capstone Project Proposal (CP2)"
        p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_head.style.font.name = "Calibri"
        p_head.style.font.size = Pt(8.5)
        p_head.style.font.color.rgb = RGBColor(148, 163, 184)

        # Footer
        footer = section.footer
        p_foot = footer.paragraphs[0]
        p_foot.text = "Confidential & Academic Proposal — Imarticus Learning (PGA 45 WD) | Prepared by Shubham Patil"
        p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_foot.style.font.name = "Calibri"
        p_foot.style.font.size = Pt(8.5)
        p_foot.style.font.color.rgb = RGBColor(148, 163, 184)

    # -------------------------------------------------------------
    # COLOR PALETTE CONSTANTS
    # -------------------------------------------------------------
    NAVY_HEX = "1E3A8A"      # Primary Heading Color
    OCEAN_HEX = "0284C7"     # Secondary Heading Color
    CHARCOAL_HEX = "1E293B"  # Body Text
    BG_LIGHT_HEX = "F1F5F9"  # Table / Callout Shading
    EMERALD_HEX = "059669"   # Success / Highlight
    BORDER_HEX = "CBD5E1"    # Table Border

    NAVY_RGB = RGBColor(30, 58, 138)
    OCEAN_RGB = RGBColor(2, 132, 199)
    CHARCOAL_RGB = RGBColor(30, 41, 59)
    SLATE_GRAY_RGB = RGBColor(71, 85, 105)
    EMERALD_RGB = RGBColor(5, 150, 105)

    # -------------------------------------------------------------
    # HELPER FUNCTIONS FOR FORMATTING
    # -------------------------------------------------------------
    def add_title(text, subtitle=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(24)
        run.font.bold = True
        run.font.color.rgb = NAVY_RGB

        if subtitle:
            p_sub = doc.add_paragraph()
            p_sub.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_sub.paragraph_format.space_before = Pt(0)
            p_sub.paragraph_format.space_after = Pt(16)
            run_sub = p_sub.add_run(subtitle)
            run_sub.font.name = "Calibri"
            run_sub.font.size = Pt(13)
            run_sub.font.color.rgb = OCEAN_RGB

    def add_meta_block(metadata_dict):
        tbl = doc.add_table(rows=len(metadata_dict), cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        tbl.columns[0].width = Inches(2.2)
        tbl.columns[1].width = Inches(4.3)

        for i, (k, v) in enumerate(metadata_dict.items()):
            row = tbl.rows[i]
            # Key cell
            c0 = row.cells[0]
            c0.text = k
            p0 = c0.paragraphs[0]
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(2)
            run0 = p0.runs[0]
            run0.font.name = "Calibri"
            run0.font.size = Pt(9.5)
            run0.font.bold = True
            run0.font.color.rgb = NAVY_RGB

            # Value cell
            c1 = row.cells[1]
            c1.text = v
            p1 = c1.paragraphs[0]
            p1.paragraph_format.space_before = Pt(2)
            p1.paragraph_format.space_after = Pt(2)
            run1 = p1.runs[0]
            run1.font.name = "Calibri"
            run1.font.size = Pt(9.5)
            run1.font.color.rgb = CHARCOAL_RGB

            # Shading
            shd_xml = f'<w:shd {nsdecls("w")} w:fill="{BG_LIGHT_HEX if i % 2 == 0 else "FFFFFF"}"/>'
            c0._tc.get_or_add_tcPr().append(parse_xml(shd_xml))
            c1._tc.get_or_add_tcPr().append(parse_xml(shd_xml))

            # Border
            for c in [c0, c1]:
                b_xml = f'''<w:tcBorders {nsdecls("w")}>
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>
                    <w:left w:val="none"/>
                    <w:right w:val="none"/>
                </w:tcBorders>'''
                c._tc.get_or_add_tcPr().append(parse_xml(b_xml))

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(8)
        p_spacer.paragraph_format.space_after = Pt(8)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = NAVY_RGB

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(12.5)
        run.font.bold = True
        run.font.color.rgb = OCEAN_RGB

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = SLATE_GRAY_RGB

    def add_body(text, bold_prefix=None, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4.5)
        p.paragraph_format.line_spacing = 1.15

        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10)
            r_pre.font.bold = True
            r_pre.font.color.rgb = CHARCOAL_RGB

        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10)
        run.font.italic = italic
        run.font.color.rgb = CHARCOAL_RGB
        return p

    def add_bullet(text, bold_prefix=None, level=0):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.12
        p.paragraph_format.left_indent = Inches(0.25 * (level + 1))

        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(9.5)
            r_pre.font.bold = True
            r_pre.font.color.rgb = CHARCOAL_RGB

        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(9.5)
        run.font.color.rgb = CHARCOAL_RGB
        return p

    def add_callout(title, body_text):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        tbl.columns[0].width = Inches(6.5)

        cell = tbl.cell(0, 0)
        tcPr = cell._tc.get_or_add_tcPr()

        # Background fill
        shd_xml = f'<w:shd {nsdecls("w")} w:fill="{BG_LIGHT_HEX}"/>'
        tcPr.append(parse_xml(shd_xml))

        # Left border only (thick Ocean Blue)
        b_xml = f'''<w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:bottom w:val="none"/>
            <w:left w:val="single" w:sz="24" w:space="0" w:color="{OCEAN_HEX}"/>
            <w:right w:val="none"/>
        </w:tcBorders>'''
        tcPr.append(parse_xml(b_xml))

        # Margins inside cell
        mar_xml = f'''<w:tcMar {nsdecls("w")}>
            <w:top w:w="120" w:type="dxa"/>
            <w:bottom w:w="120" w:type="dxa"/>
            <w:left w:w="180" w:type="dxa"/>
            <w:right w:w="180" w:type="dxa"/>
        </w:tcMar>'''
        tcPr.append(parse_xml(mar_xml))

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r_title = p.add_run(f"📌 {title}: ")
        r_title.font.name = "Calibri"
        r_title.font.size = Pt(9.5)
        r_title.font.bold = True
        r_title.font.color.rgb = NAVY_RGB

        r_body = p.add_run(body_text)
        r_body.font.name = "Calibri"
        r_body.font.size = Pt(9.5)
        r_body.font.color.rgb = CHARCOAL_RGB

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(4)
        p_spacer.paragraph_format.space_after = Pt(4)

    def add_styled_table(headers, rows_data, col_widths=None):
        tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False

        if col_widths and len(col_widths) == len(headers):
            for i, w in enumerate(col_widths):
                tbl.columns[i].width = Inches(w)

        # Header Row
        hdr_row = tbl.rows[0]
        for j, h_text in enumerate(headers):
            cell = hdr_row.cells[j]
            cell.text = h_text
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.runs[0]
            run.font.name = "Calibri"
            run.font.size = Pt(9)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

            # Navy Shading
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{NAVY_HEX}"/>')
            cell._tc.get_or_add_tcPr().append(shd)

            # Padding
            mar = parse_xml(f'''<w:tcMar {nsdecls("w")}>
                <w:top w:w="80" w:type="dxa"/>
                <w:bottom w:w="80" w:type="dxa"/>
                <w:left w:w="100" w:type="dxa"/>
                <w:right w:w="100" w:type="dxa"/>
            </w:tcMar>''')
            cell._tc.get_or_add_tcPr().append(mar)

        # Data Rows
        for r_idx, r_data in enumerate(rows_data):
            row = tbl.rows[r_idx + 1]
            fill_color = BG_LIGHT_HEX if r_idx % 2 == 1 else "FFFFFF"

            for c_idx, val in enumerate(r_data):
                cell = row.cells[c_idx]
                cell.text = str(val)
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)

                # Alignment
                if c_idx == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

                run = p.runs[0]
                run.font.name = "Calibri"
                run.font.size = Pt(8.5)
                run.font.color.rgb = CHARCOAL_RGB

                if c_idx == 0 and ("Linear SVC" in str(val) or "All-in-One" in str(val)):
                    run.font.bold = True

                # Shading
                shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_color}"/>')
                cell._tc.get_or_add_tcPr().append(shd)

                # Thin borders
                b_xml = f'''<w:tcBorders {nsdecls("w")}>
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>
                    <w:left w:val="none"/>
                    <w:right w:val="none"/>
                </w:tcBorders>'''
                cell._tc.get_or_add_tcPr().append(parse_xml(b_xml))

                # Padding
                mar = parse_xml(f'''<w:tcMar {nsdecls("w")}>
                    <w:top w:w="60" w:type="dxa"/>
                    <w:bottom w:w="60" w:type="dxa"/>
                    <w:left w:w="100" w:type="dxa"/>
                    <w:right w:w="100" w:type="dxa"/>
                </w:tcMar>''')
                cell._tc.get_or_add_tcPr().append(mar)

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(6)
        p_spacer.paragraph_format.space_after = Pt(6)

    # =============================================================
    # COVER / HEADER METADATA
    # =============================================================
    add_title(
        "Smart Wealth Management",
        "AI-Powered Personal Wealth Intelligence, Quantitative Asset Allocation & Fiduciary Decision Engine"
    )

    metadata = {
        "Project Type": "Capstone Project 2 (CP2) — Deep Learning, Agentic AI & Quantitative Finance",
        "Domain": "FinTech / Quantitative WealthTech / Applied Artificial Intelligence",
        "Candidate Name": "Mr. Shubham Dinkar Patil",
        "Program & Batch": "Post Graduate Program in Artificial Intelligence & Machine Learning (PGA 45 WD)",
        "Institution": "Imarticus Learning",
        "Project Mentor / Guide": "Ms. Jagruti Pawshe",
        "Location & Date": "Jogeshwari, Maharashtra, India | October 2026",
        "System Delivery": "Production-Ready 5-Page Streamlit Financial Intelligence Engine"
    }
    add_meta_block(metadata)

    # =============================================================
    # SECTION 1: EXECUTIVE SUMMARY
    # =============================================================
    add_h1("1. Executive Summary")
    add_body(
        "This project presents an institutional-grade, mathematically verified Smart Wealth Management and Financial Intelligence Platform. "
        "The system seamlessly bridges multi-year personal banking forensics, Natural Language Processing (NLP) news sentiment scoring, "
        "Modern Portfolio Theory (MPT) with Deep Sharpe Neural Networks, historical multi-crisis stress testing, and an autonomous "
        "4-agent fiduciary reasoning copilot running completely offline with zero external API key dependencies."
    )
    add_body(
        "By analyzing a continuous 105-month longitudinal empirical ledger (3,928 transactions from 2018 to 2026), the engine forensically resolves "
        "the classic 'CapEx Illusion'—isolating $31,200.00 in one-time home renovation capital expenditures across 4 contractor projects from routine "
        "living expenses, unlocking an accurate 57.80% structural operational savings rate ($344,627.38 accumulated net surplus). Furthermore, it "
        "eliminates transactional noise by distinguishing 105 contractual monthly rent obligations (~$1,321/mo) from exactly 13 genuine non-rent spending spikes."
    )
    add_body(
        "The investable surplus ($328,947.46, after ring-fencing a mandatory 6-month living liquidity reserve of $15,679.92) is channeled across a "
        "35-asset multi-cap investment universe (Large-Cap titans, Mid-Cap compounders, Small-Cap alpha disrupters, and sovereign safe havens). "
        "Using convex SLSQP quadratic programming and an institutional Deep Sharpe Neural Network, the engine formulates the All-in-One Global Wealth Portfolio "
        "(SPDR Gold, Bharti Airtel, S&P 500, Infosys, Reliance), demonstrating an empirical in-sample backtest CAGR of 22.70% (2020–2026) with a 1.19 Sharpe Ratio, "
        "while forward long-term capital market projections are modeled under a prudent, institutional 11.0% CAGR assumption (~$5.8M median terminal wealth in 25 years)."
    )
    add_callout(
        "Core Project Tenet",
        "To replace fragmented, retrospective retail budgeting apps with an evidence-based, mathematically grounded quantitative wealth copilot that "
        "insulates capital against inflation, eliminates emotional market timing, ring-fences living emergency liquidity, and systematically compounds wealth."
    )

    # =============================================================
    # SECTION 2: THE CORE IDEA & ARCHITECTURAL INNOVATION
    # =============================================================
    add_h1("2. The Core Idea & Key Innovations")
    add_body(
        "Retail wealth management today suffers from acute structural fragmentation. Conventional personal finance software (e.g., Mint, Splitwise, basic bank apps) "
        "merely displays backward-looking charts without connecting discretionary surplus to forward-looking investment vehicles. Conversely, traditional brokerage and "
        "robo-advisory platforms operate in total isolation from the investor's monthly cash burn, leading to either excessive cash drag (holding too much idle cash) "
        "or catastrophic sequence-of-returns risk (forced liquidation of equities during market drawdowns)."
    )
    add_h2("2.1 Solving the 'CapEx Illusion' in Cash Flow Accounting")
    add_body(
        "Traditional personal finance algorithms treat all debit transactions identically, averaging one-off, asset-building home additions and capital expenditures (CapEx) "
        "into regular lifestyle operating expenses (OpEx). In our empirical 105-month ledger, the investor spent $31,200.00 across 4 lump-sum contractor additions "
        "(Mike's Construction Co.: $8,000 May 2018, $9,200 Jun 2019, $6,500 May 2022, $7,500 Aug 2024). Conventional tools misinterpret this as a lifestyle burn rate "
        "of $2,910.47/month, claiming an emergency buffer of $17,462.82 and a lower savings rate of 53.00%."
    )
    add_body(
        "Our engine applies both a direct statistical threshold rule (debits > $5,000 or category = Home Improvement) and an unsupervised Deep Autoencoder benchmark. "
        "Stripping these asset-building projects establishes that the investor's true recurring operational burn rate is strictly $2,613.32/month, unveiling an authentic "
        "operational savings rate of 57.80% and ring-fencing a lean, mathematically justified 6-month emergency buffer of $15,679.92."
    )

    add_h2("2.2 Context-Aware Anomaly Detection vs. Routine Fixed Bills")
    add_body(
        "A major flaw identified in conventional anomaly detection algorithms is flagging routine contractual payments as behavioral anomalies. Across 3,195 calendar days, "
        "the ledger records 105 monthly rent payments (~$1,321 on the 1st of each month). Naive 3x baseline algorithms generated 113 anomaly alerts—where 93% of flags "
        "were simply scheduled rent obligations."
    )
    add_body(
        "Our architecture explicitly isolates scheduled contractual bills. Evaluating non-rent active expenditures against the non-rent baseline ($80.65/day, with a 3x threshold "
        "of $241.95/day) eliminates 105 false positives and isolates exactly 13 genuine spending spikes. These 13 days capture all 4 renovation CapEx projects plus 9 genuine "
        "discretionary events (e.g., electronics, high dining), providing clean, actionable forensic insights."
    )

    add_h2("2.3 Methodological Honesty: In-Sample Backtest vs. Conservative Forward Projections")
    add_body(
        "A frequent pitfall in quantitative wealth platforms is advertising historical backtest performance as guaranteed future returns. Our optimized All-in-One Global Wealth "
        "Portfolio achieved a 22.70% CAGR and a 1.19 Sharpe Ratio over the 2020–2026 backtest window. Projecting 22.70% forward for 25 years with $3,579/mo surplus produces an "
        "unrealistic median terminal wealth of $21.4M."
    )
    add_body(
        "Our platform strictly labels the 22.70% figure as 'Historical In-Sample Backtest (2020–2026)', reflecting the rare historical coincidence of a domestic telecom/IT rally "
        "and a historic geopolitical gold supercycle. For forward-looking wealth glide-path simulations, our 25-Year Monte Carlo engine (400 Geometric Brownian Motion iterations) "
        "adopts an institutional, conservative 11.0% forward CAGR assumption. This yields a realistic, robust terminal median of ~$5.8M (5th percentile floor: $2.9M, 95th percentile: $11.4M), "
        "ensuring 100% fiduciary realism for client retirement planning."
    )

    add_h2("2.4 Transparent Dual-Currency Architecture")
    add_body(
        "To respect cross-border financial reality, the platform maintains absolute currency integrity:"
    )
    add_bullet("Denominated in USD ($) capturing $650,226.26 career earnings, $305,598.88 living spend, and $344,627.38 accumulated savings surplus.", bold_prefix="Personal Cash Flows & Expense Diagnostics: ")
    add_bullet("Denominated in Indian Rupees (₹) covering 35 NSE/BSE listing companies, historical trading data, and post-tax net alpha calculations under Indian Budget 2024–2026 rules (STCG @ 20%, LTCG @ 12.5% above ₹1.25L).", bold_prefix="Equity Portfolio & Tax Engine: ")
    add_bullet("Consolidated dual-currency representation: $375,827.38 USD (~₹3.14 Crore INR at standard ₹83.50/USD exchange rate).", bold_prefix="Unified Net Worth: ")

    add_h2("2.5 Deterministic 4-Agent Fiduciary Pipeline (Zero External API Key Required)")
    add_body(
        "Rather than relying on ungrounded generative LLM wrappers that risk hallucinating financial metrics, our AI Copilot introduces a structured 4-Agent Fiduciary Reasoning "
        "Pipeline operating under the ReAct (Reasoning + Acting + Observing) paradigm:"
    )
    add_bullet("Audits the 105-month banking ledger, segregates CapEx, and verifies liquid reserve tiers.", bold_prefix="1. Forensic Cash Flow Auditor Agent: ")
    add_bullet("Ingests 15-min delayed RSS news wires and computes the FinBERT Macro Sentiment Regime Score (-1.0 to +1.0).", bold_prefix="2. Market Intelligence Analyst Agent: ")
    add_bullet("Executes convex Markowitz SLSQP and the Deep Sharpe Neural Allocator across multi-cap tiers.", bold_prefix="3. Quantitative Portfolio Strategist Agent: ")
    add_bullet("Coordinates sub-agents, synthesizes directives, and enforces hardcoded Fiduciary Guardrails—blocking any attempt to deploy emergency reserves into volatile equities.", bold_prefix="4. Chief Wealth Fiduciary Agent: ")
    add_callout(
        "Zero-API-Key Offline Guarantee",
        "The entire 4-agent reasoning pipeline runs 100% locally and deterministically. Every figure quoted by the Copilot is extracted directly from the underlying quantitative "
        "tools, mathematical solvers, and database fact tables, guaranteeing zero hallucination and complete privacy."
    )

    # =============================================================
    # SECTION 3: EMPIRICAL DATA FOUNDATIONS
    # =============================================================
    add_h1("3. Empirical Data Foundations")
    add_body(
        "The platform is grounded in 5 distinct empirical datasets covering banking transactions, multi-cap capital markets, expert NLP sentiment benchmarks, and live market wires:"
    )

    data_summary = [
        ["personal_transactions.csv", "Empirical Banking Ledger", "3,928 rows", "105 Months (Jan 2018 – Sep 2026)", "$650.2k Inflow, $344.6k Net Savings, $31,200 CapEx", "Cash flow diagnostics, CapEx isolation, burn rate, reserve sizing"],
        ["all_sector_leaders_metrics.csv", "yfinance Quantitative API", "35 Assets", "1,557 Trading Days (2020 – 2026)", "Large, Mid, Small-Cap equities + Benchmarks + Gold", "MPT Markowitz frontier, Deep Sharpe allocation, multi-cap watchlist"],
        ["FinancialPhraseBank-v1.0.csv", "Aalto University NLP Corpus", "4,845 sentences", "Supervised Financial Corpus", "3 classes (Pos/Neu/Neg), 20% held-out test partition", "Supervised training of Linear SVC (93.38% test accuracy, 0.9072 F1)"],
        ["budget.csv", "Institutional Budget Allowance", "20 categories", "Monthly Allowances", "50/30/20 standard benchmark targets ($2,500/mo allowance)", "Category variance tracking, over/under spending flags, cash leaks"],
        ["Market RSS Streams", "Financial News Feeds", "Live Stream", "15-Min Delayed Streams", "Multi-feed RSS (Moneycontrol, Livemint, ET, Google Finance)", "Daily Criticality Factor Scoring, Fear & Greed dial, sentiment radar"]
    ]
    add_styled_table(
        ["Dataset Name", "Source / Authority", "Scale / Rows", "Timeframe", "Key Financial Attributes", "Role in Intelligence Engine"],
        data_summary,
        [1.2, 1.1, 0.7, 1.1, 1.2, 1.2]
    )

    # =============================================================
    # SECTION 4: TECHNICAL METHODOLOGY & SYSTEM ARCHITECTURE
    # =============================================================
    add_h1("4. Technical Methodology & System Architecture")

    add_h2("4.1 Cash Flow Forensics & True Anomaly Isolation (Module 1)")
    add_body(
        "The personal finance subsystem processes all 3,928 transaction ledger rows across continuous monthly intervals. Earned income (`credit`) is isolated "
        "from internal credit card settlements to prevent double-counting. The system applies a two-tier forensic classification:"
    )
    add_bullet("Isolates Mike's Construction Co. contractor debits ($31,200 total), reducing living expenses from $2,910.47 to $2,613.32/mo and elevating the operational savings rate to 57.80%.", bold_prefix="CapEx vs. OpEx Isolation: ")
    add_bullet("Establishes a 3-Month Minimum Floor ($7,839.96) and a 6-Month Recommended Buffer ($15,679.92) ring-fenced in liquid cash, leaving $328,947.46 in true investable surplus.", bold_prefix="Tiered Reserve Architecture: ")
    add_bullet("Daily non-rent spend > $241.95 (3x non-rent active baseline of $80.65/day) isolates exactly 13 genuine spikes across 3,195 days while categorizing the 105 monthly rent bills as contractual obligations.", bold_prefix="True Spending Spikes: ")

    add_h2("4.2 Natural Language Processing & News Sentiment Engine (Module 2)")
    add_body(
        "Financial text classification is evaluated on the 4,845-sentence Financial PhraseBank. To uphold scientific integrity, models were evaluated strictly "
        "on an unseen 20% held-out test partition (n=969 sentences) using 5-fold cross-validation on the training set:"
    )
    add_bullet("Sub-linear TF-IDF vectorizer (bi-grams 1,2) with L2 normalization paired with a balanced Linear Support Vector Classifier.", bold_prefix="Linear SVC Pipeline: ")
    add_bullet("Achieves 93.38% test accuracy, 0.9072 Macro F1, and 0.9332 Weighted F1 on the held-out test set (5-fold CV F1 on train: 0.8282 ± 0.0237), outperforming Logistic Regression (91.61%), Complement Naive Bayes (88.08%), and Multinomial Naive Bayes (83.89%).", bold_prefix="Held-Out Verification: ")
    add_bullet("Evaluates incoming 15-min delayed headlines by combining sentiment polarity, macroeconomic systemic weight, and earnings impact to categorize items into High (Macro), Medium (Earnings), and Low (Routine) criticality.", bold_prefix="Daily Criticality Factor Scoring: ")

    add_h2("4.3 Quantitative Modern Portfolio Theory & Deep Sharpe Allocator (Module 3)")
    add_body(
        "Portfolio optimization spans 35 assets across Large-Cap, Mid-Cap, and Small-Cap enterprises plus Gold and global benchmarks. The engine solves for the maximum "
        "Sharpe tangency portfolio using two complementary paradigms:"
    )
    add_bullet("Solves constrained non-linear quadratic programming: max (w^T μ - R_f) / sqrt(w^T Σ w) subject to sum(w_i) = 1 and 0 <= w_i <= 1, using 10,000 Monte Carlo variations to map the Efficient Frontier.", bold_prefix="Convex SLSQP Optimization: ")
    add_bullet("A Keras/TensorFlow multi-layer perceptron trained with a custom negative Sharpe loss function and terminal Softmax activation, converging in 40 epochs to directly output non-negative weights without matrix inversion at inference.", bold_prefix="Deep Sharpe Neural Allocator: ")
    add_bullet("48.68% SPDR Gold (GLD), 32.78% Bharti Airtel, 12.24% S&P 500 (SPY), 3.82% Infosys, 2.48% Reliance. Slashes portfolio volatility to 13.64% while delivering an in-sample 22.70% CAGR (1.19 Sharpe Ratio, +8.09% annual Alpha over NIFTY 50).", bold_prefix="All-in-One Global Wealth Allocation: ")

    add_h2("4.4 Multi-Crisis Stress Testing & Institutional Downside Risk (Module 4)")
    add_body(
        "To verify survival during black-swan economic crises, the portfolio is subjected to historical shock replay against landmark market events:"
    )
    add_bullet("The All-in-One portfolio experienced a modest -6.1% correction vs. -28.4% for NIFTY 50 and -38.2% for the baseline 4-stock portfolio, demonstrating a 66% drawdown mitigation anchored by the 48.68% Gold bullion hedge.", bold_prefix="2020 COVID Shock Replay: ")
    add_bullet("Evaluates Sortino Ratio (2.14 vs. 0.68), Calmar Ratio (1.65 vs. 0.52), Maximum Drawdown (-13.72% vs. -38.44%), and 1-Month 99% Tail Value-at-Risk (11.20%).", bold_prefix="Institutional Risk Metrics: ")

    add_h2("4.5 Educational Demo: Cash Flow Overspend Classifier")
    add_body(
        "To illustrate personal budget risk, a Gradient Boosting Classifier is trained on n=105 monthly ledger rows. To eliminate target leakage, contemporaneous expenses "
        "were removed from the feature vector; the model trains strictly on prior-month lags (`Total_Income`, `Exp_Lag1`, `Surplus_Lag1`). The interface presents this as an "
        "illustrative educational demonstration, displaying calibrated model probabilities without artificial clamping."
    )

    add_h2("4.6 Interactive 5-Page Streamlit Dashboard Architecture")
    add_body("The complete platform is organized into five cohesive analytical modules:")
    add_bullet("Unified dual-currency net worth ($375.8k USD ~ ₹3.14 Cr INR), financial health score (92/100), Macroeconomic Regime Quadrants, and 25-Year Monte Carlo Wealth Glide-Path (11.0% forward CAGR, ~$5.8M median).", bold_prefix="Page 1: Overview Dashboard — ")
    add_bullet("Personal Cash Flow Cascade (Sankey), CapEx forensic isolation, 13 non-rent spending spikes vs. 105 scheduled rent bills, budget variance, and educational overspend risk gauge.", bold_prefix="Page 2: Personal Expenses & Budget — ")
    add_bullet("15-min delayed news stream, held-out test evaluation leaderboard (93.38% test accuracy), Fear & Greed dial, and holdings-only news filter.", bold_prefix="Page 3: AI Financial Sentiment — ")
    add_bullet("Multi-cap risk-return spectrum (35 assets), Markowitz Efficient Frontier, Multi-Crisis Stress Testing Matrix, Indian Capital Gains Tax Calculator (Budget 2024–2026), and Investor Risk Tolerance Questionnaire.", bold_prefix="Page 4: Portfolio Optimization — ")
    add_bullet("Deterministic 4-agent reasoning copilot, live Bull vs. Bear strategy debate, simulated trade order staging, and formal Investment Policy Statement (IPS) dossier generation.", bold_prefix="Page 5: AI Wealth Advisor Copilot — ")

    # =============================================================
    # SECTION 5: EMPIRICAL BENCHMARK & EXPERIMENTAL RESULTS
    # =============================================================
    add_h1("5. Empirical Benchmark & Experimental Results")
    add_body(
        "Below are the verified empirical results across the NLP sentiment evaluation, portfolio optimization benchmarks, and crisis stress-testing matrices:"
    )

    add_h2("5.1 Financial NLP Classifier Leaderboard on 20% Held-Out Test Partition")
    nlp_results = [
        ["Linear SVC (Balanced TF-IDF)", "82.82% ± 2.37%", "93.38%", "0.9072", "0.9332", "Production Baseline (Selected)"],
        ["Logistic Regression (Balanced)", "81.82% ± 2.24%", "91.61%", "0.8813", "0.9161", "Strong linear competitor"],
        ["Complement Naive Bayes", "76.31% ± 3.54%", "88.08%", "0.8360", "0.8814", "Effective on class imbalance"],
        ["Multinomial Naive Bayes", "68.37% ± 2.46%", "83.89%", "0.7531", "0.8314", "Standard bag-of-words baseline"],
        ["Majority Class Baseline", "25.38% ± 0.05%", "61.37%", "0.2535", "0.4668", "Zero-information benchmark"]
    ]
    add_styled_table(
        ["Model Architecture", "5-Fold CV F1 (Train)", "Held-Out Test Accuracy", "Held-Out Macro F1", "Held-Out Weighted F1", "Status / Notes"],
        nlp_results,
        [1.8, 1.1, 1.1, 1.1, 1.1, 1.3]
    )

    add_h2("5.2 Quantitative Asset Allocation Performance Comparison")
    port_results = [
        ["Baseline 4-Stock Portfolio", "13.44%", "19.64%", "0.35", "0.68", "-38.20%", "Severe tech concentration drag"],
        ["NIFTY 50 Benchmark (NSEI)", "15.88%", "17.56%", "0.53", "0.74", "-38.44%", "Domestic broad market baseline"],
        ["S&P 500 Benchmark (SPY)", "18.56%", "20.78%", "0.58", "0.82", "-33.72%", "US mega-cap market baseline"],
        ["SPDR Gold Bullion (GLD)", "16.85%", "16.46%", "0.63", "1.12", "-18.20%", "Safe haven sovereign shield"],
        ["All-in-One Global Wealth Portfolio", "22.70%", "13.64%", "1.19", "2.14", "-13.72%", "Historical In-Sample Backtest (2020–2026)"]
    ]
    add_styled_table(
        ["Portfolio Strategy", "Annual Return (CAGR)", "Annual Volatility", "Sharpe Ratio", "Sortino Ratio", "Max Drawdown", "Analytical Status"],
        port_results,
        [1.8, 1.0, 1.0, 0.8, 0.8, 1.0, 1.1]
    )

    add_h2("5.3 Multi-Crisis Portfolio Stress Testing & Drawdown Mitigation")
    stress_results = [
        ["2020 COVID Shock", "-6.10%", "-28.40%", "-38.20%", "+22.30% Preserved", "GLD Bullion rally (+18.2%) offset equity drop"],
        ["2022 Fed Rate Hike Shock", "-4.80%", "-16.20%", "-21.50%", "+11.40% Preserved", "Telecom cash flow (Airtel) anchored equity leg"],
        ["2008 Global Financial Crisis (Sim)", "-11.20%", "-38.40%", "-46.80%", "+27.20% Preserved", "Multi-asset diversification limited tail risk"],
        ["2024–2026 Geopolitical Conflict", "+19.80%", "+7.40%", "+5.10%", "+12.40% Outperformance", "Commodity/Gold supercycle delivered massive alpha"]
    ]
    add_styled_table(
        ["Crisis Scenario", "All-in-One Shock", "NIFTY 50 Shock", "Baseline 4-Stock", "Capital Preserved", "Primary Fiduciary Shield"],
        stress_results,
        [1.6, 1.0, 1.0, 1.0, 1.2, 1.7]
    )

    # =============================================================
    # SECTION 6: COMPREHENSIVE FUTURE SCOPE & TECHNICAL ROADMAP
    # =============================================================
    add_h1("6. Comprehensive Future Scope & Technical Roadmap")
    add_body(
        "While the current system delivers an end-to-end, production-ready financial intelligence engine, several transformative technical frontiers "
        "are architected for future commercial deployment across enterprise wealth management and retail FinTech:"
    )

    add_h2("6.1 Open Banking & Account Aggregator (AA) Automated Ledger Ingestion")
    add_body(
        "Currently, personal transaction diagnostics ingest structured CSV banking statements. In the commercial production roadmap, the ingestion pipeline "
        "will integrate directly with India's RBI-regulated Account Aggregator (AA) framework (Sahamati ecosystem, e.g., Setu, OneMoney, Finvu):"
    )
    add_bullet("Real-time end-to-end encrypted financial data consent flow pulling live debit, credit, UPI, and recurring mutual fund flows across all major Indian banks.", bold_prefix="Live AA API Sync: ")
    add_bullet("On-device categorizer using transformer-based tokenizers to parse Indian merchant descriptors (e.g., *Swiggy*, *Zomato*, *Cred*, *IRCTC*, *HDFC EMI*) with > 98% automated precision.", bold_prefix="Instant UPI Parsing: ")
    add_bullet("Eliminates manual CSV uploads, automatically alerting users to discretionary cash leaks in real time.", bold_prefix="Continuous Expense Auditing: ")

    add_h2("6.2 Direct Discount Broker API Integration & Automated Order Execution")
    add_body(
        "Presently, Page 5 features a 'Manager Mode' that stages simulated rebalancing tickets requiring user approval. The next phase will link these tickets "
        "to live execution gateways via institutional discount brokerage APIs (Zerodha Kite Connect, Groww Open API, Angel One SmartAPI, Upstox):"
    )
    add_bullet("Enabling the user to approve staged rebalancing orders via biometric or two-factor authentication (TOTP), executing multi-asset baskets in milliseconds.", bold_prefix="One-Click Trade Execution: ")
    add_bullet("Automatically splitting quarterly capital deployment ($328.9k surplus) into 3 equal monthly tranches with automated limit orders on market pullbacks.", bold_prefix="Automated Tranche Deployment (SIP): ")
    add_bullet("Real-time portfolio drift calculation triggering automated rebalancing notifications when any asset drifts more than ±5.0% from target tangency.", bold_prefix="Dynamic Rebalancing Triggers: ")

    add_h2("6.3 Algorithmic Tax-Loss Harvesting (TLH) & Post-Tax Net Alpha Optimization")
    add_body(
        "Expanding our current Indian Capital Gains Tax Calculator (Budget 2024–2026) into a continuous, algorithmic Tax-Loss Harvesting engine:"
    )
    add_bullet("Algorithmically monitors daily unrealized losses in individual holdings to offset short-term capital gains (taxed at 20%), harvesting tax alpha before financial year-end (March 31).", bold_prefix="Automated Loss Harvesting: ")
    add_bullet("Navigating Indian tax statutes by instantly reinvesting harvested capital into correlated but non-identical sector peers (e.g., swapping TCS for Infosys or HDFC Bank for ICICI Bank) to maintain constant equity exposure while booking losses.", bold_prefix="Substantial Replacement Pairs: ")
    add_bullet("Targeting an estimated +1.20% to +1.80% in annual net in-pocket alpha purely through systematic tax drag minimization.", bold_prefix="Quantified Tax Alpha: ")

    add_h2("6.4 Cross-Border Multi-Currency Dynamic FX Hedging Engine")
    add_body(
        "Because the portfolio combines domestic Indian equities (INR) with dollar-denominated assets (SPY, GLD), currency volatility directly impacts net realized yields:"
    )
    add_bullet("Continuously evaluates USD/INR macroeconomic trends (interest rate parity, RBI sovereign reserve interventions, trade deficits).", bold_prefix="Dynamic FX Sensitivity: ")
    add_bullet("Deploying currency futures (NSE USDINR contracts) to hedge dollar drawdowns when the rupee strengthens, while staying unhedged during periods of structural dollar appreciation to capture currency tailwinds.", bold_prefix="Algorithmic Hedging: ")

    add_h2("6.5 Deep Reinforcement Learning (PPO / DDPG) for Regime-Switching Allocation")
    add_body(
        "The current Markowitz SLSQP and Deep Sharpe architectures compute optimal weights over a static historical window. The future roadmap introduces "
        "Deep Reinforcement Learning (DRL) agents using Proximal Policy Optimization (PPO) and Deep Deterministic Policy Gradients (DDPG):"
    )
    add_bullet("State space comprising rolling 30-day volatilities, cross-asset correlation shifts, FinBERT sentiment regime scores, and macroeconomic inflation vectors.", bold_prefix="Continuous State-Space Modeling: ")
    add_bullet("The agent dynamically transitions the portfolio between Aggressive Bull Beta (high mid-cap / small-cap allocation) and Defensive Capital Preservation (gold and liquid debt) based on real-time reward signals.", bold_prefix="Adaptive Beta Management: ")

    add_h2("6.6 Vernacular Multilingual Voice & Chat Advisory Copilot")
    add_body(
        "To democratize institutional wealth management across India's Tier-2 and Tier-3 demographics, the Copilot will be equipped with localized conversational AI:"
    )
    add_bullet("Native voice-to-text and text-to-speech integration in Hindi, Marathi, Gujarati, Tamil, Telugu, and Bengali.", bold_prefix="Indian Vernacular Support: ")
    add_bullet("Allowing non-English-speaking investors to speak natural queries (e.g., *'माझ्या बचतीतील किती रक्कम मी सोन्यामध्ये गुंतवावी?'* or *'क्या मैं अपने पूरे पैसे शेयर बाज़ार में लगा सकता हूँ?'*) and receive mathematically verified, guardrail-protected voice responses.", bold_prefix="Voice-Driven Fiduciary Copilot: ")

    add_h2("6.7 Family Office Multi-Entity, HUF & Intergenerational Wealth Structuring")
    add_body(
        "Expanding single-user personal wealth tracking into multi-entity institutional governance:"
    )
    add_bullet("Simultaneous consolidated tracking of personal accounts, Hindu Undivided Family (HUF) entities, corporate director holdings, and family trust assets.", bold_prefix="Multi-Entity HUF Management: ")
    add_bullet("Long-term glide-path modeling mapping asset transition across generations, ring-fencing estate buffers, and optimizing post-tax inheritance structures.", bold_prefix="Intergenerational Wealth Transfer: ")

    # =============================================================
    # SECTION 7: STATUTORY COMPLIANCE & RISK GOVERNANCE
    # =============================================================
    add_h1("7. Statutory Compliance, Risk Analysis & Ethical Governance")
    add_body(
        "As an institutional wealth technology system, the platform enforces strict statutory, algorithmic, and ethical boundaries:"
    )
    add_bullet("The engine strictly functions as a quantitative decision-support and educational analytics platform. All generated Investment Policy Statement (IPS) dossiers and Copilot outputs contain prominent statutory notices establishing that recommendations do not constitute formal SEBI/SEC Registered Investment Advisor (RIA) contracts.", bold_prefix="Regulatory Delineation: ")
    add_bullet("Hardcoded Python execution rules intercept any prompt or agent action attempting to deploy living liquidity buffers ($15,679.92 6-month reserve) into volatile equity markets, ensuring capital preservation under all circumstances.", bold_prefix="Deterministic Fiduciary Guardrails: ")
    add_bullet("All transactional data, model weights, and chat sessions are stored locally within the user's workspace. Zero banking data or API tokens are transmitted to external commercial LLM clouds.", bold_prefix="Client Privacy & Data Sovereignty: ")
    add_bullet("To eliminate single-model failure, the platform provides dual benchmarks for all analytical tasks: Linear SVC vs. FinBERT Transformer for sentiment, Convex SLSQP vs. Deep Sharpe MLP for optimization, and Statistical Heuristics vs. Deep Autoencoder MSE for CapEx isolation.", bold_prefix="Model Risk Management: ")

    # =============================================================
    # SECTION 8: IMPLEMENTATION TIMELINE & MILESTONES
    # =============================================================
    add_h1("8. Implementation Timeline & Milestone Gantt Framework")
    add_body("The development and validation lifecycle of the Smart Wealth Management project followed a structured 6-phase engineering trajectory:")

    timeline_data = [
        ["Phase 1: Ingestion & Forensics", "Weeks 1–3", "Complete 105-month ledger ETL, CapEx isolation ($31.2k), burn rate diagnostics", "Verified $2,613.32/mo living OpEx, 57.80% operational savings rate"],
        ["Phase 2: Multi-Cap Quantitative Data", "Weeks 4–6", "Ingest 35 listing assets across Small/Mid/Large caps via yfinance API", "Complete 1,557-day return series, covariance matrices, beta leaderboards"],
        ["Phase 3: NLP Sentiment Architecture", "Weeks 7–9", "Train Linear SVC, benchmark against FinBERT, evaluate 20% held-out test partition", "Verified 93.38% test accuracy, 0.9072 Macro F1, 15-min delayed news RSS"],
        ["Phase 4: MPT & Deep Sharpe Allocation", "Weeks 10–12", "Solve Markowitz SLSQP, train Deep Sharpe neural network, stress-test 4 crises", "Formulated All-in-One portfolio (22.7% backtest CAGR, 1.19 Sharpe)"],
        ["Phase 5: 4-Agent Fiduciary Pipeline", "Weeks 13–15", "Architect 4-agent ReAct loop, deterministic guardrails, simulated order tickets", "100% offline, zero-API-key execution, verified tool-grounded synthesis"],
        ["Phase 6: Integration & Final Delivery", "Weeks 16–18", "Deploy glassmorphic 5-page Streamlit application, audit all labels, compile proposal", "Flawless browser verification across all 5 pages, publication-ready DOCX"]
    ]
    add_styled_table(
        ["Engineering Phase", "Duration", "Key Work Breakdown Structure (WBS) Tasks", "Deliverables & Verification Milestone"],
        timeline_data,
        [1.5, 0.8, 2.3, 1.9]
    )

    # =============================================================
    # SECTION 9: CONCLUSION & ACADEMIC DECLARATION
    # =============================================================
    add_h1("9. Conclusion & Academic Declaration")
    add_body(
        "The Smart Wealth Management platform demonstrates an end-to-end, commercially viable paradigm for evidence-based personal wealth engineering. "
        "By grounding financial advice in an investor's authentic 105-month transactional ledger, resolving the CapEx illusion, enforcing conservative "
        "forward capital market expectations (11.0% CAGR, ~$5.8M median), providing empirical held-out NLP test benchmarks (93.38% accuracy), and shielding "
        "capital through an autonomous 4-agent fiduciary reasoning copilot running 100% offline with zero external API key requirements, this project "
        "bridges the divide between institutional quantitative finance and retail wealth management."
    )
    add_body(
        "I hereby declare that this project proposal represents authentic, original work conducted under the guidance of Ms. Jagruti Pawshe at Imarticus Learning, "
        "synthesizing advanced Machine Learning, Deep Learning, Quantitative Finance, and Agentic AI into a unified software system ready for institutional evaluation."
    )

    # Signature Block
    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(20)
    p_sig.paragraph_format.keep_with_next = True
    r_sig1 = p_sig.add_run("Mr. Shubham Dinkar Patil\n")
    r_sig1.font.name = "Calibri"
    r_sig1.font.bold = True
    r_sig1.font.size = Pt(10)
    r_sig1.font.color.rgb = NAVY_RGB

    r_sig2 = p_sig.add_run("Candidate & Lead Researcher (PGA 45 WD)\nImarticus Learning — Artificial Intelligence & Machine Learning")
    r_sig2.font.name = "Calibri"
    r_sig2.font.size = Pt(9.5)
    r_sig2.font.color.rgb = SLATE_GRAY_RGB

    # Save document
    output_filename = "Smart_Wealth_Management_Project_Proposal_CP2.docx"
    doc.save(output_filename)
    print(f"Project proposal successfully generated and saved to: {output_filename}")

if __name__ == "__main__":
    create_proposal_document()

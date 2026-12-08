"""
generate_credentials_docx.py
Generates Smart_Wealth_Management_System_Credentials_Guide.docx
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def build_credentials_docx():
    doc = docx.Document()

    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        
        # Header & Footer
        p_h = sec.header.paragraphs[0]
        p_h.text = "Smart Wealth Management — Master System Credentials & User Guide | Shubham Patil"
        p_h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_h.style.font.name = "Calibri"
        p_h.style.font.size = Pt(8.5)
        p_h.style.font.color.rgb = RGBColor(148, 163, 184)
        
        p_f = sec.footer.paragraphs[0]
        p_f.text = "Imarticus Learning (PGA 45 WD) — Capstone Project 2 (CP2)"
        p_f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f.style.font.name = "Calibri"
        p_f.style.font.size = Pt(8.5)
        p_f.style.font.color.rgb = RGBColor(148, 163, 184)

    NAVY = RGBColor(30, 58, 138)
    OCEAN = RGBColor(2, 132, 199)
    CHARCOAL = RGBColor(30, 41, 59)
    NAVY_HEX = "1E3A8A"
    BG_LIGHT = "F1F5F9"

    def set_bg(cell, hex_color):
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))

    # Title
    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_before = Pt(16)
    p_t.paragraph_format.space_after = Pt(4)
    r = p_t.add_run("SMART WEALTH MANAGEMENT")
    r.font.name = "Calibri"
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Master System Credentials & Role-Based Access Control (RBAC) User Guide")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(12)
    r_sub.font.color.rgb = OCEAN

    # Meta box
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_after = Pt(14)
    r_meta = p_meta.add_run(
        "Candidate: Mr. Shubham Dinkar Patil | PGA 45 WD | Imarticus Learning\n"
        "Project Guide: Ms. Jagruti Pawshe | Application URL: http://localhost:8501\n"
        "Version: Enterprise v2.4 (Dual-Perspective RBAC Architecture)"
    )
    r_meta.font.name = "Calibri"
    r_meta.font.size = Pt(9.5)
    r_meta.font.italic = True
    r_meta.font.color.rgb = CHARCOAL

    # Table
    cred_data = [
        ("Role / Persona", "Username", "Password", "RBAC Role", "Supervised Wealth / Capabilities"),
        ("👑 Senior Wealth Advisor (CIO Desk)", "admin\n(or advisor)", "password123\n(or admin)", "ADMIN", "₹4.38 Cr Consolidated AUM\n• Full Firm AUM Desk & User Activity Surveillance\n• Cross-client risk diagnostics & directives dispatcher"),
        ("👤 Rahul Sharma (Private Wealth Client)", "rahul", "password123", "CLIENT", "Liquid-Heavy Conservative Wealth\n• ₹1.26 Cr Net Worth, ₹32.10L Liquid Cash (13.7 mos runway)\n• 10-holding diversified multi-cap equity portfolio"),
        ("👨‍👩‍👧 Amit Kulkarni (Private Wealth Client)", "amit", "password123", "CLIENT", "Levered Real Asset & High-Alpha Wealth\n• ₹1.23 Cr Net Worth, ₹1.64 Cr Wakad flat (₹79.6L equity)\n• ₹84.46L SBI loan, 6 Multibagger stocks (+194% profit)"),
        ("🌱 Self-Service Registered Client", "Dynamic\n(e.g. priya)", "User chosen\n(e.g. priya123)", "CLIENT", "Custom Onboarded User Profile\n• Created via Register New Client Profile tab\n• Isolated ledger, tracked live in Admin surveillance log")
    ]

    tbl = doc.add_table(rows=len(cred_data), cols=5)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths = [Inches(1.8), Inches(1.0), Inches(1.1), Inches(0.8), Inches(2.3)]

    for r_idx, row in enumerate(cred_data):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.width = widths[c_idx]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            if r_idx == 0:
                set_bg(cell, NAVY_HEX)
                r = p.add_run(val)
                r.font.name = "Calibri"
                r.font.size = Pt(9)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                set_bg(cell, BG_LIGHT if r_idx % 2 == 1 else "FFFFFF")
                r = p.add_run(val)
                r.font.name = "Calibri"
                r.font.size = Pt(8.5)
                r.font.color.rgb = CHARCOAL
                if c_idx in [1, 2]:
                    r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Sections
    h1 = doc.add_paragraph()
    r1 = h1.add_run("1. Admin Supervisory Surveillance Engine")
    r1.font.name = "Calibri"
    r1.font.size = Pt(13)
    r1.font.bold = True
    r1.font.color.rgb = NAVY

    p_adm = doc.add_paragraph()
    p_adm.paragraph_format.space_after = Pt(6)
    p_adm.add_run(
        "When logging in as admin / password123, the user enters the Institutional Wealth Supervisory Command Desk (Firm AUM Desk). "
        "The desk provides consolidated balance sheet oversight across ₹4.38 Crores in client assets. "
        "Crucially, the desk features a real-time User Activity & Ingestion Surveillance Audit Log. "
        "This audit trail tracks every client login, registration, bank statement CSV upload (with filename and record count), "
        "and manual transaction addition chronologically. Advisors can also dispatch binding Fiduciary Directives directly to any client."
    )

    h2 = doc.add_paragraph()
    r2 = h2.add_run("2. File Uploading, Processing & Cross-Page Analytics")
    r2.font.name = "Calibri"
    r2.font.size = Pt(13)
    r2.font.bold = True
    r2.font.color.rgb = NAVY

    p_up = doc.add_paragraph()
    p_up.paragraph_format.space_after = Pt(6)
    p_up.add_run(
        "Clients can upload standard bank and UPI statement CSV exports on Page 2 (Personal Expenses). "
        "The automated pipeline detects headers, normalizes dates and currencies, and runs a TF-IDF + Logistic Regression ML classifier "
        "to auto-categorize transactions into Groceries, Dining, Utilities, EMIs, and Investments. "
        "The processed metrics dynamically populate all 5 pages: Overview Dashboard (Net Worth & 3-sec traffic lights), "
        "Personal Expenses (waterfall and 50/30/20 budget gauges), AI Market Sentiment (tactical surplus deployment), "
        "Portfolio Optimization (Markowitz MPT & crash simulator), and the AI Wealth Advisor Copilot."
    )

    h3 = doc.add_paragraph()
    r3 = h3.add_run("3. AI Wealth Advisor Copilot Grounding")
    r3.font.name = "Calibri"
    r3.font.size = Pt(13)
    r3.font.bold = True
    r3.font.color.rgb = NAVY

    p_cop = doc.add_paragraph()
    p_cop.paragraph_format.space_after = Pt(6)
    p_cop.add_run(
        "The AI Wealth Advisor Copilot is strictly fiduciary-grounded. Before reasoning on any prompt, the system injects the active user's "
        "verified financial facts (Net Worth, Monthly Inflow, Monthly Burn Rate, Emergency Runway, Debt/EMI, and Portfolio Holdings) into the prompt context. "
        "Therefore, all affordability and strategy answers are derived strictly from that user's actual figures. "
        "Non-financial questions (cooking recipes, coding scripts, medical advice) are intercepted by strict fiduciary guardrails with zero tolerance."
    )

    filename = "Smart_Wealth_Management_System_Credentials_Guide.docx"
    doc.save(filename)
    print(f"[OK] Generated {filename}")

if __name__ == "__main__":
    build_credentials_docx()

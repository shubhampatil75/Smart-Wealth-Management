"""
Master Orchestrator for Capstone Project 2 (CP2) Final Academic Report
Generates: Smart_Wealth_Manager_CP2_Final_Report.docx
Candidate: Mr. Shubham Dinkar Patil
Program: Post Graduate Program in Data Science & Analytics (PGA 45 WD)
Institute: Imarticus Learning
Guide: Ms. Jagruti Pawshe
"""

import os
import sys
import datetime
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from report_chapters_part1 import (
    add_preliminary_pages,
    build_chapter_1,
    build_chapter_2,
    build_chapter_3,
    build_chapter_4,
    build_chapter_5,
    build_chapter_6
)

from report_chapters_part2 import (
    build_chapter_7,
    build_chapter_8,
    build_chapter_9,
    build_chapter_10,
    build_chapter_11,
    build_chapter_12,
    build_references,
    build_appendices
)

# ---------------------------------------------------------
# STYLING CONSTANTS & COLOR PALETTE
# ---------------------------------------------------------
COLOR_PRIMARY_NAVY = RGBColor(10, 37, 64)       # #0A2540 Deep Navy
COLOR_SECONDARY_BLUE = RGBColor(27, 54, 93)     # #1B365D Classic Slate Blue
COLOR_ACCENT_TEAL = RGBColor(0, 128, 128)       # #008080 Deep Teal
COLOR_DARK_TEXT = RGBColor(44, 62, 80)          # #2C3E50 Charcoal Text
COLOR_MUTED_GRAY = RGBColor(120, 144, 156)      # #78909C Muted Subtitle
COLOR_LIGHT_BG = "F4F7FA"                       # Light gray background for tables
COLOR_CALLOUT_BG = "F0F4F8"                     # Soft ice blue for callouts
COLOR_CALLOUT_BORDER = "0A2540"                 # Border for callouts
HEX_PRIMARY_NAVY = "0A2540"
HEX_WHITE = "FFFFFF"

WORKSPACE_DIR = r"d:\Imarticus Learning- PGA 45\CP2 Project\Smart Wealth Management"
SCREENSHOTS_DIR = os.path.join(WORKSPACE_DIR, "screenshots")
OUTPUT_DOCX_PATH = os.path.join(WORKSPACE_DIR, "Smart_Wealth_Manager_CP2_Final_Report.docx")

fig_counter = 1
tbl_counter = 1

def set_cell_background(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tc_pr.append(tc_mar)

def add_header_footer(doc):
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
        # Header
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Smart Wealth Management | CP2 Capstone Project Report | PGA 45 WD")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = COLOR_MUTED_GRAY
        
        # Footer
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        frun1 = fp.add_run("Imarticus Learning — Post Graduate Program in Data Science & Analytics\t")
        frun1.font.name = "Calibri"
        frun1.font.size = Pt(8.5)
        frun1.font.color.rgb = COLOR_MUTED_GRAY
        
        frun2 = fp.add_run("Candidate: Shubham Dinkar Patil | Guide: Ms. Jagruti Pawshe")
        frun2.font.name = "Calibri"
        frun2.font.size = Pt(8.5)
        frun2.font.color.rgb = COLOR_MUTED_GRAY

def add_heading_1(doc, text, page_break=True):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY_NAVY
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = COLOR_SECONDARY_BLUE
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = COLOR_DARK_TEXT
    return p

def add_body_p(doc, text, bold_prefix=None, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_DARK_TEXT
        
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    run.font.color.rgb = COLOR_DARK_TEXT
    return p

def add_bullet_p(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_DARK_TEXT
        
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    run.font.color.rgb = COLOR_DARK_TEXT
    return p

def add_callout(doc, text, title="KEY ARCHITECTURAL INSIGHT"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, COLOR_CALLOUT_BG)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{COLOR_CALLOUT_BORDER}"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tc_pr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    
    r_title = p.add_run(f"[{title}]\n")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(10)
    r_title.font.bold = True
    r_title.font.color.rgb = COLOR_PRIMARY_NAVY
    
    r_text = p.add_run(text)
    r_text.font.name = "Calibri"
    r_text.font.size = Pt(10.5)
    r_text.font.italic = True
    r_text.font.color.rgb = COLOR_DARK_TEXT
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)

def add_styled_table(doc, headers, rows_data, col_widths=None, caption=None):
    global tbl_counter
    if caption:
        cp = doc.add_paragraph()
        cp.paragraph_format.space_before = Pt(8)
        cp.paragraph_format.space_after = Pt(3)
        cp.paragraph_format.keep_with_next = True
        c_run = cp.add_run(f"Table {tbl_counter}: {caption}")
        c_run.font.name = "Calibri"
        c_run.font.size = Pt(10)
        c_run.font.bold = True
        c_run.font.color.rgb = COLOR_PRIMARY_NAVY
        tbl_counter += 1

    tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        set_cell_background(hdr_cells[i], HEX_PRIMARY_NAVY)
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        for r in p.runs:
            r.font.name = "Calibri"
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

    # Data Rows
    for r_idx, row_values in enumerate(rows_data):
        row_cells = tbl.rows[r_idx + 1].cells
        bg_col = COLOR_LIGHT_BG if (r_idx % 2 == 1) else HEX_WHITE
        for c_idx, val in enumerate(row_values):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_col)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=120, right=120)
            p = row_cells[c_idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            if str(val).replace('.', '', 1).replace('%', '', 1).replace('₹', '', 1).replace('-', '', 1).isdigit():
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Calibri"
                r.font.size = Pt(9.5)
                r.font.color.rgb = COLOR_DARK_TEXT

    if col_widths and len(col_widths) == len(headers):
        for row in tbl.rows:
            for c_idx, w in enumerate(col_widths):
                row.cells[c_idx].width = Inches(w)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)
    return tbl

def add_figure(doc, image_filename, caption, width_inches=6.0):
    global fig_counter
    img_path = os.path.join(SCREENSHOTS_DIR, image_filename)
    if not os.path.exists(img_path):
        img_path = os.path.join(WORKSPACE_DIR, image_filename)
    
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run()
        run.add_picture(img_path, width=Inches(width_inches))
        
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(2)
        cp.paragraph_format.space_after = Pt(10)
        c_run = cp.add_run(f"Figure {fig_counter}: {caption}")
        c_run.font.name = "Calibri"
        c_run.font.size = Pt(9.5)
        c_run.font.italic = True
        c_run.font.bold = True
        c_run.font.color.rgb = COLOR_SECONDARY_BLUE
        fig_counter += 1
    else:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(f"[Figure {fig_counter}: {caption} — Image asset {image_filename} not found]")
        run.font.italic = True
        run.font.color.rgb = RGBColor(180, 0, 0)
        fig_counter += 1

def generate_report():
    print("Initializing document...")
    doc = docx.Document()
    
    # Configure document properties
    add_header_footer(doc)
    
    args = (
        doc,
        add_heading_1,
        add_heading_2,
        add_heading_3,
        add_body_p,
        add_bullet_p,
        add_callout,
        add_styled_table,
        add_figure
    )
    
    print("Generating Preliminary Pages...")
    add_preliminary_pages(*args)
    
    print("Generating Chapter 1: Introduction...")
    build_chapter_1(*args)
    
    print("Generating Chapter 2: Literature Review...")
    build_chapter_2(*args)
    
    print("Generating Chapter 3: System Requirements...")
    build_chapter_3(*args)
    
    print("Generating Chapter 4: System Architecture & Methodology...")
    build_chapter_4(*args)
    
    print("Generating Chapter 5: Dataset Collection, Profiles & Data Dictionaries...")
    build_chapter_5(*args)
    
    print("Generating Chapter 6: Exploratory Data Analysis (EDA)...")
    build_chapter_6(*args)
    
    print("Generating Chapter 7: Data Preprocessing & Feature Engineering...")
    build_chapter_7(*args)
    
    print("Generating Chapter 8: Model Development & Implementation...")
    build_chapter_8(*args)
    
    print("Generating Chapter 9: Model Evaluation & Optimization...")
    build_chapter_9(*args)
    
    print("Generating Chapter 10: Application Architecture & UI Development (Screenshots)...")
    build_chapter_10(*args)
    
    print("Generating Chapter 11: Results and Discussion...")
    build_chapter_11(*args)
    
    print("Generating Chapter 12: Conclusion and Future Scope...")
    build_chapter_12(*args)
    
    print("Generating References...")
    build_references(*args)
    
    print("Generating Appendices...")
    build_appendices(*args)
    
    print(f"Saving compiled document to: {OUTPUT_DOCX_PATH}...")
    doc.save(OUTPUT_DOCX_PATH)
    file_size_mb = os.path.getsize(OUTPUT_DOCX_PATH) / (1024 * 1024)
    print(f"SUCCESS! Master Capstone Project Report successfully created: {OUTPUT_DOCX_PATH} ({file_size_mb:.2f} MB)")

if __name__ == "__main__":
    generate_report()

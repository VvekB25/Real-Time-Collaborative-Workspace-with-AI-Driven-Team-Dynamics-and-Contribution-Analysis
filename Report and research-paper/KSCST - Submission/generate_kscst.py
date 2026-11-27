"""
Generate KSCST SPP 50th Series Project Proposal for CollabLens
Outputs:
  01_CollabLens_AI_Collaborative_Workspace.docx  (Main Project Proposal)
  02_CollabLens_Declaration_Endorsement.docx      (Declaration + Endorsement)
  03_CollabLens_Processing_Fee.docx               (Processing Fee Details)
"""

import os, sys, copy, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

OUTPUT_DIR = r"c:\Users\V Manish\Desktop\Real-Time Collaborative Workspace with AI-Driven Team Dynamics and Contribution Analysis\collab-lens\research-paper\KSCST-Submission"
IMG_DIR = os.path.join(OUTPUT_DIR, "diagrams")
os.makedirs(IMG_DIR, exist_ok=True)

# ============================================================
# Utility functions
# ============================================================

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}></w:tcBorders>')
    for edge, val in kwargs.items():
        element = parse_xml(
            f'<w:{edge} {nsdecls("w")} w:val="{val.get("val","single")}" '
            f'w:sz="{val.get("sz","4")}" w:space="0" w:color="{val.get("color","000000")}"/>'
        )
        tcBorders.append(element)
    tcPr.append(tcBorders)

def add_para(doc, text, bold=False, italic=False, size=11, align=None, space_after=6, space_before=0, font='Times New Roman', color=None, indent=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    if italic: run.italic = True
    run.font.size = Pt(size)
    run.font.name = font
    if color:
        run.font.color.rgb = RGBColor(*color)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if indent:
        p.paragraph_format.first_line_indent = Cm(indent)
    return p, run

def add_multi_run_para(doc, runs_data, align=None, space_after=6, space_before=0):
    """runs_data: list of (text, bold, italic, size, font)"""
    p = doc.add_paragraph()
    for text, bold, italic, size, font_name in runs_data:
        run = p.add_run(text)
        run.bold = bold
        if italic: run.italic = True
        run.font.size = Pt(size)
        run.font.name = font_name
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    return p

def set_table_font(table, size=10, font_name='Times New Roman'):
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(size)
                    run.font.name = font_name

def set_narrow_margins(doc):
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

# ============================================================
# DIAGRAMS
# ============================================================

def draw_box(ax, x, y, w, h, text, color='#3498DB', tc='white', fs=8):
    box = FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                         facecolor=color, edgecolor='#2C3E50', linewidth=1.2)
    ax.add_patch(box)
    lines = text.split('\n')
    for i, line in enumerate(lines):
        off = (i - (len(lines)-1)/2) * fs * 0.016
        ax.text(x, y - off, line, ha='center', va='center', fontsize=fs, color=tc, fontweight='bold', family='sans-serif')

def draw_arrow(ax, x1, y1, x2, y2, c='#2C3E50'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color=c, lw=1.5))


def gen_system_architecture():
    fig, ax = plt.subplots(1, 1, figsize=(8, 5.5))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis('off')
    ax.text(5, 6.7, 'System Architecture – CollabLens', ha='center', fontsize=13, fontweight='bold', family='sans-serif')

    # Client Tier
    r = FancyBboxPatch((0.3, 4.8), 9.4, 1.6, boxstyle="round,pad=0.1,rounding_size=0.2",
                       facecolor='#E8F4FD', edgecolor='#2980B9', linewidth=1.5, linestyle='--')
    ax.add_patch(r)
    ax.text(0.7, 6.15, 'Client Tier (Browser)', fontsize=9, fontweight='bold', color='#2980B9', family='sans-serif')
    draw_box(ax, 2, 5.6, 2.2, 0.7, 'React 19 + TS\nVite SPA', '#3498DB')
    draw_box(ax, 5, 5.6, 2, 0.7, 'Socket.IO Client\nReal-time', '#2980B9')
    draw_box(ax, 8, 5.6, 2.2, 0.7, 'WebRTC P2P\nVideo/Audio', '#1ABC9C')

    # Server Tier
    r2 = FancyBboxPatch((0.3, 2.5), 9.4, 1.9, boxstyle="round,pad=0.1,rounding_size=0.2",
                        facecolor='#FDF2E9', edgecolor='#E67E22', linewidth=1.5, linestyle='--')
    ax.add_patch(r2)
    ax.text(0.7, 4.15, 'Server Tier (Node.js)', fontsize=9, fontweight='bold', color='#E67E22', family='sans-serif')
    draw_box(ax, 2, 3.5, 2.2, 0.7, 'Express 5\nREST API', '#E67E22')
    draw_box(ax, 5, 3.5, 2, 0.7, 'Socket.IO Server\nRoom Mgmt', '#D35400')
    draw_box(ax, 8, 3.5, 2.2, 0.7, 'JWT Auth\nMiddleware', '#F39C12')

    # Data & AI Tier
    r3 = FancyBboxPatch((0.3, 0.3), 9.4, 1.8, boxstyle="round,pad=0.1,rounding_size=0.2",
                        facecolor='#F5EEF8', edgecolor='#8E44AD', linewidth=1.5, linestyle='--')
    ax.add_patch(r3)
    ax.text(0.7, 1.85, 'Data & AI Tier', fontsize=9, fontweight='bold', color='#8E44AD', family='sans-serif')
    draw_box(ax, 2, 1.2, 2.2, 0.7, 'MongoDB\nMongoose ODM', '#8E44AD')
    draw_box(ax, 5, 1.2, 2, 0.7, 'Flask ML Service\nPyTorch + NLP', '#9B59B6')
    draw_box(ax, 8, 1.2, 2.2, 0.7, 'HuggingFace\nTransformers', '#7D3C98')

    for x in [2, 5, 8]:
        draw_arrow(ax, x, 5.2, x, 3.9)
        draw_arrow(ax, x, 3.1, x, 1.6)

    plt.tight_layout()
    p = os.path.join(IMG_DIR, 'system_architecture.png')
    plt.savefig(p, dpi=200, bbox_inches='tight', facecolor='white'); plt.close()
    return p


def gen_ml_pipeline():
    fig, ax = plt.subplots(1, 1, figsize=(8, 5.5))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7.5); ax.axis('off')
    ax.text(5, 7.2, 'ML Analysis Pipeline', ha='center', fontsize=13, fontweight='bold', family='sans-serif')

    steps = [
        ('1. Semantic Encoding\n(Sentence-BERT)', '#3498DB'),
        ('2. Sentiment Analysis\n(TextBlob)', '#2ECC71'),
        ('3. Zero-Shot Classification\n(BART-MNLI)', '#E74C3C'),
        ('4. Idea Clustering\n(DBSCAN)', '#F39C12'),
        ('5. Communication Network\n(NetworkX Graph)', '#9B59B6'),
        ('6. Stuck Detection\n(Multi-Signal Temporal)', '#1ABC9C'),
        ('7. Exploration Scoring\n(Shannon Entropy)', '#E67E22'),
        ('8. Contribution Analysis\n(Gini + Quality)', '#2980B9'),
        ('9. Timeline Generation\n(Phase Detection)', '#C0392B'),
        ('10. Report Builder\n(Composite Score)', '#27AE60'),
    ]

    draw_box(ax, 5, 6.8, 3.5, 0.45, 'Session Messages (Input)', '#34495E', fs=9)
    draw_arrow(ax, 5, 6.55, 5, 6.3)

    positions = []
    for i, (label, color) in enumerate(steps):
        col = i % 2
        row = i // 2
        x = 3 + col * 4
        y = 5.9 - row * 1.1
        positions.append((x, y))
        draw_box(ax, x, y, 3, 0.6, label, color, fs=7)

    for i in range(len(positions) - 1):
        x1, y1 = positions[i]; x2, y2 = positions[i+1]
        if i % 2 == 0:
            draw_arrow(ax, x1+1.5, y1, x2-1.5, y2, '#7f8c8d')
        else:
            draw_arrow(ax, x2, y1-0.32, x2, y2+0.32, '#7f8c8d')

    draw_box(ax, 5, 0.3, 3.5, 0.45, 'Comprehensive Report (Output)', '#2C3E50', fs=9)
    draw_arrow(ax, positions[-1][0], positions[-1][1]-0.32, 5, 0.55, '#2C3E50')

    plt.tight_layout()
    p = os.path.join(IMG_DIR, 'ml_pipeline.png')
    plt.savefig(p, dpi=200, bbox_inches='tight', facecolor='white'); plt.close()
    return p


def gen_data_flow():
    fig, ax = plt.subplots(1, 1, figsize=(8, 4.5))
    ax.set_xlim(0, 12); ax.set_ylim(0, 5.5); ax.axis('off')
    ax.text(6, 5.2, 'Real-Time Data Flow', ha='center', fontsize=13, fontweight='bold', family='sans-serif')

    draw_box(ax, 1.5, 3, 2.2, 1.2, 'User Browser\n(React SPA)', '#3498DB', fs=8)
    draw_box(ax, 5, 4.2, 2.2, 0.8, 'Socket.IO\nServer', '#E67E22', fs=8)
    draw_box(ax, 5, 1.8, 2.2, 0.8, 'Express\nREST API', '#E74C3C', fs=8)
    draw_box(ax, 8.5, 4.2, 2, 0.8, 'MongoDB', '#8E44AD', fs=8)
    draw_box(ax, 8.5, 1.8, 2, 0.8, 'Flask ML\nService', '#27AE60', fs=8)
    draw_box(ax, 11, 3, 1.5, 0.8, 'Analysis\nReport', '#2C3E50', fs=7)

    ax.annotate('', xy=(3.8, 4.2), xytext=(2.6, 3.4), arrowprops=dict(arrowstyle='->', color='#2C3E50', lw=1.3))
    ax.text(2.8, 4.0, 'WebSocket', fontsize=6, color='#555', rotation=30, family='sans-serif')
    ax.annotate('', xy=(3.8, 1.8), xytext=(2.6, 2.6), arrowprops=dict(arrowstyle='->', color='#2C3E50', lw=1.3))
    ax.text(2.8, 2.0, 'HTTP/REST', fontsize=6, color='#555', rotation=-25, family='sans-serif')
    draw_arrow(ax, 6.2, 4.2, 7.4, 4.2)
    ax.text(6.5, 4.45, 'Persist', fontsize=6, color='#555', family='sans-serif')
    draw_arrow(ax, 6.2, 1.8, 7.4, 1.8)
    ax.text(6.4, 2.0, 'Analyze', fontsize=6, color='#555', family='sans-serif')
    draw_arrow(ax, 9.5, 1.8, 10.2, 2.6)
    draw_arrow(ax, 9.5, 4.2, 10.2, 3.4)

    plt.tight_layout()
    p = os.path.join(IMG_DIR, 'data_flow.png')
    plt.savefig(p, dpi=200, bbox_inches='tight', facecolor='white'); plt.close()
    return p


def gen_scoring():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
    ax = axes[0]
    cats = ['New Ideas', 'Building', 'Questions', 'Non Off-topic']
    wts = [0.40, 0.30, 0.20, 0.10]
    cols = ['#3498DB', '#2ECC71', '#F39C12', '#E74C3C']
    bars = ax.barh(cats, wts, color=cols, edgecolor='white', height=0.6)
    ax.set_xlim(0, 0.5)
    ax.set_title('Contribution Quality Weights', fontsize=10, fontweight='bold', family='sans-serif')
    ax.set_xlabel('Weight', fontsize=8)
    for b, w in zip(bars, wts):
        ax.text(w+0.01, b.get_y()+b.get_height()/2, f'{w:.0%}', va='center', fontsize=8, fontweight='bold')
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.tick_params(labelsize=8)

    ax2 = axes[1]
    factors = ['Exploration', 'Equity', 'Network\nDensity', 'Stuck\nRecovery', 'Avg Quality']
    wts2 = [0.25, 0.25, 0.20, 0.15, 0.15]
    cols2 = ['#9B59B6', '#1ABC9C', '#E67E22', '#3498DB', '#E74C3C']
    bars2 = ax2.barh(factors, wts2, color=cols2, edgecolor='white', height=0.6)
    ax2.set_xlim(0, 0.35)
    ax2.set_title('Team Health Score Weights', fontsize=10, fontweight='bold', family='sans-serif')
    ax2.set_xlabel('Weight', fontsize=8)
    for b, w in zip(bars2, wts2):
        ax2.text(w+0.005, b.get_y()+b.get_height()/2, f'{w:.0%}', va='center', fontsize=8, fontweight='bold')
    ax2.spines['top'].set_visible(False); ax2.spines['right'].set_visible(False)
    ax2.tick_params(labelsize=8)

    plt.tight_layout()
    p = os.path.join(IMG_DIR, 'scoring_weights.png')
    plt.savefig(p, dpi=200, bbox_inches='tight', facecolor='white'); plt.close()
    return p


def gen_workplan():
    fig, ax = plt.subplots(1, 1, figsize=(8, 3))
    months = ['Month 1\n(Dec)', 'Month 2\n(Jan)', 'Month 3\n(Feb)', 'Month 4\n(Mar)', 'Month 5\n(Apr)']
    tasks = [
        'Literature Review &\nRequirements',
        'System Design &\nBackend Dev',
        'ML Pipeline &\nFrontend Dev',
        'Integration &\nTesting',
        'Evaluation &\nDocumentation'
    ]
    colors = ['#3498DB', '#E67E22', '#2ECC71', '#9B59B6', '#E74C3C']

    for i, (month, task, color) in enumerate(zip(months, tasks, colors)):
        ax.barh(0, 1, left=i, color=color, edgecolor='white', height=0.5)
        ax.text(i+0.5, 0, task, ha='center', va='center', fontsize=7, fontweight='bold', color='white', family='sans-serif')
        ax.text(i+0.5, -0.5, month, ha='center', va='center', fontsize=7, color='#333', family='sans-serif')

    ax.set_xlim(-0.1, 5.1); ax.set_ylim(-0.9, 0.5)
    ax.axis('off')
    ax.set_title('Project Work Plan (5 Months)', fontsize=12, fontweight='bold', family='sans-serif', pad=10)

    plt.tight_layout()
    p = os.path.join(IMG_DIR, 'workplan.png')
    plt.savefig(p, dpi=200, bbox_inches='tight', facecolor='white'); plt.close()
    return p


# ============================================================
# FILE 1: MAIN PROJECT PROPOSAL
# ============================================================

def build_main_proposal(imgs):
    arch_img, ml_img, flow_img, score_img, wp_img = imgs
    doc = Document()
    set_narrow_margins(doc)

    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(4)

    # ===== HEADER =====
    add_para(doc, 'KARNATAKA STATE COUNCIL FOR SCIENCE AND TECHNOLOGY', bold=True, size=13,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, 'Indian Institute of Science campus, Bengaluru – 560 012', size=10,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, 'Telephone: 080 – 23341652, 23348849 || Email: spp@kscst.org.in', size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, 'Website: www.kscst.org.in/spp.html or https://kscst.karnataka.gov.in/en', size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    add_para(doc, 'FORMAT FOR STUDENT PROJECT PROPOSAL FOR THE', bold=True, size=12,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, '50th SERIES OF STUDENT PROJECT PROGRAMME 2026 – 2027', bold=True, size=12,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, '(Celebrating the Golden Jubilee of KSCST\'s flagship Student Project Programme)', italic=True, size=10,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    # ===== PART-A: GENERAL INFORMATION =====
    add_para(doc, 'PART – A: GENERAL INFORMATION', bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER,
             space_before=10, space_after=10)
    add_para(doc, '(Please fill in all details in UPPERCASE LETTERS, except for the Email ID.)', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    # 1. Project Title
    add_para(doc, '1. Project Title:', bold=True, size=11, space_after=2)
    add_para(doc, 'REAL-TIME COLLABORATIVE WORKSPACE WITH AI-DRIVEN TEAM DYNAMICS AND CONTRIBUTION ANALYSIS',
             bold=True, size=11, space_after=8)

    # 2. Keywords
    add_para(doc, '2. Keywords (5–8):', bold=True, size=11, space_after=2)
    add_para(doc, 'REAL-TIME COLLABORATION, ARTIFICIAL INTELLIGENCE, NATURAL LANGUAGE PROCESSING, '
             'TEAM DYNAMICS ANALYSIS, CONTRIBUTION TRACKING, WEBRTC, SOCKET.IO, MACHINE LEARNING',
             size=11, space_after=8)

    # 3. Broad Theme
    add_para(doc, '3. Broad Theme:', bold=True, size=11, space_after=2)
    add_para(doc, 'Theme No.: 4', size=11, space_after=2)
    add_para(doc, 'Theme Name: ARTIFICIAL INTELLIGENCE, DATA SCIENCE AND DIGITAL TECHNOLOGIES', size=11, space_after=2)
    add_para(doc, 'Sub-theme / Focus Area: NATURAL LANGUAGE PROCESSING (NLP) AND GENERATIVE AI; '
             'HUMAN–COMPUTER INTERACTION (HCI); AI, DATA ANALYTICS AND DIGITAL TECHNOLOGIES FOR EDUCATION AND GOVERNANCE',
             size=11, space_after=8)

    # 4. Institution Details
    add_para(doc, '4. Institution Details:', bold=True, size=11, space_after=2)
    add_para(doc, 'Name of Institution: [YOUR INSTITUTION NAME]', size=11, space_after=2)
    add_para(doc, 'Course Name: B.E.', size=11, space_after=2)
    add_para(doc, 'Department Name: COMPUTER SCIENCE AND ENGINEERING', size=11, space_after=2)
    add_para(doc, 'Affiliated University: [YOUR UNIVERSITY NAME / VTU]', size=11, space_after=2)
    add_para(doc, 'District of Your Institution: [DISTRICT]', size=11, space_after=2)
    add_para(doc, 'Complete Postal Address of the Institution with Pin code: [FULL ADDRESS WITH PIN CODE]', size=11, space_after=8)

    # 5. Project Guide Details
    add_para(doc, '5. Project Guide Details:', bold=True, size=11, space_after=2)
    add_para(doc, 'Project Guide Name: Prof. / Dr. [GUIDE NAME]', size=11, space_after=2)
    add_para(doc, 'Project Guide Designation: [DESIGNATION]', size=11, space_after=2)
    add_para(doc, 'Project Guide Department: COMPUTER SCIENCE AND ENGINEERING', size=11, space_after=2)
    add_para(doc, 'Project Guide Email id: [guide@email.com]', size=11, space_after=2)
    add_para(doc, 'Project Guide Mobile Number: [MOBILE NUMBER]', size=11, space_after=8)

    # 6. Student Team Details
    add_para(doc, '6. Student Team Details:', bold=True, size=11, space_after=6)

    tbl = doc.add_table(rows=5, cols=8)
    tbl.style = 'Table Grid'
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ['Sl.\nNo.', 'Passport\nPhoto', 'Name of Student\n(BLOCK LETTERS)', 'USN /\nReg. No.',
               'Degree & Branch\n& Semester', 'Category\n(SC/ST/OBC/\nGeneral)', 'Mobile\nNo.', 'Email Id']
    for i, h in enumerate(headers):
        cell = tbl.rows[0].cells[i]
        cell.text = h
        set_cell_shading(cell, 'D6EAF8')
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(8)
                r.font.name = 'Times New Roman'

    students = [
        ['1.', '[Photo]', 'MR. / MS. [STUDENT 1]\n(TEAM LEADER)', '[USN]', 'Degree: B.E.\nBranch: CSE\nSemester: 8th', '[Category]', '[Mobile]', '[email]'],
        ['2.', '[Photo]', 'MR. / MS. [STUDENT 2]', '[USN]', 'Degree: B.E.\nBranch: CSE\nSemester: 8th', '[Category]', '[Mobile]', '[email]'],
        ['3.', '[Photo]', 'MR. / MS. [STUDENT 3]', '[USN]', 'Degree: B.E.\nBranch: CSE\nSemester: 8th', '[Category]', '[Mobile]', '[email]'],
        ['4.', '[Photo]', 'MR. / MS. [STUDENT 4]', '[USN]', 'Degree: B.E.\nBranch: CSE\nSemester: 8th', '[Category]', '[Mobile]', '[email]'],
    ]
    for r_idx, row_data in enumerate(students):
        for c_idx, val in enumerate(row_data):
            cell = tbl.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(8)
                    r.font.name = 'Times New Roman'

    doc.add_paragraph()

    # 7. SPP Coordinator Details
    add_para(doc, '7. SPP Coordinator Details:', bold=True, size=11, space_after=2)
    add_para(doc, 'SPP Coordinator Name: Prof. / Dr. [SPP COORDINATOR NAME]', size=11, space_after=2)
    add_para(doc, 'SPP Coordinator Designation: [DESIGNATION]', size=11, space_after=2)
    add_para(doc, 'SPP Coordinator Email: [spp.coordinator@institution.edu]', size=11, space_after=2)
    add_para(doc, 'SPP Coordinator Mobile Number: [MOBILE NUMBER]', size=11, space_after=10)

    # ===== PART-B: PROJECT DESCRIPTION =====
    doc.add_page_break()
    add_para(doc, 'PART – B: PROJECT DESCRIPTION', bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER,
             space_before=10, space_after=10)

    # --- B1: Background and Need ---
    add_para(doc, '1. Background and Need of the Project', bold=True, size=11, space_after=4, space_before=6)

    add_para(doc, (
        'Background: Effective team collaboration is a cornerstone of modern software development, education, '
        'and knowledge work. Organizations, universities, and development teams increasingly rely on distributed '
        'collaboration tools to coordinate work across geographical boundaries. The global collaboration software '
        'market is projected to exceed $20 billion by 2027, reflecting the growing demand for effective teamwork platforms.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Existing Scenario: Current collaboration tools such as Slack, Microsoft Teams, and Google Workspace '
        'focus primarily on communication and content sharing. While they excel at facilitating information exchange, '
        'they provide minimal insight into the qualitative dynamics of team interactions—such as whether '
        'contributions are equitable, how ideas flow between members, or when teams become stuck in unproductive patterns.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Problem Statement: There is a significant gap between collaboration tooling and team performance analytics. '
        'Existing analytics solutions operate retrospectively on metrics like commit history and ticket counts, '
        'missing the rich behavioural data embedded in real-time interactions. Educators conducting group assessments, '
        'team leads optimizing productivity, and organizations improving collaborative outcomes lack tools that '
        'capture and analyze the process of collaboration itself.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Need for the Project: A platform that seamlessly integrates real-time collaboration tools (chat, code editor, '
        'whiteboard, video conferencing) with an embedded AI-powered analytics engine can bridge this gap. By analyzing '
        'the semantic content, sentiment, communication patterns, and equity of participation during live sessions, '
        'such a system can provide actionable insights for improving team effectiveness.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Beneficiaries: (i) Educational institutions—for assessing group projects and collaborative learning; '
        '(ii) Software development teams—for improving sprint dynamics and communication; '
        '(iii) Corporate teams—for data-driven team optimization; '
        '(iv) Researchers—studying collective intelligence and group behaviour.'
    ), size=10, space_after=8, indent=0.5)

    # --- B2: Review of Existing Work ---
    add_para(doc, '2. Review of Existing Work', bold=True, size=11, space_after=4, space_before=6)

    add_para(doc, (
        'Existing Technologies: Microsoft Teams and Slack provide real-time messaging and file sharing but lack '
        'analytical capabilities for measuring collaboration quality. GitHub Insights and Jira dashboards offer '
        'retrospective metrics (commit frequency, ticket completion) but do not analyze real-time interaction dynamics.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Research Papers: Woolley et al. (Science, 2010) demonstrated that collective intelligence correlates '
        'with equal turn-taking and social sensitivity rather than individual ability. Reimers & Gurevych (EMNLP, 2019) '
        'introduced Sentence-BERT for computing semantic similarity. Lewis et al. (ACL, 2020) presented BART for '
        'zero-shot text classification. Ester et al. (KDD, 1996) proposed the DBSCAN clustering algorithm.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Shortcomings and Research Gaps: (i) No existing platform combines real-time collaboration tools with '
        'embedded NLP-based team dynamics analysis. (ii) Current analytics are outcome-based (what was produced) '
        'rather than process-based (how the team collaborated). (iii) Stuck detection and collaboration pattern '
        'analysis are not addressed by any commercial tool. (iv) Contribution equity measurement using established '
        'metrics like the Gini coefficient is absent from existing solutions.'
    ), size=10, space_after=8, indent=0.5)

    # --- B3: Problem Statement ---
    add_para(doc, '3. Problem Statement', bold=True, size=11, space_after=4, space_before=6)
    add_para(doc, (
        'To design and develop a real-time collaborative workspace platform that integrates AI-driven natural '
        'language processing to automatically analyze team dynamics, track individual contributions, detect '
        'collaborative deadlocks, measure participation equity, and generate actionable insights for improving '
        'team collaboration effectiveness—addressing the gap between collaborative tooling and data-driven '
        'team performance analytics.'
    ), size=10, space_after=8, indent=0.5)

    # --- B4: Objectives ---
    add_para(doc, '4. Objectives', bold=True, size=11, space_after=4, space_before=6)
    objectives = [
        'To design a three-tier web architecture integrating real-time collaboration tools (chat, code editor, whiteboard, video conferencing) with an AI analytics engine.',
        'To develop a ten-step machine learning pipeline using Sentence-BERT embeddings, zero-shot classification (BART-MNLI), DBSCAN clustering, and graph-theoretic network analysis for holistic team dynamics assessment.',
        'To implement a multi-signal temporal algorithm for detecting collaborative deadlocks (stuck detection) and attributing recovery to specific team members.',
        'To design a contribution equity framework using the Gini coefficient and weighted quality scoring that measures both quantity and quality of individual participation.',
        'To evaluate the system\'s discriminative capability through benchmark scenarios demonstrating accurate characterization of diverse team configurations (balanced, exploratory, dominant-member, stuck-then-recovered).',
        'To validate the platform as a tool for educators, team leads, and organizations to gain data-driven insights into collaborative processes.'
    ]
    for i, obj in enumerate(objectives):
        add_para(doc, f'{i+1}. {obj}', size=10, space_after=3)

    # --- B5: Innovation / Novelty ---
    add_para(doc, '5. Innovation / Novelty', bold=True, size=11, space_after=4, space_before=8)
    add_para(doc, (
        'What is New: CollabLens is the first platform to seamlessly embed a multi-stage NLP analytics engine '
        'within a real-time collaborative workspace. Unlike existing tools that separate collaboration and analytics, '
        'our system captures interaction data during live sessions and processes it through a comprehensive ten-step '
        'ML pipeline immediately upon session completion.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'How is it Different: (i) The stuck detection algorithm uses four weighted signals (semantic similarity spike, '
        'sentiment drop, topic stagnation, message gaps) to identify collaborative deadlocks—a capability absent from '
        'all existing tools. (ii) Zero-shot classification eliminates the need for domain-specific training data, '
        'making the system applicable across diverse contexts. (iii) The Gini coefficient is applied to measure '
        'contribution equity, operationalizing collective intelligence research findings. (iv) Communication network '
        'analysis using graph theory reveals interaction patterns (healthy mesh vs. hub-and-spoke vs. fragmented).'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, (
        'Why is it Innovative: The system bridges Computer-Supported Cooperative Work (CSCW) and AI/NLP by providing '
        'real-time collaboration tools integrated with transformer-based analytics, graph-theoretic network analysis, '
        'information-theoretic exploration scoring, and statistical equity measurement—all in a single unified platform.'
    ), size=10, space_after=8, indent=0.5)

    # --- B6: Proposed Methodology ---
    add_para(doc, '6. Proposed Methodology', bold=True, size=11, space_after=4, space_before=6)
    add_para(doc, (
        'The proposed system follows a three-tier architecture with a React frontend, Node.js real-time server, '
        'and a Python Flask ML service. The methodology encompasses:'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, 'Overall Methodology:', bold=True, size=10, space_after=2)
    methodology_steps = [
        'Phase 1 – Requirements Analysis and Literature Review: Study existing collaboration platforms, collective intelligence research, and NLP techniques.',
        'Phase 2 – System Design and Backend Development: Design the three-tier architecture, implement the Express REST API, Socket.IO real-time server, MongoDB database with six collections, and JWT authentication.',
        'Phase 3 – ML Pipeline and Frontend Development: Implement the ten-step ML pipeline (Sentence-BERT encoding, TextBlob sentiment analysis, BART-MNLI zero-shot classification, DBSCAN clustering, NetworkX graph analysis, stuck detection, Shannon entropy exploration scoring, Gini-based contribution analysis, timeline generation, composite report building). Develop the React frontend with glassmorphism UI.',
        'Phase 4 – Integration and Testing: Integrate all components, implement WebRTC video conferencing, conduct end-to-end testing with benchmark scenarios.',
        'Phase 5 – Evaluation and Documentation: Run benchmark evaluations (balanced team, exploratory, dominant member, stuck-then-recovered), analyze results, document findings.'
    ]
    for step in methodology_steps:
        add_para(doc, f'• {step}', size=10, space_after=3)

    # Insert System Architecture diagram
    add_para(doc, 'System Architecture:', bold=True, size=10, space_after=2, space_before=6)
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_img.add_run()
    run.add_picture(arch_img, width=Inches(5.5))
    add_para(doc, 'Fig. 1: Three-Tier System Architecture of CollabLens', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    # Insert ML Pipeline diagram
    add_para(doc, 'Block Diagram – ML Analysis Pipeline:', bold=True, size=10, space_after=2, space_before=6)
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p_img2.add_run()
    run2.add_picture(ml_img, width=Inches(5.5))
    add_para(doc, 'Fig. 2: Ten-Step Machine Learning Analysis Pipeline', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    # Insert Data Flow diagram
    add_para(doc, 'Data Flow Diagram:', bold=True, size=10, space_after=2, space_before=6)
    p_img3 = doc.add_paragraph()
    p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = p_img3.add_run()
    run3.add_picture(flow_img, width=Inches(5.5))
    add_para(doc, 'Fig. 3: Real-Time Data Flow Between System Components', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    # Insert Scoring diagram
    p_img4 = doc.add_paragraph()
    p_img4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run4 = p_img4.add_run()
    run4.add_picture(score_img, width=Inches(5.5))
    add_para(doc, 'Fig. 4: Contribution Quality and Team Health Score Weights', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    add_para(doc, 'Software/Hardware to be used:', bold=True, size=10, space_after=2, space_before=4)
    sw_items = [
        'Frontend: React 19, TypeScript, Vite, Tailwind CSS 4, Chart.js, Recharts, Framer Motion, Socket.IO Client',
        'Backend: Node.js, Express 5, Socket.IO 4, Mongoose 9 (MongoDB), JWT, bcrypt',
        'ML Service: Python, Flask, PyTorch, HuggingFace Transformers (BART-MNLI), Sentence-BERT (all-MiniLM-L6-v2), scikit-learn (DBSCAN), NetworkX, TextBlob, SciPy, NLTK',
        'Database: MongoDB',
        'Hardware: Standard PC with optional NVIDIA GPU for ML acceleration (CUDA support)'
    ]
    for item in sw_items:
        add_para(doc, f'• {item}', size=10, space_after=2)

    # --- B7: Expected Deliverables ---
    add_para(doc, '7. Expected Deliverables', bold=True, size=11, space_after=4, space_before=8)
    deliverables = [
        'A fully functional web-based real-time collaborative workspace platform (CollabLens)',
        'An AI-powered ML analysis engine with ten analytical modules',
        'Interactive dashboard with data visualizations (charts, heatmaps, network graphs)',
        'Comprehensive team dynamics reports with contribution scoring and equity metrics',
        'WebRTC-based video/audio conferencing module',
        'Real-time collaborative code editor and interactive whiteboard',
        'Benchmark evaluation results demonstrating system effectiveness',
        'Project documentation and user guide'
    ]
    for d in deliverables:
        add_para(doc, f'• {d}', size=10, space_after=2)

    # --- B8: Expected Outcomes and Impact ---
    add_para(doc, '8. Expected Outcomes and Impact', bold=True, size=11, space_after=4, space_before=8)

    add_para(doc, 'Technical Impact:', bold=True, size=10, space_after=2)
    add_para(doc, (
        'Demonstration of a novel integration of transformer-based NLP models (Sentence-BERT, BART-MNLI) with '
        'real-time collaboration tools, establishing a new paradigm for AI-embedded collaborative platforms. '
        'The stuck detection algorithm and Gini-based equity scoring represent novel technical contributions.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, 'Social / Educational Impact:', bold=True, size=10, space_after=2)
    add_para(doc, (
        'Enables educators to objectively assess group collaboration quality rather than relying solely on output. '
        'Promotes equitable participation by making contribution patterns visible. Helps teams identify and overcome '
        'collaborative deadlocks through data-driven insights.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, 'Academic Impact:', bold=True, size=10, space_after=2)
    add_para(doc, (
        'Contributes to the fields of CSCW, collective intelligence, and AI-driven analytics. Provides a validated '
        'experimental framework with benchmark scenarios for evaluating team collaboration quality.'
    ), size=10, space_after=4, indent=0.5)

    add_para(doc, 'Potential Users:', bold=True, size=10, space_after=2)
    add_para(doc, (
        'Educational institutions (Karnataka and beyond), software development teams, corporate organizations, '
        'research groups studying collective intelligence, and hackathon organizers.'
    ), size=10, space_after=8, indent=0.5)

    # --- B9: Relevance ---
    add_para(doc, '9. Relevance', bold=True, size=11, space_after=4, space_before=6)
    relevance = [
        '☑ SDGs (Sustainable Development Goals) – SDG 4: Quality Education; SDG 9: Industry, Innovation and Infrastructure',
        '☑ Digital India',
        '☑ Startup – Platform can be commercialized as an EdTech / HR-Tech SaaS product',
        '☑ Karnataka Priority Sector – IT/Digital Technology sector is a priority for Karnataka',
    ]
    for r in relevance:
        add_para(doc, r, size=10, space_after=2)

    # --- B10: Work Plan ---
    add_para(doc, '10. Work Plan', bold=True, size=11, space_after=4, space_before=8)

    # Work plan table
    wp_tbl = doc.add_table(rows=7, cols=6)
    wp_tbl.style = 'Table Grid'
    wp_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    wp_headers = ['Activity / Task', 'Month 1\n(Dec 2026)', 'Month 2\n(Jan 2027)', 'Month 3\n(Feb 2027)', 'Month 4\n(Mar 2027)', 'Month 5\n(Apr 2027)']
    for i, h in enumerate(wp_headers):
        c = wp_tbl.rows[0].cells[i]
        c.text = h
        set_cell_shading(c, 'D6EAF8')
        for p in c.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.bold = True; r.font.size = Pt(8); r.font.name = 'Times New Roman'

    wp_data = [
        ['Literature Review & Requirements Analysis', '✓', '', '', '', ''],
        ['System Architecture Design', '✓', '✓', '', '', ''],
        ['Backend & Database Development', '', '✓', '✓', '', ''],
        ['ML Pipeline Implementation', '', '✓', '✓', '', ''],
        ['Frontend Development & Integration', '', '', '✓', '✓', ''],
        ['Testing, Evaluation & Documentation', '', '', '', '✓', '✓'],
    ]
    for r_idx, row_data in enumerate(wp_data):
        for c_idx, val in enumerate(row_data):
            cell = wp_tbl.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    r.font.size = Pt(8); r.font.name = 'Times New Roman'

    # Insert Gantt-style diagram
    doc.add_paragraph()
    p_wp = doc.add_paragraph()
    p_wp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_wp = p_wp.add_run()
    run_wp.add_picture(wp_img, width=Inches(5.5))
    add_para(doc, 'Fig. 5: Project Work Plan (Gantt Chart)', italic=True, size=9,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)

    # --- B11: Facilities Available ---
    add_para(doc, '11. Facilities Available', bold=True, size=11, space_after=4, space_before=6)
    facilities = [
        'Computing Laboratory: Computers with internet access, modern browsers',
        'Software: Node.js, Python, MongoDB, VS Code (all open-source/free)',
        'Hardware: PCs with optional NVIDIA GPU for ML inference acceleration',
        'Network: High-speed internet for WebRTC and real-time communication testing',
        'Library: Access to IEEE, ACM, and Springer digital libraries for research papers',
    ]
    for f in facilities:
        add_para(doc, f'• {f}', size=10, space_after=2)

    # --- B12: Major Requirements ---
    add_para(doc, '12. Major Requirements for the Project', bold=True, size=11, space_after=4, space_before=8)
    add_para(doc, 'Software:', bold=True, size=10, space_after=2)
    sw_req = [
        'Node.js (v18+) – Backend runtime',
        'Python (v3.10+) – ML service runtime',
        'MongoDB – Database',
        'React 19 – Frontend framework',
        'PyTorch + HuggingFace Transformers – Deep learning models',
        'VS Code / Any IDE – Development environment',
    ]
    for s in sw_req:
        add_para(doc, f'• {s}', size=10, space_after=2)

    add_para(doc, 'Hardware:', bold=True, size=10, space_after=2)
    add_para(doc, '• PC/Laptop with minimum 8GB RAM, modern CPU (16GB+ and NVIDIA GPU recommended for ML)', size=10, space_after=2)
    add_para(doc, '• Webcam and microphone for WebRTC testing', size=10, space_after=8)

    # --- B13: Budget Estimate ---
    add_para(doc, '13. Budget Estimate', bold=True, size=11, space_after=4, space_before=6)
    add_para(doc, 'Important Note: All software used is open-source and free. The project primarily requires computational '
             'resources and minimal consumables.', italic=True, size=9, space_after=4)

    budget_tbl = doc.add_table(rows=6, cols=3)
    budget_tbl.style = 'Table Grid'
    budget_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    b_headers = ['Sl. No.', 'Item / Subhead', 'Estimated Cost (₹)']
    for i, h in enumerate(b_headers):
        c = budget_tbl.rows[0].cells[i]
        c.text = h
        set_cell_shading(c, 'D6EAF8')
        for p in c.paragraphs:
            for r in p.runs:
                r.bold = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'

    b_data = [
        ['1', 'Cloud hosting / server rental (if needed for testing)', '3,000/-'],
        ['2', 'Domain name / SSL certificate', '1,000/-'],
        ['3', 'Stationery, printing, documentation', '1,500/-'],
        ['4', 'TURN server / WebRTC infrastructure', '2,500/-'],
        ['5', 'Miscellaneous / Contingency', '2,000/-'],
    ]
    for r_idx, row_data in enumerate(b_data):
        for c_idx, val in enumerate(row_data):
            cell = budget_tbl.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9); r.font.name = 'Times New Roman'

    doc.add_paragraph()
    add_para(doc, 'Total Estimated Budget: ₹10,000/-', bold=True, size=11, space_after=8)

    # --- B14: References ---
    add_para(doc, '14. References', bold=True, size=11, space_after=4, space_before=6)
    refs = [
        '[1] A. Woolley, C. Chabris, A. Pentland, N. Hashmi, and T. Malone, "Evidence for a collective intelligence factor in the performance of human groups," Science, vol. 330, no. 6004, pp. 686–688, 2010.',
        '[2] N. Reimers and I. Gurevych, "Sentence-BERT: Sentence embeddings using siamese BERT-networks," in Proc. EMNLP-IJCNLP, 2019, pp. 3982–3992.',
        '[3] M. Lewis et al., "BART: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension," in Proc. ACL, 2020, pp. 7871–7880.',
        '[4] M. Ester, H.-P. Kriegel, J. Sander, and X. Xu, "A density-based algorithm for discovering clusters in large spatial databases with noise," in Proc. KDD, 1996, pp. 226–231.',
        '[5] C. E. Shannon, "A mathematical theory of communication," Bell System Technical Journal, vol. 27, no. 3, pp. 379–423, 1948.',
        '[6] A. A. Hagberg, D. A. Schult, and P. J. Swart, "Exploring network structure, dynamics, and function using NetworkX," in Proc. SciPy, 2008, pp. 11–15.',
        '[7] C. Gini, "Measurement of inequality of incomes," The Economic Journal, vol. 31, no. 121, pp. 124–126, 1921.',
        '[8] Y. Yin et al., "A survey on zero-shot learning," ACM Computing Surveys, vol. 54, no. 3, pp. 1–37, 2021.',
        '[9] I. Fette and A. Melnikov, "The WebSocket protocol," IETF RFC 6455, 2011.',
        '[10] S. Loria, "TextBlob: Simplified text processing," 2020. [Online]. Available: https://textblob.readthedocs.io',
    ]
    for ref in refs:
        add_para(doc, ref, size=9, space_after=2)

    # --- Processing Fee placeholder ---
    doc.add_page_break()
    add_para(doc, 'Processing Fee Payment Details', bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER,
             space_before=10, space_after=6)
    add_para(doc, 'Mode of Payment: ☐ UPI  ☐ NEFT', size=10, space_after=4)
    add_para(doc, 'Transaction / UTR / Reference Number: ____________________________', size=10, space_after=4)
    add_para(doc, 'Date of Payment: ____ / ____ / ____', size=10, space_after=4)
    add_para(doc, 'Amount Paid: ₹1,180/-', size=10, space_after=4)
    add_para(doc, 'Name of Account Holder: ____________________________', size=10, space_after=4)
    add_para(doc, 'Name of Bank (for NEFT): ____________________________', size=10, space_after=4)
    add_para(doc, 'UPI ID Used: ____________________________', size=10, space_after=4)
    add_para(doc, 'Attachment: ☐ Copy of UPI Payment Receipt / NEFT Transaction Receipt enclosed.', size=10, space_after=10)

    # --- Signature section ---
    sig_tbl = doc.add_table(rows=3, cols=2)
    sig_tbl.style = 'Table Grid'
    sig_tbl.rows[0].cells[0].text = '(Name & Signature of\nSPP Coordinator with Seal)'
    sig_tbl.rows[0].cells[1].text = 'Name and signature of the\nProject Guide with Seal:'
    sig_tbl.rows[1].cells[0].text = 'Email id:'
    sig_tbl.rows[1].cells[1].text = 'Email id:'
    sig_tbl.rows[2].cells[0].text = 'Contact No.:'
    sig_tbl.rows[2].cells[1].text = 'Contact No.:'
    set_table_font(sig_tbl, 9)

    # Save
    path = os.path.join(OUTPUT_DIR, '01_CollabLens_AI_Collaborative_Workspace.docx')
    doc.save(path)
    print(f"Saved: {path}")
    return path


# ============================================================
# FILE 2: DECLARATION + ENDORSEMENT
# ============================================================

def build_declaration():
    doc = Document()
    set_narrow_margins(doc)
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)

    # ===== DECLARATION =====
    add_para(doc, 'DECLARATION', bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_para(doc, '(From the Project Team)', size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, '(To be signed by all student members, scanned, and uploaded along with the project proposal)',
             italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    add_para(doc, 'Project Details', bold=True, size=11, space_after=4)
    add_para(doc, 'Title of the Project: REAL-TIME COLLABORATIVE WORKSPACE WITH AI-DRIVEN TEAM DYNAMICS AND CONTRIBUTION ANALYSIS',
             bold=True, size=10, space_after=4)
    add_para(doc, 'Broad Theme: ARTIFICIAL INTELLIGENCE, DATA SCIENCE AND DIGITAL TECHNOLOGIES', size=10, space_after=4)
    add_para(doc, 'Sub-theme / Focus Area: NATURAL LANGUAGE PROCESSING (NLP); HUMAN–COMPUTER INTERACTION (HCI); '
             'AI AND DIGITAL TECHNOLOGIES FOR EDUCATION', size=10, space_after=4)
    add_para(doc, 'Department: COMPUTER SCIENCE AND ENGINEERING', size=10, space_after=4)
    add_para(doc, 'Institution: [YOUR INSTITUTION NAME]', size=10, space_after=8)

    # Declaration text
    declaration_paras = [
        'We, the undersigned members of the above project team, hereby declare that the information furnished in this project proposal is true, complete, and correct to the best of our knowledge and belief.',
        'We further declare that:',
        'The proposed project is our original work and has not been copied, purchased, or submitted previously to any agency or institution for financial assistance or academic evaluation.',
        'We shall execute the project under the guidance of our Project Guide using the facilities available at our institution and maintain the highest standards of academic integrity and professional ethics. We shall abide by the financial and project policies of our institution throughout the execution and completion of the project.',
        'We shall not indulge in plagiarism, fabrication, falsification, manipulation, or misrepresentation of data or results or other project-related information, or inappropriate use of AI tools, including ChatGPT and similar AI-based tools. Any violation shall render the proposal / project liable for rejection or cancellation, and may attract such further action as deemed appropriate by KSCST. We shall promptly inform KSCST, through the Project Guide or the SPP Coordinator, of any changes in the project title, objectives, methodology, or team composition after obtaining the necessary approvals.',
        'We understand that the processing fee of ₹1,180/- (₹1,000/- + 18% GST) has to be paid before submission of the proposal through the Google Form. We certify that the payment details furnished in the proposal are true and verifiable. We also understand that the processing fee is non-transferable and non-refundable, and that proposals submitted without payment or with incorrect, incomplete, or unverifiable payment details are liable to be rejected.',
        'We agree to participate in all stages of the Student Project Programme, including the Mid-term Evaluation, submission of the Synopsis and Final Project Report, and the Annual State-Level Poster Presentation and Exhibition, if selected.',
        'We understand that if the project is sanctioned and the team fails to participate in the Mid-term Evaluation, submit the required reports, or participate in the Annual State-Level Poster Presentation and Exhibition (if selected), KSCST reserves the right to recover the financial assistance released for the project.',
        'We authorize KSCST to use, publish, reproduce, archive, and disseminate the project title, abstract, photographs, videos, and other non-confidential information relating to the project for academic, educational, promotional, reporting, and publication purposes, with due acknowledgement wherever applicable.',
        'We understand that submission of the proposal and payment of the processing fee does not guarantee sponsorship. The decision of KSCST and the Expert Committee regarding evaluation and selection of project proposals shall be final and binding.',
        'We agree that any dispute arising out of the submission of this proposal or participation in the Student Project Programme shall be subject to the exclusive jurisdiction of the competent courts at Bengaluru, Karnataka.',
        'We hereby affirm that we have carefully read and understood all the guidelines, terms, and conditions of the 50th Series Student Project Programme (SPP): 2026–2027, and agree to abide by them.',
    ]
    for para_text in declaration_paras:
        add_para(doc, para_text, size=10, space_after=4, indent=0.5)

    add_para(doc, 'Note: The use of AI tools, including ChatGPT and similar AI-based tools, shall not be used to generate or substitute the core project work, technical content, experimental results, data, analysis, or conclusions. Any use of AI tools for limited assistance, such as language improvement or formatting, shall be appropriately verified by the students and project guide and the students shall remain fully responsible for the accuracy, originality, and authenticity of the submitted work.',
             italic=True, size=9, space_after=10)

    # Student signature table
    add_para(doc, 'Student Details with Signature:', bold=True, size=11, space_after=4)
    s_tbl = doc.add_table(rows=5, cols=5)
    s_tbl.style = 'Table Grid'
    s_headers = ['Sl. No.', 'Name of Student', 'USN / Registration No.', 'Signature', 'Date']
    for i, h in enumerate(s_headers):
        c = s_tbl.rows[0].cells[i]
        c.text = h
        set_cell_shading(c, 'D6EAF8')
        for p in c.paragraphs:
            for r in p.runs:
                r.bold = True; r.font.size = Pt(9); r.font.name = 'Times New Roman'

    for r in range(1, 5):
        s_tbl.rows[r].cells[0].text = f'{r}.'
        s_tbl.rows[r].cells[1].text = '[STUDENT NAME]'
        s_tbl.rows[r].cells[2].text = '[USN]'
    set_table_font(s_tbl, 9)

    doc.add_paragraph()
    # Guide/Coordinator signatures
    sig = doc.add_table(rows=3, cols=2)
    sig.style = 'Table Grid'
    sig.rows[0].cells[0].text = '(Name & Signature of\nSPP Coordinator with Seal)'
    sig.rows[0].cells[1].text = 'Name and signature of the\nProject Guide with Seal:'
    sig.rows[1].cells[0].text = 'Email id:'
    sig.rows[1].cells[1].text = 'Email id:'
    sig.rows[2].cells[0].text = 'Contact No.:'
    sig.rows[2].cells[1].text = 'Contact No.:'
    set_table_font(sig, 9)

    # ===== ENDORSEMENT (new page) =====
    doc.add_page_break()
    add_para(doc, 'ENDORSEMENT', bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_para(doc, '(From the Institution)', size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, '(To be issued on the Institution/Department Letterhead, signed, scanned, and uploaded along with the project proposal)',
             italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    add_para(doc, 'This is to certify that:', bold=True, size=11, space_after=6)
    for i in range(1, 5):
        add_para(doc, f'Mr./Ms. [STUDENT {i} NAME] ____________________________________', size=10, space_after=4)

    add_para(doc, (
        'are bonafide final-year students of the Department of COMPUTER SCIENCE AND ENGINEERING, '
        'pursuing B.E. at [NAME OF THE INSTITUTION].'
    ), size=10, space_after=8, indent=0.5)

    add_para(doc, (
        'The institution has scrutinized and approved this project proposal for submission to the '
        'Karnataka State Council for Science and Technology (KSCST) under the 50th Series Student '
        'Project Programme (SPP): 2026 - 2027.'
    ), size=10, space_after=6, indent=0.5)

    add_para(doc, 'We hereby certify and undertake that:', bold=True, size=10, space_after=4)

    endorsement_points = [
        'The project proposal has been reviewed by the Department and recommended for submission under the appropriate SPP broad theme.',
        'The institution shall provide the necessary laboratory facilities, equipment, software, workshop, computing facilities, infrastructure, and academic guidance required for successful completion of the project.',
        'The Project Guide shall monitor the progress of the project and ensure its timely completion in accordance with the approved objectives and work plan.',
        'The institution shall facilitate the participation of the student team in the Mid-term Evaluation, submission of the Synopsis and Final Project Report, and the Annual State-Level Poster Presentation and Exhibition, if selected.',
        'If the project receives financial assistance from KSCST, the institution shall ensure that the grant is utilized exclusively for the approved project and that all financial and technical requirements prescribed by KSCST are duly complied with and will submit the Utilisation Certificate and Statement of Expenditure after the completion of the project.',
        'If the student team fails to complete the project, submit the required reports, participate in the Mid-term Evaluation, or participate in the Annual State-Level Poster Presentation and Exhibition (if selected), the institution agrees to cooperate with KSCST in recovering the financial assistance released for the project, wherever applicable.',
        'The institution certifies that the information furnished in this proposal is true and correct to the best of its knowledge.',
    ]
    for point in endorsement_points:
        add_para(doc, f'• {point}', size=10, space_after=3)

    doc.add_paragraph()
    add_para(doc, (
        'Institutional Certification: The institution certifies that this proposal has been scrutinized by the '
        'Department and the Institutional SPP Coordinator, and is recommended as one of the officially approved '
        'project proposals of the institution for submission under the KSCST 50th Series Student Project Programme '
        '(SPP): 2026 - 2027.'
    ), bold=True, size=10, space_after=10, indent=0.5)

    # Endorsement signatures
    e_sig = doc.add_table(rows=3, cols=3)
    e_sig.style = 'Table Grid'
    e_sig.rows[0].cells[0].text = '(Name & Signature of\nProject Guide with Seal)'
    e_sig.rows[0].cells[1].text = '(Name & Signature of\nSPP Coordinator with Seal)'
    e_sig.rows[0].cells[2].text = '(Signature of HoD\nwith Seal)'
    e_sig.rows[1].cells[0].text = 'Email id:'
    e_sig.rows[1].cells[1].text = 'Email id:'
    e_sig.rows[1].cells[2].text = 'Email id:'
    e_sig.rows[2].cells[0].text = 'Contact No.:'
    e_sig.rows[2].cells[1].text = 'Contact No.:'
    e_sig.rows[2].cells[2].text = 'Contact No.:'
    set_table_font(e_sig, 9)

    doc.add_paragraph()
    doc.add_paragraph()

    # Principal signature
    p_sig = doc.add_table(rows=3, cols=3)
    p_sig.style = 'Table Grid'
    p_sig.rows[0].cells[0].text = ''
    p_sig.rows[0].cells[1].text = ''
    p_sig.rows[0].cells[2].text = '(Signature of the Principal with Seal)'
    p_sig.rows[1].cells[0].text = ''
    p_sig.rows[1].cells[1].text = ''
    p_sig.rows[1].cells[2].text = 'Email id:'
    p_sig.rows[2].cells[0].text = ''
    p_sig.rows[2].cells[1].text = ''
    p_sig.rows[2].cells[2].text = 'Contact No.:'
    set_table_font(p_sig, 9)

    path = os.path.join(OUTPUT_DIR, '02_CollabLens_Declaration_Endorsement.docx')
    doc.save(path)
    print(f"Saved: {path}")
    return path


# ============================================================
# FILE 3: PROCESSING FEE DETAILS
# ============================================================

def build_processing_fee():
    doc = Document()
    set_narrow_margins(doc)
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)

    add_para(doc, 'KARNATAKA STATE COUNCIL FOR SCIENCE AND TECHNOLOGY', bold=True, size=12,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, 'Indian Institute of Science campus, Bengaluru', size=10,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    add_para(doc, '50th SERIES OF STUDENT PROJECT PROGRAMME (SPP)', bold=True, size=11,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    add_para(doc, 'DETAILS OF PROCESSING FEES MADE THROUGH NEFT / UPI PAYMENT', bold=True, size=12,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

    add_para(doc, 'PAYMENT MADE DETAILS', bold=True, size=11, space_after=6)

    # Project details table
    pj_tbl = doc.add_table(rows=4, cols=3)
    pj_tbl.style = 'Table Grid'
    pj_data = [
        ['TITLE OF THE PROJECT', ':', 'REAL-TIME COLLABORATIVE WORKSPACE WITH AI-DRIVEN TEAM DYNAMICS AND CONTRIBUTION ANALYSIS'],
        ['NAME OF THE TEAM LEADER', ':', '[TEAM LEADER NAME]'],
        ['EMAIL ID', ':', '[team.leader@email.com]'],
        ['CONTACT MOBILE NO.', ':', '[MOBILE NUMBER]'],
    ]
    for r_idx, row_data in enumerate(pj_data):
        for c_idx, val in enumerate(row_data):
            pj_tbl.rows[r_idx].cells[c_idx].text = val
    set_table_font(pj_tbl, 10)

    doc.add_paragraph()

    # Payment details table
    pay_tbl = doc.add_table(rows=8, cols=3)
    pay_tbl.style = 'Table Grid'
    pay_data = [
        ['BANK REF. NO. / UTR NO. / UPI No. (12 digits)', ':', '[ENTER 12-DIGIT UTR/UPI NUMBER]'],
        ['TRANSACTION ID', ':', '[TRANSACTION ID]'],
        ['NAME OF THE SENDER / ACCOUNT HOLDER\nand CONTACT NUMBER', ':', '[NAME] / [CONTACT NUMBER]'],
        ['NAME OF THE BANK', ':', '[BANK NAME]'],
        ['PROCESSING FEES', ':', 'Rs. 1,180/- (Inclusive of 18% GST)'],
        ['DATE OF PAYMENT MADE', ':', '[DD/MM/YYYY]'],
        ['TIME', ':', '[TIME]'],
        ['MODE OF PAYMENT MADE\n(NEFT / UPI, PLEASE SPECIFY)', ':', '[UPI / NEFT]'],
    ]
    for r_idx, row_data in enumerate(pay_data):
        for c_idx, val in enumerate(row_data):
            pay_tbl.rows[r_idx].cells[c_idx].text = val
    set_table_font(pay_tbl, 10)

    doc.add_paragraph()
    doc.add_paragraph()

    # Signature
    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.style = 'Table Grid'
    sig_tbl.rows[0].cells[0].text = '(Name & Signature of\nthe team leader)'
    sig_tbl.rows[0].cells[1].text = '(Name & Signature of\nProject Guide / SPP Co-ordinator / HOD\nwith Seal)'
    set_table_font(sig_tbl, 10)

    doc.add_paragraph()
    doc.add_paragraph()

    # Bank details reference
    add_para(doc, 'BANK ACCOUNT DETAILS OF KSCST', bold=True, size=11, space_after=6, space_before=10)

    bank_tbl = doc.add_table(rows=6, cols=2)
    bank_tbl.style = 'Table Grid'
    bank_data = [
        ['Name and address of the Institution', 'Karnataka State Council for Science and Technology, IISc Campus, Bangalore -560012'],
        ["Account holder's name / Designation", 'Secretary, Karnataka State Council for Science and Technology'],
        ['Bank Account No. & Name of the bank', 'Current A/C No. 0683201000024\nCanara Bank, IISc Campus Branch, Bangalore-560012'],
        ['IFSC Code', 'CNRB0000683'],
        ['MICR Code', '560015023'],
        ['Bank Branch Address', 'Canara Bank, Indian Institute of Science, Bangalore-560012'],
    ]
    for r_idx, row_data in enumerate(bank_data):
        for c_idx, val in enumerate(row_data):
            bank_tbl.rows[r_idx].cells[c_idx].text = val
            if c_idx == 0:
                for p in bank_tbl.rows[r_idx].cells[c_idx].paragraphs:
                    for r in p.runs:
                        r.bold = True
    set_table_font(bank_tbl, 10)

    add_para(doc, 'Note: For finance related queries, please contact KSCST accounts section: '
             '080 – 23341652, 23348849 during office hours between 3.00 pm to 5 pm, '
             'email: finance@kscst.org.in with a copy to spp@kscst.org.in', italic=True, size=9, space_before=8)

    path = os.path.join(OUTPUT_DIR, '03_CollabLens_Processing_Fee.docx')
    doc.save(path)
    print(f"Saved: {path}")
    return path


# ============================================================
# MAIN
# ============================================================

if __name__ == '__main__':
    print("Generating diagrams...")
    img1 = gen_system_architecture()
    img2 = gen_ml_pipeline()
    img3 = gen_data_flow()
    img4 = gen_scoring()
    img5 = gen_workplan()
    print("  All diagrams generated.")

    print("\nBuilding File 1: Main Project Proposal...")
    build_main_proposal([img1, img2, img3, img4, img5])

    print("Building File 2: Declaration & Endorsement...")
    build_declaration()

    print("Building File 3: Processing Fee Details...")
    build_processing_fee()

    print(f"\n✅ All files saved to: {OUTPUT_DIR}")
    print("Files generated:")
    for f in os.listdir(OUTPUT_DIR):
        if f.endswith('.docx'):
            fpath = os.path.join(OUTPUT_DIR, f)
            size = os.path.getsize(fpath)
            print(f"  📄 {f} ({size:,} bytes)")

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_screenshot_rich_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_LIGHT = RGBColor(248, 250, 252)     # Slate 50
    CARD_BG = RGBColor(255, 255, 255)      # White
    CARD_BORDER = RGBColor(226, 232, 240)  # Slate 200
    
    PRIMARY = RGBColor(29, 78, 216)        # Blue 700
    PRIMARY_LIGHT = RGBColor(239, 246, 255)# Blue 50
    ACCENT_TEAL = RGBColor(13, 148, 136)   # Teal 600
    ACCENT_INDIGO = RGBColor(79, 70, 229)  # Indigo 600
    ACCENT_EMERALD = RGBColor(16, 185, 129)# Emerald 500
    
    TEXT_MAIN = RGBColor(15, 23, 42)       # Slate 900
    TEXT_MUTED = RGBColor(100, 116, 139)   # Slate 500
    TEXT_WHITE = RGBColor(255, 255, 255)
    
    DARK_BG = RGBColor(15, 23, 42)
    DARK_CARD = RGBColor(30, 41, 59)
    DARK_BORDER = RGBColor(51, 65, 85)
    
    MEDIA = r"C:\other\Employee-Task-Project-Management\documenation\extracted_media"
    REAL_SCREENSHOTS = r"C:\other\Employee-Task-Project-Management\documenation\real_screenshots"
    
    def set_shape(shape, fill_c, line_c=None, width=1):
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_c
        if line_c:
            shape.line.color.rgb = line_c
            shape.line.width = Pt(width)
        else:
            shape.line.fill.background()

    def add_header(slide, slide_num, category, title):
        # Category
        tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(8.0), Inches(0.3))
        tf_c = tb_cat.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
        p = tf_c.paragraphs[0]
        p.text = category.upper()
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        
        # Title
        tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(9.5), Inches(0.55))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p2 = tf_t.paragraphs[0]
        p2.text = title
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MAIN
        p2.font.name = "Segoe UI"
        
        # Slide Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.4), Inches(0.45), Inches(1.15), Inches(0.38))
        set_shape(badge, PRIMARY_LIGHT, PRIMARY, 1)
        tf_b = badge.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        pb = tf_b.paragraphs[0]
        pb.text = f"{slide_num:02d} / 10"
        pb.alignment = PP_ALIGN.CENTER
        pb.font.size = Pt(10.5)
        pb.font.bold = True
        pb.font.color.rgb = PRIMARY
        pb.font.name = "Segoe UI"

    # ==============================================================
    # SLIDE 1: Title Slide (No "Project Presentation" badge, perfectly balanced)
    # ==============================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg1, DARK_BG)
    
    # Outer Framing Border (No text inside to prevent any text flow collisions)
    frame = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    set_shape(frame, DARK_CARD, DARK_BORDER, 1)
    
    # 1. Main Title (Centered vertically in top section, clean & prominent)
    tb_title = s1.shapes.add_textbox(Inches(1.2), Inches(1.35), Inches(10.9), Inches(0.85))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p_title = tf_title.paragraphs[0]
    p_title.text = "Employee Task & Project Management System"
    p_title.font.size = Pt(30)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_WHITE
    p_title.font.name = "Segoe UI"
    
    # 2. Subtitle
    tb_sub = s1.shapes.add_textbox(Inches(1.2), Inches(2.25), Inches(10.9), Inches(0.45))
    tf_sub = tb_sub.text_frame
    tf_sub.word_wrap = True
    tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = "A Modern Web-Based Application for Agile Task, Sprint & Project Tracking"
    p_sub.font.size = Pt(14)
    p_sub.font.color.rgb = RGBColor(148, 163, 184)
    p_sub.font.name = "Segoe UI"
    
    # 3. Tech Badges (Horizontal Row perfectly spaced)
    badges = [
        ("Laravel 11.x", 1.6),
        ("MongoDB Database", 2.0),
        ("Livewire 3 + Alpine.js", 2.2),
        ("Tailwind CSS", 1.6),
        ("Kanban Workflow", 1.9)
    ]
    cur_x = 1.2
    for b_text, b_w in badges:
        pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cur_x), Inches(2.9), Inches(b_w), Inches(0.38))
        set_shape(pill, RGBColor(30, 58, 138), RGBColor(96, 165, 250), 1)
        tf_p = pill.text_frame
        tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_pill = tf_p.paragraphs[0]
        p_pill.text = b_text
        p_pill.alignment = PP_ALIGN.CENTER
        p_pill.font.size = Pt(10)
        p_pill.font.bold = True
        p_pill.font.color.rgb = RGBColor(224, 242, 254)
        p_pill.font.name = "Segoe UI"
        cur_x += b_w + 0.25

    # 4. Three Feature Cards (Bottom Area: Y=3.60 to 6.25)
    f_cards = [
        ("Centralized Project Hub", "Consolidates company projects, sprint backlogs, and task issues into a unified web workspace."),
        ("Interactive Kanban Flow", "Dynamic drag-and-drop state transitions across To Do, In Progress, Review, and Done stages."),
        ("Multi-Role Portals", "Tailored views and security permissions for Administrators, Project Managers, and Assignees.")
    ]
    card_w = 3.4
    card_gap = 0.35
    for idx, (fc_t, fc_d) in enumerate(f_cards):
        c_left = 1.2 + idx * (card_w + card_gap)
        c_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(c_left), Inches(3.6), Inches(card_w), Inches(2.65))
        set_shape(c_box, RGBColor(15, 23, 42), DARK_BORDER, 1)
        tf_c = c_box.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_right = tf_c.margin_top = Inches(0.25)
        
        p = tf_c.paragraphs[0]
        p.text = fc_t
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = RGBColor(56, 189, 248)
        p.font.name = "Segoe UI"
        
        p_desc = tf_c.add_paragraph()
        p_desc.text = fc_d
        p_desc.font.size = Pt(10.5)
        p_desc.font.color.rgb = RGBColor(148, 163, 184)
        p_desc.font.name = "Segoe UI"
        p_desc.space_before = Pt(8)

    # ==============================================================
    # SLIDE 2: Project Overview & SDLC Model
    # ==============================================================
    s2 = prs.slides.add_slide(blank_layout)
    bg2 = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg2, BG_LIGHT)
    add_header(s2, 2, "Overview & Methodology", "Project Objectives & SDLC Lifecycle Model")
    
    # Left Card: Core Points
    left_c = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.4), Inches(5.6))
    set_shape(left_c, CARD_BG, CARD_BORDER, 1)
    
    hdr_l = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.4), Inches(0.42))
    set_shape(hdr_l, RGBColor(238, 242, 255), None)
    tf_hl = hdr_l.text_frame
    tf_hl.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_hl.paragraphs[0]
    p.text = "  CORE PROJECT OBJECTIVES"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    tf_lc = s2.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.0), Inches(4.9)).text_frame
    tf_lc.word_wrap = True
    
    core_pts = [
        ("Unified Task Management", "Replaces scattered manual sheets with a centralized, searchable platform for all company tasks and issues."),
        ("Sprint & Backlog Tracking", "Allows leads to group issues into active sprints, set milestones, and prioritize urgent deliverables."),
        ("Live Kanban Board", "Delivers visual transparency through an interactive drag-and-drop board powered by Laravel Livewire 3."),
        ("Role-Based Security", "Ensures strict authorization boundaries across Admin, Manager, and Developer accounts.")
    ]
    for idx, (t, d) in enumerate(core_pts):
        pt = tf_lc.paragraphs[0] if idx == 0 else tf_lc.add_paragraph()
        pt.text = f"•  {t}"
        pt.font.bold = True
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = TEXT_MAIN
        pt.font.name = "Segoe UI"
        if idx > 0:
            pt.space_before = Pt(8)
        
        pd = tf_lc.add_paragraph()
        pd.text = d
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_MUTED
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(2)

    # Right Card: SDLC Diagram
    right_c = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.5), Inches(1.35), Inches(6.033), Inches(5.6))
    set_shape(right_c, CARD_BG, CARD_BORDER, 1)
    
    hdr_r = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.5), Inches(1.35), Inches(6.033), Inches(0.42))
    set_shape(hdr_r, RGBColor(245, 243, 255), None)
    tf_hr = hdr_r.text_frame
    tf_hr.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_hr.paragraphs[0]
    p.text = "  SDLC ITERATIVE WATERFALL MODEL"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    img2_p = os.path.join(MEDIA, "image2.png")
    if os.path.exists(img2_p):
        s2.shapes.add_picture(img2_p, Inches(6.7), Inches(1.85), width=Inches(5.633), height=Inches(3.2))
        
    tf_sd = s2.shapes.add_textbox(Inches(6.7), Inches(5.15), Inches(5.633), Inches(1.6)).text_frame
    tf_sd.word_wrap = True
    sd_lines = [
        "1. Requirement Gathering: Evaluated workflow needs, user stories, and features.",
        "2. System Design: Created DFDs, ER models, and responsive Livewire wireframes.",
        "3. Development & Sprints: Built MongoDB schemas, backend APIs, and Kanban UI.",
        "4. Testing & Verification: Verified test cases across user roles and drag-and-drop."
    ]
    for idx, line in enumerate(sd_lines):
        pl = tf_sd.paragraphs[0] if idx == 0 else tf_sd.add_paragraph()
        pl.text = f"✓ {line}"
        pl.font.size = Pt(9.5)
        pl.font.color.rgb = TEXT_MUTED
        pl.font.name = "Segoe UI"
        if idx > 0:
            pl.space_before = Pt(3)

    # ==============================================================
    # SLIDE 3: System Modeling - DFD & Use Case
    # ==============================================================
    s3 = prs.slides.add_slide(blank_layout)
    bg3 = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg3, BG_LIGHT)
    add_header(s3, 3, "System Modeling", "Data Flow Diagram & Use Case Analysis")
    
    # Left: DFD Diagram (image3.jpg)
    d_card1 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.6))
    set_shape(d_card1, CARD_BG, CARD_BORDER, 1)
    
    hdr_d1 = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(0.42))
    set_shape(hdr_d1, RGBColor(238, 242, 255), None)
    tf_d1h = hdr_d1.text_frame
    tf_d1h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_d1h.paragraphs[0]
    p.text = "  DATA FLOW DIAGRAM (DFD LEVEL 0)"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img3_p = os.path.join(MEDIA, "image3.jpg")
    if os.path.exists(img3_p):
        s3.shapes.add_picture(img3_p, Inches(0.95), Inches(1.85), width=Inches(5.3), height=Inches(2.5))
        
    tf_df = s3.shapes.add_textbox(Inches(0.95), Inches(4.5), Inches(5.3), Inches(2.2)).text_frame
    tf_df.word_wrap = True
    df_pts = [
        "External Entities: Admin, Project Manager, Developer, QA Reporter.",
        "Input Data: Login credentials, project setup, task cards, worklogs.",
        "Process Output: Real-time board state, sprint metrics, notifications."
    ]
    for idx, pt in enumerate(df_pts):
        pp = tf_df.paragraphs[0] if idx == 0 else tf_df.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(4)

    # Right: Use Case Diagram (image6.jpg)
    d_card2 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.6))
    set_shape(d_card2, CARD_BG, CARD_BORDER, 1)
    
    hdr_d2 = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(0.42))
    set_shape(hdr_d2, RGBColor(245, 243, 255), None)
    tf_d2h = hdr_d2.text_frame
    tf_d2h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_d2h.paragraphs[0]
    p.text = "  USE CASE DIAGRAM & SYSTEM ACTORS"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    img6_p = os.path.join(MEDIA, "image6.jpg")
    if os.path.exists(img6_p):
        s3.shapes.add_picture(img6_p, Inches(6.95), Inches(1.85), width=Inches(5.433), height=Inches(3.1))
        
    tf_uc = s3.shapes.add_textbox(Inches(6.95), Inches(5.05), Inches(5.433), Inches(1.7)).text_frame
    tf_uc.word_wrap = True
    uc_pts = [
        "Super Admin: Workspace settings, employee accounts, security logs.",
        "Project Manager: Project creation, sprint planning, task assignment.",
        "Developer / Assignee: Move Kanban cards, record worklogs, post comments."
    ]
    for idx, pt in enumerate(uc_pts):
        pp = tf_uc.paragraphs[0] if idx == 0 else tf_uc.add_paragraph()
        pp.text = f"✓ {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # ==============================================================
    # SLIDE 4: Database Design - ER Diagram & Schema
    # ==============================================================
    s4 = prs.slides.add_slide(blank_layout)
    bg4 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg4, BG_LIGHT)
    add_header(s4, 4, "Database Architecture", "Entity-Relationship (ER) Diagram & MongoDB Schema")
    
    # Left: Collections
    db_c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.2), Inches(5.6))
    set_shape(db_c, CARD_BG, CARD_BORDER, 1)
    
    hdr_dbc = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.2), Inches(0.42))
    set_shape(hdr_dbc, RGBColor(238, 242, 255), None)
    tf_dh = hdr_dbc.text_frame
    tf_dh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_dh.paragraphs[0]
    p.text = "  MONGODB DOCUMENT COLLECTIONS"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    tf_dbc = s4.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(4.8), Inches(4.9)).text_frame
    tf_dbc.word_wrap = True
    
    cols = [
        ("users", "User credentials, roles, departments, profile info."),
        ("projects", "Project details, unique project keys (EMP), manager ID."),
        ("issues", "Tasks, stories, and bugs with status, assignee, priority."),
        ("sprints", "Sprint name, goals, duration, active/future status."),
        ("worklogs", "Logged hours, developer ID, task ID, work description.")
    ]
    for idx, (cn, cd) in enumerate(cols):
        pc = tf_dbc.paragraphs[0] if idx == 0 else tf_dbc.add_paragraph()
        pc.text = f"🗄  {cn} Collection"
        pc.font.bold = True
        pc.font.size = Pt(10.5)
        pc.font.color.rgb = PRIMARY
        pc.font.name = "Segoe UI"
        if idx > 0:
            pc.space_before = Pt(8)
        
        pcd = tf_dbc.add_paragraph()
        pcd.text = cd
        pcd.font.size = Pt(9.5)
        pcd.font.color.rgb = TEXT_MUTED
        pcd.font.name = "Segoe UI"
        pcd.space_before = Pt(1)

    # Right: ER Diagram (image5.jpg)
    er_c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.3), Inches(1.35), Inches(6.233), Inches(5.6))
    set_shape(er_c, CARD_BG, CARD_BORDER, 1)
    
    hdr_erc = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.3), Inches(1.35), Inches(6.233), Inches(0.42))
    set_shape(hdr_erc, RGBColor(240, 253, 244), None)
    tf_erh = hdr_erc.text_frame
    tf_erh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_erh.paragraphs[0]
    p.text = "  ENTITY-RELATIONSHIP (ER) DIAGRAM"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    img5_p = os.path.join(MEDIA, "image5.jpg")
    if os.path.exists(img5_p):
        s4.shapes.add_picture(img5_p, Inches(6.45), Inches(1.85), width=Inches(5.933), height=Inches(4.8))

    # ==============================================================
    # SLIDE 5: SYSTEM SCREENSHOTS 1 & 2 - Kanban Board & Sprint Backlog
    # ==============================================================
    s5 = prs.slides.add_slide(blank_layout)
    bg5 = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg5, BG_LIGHT)
    add_header(s5, 5, "System Screenshots", "Interactive Agile Kanban Board & Sprint Backlog")
    
    # Screenshot 1: Kanban Board (kanban_board.png)
    sc1_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.6))
    set_shape(sc1_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s1 = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(0.42))
    set_shape(hdr_s1, RGBColor(238, 242, 255), None)
    tf_s1h = hdr_s1.text_frame
    tf_s1h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s1h.paragraphs[0]
    p.text = "  INTERACTIVE AGILE KANBAN BOARD"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img_kb = os.path.join(REAL_SCREENSHOTS, "kanban_board.png")
    if os.path.exists(img_kb):
        s5.shapes.add_picture(img_kb, Inches(0.95), Inches(1.85), width=Inches(5.3), height=Inches(3.2))
        
    tf_sc1 = s5.shapes.add_textbox(Inches(0.95), Inches(5.15), Inches(5.3), Inches(1.6)).text_frame
    tf_sc1.word_wrap = True
    p1_pts = [
        "Dynamic multi-column workflow across To Do, In Progress, In Review, Testing, and Done.",
        "Smooth drag-and-drop state transitions with real-time MongoDB status updates and priority badges."
    ]
    for idx, pt in enumerate(p1_pts):
        pp = tf_sc1.paragraphs[0] if idx == 0 else tf_sc1.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # Screenshot 2: Sprint Backlog (backlog.png)
    sc2_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.6))
    set_shape(sc2_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s2 = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(0.42))
    set_shape(hdr_s2, RGBColor(245, 243, 255), None)
    tf_s2h = hdr_s2.text_frame
    tf_s2h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s2h.paragraphs[0]
    p.text = "  SPRINT BACKLOG & PLANNING SCREEN"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    img_bl = os.path.join(REAL_SCREENSHOTS, "backlog.png")
    if os.path.exists(img_bl):
        s5.shapes.add_picture(img_bl, Inches(6.95), Inches(1.85), width=Inches(5.433), height=Inches(3.2))
        
    tf_sc2 = s5.shapes.add_textbox(Inches(6.95), Inches(5.15), Inches(5.433), Inches(1.6)).text_frame
    tf_sc2.word_wrap = True
    p2_pts = [
        "Structured backlog hierarchy organizing epics, user stories, tasks, and bugs.",
        "Facilitates rapid milestone planning with story point velocity and active sprint tracking."
    ]
    for idx, pt in enumerate(p2_pts):
        pp = tf_sc2.paragraphs[0] if idx == 0 else tf_sc2.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # ==============================================================
    # SLIDE 6: SYSTEM SCREENSHOTS 3 & 4 - Executive Dashboard & Projects
    # ==============================================================
    s6 = prs.slides.add_slide(blank_layout)
    bg6 = s6.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg6, BG_LIGHT)
    add_header(s6, 6, "System Screenshots", "Executive Dashboard & Project Portfolio Management")
    
    # Screenshot 3: Executive Dashboard (dashboard.png)
    sc3_card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.6))
    set_shape(sc3_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s3 = s6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(0.42))
    set_shape(hdr_s3, RGBColor(238, 242, 255), None)
    tf_s3h = hdr_s3.text_frame
    tf_s3h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s3h.paragraphs[0]
    p.text = "  ADMIN EXECUTIVE DASHBOARD"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img_db = os.path.join(REAL_SCREENSHOTS, "dashboard.png")
    if os.path.exists(img_db):
        s6.shapes.add_picture(img_db, Inches(0.95), Inches(1.85), width=Inches(5.3), height=Inches(3.2))
        
    tf_sc3 = s6.shapes.add_textbox(Inches(0.95), Inches(5.15), Inches(5.3), Inches(1.6)).text_frame
    tf_sc3.word_wrap = True
    p3_pts = [
        "Real-time operational overview with key metrics: total tasks, active sprints, and completion health.",
        "Direct action shortcuts to create issues, view team velocity, and monitor recent project activity."
    ]
    for idx, pt in enumerate(p3_pts):
        pp = tf_sc3.paragraphs[0] if idx == 0 else tf_sc3.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # Screenshot 4: Project Portfolio (projects.png)
    sc4_card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.6))
    set_shape(sc4_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s4 = s6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(0.42))
    set_shape(hdr_s4, RGBColor(245, 243, 255), None)
    tf_s4h = hdr_s4.text_frame
    tf_s4h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s4h.paragraphs[0]
    p.text = "  PROJECT PORTFOLIO MANAGEMENT"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    img_pj = os.path.join(REAL_SCREENSHOTS, "projects.png")
    if os.path.exists(img_pj):
        s6.shapes.add_picture(img_pj, Inches(6.95), Inches(1.85), width=Inches(5.433), height=Inches(3.2))
        
    tf_sc4 = s6.shapes.add_textbox(Inches(6.95), Inches(5.15), Inches(5.433), Inches(1.6)).text_frame
    tf_sc4.word_wrap = True
    p4_pts = [
        "Comprehensive workspace for managing multiple active enterprise projects simultaneously.",
        "Displays project lead assignments, unique key codes (EMP), and team contributor distribution."
    ]
    for idx, pt in enumerate(p4_pts):
        pp = tf_sc4.paragraphs[0] if idx == 0 else tf_sc4.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # ==============================================================
    # SLIDE 7: SYSTEM SCREENSHOTS 5 & 6 - Team Management & Analytics
    # ==============================================================
    s7 = prs.slides.add_slide(blank_layout)
    bg7 = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg7, BG_LIGHT)
    add_header(s7, 7, "System Screenshots", "Team Directory & Sprint Performance Analytics")
    
    # Screenshot 5: Team Management (user_management.png)
    sc5_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.6))
    set_shape(sc5_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s5 = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(0.42))
    set_shape(hdr_s5, RGBColor(238, 242, 255), None)
    tf_s5h = hdr_s5.text_frame
    tf_s5h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s5h.paragraphs[0]
    p.text = "  TEAM & ROLE-BASED ACCESS CONTROL"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img_um = os.path.join(REAL_SCREENSHOTS, "user_management.png")
    if os.path.exists(img_um):
        s7.shapes.add_picture(img_um, Inches(0.95), Inches(1.85), width=Inches(5.3), height=Inches(3.2))
        
    tf_sc5 = s7.shapes.add_textbox(Inches(0.95), Inches(5.15), Inches(5.3), Inches(1.6)).text_frame
    tf_sc5.word_wrap = True
    p5_pts = [
        "User directory with authentic Indian employee profiles: Pooja Sharma, Rajesh Kumar, Arjun Verma, etc.",
        "Role-based permission architecture separating Admin, Project Manager, Developer, and QA views."
    ]
    for idx, pt in enumerate(p5_pts):
        pp = tf_sc5.paragraphs[0] if idx == 0 else tf_sc5.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # Screenshot 6: Reports & Analytics (reports.png)
    sc6_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.6))
    set_shape(sc6_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s6 = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(0.42))
    set_shape(hdr_s6, RGBColor(240, 253, 244), None)
    tf_s6h = hdr_s6.text_frame
    tf_s6h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s6h.paragraphs[0]
    p.text = "  REPORTS & SPRINT ANALYTICS"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    img_rp = os.path.join(REAL_SCREENSHOTS, "reports.png")
    if os.path.exists(img_rp):
        s7.shapes.add_picture(img_rp, Inches(6.95), Inches(1.85), width=Inches(5.433), height=Inches(3.2))
        
    tf_sc6 = s7.shapes.add_textbox(Inches(6.95), Inches(5.15), Inches(5.433), Inches(1.6)).text_frame
    tf_sc6.word_wrap = True
    p6_pts = [
        "Visual velocity charts and issue status breakdown for data-driven sprint reviews.",
        "Provides project managers with accurate metrics to identify delivery bottlenecks."
    ]
    for idx, pt in enumerate(p6_pts):
        pp = tf_sc6.paragraphs[0] if idx == 0 else tf_sc6.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # ==============================================================
    # SLIDE 8: SYSTEM SCREENSHOTS 7 & 8 - Task Workspace & Time Tracking
    # ==============================================================
    s8 = prs.slides.add_slide(blank_layout)
    bg8 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg8, BG_LIGHT)
    add_header(s8, 8, "System Screenshots", "Comprehensive Issue Workspace & Time Tracking")
    
    # Screenshot 7: Issue Detail Modal (issue_modal.png)
    sc7_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.6))
    set_shape(sc7_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s7 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(0.42))
    set_shape(hdr_s7, RGBColor(238, 242, 255), None)
    tf_s7h = hdr_s7.text_frame
    tf_s7h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s7h.paragraphs[0]
    p.text = "  TASK WORKSPACE & SUBTASK CHECKLIST"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img_im = os.path.join(REAL_SCREENSHOTS, "issue_modal.png")
    if os.path.exists(img_im):
        s8.shapes.add_picture(img_im, Inches(0.95), Inches(1.85), width=Inches(5.3), height=Inches(3.2))
        
    tf_sc7 = s8.shapes.add_textbox(Inches(0.95), Inches(5.15), Inches(5.3), Inches(1.6)).text_frame
    tf_sc7.word_wrap = True
    p7_pts = [
        "In-depth issue inspector with rich description, subtasks checklist, and file attachments.",
        "Live field synchronization: instant updates to status, priority, and employee assignee."
    ]
    for idx, pt in enumerate(p7_pts):
        pp = tf_sc7.paragraphs[0] if idx == 0 else tf_sc7.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # Screenshot 8: Time Tracking & Audit Trail
    sc8_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(5.6))
    set_shape(sc8_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_s8 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.35), Inches(5.733), Inches(0.42))
    set_shape(hdr_s8, RGBColor(240, 253, 250), None)
    tf_s8h = hdr_s8.text_frame
    tf_s8h.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_s8h.paragraphs[0]
    p.text = "  WORKLOG TIME TRACKING & AUDIT TRAIL"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_TEAL
    p.font.name = "Segoe UI"
    
    if os.path.exists(img_im):
        s8.shapes.add_picture(img_im, Inches(6.95), Inches(1.85), width=Inches(5.433), height=Inches(3.2))
        
    tf_sc8 = s8.shapes.add_textbox(Inches(6.95), Inches(5.15), Inches(5.433), Inches(1.6)).text_frame
    tf_sc8.word_wrap = True
    p8_pts = [
        "Accurate worklog logging in hours and minutes linked directly to sprint burn-down.",
        "Chronological activity log recording every column transition, assignee change, and comment."
    ]
    for idx, pt in enumerate(p8_pts):
        pp = tf_sc8.paragraphs[0] if idx == 0 else tf_sc8.add_paragraph()
        pp.text = f"• {pt}"
        pp.font.size = Pt(9.5)
        pp.font.color.rgb = TEXT_MUTED
        pp.font.name = "Segoe UI"
        if idx > 0:
            pp.space_before = Pt(3)

    # ==============================================================
    # SLIDE 9: Project Timeline & Testing Strategy
    # ==============================================================
    s9 = prs.slides.add_slide(blank_layout)
    bg9 = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg9, BG_LIGHT)
    add_header(s9, 9, "Planning & Verification", "Project Schedule (Gantt Chart) & Testing Summary")
    
    # Left: Gantt Chart (image7.jpg)
    gt_card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.8), Inches(5.6))
    set_shape(gt_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_gt = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.8), Inches(0.42))
    set_shape(hdr_gt, RGBColor(238, 242, 255), None)
    tf_gth = hdr_gt.text_frame
    tf_gth.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_gth.paragraphs[0]
    p.text = "  4-MONTH DEVELOPMENT GANTT CHART"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img7_p = os.path.join(MEDIA, "image7.jpg")
    if os.path.exists(img7_p):
        s9.shapes.add_picture(img7_p, Inches(0.95), Inches(1.85), width=Inches(5.5), height=Inches(3.8))
        
    tf_gt = s9.shapes.add_textbox(Inches(0.95), Inches(5.75), Inches(5.5), Inches(1.0)).text_frame
    tf_gt.word_wrap = True
    p = tf_gt.paragraphs[0]
    p.text = "Milestones: Requirements Analysis → DB Architecture → Livewire UI → Testing & Deployment."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Right: Test Execution Table
    ts_card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.0), Inches(1.35), Inches(5.533), Inches(5.6))
    set_shape(ts_card, CARD_BG, CARD_BORDER, 1)
    
    hdr_ts = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.0), Inches(1.35), Inches(5.533), Inches(0.42))
    set_shape(hdr_ts, RGBColor(245, 243, 255), None)
    tf_tsh = hdr_ts.text_frame
    tf_tsh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_tsh.paragraphs[0]
    p.text = "  VERIFIED TEST CASES SUMMARY"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    t_shape = s9.shapes.add_table(6, 4, Inches(7.15), Inches(1.9), Inches(5.233), Inches(4.7))
    tbl = t_shape.table
    tbl.columns[0].width = Inches(0.8)
    tbl.columns[1].width = Inches(1.6)
    tbl.columns[2].width = Inches(2.033)
    tbl.columns[3].width = Inches(0.8)
    
    headers = ["TC ID", "Module", "Expected Result", "Status"]
    for i, h in enumerate(headers):
        c = tbl.cell(0, i)
        c.fill.solid()
        c.fill.fore_color.rgb = PRIMARY
        p = c.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        if i in [0, 3]:
            p.alignment = PP_ALIGN.CENTER
            
    test_rows = [
        ("TC-01", "User Login", "Valid auth redirect to dashboard", "PASS"),
        ("TC-02", "Kanban Drag-Drop", "Card snaps to In Progress & DB syncs", "PASS"),
        ("TC-03", "Issue Validation", "Required field validation triggered", "PASS"),
        ("TC-04", "Role Middleware", "403 Forbidden on unauthorized path", "PASS"),
        ("TC-05", "Worklog Tracking", "Time spent recorded in MongoDB", "PASS")
    ]
    for r_idx, (t_id, t_mod, t_exp, t_st) in enumerate(test_rows, start=1):
        row_bg = RGBColor(255, 255, 255) if r_idx % 2 != 0 else RGBColor(248, 250, 252)
        vals = [t_id, t_mod, t_exp, t_st]
        for c_idx, val in enumerate(vals):
            c = tbl.cell(r_idx, c_idx)
            c.fill.solid()
            c.fill.fore_color.rgb = row_bg
            p = c.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(9.5)
            p.font.name = "Segoe UI"
            if c_idx == 0:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.color.rgb = TEXT_MAIN
            elif c_idx == 3:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.color.rgb = ACCENT_EMERALD
            else:
                p.font.color.rgb = TEXT_MAIN

    # ==============================================================
    # SLIDE 10: Conclusion & Future Scope (Clean Closing)
    # ==============================================================
    s10 = prs.slides.add_slide(blank_layout)
    bg10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg10, DARK_BG)
    
    # Title Box
    tb10 = s10.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.733), Inches(0.8))
    tf10 = tb10.text_frame
    p = tf10.paragraphs[0]
    p.text = "Project Summary & Future Roadmap"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.font.name = "Segoe UI"
    
    # Left Card: Project Outcomes
    c_out = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(4.2))
    set_shape(c_out, DARK_CARD, DARK_BORDER, 1)
    tf_co = c_out.text_frame
    tf_co.word_wrap = True
    tf_co.margin_left = tf_co.margin_right = tf_co.margin_top = Inches(0.3)
    
    p = tf_co.paragraphs[0]
    p.text = "KEY PROJECT ACHIEVEMENTS"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    outcomes = [
        ("Centralized Platform", "Eliminated manual tracking by uniting projects, sprint backlogs, and task issues into a single web application."),
        ("Reactive Performance", "Implemented Laravel Livewire 3 with Alpine.js for instant, dynamic status updates without page reloads."),
        ("Document Scalability", "Leveraged MongoDB for flexible schema evolution and high-throughput document operations."),
        ("100% Quality Assurance", "Successfully executed and verified all functional test cases with zero critical failures.")
    ]
    for ot, od in outcomes:
        po = tf_co.add_paragraph()
        po.text = f"✓ {ot}: "
        po.font.bold = True
        po.font.size = Pt(10.5)
        po.font.color.rgb = TEXT_WHITE
        po.font.name = "Segoe UI"
        po.space_before = Pt(8)
        run = po.add_run()
        run.text = od
        run.font.bold = False
        run.font.color.rgb = RGBColor(148, 163, 184)

    # Right Card: Future Enhancements
    c_fut = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.5), Inches(5.733), Inches(4.2))
    set_shape(c_fut, DARK_CARD, DARK_BORDER, 1)
    tf_cf = c_fut.text_frame
    tf_cf.word_wrap = True
    tf_cf.margin_left = tf_cf.margin_right = tf_cf.margin_top = Inches(0.3)
    
    p = tf_cf.paragraphs[0]
    p.text = "FUTURE ENHANCEMENTS & ROADMAP"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RGBColor(56, 189, 248)
    p.font.name = "Segoe UI"
    
    futures = [
        ("Mobile Client (Android/iOS)", "Develop cross-platform Flutter/React Native application for on-the-go notifications and task updates."),
        ("AI-Powered Estimations", "Integrate machine learning models to forecast task effort, detect delays, and optimize sprint allocations."),
        ("Online Payment Gateway", "Incorporate secure digital payment processing (Stripe/PayPal) for automated invoice settlement."),
        ("Third-Party Integrations", "Connect external tools like GitHub webhooks, Slack alerts, and calendar synchronization.")
    ]
    for ft, fd in futures:
        pf = tf_cf.add_paragraph()
        pf.text = f"✦ {ft}: "
        pf.font.bold = True
        pf.font.size = Pt(10.5)
        pf.font.color.rgb = TEXT_WHITE
        pf.font.name = "Segoe UI"
        pf.space_before = Pt(8)
        run = pf.add_run()
        run.text = fd
        run.font.bold = False
        run.font.color.rgb = RGBColor(148, 163, 184)

    # Bottom Banner: Q&A Closing
    b_close = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.95), Inches(11.733), Inches(0.95))
    set_shape(b_close, DARK_CARD, PRIMARY, 1)
    tf_cl = b_close.text_frame
    tf_cl.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    p = tf_cl.paragraphs[0]
    p.text = "THANK YOU! QUESTIONS & DISCUSSION WELCOME"
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_WHITE
    p.font.name = "Segoe UI"
    
    p2 = tf_cl.add_paragraph()
    p2.text = "Employee Task & Project Management System  •  Modern Web-Based Project Platform"
    p2.alignment = PP_ALIGN.CENTER
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.font.name = "Segoe UI"
    p2.space_before = Pt(3)

    # Save to both paths
    out_path1 = r"C:\other\Employee-Task-Project-Management\documenation\Employee_Task_and_Project_Management_System_Presentation.pptx"
    out_path2 = r"C:\other\Employee-Task-Project-Management\Employee_Task_and_Project_Management_System_Presentation.pptx"
    
    prs.save(out_path1)
    prs.save(out_path2)
    print("Successfully rebuilt presentation with 'PROJECT PRESENTATION' badge removed.")

if __name__ == "__main__":
    build_screenshot_rich_deck()

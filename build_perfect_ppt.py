import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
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
    
    def set_shape(shape, fill_c, line_c=None, width=1):
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_c
        if line_c:
            shape.line.color.rgb = line_c
            shape.line.width = Pt(width)
        else:
            shape.line.fill.background()

    def add_slide_header(slide, slide_num, category, title):
        # Category Tracker
        tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(8.0), Inches(0.3))
        tf_c = tb_cat.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
        p = tf_c.paragraphs[0]
        p.text = f"{category.upper()}"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.font.name = "Segoe UI"
        
        # Main Title
        tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(9.5), Inches(0.6))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
        p2 = tf_t.paragraphs[0]
        p2.text = title
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MAIN
        p2.font.name = "Segoe UI"
        
        # Page Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.4), Inches(0.5), Inches(1.15), Inches(0.4))
        set_shape(badge, PRIMARY_LIGHT, PRIMARY, 1)
        tf_b = badge.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        pb = tf_b.paragraphs[0]
        pb.text = f"{slide_num:02d} / 10"
        pb.alignment = PP_ALIGN.CENTER
        pb.font.size = Pt(11)
        pb.font.bold = True
        pb.font.color.rgb = PRIMARY
        pb.font.name = "Segoe UI"

    # ==============================================================
    # SLIDE 1: Title Slide (Modern Dark Hero)
    # ==============================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg1, DARK_BG)
    
    # Hero container
    hero = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    set_shape(hero, DARK_CARD, DARK_BORDER, 1)
    
    tf1 = hero.text_frame
    tf1.word_wrap = True
    tf1.margin_left = Inches(0.6)
    tf1.margin_top = Inches(0.6)
    tf1.margin_right = Inches(0.6)
    
    p = tf1.paragraphs[0]
    p.text = "ENTERPRISE SOFTWARE SOLUTION"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = RGBColor(56, 189, 248) # Sky 400
    p.font.name = "Segoe UI"
    
    p_t = tf1.add_paragraph()
    p_t.text = "Employee Task & Project Management System"
    p_t.font.size = Pt(32)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE
    p_t.font.name = "Segoe UI"
    p_t.space_before = Pt(8)
    
    p_sub = tf1.add_paragraph()
    p_sub.text = "A full-stack, Jira-inspired Agile tracking platform built with Laravel 11, MongoDB, and Livewire."
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = RGBColor(148, 163, 184)
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(8)
    
    # Tech badges row
    badges = ["Laravel 11.x (PHP 8.2+)", "MongoDB (Document Store)", "Livewire 3 + Alpine.js", "Tailwind CSS", "Kanban Workflow"]
    left_start = 1.4
    for b in badges:
        pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_start), Inches(2.9), Inches(len(b)*0.11 + 0.5), Inches(0.38))
        set_shape(pill, RGBColor(30, 58, 138), RGBColor(96, 165, 250), 1)
        tf_p = pill.text_frame
        tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_pill = tf_p.paragraphs[0]
        p_pill.text = b
        p_pill.alignment = PP_ALIGN.CENTER
        p_pill.font.size = Pt(10)
        p_pill.font.bold = True
        p_pill.font.color.rgb = RGBColor(224, 242, 254)
        p_pill.font.name = "Segoe UI"
        left_start += len(b)*0.11 + 0.62

    # 3 Summary Feature Cards inside Hero
    f_cards = [
        ("Agile Sprint & Issue Tracking", "Unified issue model supporting Tasks, User Stories, and Bug reports with sprint estimation and priority tagging."),
        ("Dynamic Kanban Board", "Interactive drag-and-drop status flow (To Do → In Progress → In Review → Done) with reactive Livewire DOM updates."),
        ("Enterprise Role Governance", "Granular role-based portals for Super Admins, Project Managers, Developers/Assignees, and QA Reporters.")
    ]
    for idx, (fc_t, fc_d) in enumerate(f_cards):
        c_left = 1.4 + (idx * 3.6)
        c_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(c_left), Inches(3.6), Inches(3.4), Inches(2.6))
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
    # SLIDE 2: System Overview & SDLC Model
    # ==============================================================
    s2 = prs.slides.add_slide(blank_layout)
    bg2 = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg2, BG_LIGHT)
    add_slide_header(s2, 2, "Project Overview", "System Purpose & SDLC Process Model")
    
    # Left Box: Purpose & Problem-Solution
    left_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.4))
    set_shape(left_box, CARD_BG, CARD_BORDER, 1)
    tf_lb = left_box.text_frame
    tf_lb.word_wrap = True
    tf_lb.margin_left = tf_lb.margin_right = tf_lb.margin_top = Inches(0.3)
    
    p = tf_lb.paragraphs[0]
    p.text = "CORE SYSTEM OBJECTIVES"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    pts = [
        ("Centralized Management", "Replaces scattered spreadsheets and messaging apps with an integrated, company-wide project management workspace."),
        ("Visual Workflow Tracking", "Delivers complete transparency across task lifecycles using interactive Kanban sprint boards."),
        ("Accountability & Worklogs", "Enables developers to log time spent on issues and provides leads with real-time sprint burndown insights."),
        ("Secure Multi-Role Access", "Maintains clean operational boundaries between administrators, managers, and software engineers.")
    ]
    for idx, (t, d) in enumerate(pts):
        pt_p = tf_lb.add_paragraph()
        pt_p.text = f"•  {t}"
        pt_p.font.bold = True
        pt_p.font.size = Pt(11)
        pt_p.font.color.rgb = TEXT_MAIN
        pt_p.font.name = "Segoe UI"
        pt_p.space_before = Pt(10)
        
        pd_p = tf_lb.add_paragraph()
        pd_p.text = d
        pd_p.font.size = Pt(10)
        pd_p.font.color.rgb = TEXT_MUTED
        pd_p.font.name = "Segoe UI"
        pd_p.space_before = Pt(2)

    # Right Box: SDLC Model Diagram
    right_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.4))
    set_shape(right_box, CARD_BG, CARD_BORDER, 1)
    
    p_rb = right_box.text_frame.paragraphs[0]
    p_rb.text = "SDLC ITERATIVE WATERFALL MODEL"
    p_rb.font.size = Pt(12)
    p_rb.font.bold = True
    p_rb.font.color.rgb = ACCENT_INDIGO
    p_rb.font.name = "Segoe UI"
    right_box.text_frame.margin_left = Inches(0.3)
    right_box.text_frame.margin_top = Inches(0.2)
    
    img2_p = os.path.join(MEDIA, "image2.png")
    if os.path.exists(img2_p):
        s2.shapes.add_picture(img2_p, Inches(7.0), Inches(2.0), width=Inches(5.333), height=Inches(2.8))
        
    tf_sd = s2.shapes.add_textbox(Inches(7.0), Inches(4.9), Inches(5.333), Inches(1.7)).text_frame
    tf_sd.word_wrap = True
    sd_points = [
        ("Requirements Analysis", "Evaluated core workflows, team structure, and backlog specifications."),
        ("System Architecture", "Designed document schemas in MongoDB, DFD pipelines, and UI layouts."),
        ("Incremental Sprints", "Iterative implementation of auth, sprint boards, and Livewire state."),
        ("Verification & Testing", "Verified test cases across user roles and drag-and-drop interactions.")
    ]
    for idx, (st, sd) in enumerate(sd_points):
        p_sd = tf_sd.paragraphs[0] if idx == 0 else tf_sd.add_paragraph()
        p_sd.text = f"✓ {st}: {sd}"
        p_sd.font.size = Pt(9.5)
        p_sd.font.color.rgb = TEXT_MUTED
        p_sd.font.name = "Segoe UI"
        if idx > 0:
            p_sd.space_before = Pt(3)

    # ==============================================================
    # SLIDE 3: Project Schedule & Timeline (Gantt Chart)
    # ==============================================================
    s3 = prs.slides.add_slide(blank_layout)
    bg3 = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg3, BG_LIGHT)
    add_slide_header(s3, 3, "Project Planning", "Execution Timeline & Project Gantt Chart")
    
    # Left container: Gantt Chart Image
    g_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(7.5), Inches(5.4))
    set_shape(g_card, CARD_BG, CARD_BORDER, 1)
    
    tf_gc = g_card.text_frame
    tf_gc.margin_left = Inches(0.25)
    tf_gc.margin_top = Inches(0.2)
    p = tf_gc.paragraphs[0]
    p.text = "4-MONTH PROJECT MILESTONE SCHEDULE"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img7_p = os.path.join(MEDIA, "image7.jpg")
    if os.path.exists(img7_p):
        s3.shapes.add_picture(img7_p, Inches(0.95), Inches(1.9), width=Inches(7.2), height=Inches(4.6))
        
    # Right container: Phase Highlights
    r_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.4), Inches(3.933), Inches(5.4))
    set_shape(r_card, CARD_BG, CARD_BORDER, 1)
    tf_rc = r_card.text_frame
    tf_rc.word_wrap = True
    tf_rc.margin_left = tf_rc.margin_right = tf_rc.margin_top = Inches(0.3)
    
    p = tf_rc.paragraphs[0]
    p.text = "MILESTONE BREAKDOWN"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_TEAL
    p.font.name = "Segoe UI"
    
    phases = [
        ("Month 1: Requirements & DB Design", "Gathered feature specifications, established project scope, designed MongoDB collections, and planned normalizations."),
        ("Month 2: Backend Architecture", "Implemented Laravel 11 MVC foundations, authentication guards, role middlewares, and RESTful Eloquent pipelines."),
        ("Month 3: Frontend & Kanban Board", "Engineered reactive Livewire 3 components, Alpine drag-and-drop Kanban board, and responsive Tailwind UI."),
        ("Month 4: Testing & System Handover", "Conducted black-box testing, verified database indexing, fine-tuned UI interactions, and completed system documentation.")
    ]
    for idx, (m_t, m_d) in enumerate(phases):
        p_m = tf_rc.add_paragraph()
        p_m.text = m_t
        p_m.font.bold = True
        p_m.font.size = Pt(11)
        p_m.font.color.rgb = TEXT_MAIN
        p_m.font.name = "Segoe UI"
        p_m.space_before = Pt(10)
        
        p_md = tf_rc.add_paragraph()
        p_md.text = m_d
        p_md.font.size = Pt(9.5)
        p_md.font.color.rgb = TEXT_MUTED
        p_md.font.name = "Segoe UI"
        p_md.space_before = Pt(2)

    # ==============================================================
    # SLIDE 4: System Architecture & Workflow
    # ==============================================================
    s4 = prs.slides.add_slide(blank_layout)
    bg4 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg4, BG_LIGHT)
    add_slide_header(s4, 4, "System Architecture", "Application Architecture & Flow Hierarchy")
    
    # Left container: Flow Diagram
    arch_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(7.5), Inches(5.4))
    set_shape(arch_card, CARD_BG, CARD_BORDER, 1)
    
    tf_ac = arch_card.text_frame
    tf_ac.margin_left = Inches(0.25)
    tf_ac.margin_top = Inches(0.2)
    p = tf_ac.paragraphs[0]
    p.text = "SYSTEM FLOW & ARCHITECTURAL STRUCTURE"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    img8_p = os.path.join(MEDIA, "image8.png")
    if os.path.exists(img8_p):
        s4.shapes.add_picture(img8_p, Inches(0.95), Inches(1.9), width=Inches(7.2), height=Inches(4.6))
        
    # Right container: 3-Tier Layer Specifications
    tier_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.4), Inches(3.933), Inches(5.4))
    set_shape(tier_card, CARD_BG, CARD_BORDER, 1)
    tf_tc = tier_card.text_frame
    tf_tc.word_wrap = True
    tf_tc.margin_left = tf_tc.margin_right = tf_tc.margin_top = Inches(0.3)
    
    p = tf_tc.paragraphs[0]
    p.text = "3-TIER LAYERED STACK"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    tiers = [
        ("Tier 1: Presentation Layer", "• Laravel Blade templating\n• Livewire 3 reactive DOM diffing\n• Alpine.js client-side toggles\n• Tailwind CSS responsive layout"),
        ("Tier 2: Business Logic Layer", "• Laravel 11.x MVC framework\n• Middleware role guards & auth\n• Kanban state-machine controller\n• In-app notification dispatcher"),
        ("Tier 3: Database & Storage Layer", "• MongoDB document database\n• Official mongodb/laravel-mongodb\n• Schema-flexible issue storage\n• Embedded comments & worklogs")
    ]
    for idx, (tt, td) in enumerate(tiers):
        pt = tf_tc.add_paragraph()
        pt.text = tt
        pt.font.bold = True
        pt.font.size = Pt(11)
        pt.font.color.rgb = ACCENT_INDIGO
        pt.font.name = "Segoe UI"
        pt.space_before = Pt(12)
        
        pd = tf_tc.add_paragraph()
        pd.text = td
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = TEXT_MUTED
        pd.font.name = "Segoe UI"
        pd.space_before = Pt(2)

    # ==============================================================
    # SLIDE 5: Data Flow Diagrams (DFD Level 0 & Level 1)
    # ==============================================================
    s5 = prs.slides.add_slide(blank_layout)
    bg5 = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg5, BG_LIGHT)
    add_slide_header(s5, 5, "Data Flow Modeling", "System Data Flow Diagrams (DFD Level 0 & Level 1)")
    
    # Left container: DFD Level 0
    dfd0_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.4))
    set_shape(dfd0_card, CARD_BG, CARD_BORDER, 1)
    
    p = dfd0_card.text_frame.paragraphs[0]
    p.text = "DFD LEVEL 0: CONTEXT LEVEL DIAGRAM"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    dfd0_card.text_frame.margin_left = Inches(0.3)
    dfd0_card.text_frame.margin_top = Inches(0.2)
    
    img3_p = os.path.join(MEDIA, "image3.jpg")
    if os.path.exists(img3_p):
        s5.shapes.add_picture(img3_p, Inches(0.95), Inches(1.9), width=Inches(5.3), height=Inches(2.3))
        
    tf_d0 = s5.shapes.add_textbox(Inches(0.95), Inches(4.35), Inches(5.3), Inches(2.2)).text_frame
    tf_d0.word_wrap = True
    p = tf_d0.paragraphs[0]
    p.text = "Contextual Flow Summary:"
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    d0_notes = [
        "External Actors: Administrator, Project Manager, Developer, QA Reporter.",
        "Input Data: Authentication tokens, project parameters, issues, worklogs.",
        "Output Streams: Real-time board states, sprint metrics, in-app alerts."
    ]
    for note in d0_notes:
        pn = tf_d0.add_paragraph()
        pn.text = f"• {note}"
        pn.font.size = Pt(9.5)
        pn.font.color.rgb = TEXT_MUTED
        pn.font.name = "Segoe UI"
        pn.space_before = Pt(2)

    # Right container: DFD Level 1
    dfd1_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.4))
    set_shape(dfd1_card, CARD_BG, CARD_BORDER, 1)
    
    p = dfd1_card.text_frame.paragraphs[0]
    p.text = "DFD LEVEL 1: DETAILED PROCESS PIPELINE"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    dfd1_card.text_frame.margin_left = Inches(0.3)
    dfd1_card.text_frame.margin_top = Inches(0.2)
    
    img4_p = os.path.join(MEDIA, "image4.jpg")
    if os.path.exists(img4_p):
        s5.shapes.add_picture(img4_p, Inches(6.95), Inches(1.9), width=Inches(5.433), height=Inches(3.2))
        
    tf_d1 = s5.shapes.add_textbox(Inches(6.95), Inches(5.2), Inches(5.433), Inches(1.4)).text_frame
    tf_d1.word_wrap = True
    d1_notes = [
        "1.0 Auth Subsystem: Credential verification, session generation, role binding.",
        "2.0 Project Subsystem: Project provisioning, team assignment, sprint setup.",
        "3.0 Issue Subsystem: Kanban state updates, worklog capture, MongoDB atomic writes."
    ]
    for idx, n in enumerate(d1_notes):
        pn = tf_d1.paragraphs[0] if idx == 0 else tf_d1.add_paragraph()
        pn.text = f"✓ {n}"
        pn.font.size = Pt(9.5)
        pn.font.color.rgb = TEXT_MUTED
        pn.font.name = "Segoe UI"
        if idx > 0:
            pn.space_before = Pt(2)

    # ==============================================================
    # SLIDE 6: Database Design & ER Modeling
    # ==============================================================
    s6 = prs.slides.add_slide(blank_layout)
    bg6 = s6.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg6, BG_LIGHT)
    add_slide_header(s6, 6, "Data Architecture", "Database Schema & Entity-Relationship (ER) Model")
    
    # Left Box: MongoDB Document Collections
    schema_card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.4), Inches(5.4))
    set_shape(schema_card, CARD_BG, CARD_BORDER, 1)
    tf_sc = schema_card.text_frame
    tf_sc.word_wrap = True
    tf_sc.margin_left = tf_sc.margin_right = tf_sc.margin_top = Inches(0.3)
    
    p = tf_sc.paragraphs[0]
    p.text = "MONGODB DOCUMENT COLLECTIONS"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    cols = [
        ("users", "_id, name, email, password, role, department, created_at"),
        ("projects", "_id, project_name, key, description, manager_id, status"),
        ("issues", "_id, project_id, issue_key, title, type, status, assignee_id, priority"),
        ("sprints", "_id, project_id, sprint_name, goal, status (active/future), dates"),
        ("worklogs", "_id, issue_id, user_id, time_spent, comment, logged_at")
    ]
    for idx, (cn, cf) in enumerate(cols):
        p_c = tf_sc.add_paragraph()
        p_c.text = f"🗄  {cn} Collection"
        p_c.font.bold = True
        p_c.font.size = Pt(10.5)
        p_c.font.color.rgb = PRIMARY
        p_c.font.name = "Segoe UI"
        p_c.space_before = Pt(8)
        
        p_cf = tf_sc.add_paragraph()
        p_cf.text = cf
        p_cf.font.size = Pt(9)
        p_cf.font.color.rgb = TEXT_MUTED
        p_cf.font.name = "Consolas"
        p_cf.space_before = Pt(1)

    # Right Box: ER Diagram Image
    er_card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.5), Inches(1.4), Inches(6.033), Inches(5.4))
    set_shape(er_card, CARD_BG, CARD_BORDER, 1)
    
    p = er_card.text_frame.paragraphs[0]
    p.text = "ENTITY-RELATIONSHIP (ER) DIAGRAM"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    er_card.text_frame.margin_left = Inches(0.3)
    er_card.text_frame.margin_top = Inches(0.2)
    
    img5_p = os.path.join(MEDIA, "image5.jpg")
    if os.path.exists(img5_p):
        s6.shapes.add_picture(img5_p, Inches(6.65), Inches(1.9), width=Inches(5.733), height=Inches(4.5))

    # ==============================================================
    # SLIDE 7: Use Case Modeling & System Actors
    # ==============================================================
    s7 = prs.slides.add_slide(blank_layout)
    bg7 = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg7, BG_LIGHT)
    add_slide_header(s7, 7, "Behavioral Modeling", "System Use Case Diagram & Actor Permissions")
    
    # Left Box: Use Case Diagram Image
    uc_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(7.5), Inches(5.4))
    set_shape(uc_card, CARD_BG, CARD_BORDER, 1)
    
    p = uc_card.text_frame.paragraphs[0]
    p.text = "USE CASE DIAGRAM"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    uc_card.text_frame.margin_left = Inches(0.25)
    uc_card.text_frame.margin_top = Inches(0.2)
    
    img6_p = os.path.join(MEDIA, "image6.jpg")
    if os.path.exists(img6_p):
        s7.shapes.add_picture(img6_p, Inches(0.95), Inches(1.9), width=Inches(7.2), height=Inches(4.6))

    # Right Box: Actor Responsibilities
    act_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.4), Inches(3.933), Inches(5.4))
    set_shape(act_card, CARD_BG, CARD_BORDER, 1)
    tf_ac = act_card.text_frame
    tf_ac.word_wrap = True
    tf_ac.margin_left = tf_ac.margin_right = tf_ac.margin_top = Inches(0.3)
    
    p = tf_ac.paragraphs[0]
    p.text = "SYSTEM ACTORS & SCOPE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    actors = [
        ("Super Admin", "• Organization & workspace settings\n• Employee account provisioning\n• Global security & audit monitoring"),
        ("Project Manager", "• Project creation & sprint definition\n• Issue assignment & backlog grooming\n• Team burndown & workload oversight"),
        ("Developer / Assignee", "• Assigned issue execution\n• Kanban card drag-and-drop movement\n• Worklog hours & comment updates"),
        ("QA / Reporter", "• Bug ticket submission with severity\n• Resolution verification & sign-off")
    ]
    for idx, (at, ad) in enumerate(actors):
        pat = tf_ac.add_paragraph()
        pat.text = at
        pat.font.bold = True
        pat.font.size = Pt(10.5)
        pat.font.color.rgb = PRIMARY
        pat.font.name = "Segoe UI"
        pat.space_before = Pt(8)
        
        pad = tf_ac.add_paragraph()
        pad.text = ad
        pad.font.size = Pt(9)
        pad.font.color.rgb = TEXT_MUTED
        pad.font.name = "Segoe UI"
        pad.space_before = Pt(1)

    # ==============================================================
    # SLIDE 8: UI Showcase 1 - Landing & Authentication
    # ==============================================================
    s8 = prs.slides.add_slide(blank_layout)
    bg8 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg8, BG_LIGHT)
    add_slide_header(s8, 8, "User Interface", "Application Showcase: Landing Page & Secure Authentication")
    
    # Screen 1: Home Page (image9.png)
    c1 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.5))
    set_shape(c1, CARD_BG, CARD_BORDER, 1)
    
    p = c1.text_frame.paragraphs[0]
    p.text = "APPLICATION LANDING / HOME PAGE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    c1.text_frame.margin_left = Inches(0.25)
    c1.text_frame.margin_top = Inches(0.15)
    
    img9_p = os.path.join(MEDIA, "image9.png")
    if os.path.exists(img9_p):
        s8.shapes.add_picture(img9_p, Inches(0.95), Inches(1.9), width=Inches(5.3), height=Inches(3.3))
        
    tf_c1 = s8.shapes.add_textbox(Inches(0.95), Inches(5.3), Inches(5.3), Inches(0.5)).text_frame
    p = tf_c1.paragraphs[0]
    p.text = "Features: Responsive portal landing screen with intuitive navigation to access employee services."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Screen 2: Login Page (image11.png)
    c2 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.5))
    set_shape(c2, CARD_BG, CARD_BORDER, 1)
    
    p = c2.text_frame.paragraphs[0]
    p.text = "SECURE ROLE-BASED LOGIN"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    c2.text_frame.margin_left = Inches(0.25)
    c2.text_frame.margin_top = Inches(0.15)
    
    img11_p = os.path.join(MEDIA, "image11.png")
    if os.path.exists(img11_p):
        s8.shapes.add_picture(img11_p, Inches(6.95), Inches(1.9), width=Inches(5.433), height=Inches(3.3))
        
    tf_c2 = s8.shapes.add_textbox(Inches(6.95), Inches(5.3), Inches(5.433), Inches(0.5)).text_frame
    p = tf_c2.paragraphs[0]
    p.text = "Features: CSRF-protected session authentication with automatic role redirection and validation."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Bottom Highlight Bar
    bar_b = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.1), Inches(11.733), Inches(0.75))
    set_shape(bar_b, CARD_BG, CARD_BORDER, 1)
    tf_bb = bar_b.text_frame
    tf_bb.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_bb.margin_left = Inches(0.3)
    p = tf_bb.paragraphs[0]
    p.text = "KEY HIGHLIGHTS:  "
    p.font.bold = True
    p.font.size = Pt(10)
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    
    run = p.add_run()
    run.text = "Tailwind CSS responsive design  •  Session guard with password hashing  •  Role-aware navigation menus"
    run.font.bold = False
    run.font.color.rgb = TEXT_MAIN

    # ==============================================================
    # SLIDE 9: UI Showcase 2 - Dashboard & Kanban Board
    # ==============================================================
    s9 = prs.slides.add_slide(blank_layout)
    bg9 = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg9, BG_LIGHT)
    add_slide_header(s9, 9, "Core Experience", "Application Showcase: Management Dashboard & Kanban Board")
    
    # Screen 1: Dashboard (image12.png)
    d1 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.5))
    set_shape(d1, CARD_BG, CARD_BORDER, 1)
    
    p = d1.text_frame.paragraphs[0]
    p.text = "ADMIN & PROJECT MANAGEMENT DASHBOARD"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    d1.text_frame.margin_left = Inches(0.25)
    d1.text_frame.margin_top = Inches(0.15)
    
    img12_p = os.path.join(MEDIA, "image12.png")
    if os.path.exists(img12_p):
        s9.shapes.add_picture(img12_p, Inches(0.95), Inches(1.9), width=Inches(5.3), height=Inches(3.3))
        
    tf_d1 = s9.shapes.add_textbox(Inches(0.95), Inches(5.3), Inches(5.3), Inches(0.5)).text_frame
    p = tf_d1.paragraphs[0]
    p.text = "Features: Live summary metrics, project statuses, pending requests, and rapid action shortcuts."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Screen 2: Kanban Board / Backlog (image13.png)
    d2 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.4), Inches(5.733), Inches(4.5))
    set_shape(d2, CARD_BG, CARD_BORDER, 1)
    
    p = d2.text_frame.paragraphs[0]
    p.text = "AGILE KANBAN SPRINT BACKLOG"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    d2.text_frame.margin_left = Inches(0.25)
    d2.text_frame.margin_top = Inches(0.15)
    
    img13_p = os.path.join(MEDIA, "image13.png")
    if os.path.exists(img13_p):
        s9.shapes.add_picture(img13_p, Inches(6.95), Inches(1.9), width=Inches(5.433), height=Inches(3.3))
        
    tf_d2 = s9.shapes.add_textbox(Inches(6.95), Inches(5.3), Inches(5.433), Inches(0.5)).text_frame
    p = tf_d2.paragraphs[0]
    p.text = "Features: Livewire 3 drag-and-drop task card transitions across development stages without page reloads."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Bottom Highlight Bar
    bar_b2 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.1), Inches(11.733), Inches(0.75))
    set_shape(bar_b2, CARD_BG, CARD_BORDER, 1)
    tf_bb2 = bar_b2.text_frame
    tf_bb2.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_bb2.margin_left = Inches(0.3)
    p = tf_bb2.paragraphs[0]
    p.text = "KEY HIGHLIGHTS:  "
    p.font.bold = True
    p.font.size = Pt(10)
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    run = p.add_run()
    run.text = "Real-time DOM reactivity  •  SortableJS Kanban interaction  •  Instant MongoDB persistence on drag end"
    run.font.bold = False
    run.font.color.rgb = TEXT_MAIN

    # ==============================================================
    # SLIDE 10: Quality Assurance, Conclusion & Future Scope
    # ==============================================================
    s10 = prs.slides.add_slide(blank_layout)
    bg10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape(bg10, BG_LIGHT)
    add_slide_header(s10, 10, "Summary & Roadmap", "Quality Assurance, Conclusion & Future Scope")
    
    # Left Container: Test Execution Table
    t_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(6.4), Inches(5.4))
    set_shape(t_box, CARD_BG, CARD_BORDER, 1)
    
    p = t_box.text_frame.paragraphs[0]
    p.text = "VERIFIED TEST CASE EXECUTION SUMMARY"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.font.name = "Segoe UI"
    t_box.text_frame.margin_left = Inches(0.25)
    t_box.text_frame.margin_top = Inches(0.15)
    
    t_shape = s10.shapes.add_table(6, 4, Inches(0.95), Inches(1.9), Inches(6.1), Inches(4.7))
    tbl = t_shape.table
    tbl.columns[0].width = Inches(0.9)
    tbl.columns[1].width = Inches(1.8)
    tbl.columns[2].width = Inches(2.5)
    tbl.columns[3].width = Inches(0.9)
    
    headers = ["TC ID", "Module Under Test", "Expected Result", "Status"]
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

    # Right Container: Conclusion & Future Scope
    r_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.4), Inches(5.033), Inches(5.4))
    set_shape(r_box, CARD_BG, CARD_BORDER, 1)
    tf_rb = r_box.text_frame
    tf_rb.word_wrap = True
    tf_rb.margin_left = tf_rb.margin_right = tf_rb.margin_top = Inches(0.3)
    
    p = tf_rb.paragraphs[0]
    p.text = "PROJECT CONCLUSION & FUTURE ROADMAP"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    p_con = tf_rb.add_paragraph()
    p_con.text = "Key Outcomes Delivered:"
    p_con.font.bold = True
    p_con.font.size = Pt(11)
    p_con.font.color.rgb = TEXT_MAIN
    p_con.font.name = "Segoe UI"
    p_con.space_before = Pt(8)
    
    outcomes = [
        "Delivered a centralized, production-ready Agile project & issue tracking platform.",
        "Engineered reactive Kanban board with smooth Livewire drag-and-drop state syncing.",
        "Achieved 100% test scenario pass rate across all functional modules."
    ]
    for o in outcomes:
        po = tf_rb.add_paragraph()
        po.text = f"✓ {o}"
        po.font.size = Pt(9.5)
        po.font.color.rgb = TEXT_MUTED
        po.font.name = "Segoe UI"
        po.space_before = Pt(2)
        
    p_fut = tf_rb.add_paragraph()
    p_fut.text = "Future Enhancements:"
    p_fut.font.bold = True
    p_fut.font.size = Pt(11)
    p_fut.font.color.rgb = ACCENT_TEAL
    p_fut.font.name = "Segoe UI"
    p_fut.space_before = Pt(12)
    
    enhancements = [
        "AI Sprint Estimator for automated effort forecasting.",
        "Cross-platform mobile client for push notifications.",
        "Interactive velocity & burndown retrospective charts."
    ]
    for e in enhancements:
        pe = tf_rb.add_paragraph()
        pe.text = f"✦ {e}"
        pe.font.size = Pt(9.5)
        pe.font.color.rgb = TEXT_MUTED
        pe.font.name = "Segoe UI"
        pe.space_before = Pt(2)

    # Save to both paths
    out_path1 = r"C:\other\Employee-Task-Project-Management\documenation\Employee_Task_and_Project_Management_System_Presentation.pptx"
    out_path2 = r"C:\other\Employee-Task-Project-Management\Employee_Task_and_Project_Management_System_Presentation.pptx"
    
    prs.save(out_path1)
    prs.save(out_path2)
    print("Successfully built visual, professional PowerPoint presentation with real screenshots & diagrams.")

if __name__ == "__main__":
    build_presentation()

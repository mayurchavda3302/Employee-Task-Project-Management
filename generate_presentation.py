import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # completely blank layout

    # Palettes
    BG_DARK = RGBColor(15, 23, 42)      # Slate 900
    CARD_DARK = RGBColor(30, 41, 59)    # Slate 800
    BORDER_DARK = RGBColor(51, 65, 85)  # Slate 700
    
    BG_LIGHT = RGBColor(248, 250, 252)  # Slate 50
    CARD_LIGHT = RGBColor(255, 255, 255)# Pure White
    BORDER_LIGHT = RGBColor(226, 232, 240) # Slate 200
    
    PRIMARY_BLUE = RGBColor(37, 99, 235)  # Blue 600
    ACCENT_SKY = RGBColor(14, 165, 233)   # Sky 500
    ACCENT_INDIGO = RGBColor(99, 102, 241)# Indigo 500
    ACCENT_EMERALD = RGBColor(16, 185, 129)# Emerald 500
    ACCENT_AMBER = RGBColor(245, 158, 11) # Amber 500
    ACCENT_ROSE = RGBColor(239, 68, 68)   # Rose 500
    
    TEXT_DARK = RGBColor(15, 23, 42)
    TEXT_MUTED = RGBColor(100, 116, 139)
    TEXT_WHITE = RGBColor(255, 255, 255)
    TEXT_LIGHT_MUTED = RGBColor(148, 163, 184)
    
    MEDIA_DIR = r"C:\other\Employee-Task-Project-Management\documenation\extracted_media"
    
    def set_shape_flat(shape, fill_color, border_color=None, border_width=1):
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(border_width)
        else:
            shape.line.fill.background()

    def add_header(slide, kicker, title, slide_num_str):
        # Kicker / Category
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(9.0), Inches(0.35))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = kicker.upper()
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = PRIMARY_BLUE
        p.font.name = "Segoe UI"
        
        # Title
        tx_box2 = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(9.5), Inches(0.6))
        tf2 = tx_box2.text_frame
        tf2.word_wrap = True
        tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
        p2 = tf2.paragraphs[0]
        p2.text = title
        p2.font.size = Pt(22)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_DARK
        p2.font.name = "Segoe UI"
        
        # Slide Number Badge
        num_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.2), Inches(0.5), Inches(1.33), Inches(0.4))
        set_shape_flat(num_box, RGBColor(238, 242, 255), PRIMARY_BLUE, 1)
        tf_num = num_box.text_frame
        tf_num.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_num = tf_num.paragraphs[0]
        p_num.text = slide_num_str
        p_num.alignment = PP_ALIGN.CENTER
        p_num.font.size = Pt(11)
        p_num.font.bold = True
        p_num.font.color.rgb = PRIMARY_BLUE
        p_num.font.name = "Segoe UI"

    # ==========================================
    # SLIDE 1: Title Slide (Dark Theme) - Neutral & Professional
    # ==========================================
    slide1 = prs.slides.add_slide(blank_layout)
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg1, BG_DARK, None)
    
    # Accent top border
    accent_bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.6), Inches(1.8), Inches(0.08))
    set_shape_flat(accent_bar, PRIMARY_BLUE, None)
    
    # Pill Tag
    pill = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.95), Inches(4.5), Inches(0.38))
    set_shape_flat(pill, CARD_DARK, PRIMARY_BLUE, 1)
    p_pill = pill.text_frame.paragraphs[0]
    p_pill.text = "ENTERPRISE SOFTWARE SOLUTION • PRODUCT OVERVIEW"
    p_pill.font.size = Pt(10.5)
    p_pill.font.bold = True
    p_pill.font.color.rgb = ACCENT_SKY
    p_pill.font.name = "Segoe UI"
    pill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    # Title Text
    t_box = slide1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.4))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = "Employee Task & Project Management System"
    p_t.font.size = Pt(32)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE
    p_t.font.name = "Segoe UI"
    
    p_sub = tf_t.add_paragraph()
    p_sub.text = "A Modern Jira-Inspired Agile Tracking Platform with Dynamic Kanban Workflow & MongoDB"
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = TEXT_LIGHT_MUTED
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(8)
    
    # Two Cards on Slide 1
    # Left Card: Technology & Project Details
    card_l = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.2), Inches(5.6), Inches(3.6))
    set_shape_flat(card_l, CARD_DARK, BORDER_DARK, 1)
    tf_cl = card_l.text_frame
    tf_cl.word_wrap = True
    tf_cl.margin_left = tf_cl.margin_right = tf_cl.margin_top = Inches(0.3)
    
    p = tf_cl.paragraphs[0]
    p.text = "CORE ARCHITECTURE & TECH STACK"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_SKY
    p.font.name = "Segoe UI"
    
    specs = [
        ("Backend Framework", "Laravel 11.x (PHP 8.2+ MVC Architecture)"),
        ("Reactive UI Layer", "Laravel Livewire 3 + Alpine.js (SPA Experience)"),
        ("Design System", "Tailwind CSS (Modern & Fully Responsive)"),
        ("Database Engine", "MongoDB (Document Model via Laravel-MongoDB)"),
        ("Workflow Standard", "Agile Kanban & Sprint Lifecycle Tracking")
    ]
    for label, val in specs:
        p_item = tf_cl.add_paragraph()
        p_item.text = f"•  {label}: "
        p_item.font.bold = True
        p_item.font.size = Pt(11.5)
        p_item.font.color.rgb = TEXT_WHITE
        p_item.font.name = "Segoe UI"
        p_item.space_before = Pt(8)
        
        run = p_item.add_run()
        run.text = val
        run.font.bold = False
        run.font.color.rgb = TEXT_LIGHT_MUTED

    # Right Card: Key Capabilities & Features
    card_r = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(3.2), Inches(5.6), Inches(3.6))
    set_shape_flat(card_r, CARD_DARK, BORDER_DARK, 1)
    tf_cr = card_r.text_frame
    tf_cr.word_wrap = True
    tf_cr.margin_left = tf_cr.margin_right = tf_cr.margin_top = Inches(0.3)
    
    p = tf_cr.paragraphs[0]
    p.text = "KEY PLATFORM CAPABILITIES"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    capabilities = [
        ("Agile Sprint Planning", "Sprint backlog management, estimation & milestones"),
        ("Visual Kanban Board", "Interactive drag-and-drop task status workflow"),
        ("Multi-Role Governance", "Granular access for Admin, Manager, Developer & QA"),
        ("Time Logs & Auditing", "Worklog hour tracking and automatic activity logs"),
        ("In-App Notifications", "Instant alerts for task assignments and issue updates")
    ]
    for label, val in capabilities:
        p_item = tf_cr.add_paragraph()
        p_item.text = f"•  {label}: "
        p_item.font.bold = True
        p_item.font.size = Pt(11.5)
        p_item.font.color.rgb = TEXT_WHITE
        p_item.font.name = "Segoe UI"
        p_item.space_before = Pt(8)
        
        run = p_item.add_run()
        run.text = val
        run.font.bold = False
        run.font.color.rgb = TEXT_LIGHT_MUTED

    # ==========================================
    # SLIDE 2: Introduction & Problem Statement
    # ==========================================
    slide2 = prs.slides.add_slide(blank_layout)
    bg2 = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg2, BG_LIGHT, None)
    add_header(slide2, "01. Introduction & Overview", "Problem Statement & Project Motivation", "02 / 10")
    
    # Left Box: Traditional Challenges
    box_p = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(box_p, CARD_LIGHT, BORDER_LIGHT, 1)
    
    top_p = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.55))
    set_shape_flat(top_p, RGBColor(254, 242, 242), None)
    tf_top_p = top_p.text_frame
    tf_top_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_top_p.paragraphs[0]
    p.text = "  ⚠  EXISTING CHALLENGES (CONVENTIONAL WORKFLOW)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ROSE
    p.font.name = "Segoe UI"
    
    tf_bp = box_p.text_frame
    tf_bp.word_wrap = True
    tf_bp.margin_left = tf_bp.margin_right = Inches(0.3)
    tf_bp.margin_top = Inches(0.7)
    
    challenges = [
        ("Fragmented Task Tracking", "Teams often rely on spreadsheets, emails, and disconnected chat tools, leading to missed updates, orphaned tasks, and duplicate efforts."),
        ("No Real-Time Visibility", "Project leads lack real-time visibility into active sprint progress, resource bottlenecks, and pending code reviews."),
        ("Unstructured Role Boundaries", "Absence of strict role-based access creates security issues, accidental overwrites, and confusion in task ownership."),
        ("Absent Worklog Tracking", "Manual time logging makes it difficult to audit developer velocity, workload balance, and sprint completion timelines.")
    ]
    for i, (title, desc) in enumerate(challenges):
        p_title = tf_bp.paragraphs[0] if i == 0 else tf_bp.add_paragraph()
        p_title.text = f"{i+1}. {title}"
        p_title.font.bold = True
        p_title.font.size = Pt(12)
        p_title.font.color.rgb = TEXT_DARK
        p_title.font.name = "Segoe UI"
        if i > 0:
            p_title.space_before = Pt(10)
            
        p_desc = tf_bp.add_paragraph()
        p_desc.text = desc
        p_desc.font.size = Pt(10.5)
        p_desc.font.color.rgb = TEXT_MUTED
        p_desc.font.name = "Segoe UI"
        p_desc.space_before = Pt(2)

    # Right Box: The ETPMS Solution
    box_s = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(box_s, CARD_LIGHT, BORDER_LIGHT, 1)
    
    top_s = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(0.55))
    set_shape_flat(top_s, RGBColor(239, 246, 255), None)
    tf_top_s = top_s.text_frame
    tf_top_s.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_top_s.paragraphs[0]
    p.text = "  ✓  THE ETPMS SOLUTION (PROPOSED SYSTEM)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    tf_bs = box_s.text_frame
    tf_bs.word_wrap = True
    tf_bs.margin_left = tf_bs.margin_right = Inches(0.3)
    tf_bs.margin_top = Inches(0.7)
    
    solutions = [
        ("Centralized Web Platform", "A single unified portal bringing projects, sprints, tasks, bugs, and employees together with secure authentication."),
        ("Interactive Kanban Board", "Visual card movement (To Do → In Progress → In Review → Done) with live drag-and-drop powered by Laravel Livewire & Alpine.js."),
        ("Granular Role-Based Access", "Dedicated dashboards for Super Admin, Project Manager, Developer/Assignee, and QA Reporter with specific permissions."),
        ("Automated Worklogs & Audit Trail", "Real-time task time tracking, activity history logs, and instant in-app notifications for every state change.")
    ]
    for i, (title, desc) in enumerate(solutions):
        p_title = tf_bs.paragraphs[0] if i == 0 else tf_bs.add_paragraph()
        p_title.text = f"{i+1}. {title}"
        p_title.font.bold = True
        p_title.font.size = Pt(12)
        p_title.font.color.rgb = PRIMARY_BLUE
        p_title.font.name = "Segoe UI"
        if i > 0:
            p_title.space_before = Pt(10)
            
        p_desc = tf_bs.add_paragraph()
        p_desc.text = desc
        p_desc.font.size = Pt(10.5)
        p_desc.font.color.rgb = TEXT_MUTED
        p_desc.font.name = "Segoe UI"
        p_desc.space_before = Pt(2)

    # ==========================================
    # SLIDE 3: Objectives & System Scope
    # ==========================================
    slide3 = prs.slides.add_slide(blank_layout)
    bg3 = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg3, BG_LIGHT, None)
    add_header(slide3, "02. Objectives & Scope", "Project Goals & Boundary Specifications", "03 / 10")
    
    quads = [
        ("A. Primary Objectives", PRIMARY_BLUE, [
            ("Centralized Task Tracking", "Provide an enterprise-ready hub to assign, prioritize, and track all development issues."),
            ("Streamlined Collaboration", "Enable transparent real-time interaction between managers and assignees."),
            ("Resource Optimization", "Monitor work hours and avoid team burnout via balanced backlog allocation.")
        ], Inches(0.8), Inches(1.5)),
        
        ("B. Functional Scope", ACCENT_INDIGO, [
            ("Project & Sprint Management", "Create multiple company projects with associated sprint backlogs."),
            ("Kanban Workflow Board", "Drag-and-drop cards dynamically across distinct stages of development."),
            ("Issue Categorization", "Differentiate Tasks, User Stories, and Bug reports under unified tracking.")
        ], Inches(6.9), Inches(1.5)),
        
        ("C. Technical Scope", ACCENT_SKY, [
            ("Laravel 11 Full-Stack", "Leverage robust routing, middleware, Blade templates, and Livewire 3 reactivity."),
            ("MongoDB Document Store", "Flexible schema handling rapid issue field changes and embedded comments."),
            ("Tailwind CSS Interface", "Modern, responsive UI compliant across desktop, laptop, and mobile devices.")
        ], Inches(0.8), Inches(4.3)),
        
        ("D. Feasibility Analysis", ACCENT_EMERALD, [
            ("Technical Feasibility", "Utilizes modern PHP 8.2+, Node tooling, and official MongoDB driver."),
            ("Economic Feasibility", "100% open-source software stack with zero licensing or subscription costs."),
            ("Operational & Schedule", "Structured multi-phase delivery roadmap executed and verified on schedule.")
        ], Inches(6.9), Inches(4.3)),
    ]
    
    for q_title, color, items, left, top in quads:
        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.6), Inches(2.55))
        set_shape_flat(card, CARD_LIGHT, BORDER_LIGHT, 1)
        
        card_hdr = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(5.6), Inches(0.42))
        set_shape_flat(card_hdr, RGBColor(241, 245, 249), None)
        tf_ch = card_hdr.text_frame
        tf_ch.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf_ch.paragraphs[0]
        p.text = f"  {q_title}"
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = color
        p.font.name = "Segoe UI"
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.55)
        
        for idx, (it_title, it_desc) in enumerate(items):
            p_it = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p_it.text = f"• {it_title}: "
            p_it.font.bold = True
            p_it.font.size = Pt(11)
            p_it.font.color.rgb = TEXT_DARK
            p_it.font.name = "Segoe UI"
            if idx > 0:
                p_it.space_before = Pt(4)
            
            run = p_it.add_run()
            run.text = it_desc
            run.font.bold = False
            run.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 4: SDLC Model & System Architecture
    # ==========================================
    slide4 = prs.slides.add_slide(blank_layout)
    bg4 = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg4, BG_LIGHT, None)
    add_header(slide4, "03. Methodology & Design", "SDLC Model & 3-Tier Layered Architecture", "04 / 10")
    
    # Left Card: SDLC Lifecycle Phases
    sdlc_card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(sdlc_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    sdlc_hdr = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(sdlc_hdr, RGBColor(238, 242, 255), None)
    tf_sh = sdlc_hdr.text_frame
    tf_sh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_sh.paragraphs[0]
    p.text = "  SDLC ITERATIVE WATERFALL MODEL"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    # Embed image2.png if available
    img2_path = os.path.join(MEDIA_DIR, "image2.png")
    if os.path.exists(img2_path):
        slide4.shapes.add_picture(img2_path, Inches(1.0), Inches(2.1), width=Inches(5.2), height=Inches(2.0))
        
    tf_sdlc = slide4.shapes.add_textbox(Inches(1.0), Inches(4.2), Inches(5.2), Inches(2.4)).text_frame
    tf_sdlc.word_wrap = True
    phases = [
        ("1. Planning & Requirement Analysis", "Defined scope, business workflow analysis, and feature requirement gathering."),
        ("2. System Design & Modeling", "Constructed DFDs, ER models, normalization tables, and Livewire wireframes."),
        ("3. Implementation & Sprints", "Configured MongoDB collections, wrote Laravel Eloquent models & Livewire views."),
        ("4. Testing & System Deployment", "Conducted functional test suites, drag-and-drop validation, and system verification.")
    ]
    for idx, (ph_name, ph_det) in enumerate(phases):
        p_ph = tf_sdlc.paragraphs[0] if idx == 0 else tf_sdlc.add_paragraph()
        p_ph.text = f"{ph_name}: "
        p_ph.font.bold = True
        p_ph.font.size = Pt(10.5)
        p_ph.font.color.rgb = PRIMARY_BLUE
        p_ph.font.name = "Segoe UI"
        if idx > 0:
            p_ph.space_before = Pt(4)
        run = p_ph.add_run()
        run.text = ph_det
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Card: 3-Tier Layered Architecture
    arch_card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(arch_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    arch_hdr = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(arch_hdr, RGBColor(240, 253, 244), None)
    tf_ah = arch_hdr.text_frame
    tf_ah.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_ah.paragraphs[0]
    p.text = "  3-TIER ENTERPRISE ARCHITECTURE"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    tiers = [
        ("Tier 1: Presentation Layer (Client UI)", ACCENT_SKY, [
            "Laravel Blade templates with modular components",
            "Livewire 3 for SPA-speed reactive DOM diffing",
            "Alpine.js client-side toggles & Tailwind CSS styling",
            "Kanban drag-and-drop event listeners"
        ]),
        ("Tier 2: Application / Business Logic (Server)", PRIMARY_BLUE, [
            "Laravel 11.x MVC framework with PHP 8.2+",
            "Role & Permission middleware authentication",
            "Issue state-machine controller & sprint transition hooks",
            "In-app notification dispatchers & worklog calculators"
        ]),
        ("Tier 3: Database & Persistence Layer", ACCENT_INDIGO, [
            "MongoDB Atlas / Community NoSQL database",
            "Official mongodb/laravel-mongodb Eloquent package",
            "Documents: users, projects, issues, sprints, worklogs",
            "Indexed queries for millisecond board loading"
        ])
    ]
    
    t_top = 2.15
    for t_title, t_color, bullets in tiers:
        t_box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(t_top), Inches(5.2), Inches(1.4))
        set_shape_flat(t_box, RGBColor(248, 250, 252), t_color, 1)
        tf_tbox = t_box.text_frame
        tf_tbox.word_wrap = True
        tf_tbox.margin_left = tf_tbox.margin_right = Inches(0.2)
        tf_tbox.margin_top = Inches(0.12)
        
        p = tf_tbox.paragraphs[0]
        p.text = t_title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = t_color
        p.font.name = "Segoe UI"
        
        for b in bullets:
            p_b = tf_tbox.add_paragraph()
            p_b.text = f"• {b}"
            p_b.font.size = Pt(9.5)
            p_b.font.color.rgb = TEXT_DARK
            p_b.font.name = "Segoe UI"
            p_b.space_before = Pt(1)
            
        t_top += 1.55

    # ==========================================
    # SLIDE 5: User Roles & Core Modules
    # ==========================================
    slide5 = prs.slides.add_slide(blank_layout)
    bg5 = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg5, BG_LIGHT, None)
    add_header(slide5, "04. Modular Breakdown", "User Roles & Functional Modules", "05 / 10")
    
    modules = [
        ("Super Admin Module", PRIMARY_BLUE, [
            ("Company Workspace", "Manage organizational departments and core platform settings."),
            ("User Provisioning", "Create team accounts, assign system roles, and toggle access."),
            ("Global Oversight", "Review platform-wide project activity, sprints, and security logs.")
        ], Inches(0.8)),
        
        ("Project Manager Module", ACCENT_INDIGO, [
            ("Project Roadmap", "Define project parameters, milestones, and sprint durations."),
            ("Sprint Backlog", "Create issues, groom backlogs, and prioritize urgent items."),
            ("Resource Allocation", "Assign issues to developers and monitor team workload & burndown.")
        ], Inches(3.8)),
        
        ("Developer / Assignee", ACCENT_EMERALD, [
            ("Assigned Tasks Queue", "Dedicated view of issues filtered specifically to current assignee."),
            ("Kanban Workflow", "Move cards between To Do, In Progress, In Review, and Done."),
            ("Time Logging", "Record worklogs (hours spent) and post implementation comments.")
        ], Inches(6.8)),
        
        ("Reporter / QA Module", ACCENT_AMBER, [
            ("Bug Reporting", "Submit detailed defects with severity tags and reproduction notes."),
            ("Real-Time Tracking", "Receive live in-app notifications as developers resolve tickets."),
            ("Verification & Closure", "Re-test resolved bugs and approve them for final sprint closure.")
        ], Inches(9.8)),
    ]
    
    for mod_title, mod_color, funcs, mod_left in modules:
        col_box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, mod_left, Inches(1.5), Inches(2.73), Inches(5.3))
        set_shape_flat(col_box, CARD_LIGHT, BORDER_LIGHT, 1)
        
        hdr = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, mod_left, Inches(1.5), Inches(2.73), Inches(0.6))
        set_shape_flat(hdr, mod_color, None)
        tf_h = hdr.text_frame
        tf_h.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf_h.paragraphs[0]
        p.text = mod_title
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        
        tf_col = col_box.text_frame
        tf_col.word_wrap = True
        tf_col.margin_left = tf_col.margin_right = Inches(0.2)
        tf_col.margin_top = Inches(0.8)
        
        for idx, (f_title, f_desc) in enumerate(funcs):
            p_f = tf_col.paragraphs[0] if idx == 0 else tf_col.add_paragraph()
            p_f.text = f"✓ {f_title}"
            p_f.font.bold = True
            p_f.font.size = Pt(11)
            p_f.font.color.rgb = mod_color
            p_f.font.name = "Segoe UI"
            if idx > 0:
                p_f.space_before = Pt(12)
                
            p_fd = tf_col.add_paragraph()
            p_fd.text = f_desc
            p_fd.font.size = Pt(9.5)
            p_fd.font.color.rgb = TEXT_MUTED
            p_fd.font.name = "Segoe UI"
            p_fd.space_before = Pt(2)

    # ==========================================
    # SLIDE 6: System Analysis & Modeling (DFD & Use Case)
    # ==========================================
    slide6 = prs.slides.add_slide(blank_layout)
    bg6 = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg6, BG_LIGHT, None)
    add_header(slide6, "05. System Analysis & Modeling", "Data Flow Diagram & Use Case Modeling", "06 / 10")
    
    # Left Box: Data Flow Diagram
    dfd_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(dfd_box, CARD_LIGHT, BORDER_LIGHT, 1)
    
    dfd_hdr = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(dfd_hdr, RGBColor(238, 242, 255), None)
    tf_dh = dfd_hdr.text_frame
    tf_dh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_dh.paragraphs[0]
    p.text = "  DATA FLOW DIAGRAM (DFD LEVEL 0 & 1)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    # Insert image3.jpg or image4.jpg
    img3_path = os.path.join(MEDIA_DIR, "image3.jpg")
    if os.path.exists(img3_path):
        slide6.shapes.add_picture(img3_path, Inches(1.0), Inches(2.1), width=Inches(5.2), height=Inches(1.8))
        
    tf_dfd = slide6.shapes.add_textbox(Inches(1.0), Inches(4.0), Inches(5.2), Inches(2.6)).text_frame
    tf_dfd.word_wrap = True
    dfd_points = [
        ("Context Level (Level 0)", "External entities (Admin, PM, Developer, QA) interact with the central ETPMS core engine."),
        ("Level 1 Decomposition", "Detailed pipelines: Authentication Check, Project Setup, Sprint Dispatch, and Issue Transitions."),
        ("Data Persistence", "Seamless data pipelines writing state updates to MongoDB collections with validation.")
    ]
    for idx, (dp_title, dp_desc) in enumerate(dfd_points):
        p_dp = tf_dfd.paragraphs[0] if idx == 0 else tf_dfd.add_paragraph()
        p_dp.text = f"• {dp_title}: "
        p_dp.font.bold = True
        p_dp.font.size = Pt(10.5)
        p_dp.font.color.rgb = PRIMARY_BLUE
        p_dp.font.name = "Segoe UI"
        if idx > 0:
            p_dp.space_before = Pt(6)
        run = p_dp.add_run()
        run.text = dp_desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # Right Box: Use Case Diagram
    uc_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(uc_box, CARD_LIGHT, BORDER_LIGHT, 1)
    
    uc_hdr = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(uc_hdr, RGBColor(245, 243, 255), None)
    tf_uh = uc_hdr.text_frame
    tf_uh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_uh.paragraphs[0]
    p.text = "  USE CASE MODELING & ACTORS"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_INDIGO
    p.font.name = "Segoe UI"
    
    # Insert image6.jpg
    img6_path = os.path.join(MEDIA_DIR, "image6.jpg")
    if os.path.exists(img6_path):
        slide6.shapes.add_picture(img6_path, Inches(7.1), Inches(2.1), width=Inches(5.2), height=Inches(2.1))
        
    tf_uc = slide6.shapes.add_textbox(Inches(7.1), Inches(4.3), Inches(5.2), Inches(2.3)).text_frame
    tf_uc.word_wrap = True
    uc_points = [
        ("Actor: Super Admin", "Use Cases: Manage Users, Configure System, View Audit Logs."),
        ("Actor: Project Manager", "Use Cases: Create Projects, Plan Sprints, Assign Issues, Track Velocity."),
        ("Actor: Developer / Assignee", "Use Cases: Move Kanban Cards, Submit Worklogs, Post Comments."),
        ("Actor: QA Reporter", "Use Cases: File Bug Tickets, Verify Fixes, Request Re-open.")
    ]
    for idx, (up_title, up_desc) in enumerate(uc_points):
        p_up = tf_uc.paragraphs[0] if idx == 0 else tf_uc.add_paragraph()
        p_up.text = f"• {up_title}: "
        p_up.font.bold = True
        p_up.font.size = Pt(10.5)
        p_up.font.color.rgb = ACCENT_INDIGO
        p_up.font.name = "Segoe UI"
        if idx > 0:
            p_up.space_before = Pt(4)
        run = p_up.add_run()
        run.text = up_desc
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 7: Database Design & ER Modeling
    # ==========================================
    slide7 = prs.slides.add_slide(blank_layout)
    bg7 = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg7, BG_LIGHT, None)
    add_header(slide7, "06. Database Design", "Database Schema & Entity Relationships", "07 / 10")
    
    # Left Container: MongoDB Collections & Schema
    db_card = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(db_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    db_hdr = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(db_hdr, RGBColor(238, 242, 255), None)
    tf_dbh = db_hdr.text_frame
    tf_dbh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_dbh.paragraphs[0]
    p.text = "  MONGODB DOCUMENT COLLECTIONS & NORMALIZATION"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    tf_db = slide7.shapes.add_textbox(Inches(1.0), Inches(2.1), Inches(5.2), Inches(4.5)).text_frame
    tf_db.word_wrap = True
    collections = [
        ("users Collection", "_id, name, email, password, role ('admin'|'manager'|'developer'|'reporter'), department, created_at"),
        ("projects Collection", "_id, project_name, key (e.g. 'EMP'), description, manager_id (FK), status, created_at"),
        ("issues Collection", "_id, project_id (FK), issue_key ('EMP-101'), title, type ('Task'|'Bug'|'Story'), status ('To Do'|'In Progress'|'Done'), assignee_id, priority"),
        ("sprints Collection", "_id, project_id (FK), sprint_name, status ('active'|'future'|'closed'), goal, start_date, end_date"),
        ("worklogs Collection", "_id, issue_id (FK), user_id (FK), time_spent (mins), description, logged_at")
    ]
    for idx, (col_name, col_fields) in enumerate(collections):
        p_c = tf_db.paragraphs[0] if idx == 0 else tf_db.add_paragraph()
        p_c.text = f"🗄 {col_name}"
        p_c.font.bold = True
        p_c.font.size = Pt(11)
        p_c.font.color.rgb = PRIMARY_BLUE
        p_c.font.name = "Segoe UI"
        if idx > 0:
            p_c.space_before = Pt(8)
            
        p_cf = tf_db.add_paragraph()
        p_cf.text = col_fields
        p_cf.font.size = Pt(9.5)
        p_cf.font.color.rgb = TEXT_MUTED
        p_cf.font.name = "Consolas"
        p_cf.space_before = Pt(1)

    # Right Container: ER Diagram
    er_card = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.3))
    set_shape_flat(er_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    er_hdr = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(0.5))
    set_shape_flat(er_hdr, RGBColor(240, 253, 244), None)
    tf_erh = er_hdr.text_frame
    tf_erh.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf_erh.paragraphs[0]
    p.text = "  ENTITY-RELATIONSHIP (ER) MODEL"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    # Insert image5.jpg
    img5_path = os.path.join(MEDIA_DIR, "image5.jpg")
    if os.path.exists(img5_path):
        slide7.shapes.add_picture(img5_path, Inches(7.1), Inches(2.1), width=Inches(5.2), height=Inches(2.8))
        
    tf_er = slide7.shapes.add_textbox(Inches(7.1), Inches(5.0), Inches(5.2), Inches(1.6)).text_frame
    tf_er.word_wrap = True
    er_rels = [
        ("1:N Project to Sprints & Issues", "Each project encompasses multiple active/future sprints and task issues."),
        ("1:N User to Worklogs & Assigned Tasks", "Each developer manages multiple assigned cards and writes time logs."),
        ("Normalized Relational Parity", "Designed in 1NF and 2NF to prevent redundant updates and orphaned documents.")
    ]
    for idx, (rt, rd) in enumerate(er_rels):
        p_r = tf_er.paragraphs[0] if idx == 0 else tf_er.add_paragraph()
        p_r.text = f"• {rt}: "
        p_r.font.bold = True
        p_r.font.size = Pt(10)
        p_r.font.color.rgb = ACCENT_EMERALD
        p_r.font.name = "Segoe UI"
        if idx > 0:
            p_r.space_before = Pt(3)
        run = p_r.add_run()
        run.text = rd
        run.font.bold = False
        run.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 8: Application Implementation & UI Showcase
    # ==========================================
    slide8 = prs.slides.add_slide(blank_layout)
    bg8 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg8, BG_LIGHT, None)
    add_header(slide8, "07. Implementation & UI", "System Screens & User Interface Showcase", "08 / 10")
    
    # Screen 1: Dashboard
    sc1_card = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(4.3))
    set_shape_flat(sc1_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    sc1_hdr = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(0.45))
    set_shape_flat(sc1_hdr, RGBColor(238, 242, 255), None)
    p = sc1_hdr.text_frame.paragraphs[0]
    p.text = "  ADMIN & PROJECT OVERVIEW DASHBOARD"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    img12_path = os.path.join(MEDIA_DIR, "image12.png")
    if os.path.exists(img12_path):
        slide8.shapes.add_picture(img12_path, Inches(0.95), Inches(2.05), width=Inches(5.3), height=Inches(3.1))
    else:
        img10_path = os.path.join(MEDIA_DIR, "image10.png")
        if os.path.exists(img10_path):
            slide8.shapes.add_picture(img10_path, Inches(0.95), Inches(2.05), width=Inches(5.3), height=Inches(3.1))
            
    tf_c1 = slide8.shapes.add_textbox(Inches(0.95), Inches(5.25), Inches(5.3), Inches(0.5)).text_frame
    p = tf_c1.paragraphs[0]
    p.text = "Centralized metrics: active projects, pending issues, assignee workload, and rapid navigation."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Screen 2: Kanban Sprint Board
    sc2_card = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(4.3))
    set_shape_flat(sc2_card, CARD_LIGHT, BORDER_LIGHT, 1)
    
    sc2_hdr = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(0.45))
    set_shape_flat(sc2_hdr, RGBColor(240, 253, 244), None)
    p = sc2_hdr.text_frame.paragraphs[0]
    p.text = "  AGILE KANBAN BOARD & SPRINT BACKLOG"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    img13_path = os.path.join(MEDIA_DIR, "image13.png")
    if os.path.exists(img13_path):
        slide8.shapes.add_picture(img13_path, Inches(7.05), Inches(2.05), width=Inches(5.3), height=Inches(3.1))
        
    tf_c2 = slide8.shapes.add_textbox(Inches(7.05), Inches(5.25), Inches(5.3), Inches(0.5)).text_frame
    p = tf_c2.paragraphs[0]
    p.text = "Dynamic drag-and-drop state transitions across To Do, In Progress, Review, and Done via Livewire."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.font.name = "Segoe UI"

    # Bottom Banner: Implementation Highlights
    bar_b = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.8))
    set_shape_flat(bar_b, CARD_LIGHT, BORDER_LIGHT, 1)
    tf_bb = bar_b.text_frame
    tf_bb.word_wrap = True
    tf_bb.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_bb.margin_left = tf_bb.margin_right = Inches(0.3)
    p = tf_bb.paragraphs[0]
    p.text = "HIGHLIGHTS:  "
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = PRIMARY_BLUE
    p.font.name = "Segoe UI"
    
    run = p.add_run()
    run.text = "100% Laravel Full-Stack (Blade + Livewire 3 + Alpine.js)  |  Zero full-page refreshes during card drag  |  Real-time database sync with MongoDB  |  Fully responsive Tailwind CSS UI"
    run.font.bold = False
    run.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 9: Testing Strategy & Test Cases
    # ==========================================
    slide9 = prs.slides.add_slide(blank_layout)
    bg9 = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg9, BG_LIGHT, None)
    add_header(slide9, "08. Quality Assurance", "Testing Strategy & Verified Test Cases", "09 / 10")
    
    stat_cards = [
        ("TESTS EXECUTED", "100%", ACCENT_EMERALD, Inches(0.8)),
        ("PASS RATE", "100% PASS", PRIMARY_BLUE, Inches(3.8)),
        ("TESTING SCOPE", "Black Box / Unit / Integration", ACCENT_INDIGO, Inches(6.8)),
        ("DATABASE INTEGRITY", "MongoDB Atomic Updates", ACCENT_SKY, Inches(9.8))
    ]
    for s_label, s_val, s_col, s_l in stat_cards:
        box = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, s_l, Inches(1.45), Inches(2.73), Inches(0.85))
        set_shape_flat(box, CARD_LIGHT, BORDER_LIGHT, 1)
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_top = Inches(0.12)
        p = tf.paragraphs[0]
        p.text = s_label
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = TEXT_MUTED
        p.font.name = "Segoe UI"
        
        p2 = tf.add_paragraph()
        p2.text = s_val
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = s_col
        p2.font.name = "Segoe UI"

    # Test Cases Table
    t_shape = slide9.shapes.add_table(6, 5, Inches(0.8), Inches(2.55), Inches(11.7), Inches(4.2))
    table = t_shape.table
    table.columns[0].width = Inches(1.1)
    table.columns[1].width = Inches(2.3)
    table.columns[2].width = Inches(3.3)
    table.columns[3].width = Inches(3.7)
    table.columns[4].width = Inches(1.3)
    
    headers = ["TC ID", "Module Under Test", "Test Input / Action", "Expected vs. Actual Result", "Status"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_BLUE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.alignment = PP_ALIGN.CENTER if i in [0, 4] else PP_ALIGN.LEFT
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"
        
    test_cases_data = [
        ("TC-01", "User Login Module", "Enter valid credentials (admin@etpms.com) and click Submit", "Credentials validated; successfully redirected to Role Dashboard", "PASS"),
        ("TC-02", "Kanban Drag & Drop", "Drag card EMP-102 from 'To Do' to 'In Progress' column", "Card snaps to In Progress; MongoDB status updated to In Progress", "PASS"),
        ("TC-03", "Issue Validation", "Attempt to create an issue without required Title field", "Form submission blocked; validation error 'Title is required' shown", "PASS"),
        ("TC-04", "Role Authorization", "Developer role navigates directly to Admin Settings URL", "Middleware blocks request; 403 Forbidden page displayed", "PASS"),
        ("TC-05", "Worklog Logging", "Developer logs 240 mins on EMP-102 with work summary", "Worklog record persisted; issue total time updated accurately", "PASS")
    ]
    
    for row_idx, row_data in enumerate(test_cases_data, start=1):
        bg_row = RGBColor(255, 255, 255) if row_idx % 2 != 0 else RGBColor(248, 250, 252)
        for col_idx, cell_value in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_row
            p = cell.text_frame.paragraphs[0]
            p.text = cell_value
            p.font.size = Pt(10)
            p.font.name = "Segoe UI"
            if col_idx == 0:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.color.rgb = TEXT_DARK
            elif col_idx == 4:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.color.rgb = ACCENT_EMERALD
            else:
                p.alignment = PP_ALIGN.LEFT
                p.font.color.rgb = TEXT_DARK

    # ==========================================
    # SLIDE 10: Conclusion & Future Scope (Dark Theme) - Professional & Neutral
    # ==========================================
    slide10 = prs.slides.add_slide(blank_layout)
    bg10 = slide10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    set_shape_flat(bg10, BG_DARK, None)
    
    pill10 = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.6), Inches(4.5), Inches(0.38))
    set_shape_flat(pill10, CARD_DARK, PRIMARY_BLUE, 1)
    p_pill10 = pill10.text_frame.paragraphs[0]
    p_pill10.text = "PROJECT SUMMARY • CONCLUSION"
    p_pill10.font.size = Pt(10.5)
    p_pill10.font.bold = True
    p_pill10.font.color.rgb = ACCENT_SKY
    p_pill10.font.name = "Segoe UI"
    pill10.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    t10_box = slide10.shapes.add_textbox(Inches(0.8), Inches(1.1), Inches(10.0), Inches(0.6))
    p10_t = t10_box.text_frame.paragraphs[0]
    p10_t.text = "Project Conclusion & Future Roadmap"
    p10_t.font.size = Pt(24)
    p10_t.font.bold = True
    p10_t.font.color.rgb = TEXT_WHITE
    p10_t.font.name = "Segoe UI"
    
    # Left Card: Project Achievements
    card_ach = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.85), Inches(5.6), Inches(3.9))
    set_shape_flat(card_ach, CARD_DARK, BORDER_DARK, 1)
    tf_ach = card_ach.text_frame
    tf_ach.word_wrap = True
    tf_ach.margin_left = tf_ach.margin_right = tf_ach.margin_top = Inches(0.3)
    
    p = tf_ach.paragraphs[0]
    p.text = "PROJECT ACHIEVEMENTS & OUTCOMES"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_EMERALD
    p.font.name = "Segoe UI"
    
    achievements = [
        ("Unified Tracking System", "Successfully eliminated fragmented manual spreadsheets by centralizing company tasks, bugs, and sprints into one accessible portal."),
        ("Modern Interactive UI", "Delivered a reactive Kanban sprint board with real-time drag-and-drop state transitions without requiring full page reloads."),
        ("Scalable Document Architecture", "Leveraged Laravel 11.x with MongoDB to provide flexible document indexing and high-throughput read/write performance."),
        ("100% Quality Verification", "All test scenarios passed with zero critical flaws, ensuring high reliability for end-user adoption.")
    ]
    for idx, (at, ad) in enumerate(achievements):
        p_a = tf_ach.add_paragraph()
        p_a.text = f"✓ {at}: "
        p_a.font.bold = True
        p_a.font.size = Pt(11)
        p_a.font.color.rgb = TEXT_WHITE
        p_a.font.name = "Segoe UI"
        p_a.space_before = Pt(8)
        run = p_a.add_run()
        run.text = ad
        run.font.bold = False
        run.font.color.rgb = TEXT_LIGHT_MUTED

    # Right Card: Future Enhancements
    card_fut = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.85), Inches(5.6), Inches(3.9))
    set_shape_flat(card_fut, CARD_DARK, BORDER_DARK, 1)
    tf_fut = card_fut.text_frame
    tf_fut.word_wrap = True
    tf_fut.margin_left = tf_fut.margin_right = tf_fut.margin_top = Inches(0.3)
    
    p = tf_fut.paragraphs[0]
    p.text = "FUTURE ENHANCEMENTS & ROADMAP"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_SKY
    p.font.name = "Segoe UI"
    
    futures = [
        ("AI-Powered Sprint Estimation", "Integrate machine learning models to forecast task completion times and detect potential sprint bottlenecks automatically."),
        ("Dedicated Mobile Application", "Develop cross-platform Flutter/React Native mobile clients for on-the-go push notifications and rapid approvals."),
        ("Advanced Burndown Analytics", "Incorporate interactive visual charts (Velocity, Cumulative Flow, Burndown) for executive project retrospectives."),
        ("CI/CD & Git Webhooks", "Integrate automated issue closing via commit messages and Pull Requests (GitHub/GitLab linking).")
    ]
    for idx, (ft, fd) in enumerate(futures):
        p_f = tf_fut.add_paragraph()
        p_f.text = f"✦ {ft}: "
        p_f.font.bold = True
        p_f.font.size = Pt(11)
        p_f.font.color.rgb = TEXT_WHITE
        p_f.font.name = "Segoe UI"
        p_f.space_before = Pt(8)
        run = p_f.add_run()
        run.text = fd
        run.font.bold = False
        run.font.color.rgb = TEXT_LIGHT_MUTED

    # Bottom Banner: Professional Q&A
    banner_ty = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.95))
    set_shape_flat(banner_ty, CARD_DARK, PRIMARY_BLUE, 1)
    tf_ty = banner_ty.text_frame
    tf_ty.word_wrap = True
    tf_ty.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    p_ty1 = tf_ty.paragraphs[0]
    p_ty1.text = "THANK YOU! QUESTIONS & DISCUSSION WELCOME"
    p_ty1.alignment = PP_ALIGN.CENTER
    p_ty1.font.bold = True
    p_ty1.font.size = Pt(14)
    p_ty1.font.color.rgb = TEXT_WHITE
    p_ty1.font.name = "Segoe UI"
    
    p_ty2 = tf_ty.add_paragraph()
    p_ty2.text = "Employee Task & Project Management System  •  Enterprise Agile & Task Tracking Platform"
    p_ty2.alignment = PP_ALIGN.CENTER
    p_ty2.font.size = Pt(10.5)
    p_ty2.font.color.rgb = TEXT_LIGHT_MUTED
    p_ty2.font.name = "Segoe UI"
    p_ty2.space_before = Pt(3)

    # Save to files
    out_path1 = r"C:\other\Employee-Task-Project-Management\documenation\Employee_Task_and_Project_Management_System_Presentation.pptx"
    out_path2 = r"C:\other\Employee-Task-Project-Management\Employee_Task_and_Project_Management_System_Presentation.pptx"
    
    prs.save(out_path1)
    prs.save(out_path2)
    print("Successfully generated clean, professional PowerPoint presentation (no student/academic names).")

if __name__ == "__main__":
    create_deck()

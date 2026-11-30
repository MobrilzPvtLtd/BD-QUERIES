import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_proposal():
    doc = Document()
    
    # Page setup - Margins: 0.75 in
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # Palette
    COLOR_PRIMARY = RGBColor(14, 76, 146)     # Mobrilz Blue
    COLOR_SECONDARY = RGBColor(30, 41, 59)   # Slate 800
    COLOR_MUTED = RGBColor(100, 116, 139)    # Slate 500
    HEX_PRIMARY = "0E4C92"
    HEX_LIGHT_BG = "F1F5F9"
    HEX_BORDER = "CBD5E1"
    
    def set_cell_background(cell, hex_color):
        shading_xml = f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'
        cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))
        
    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)

    def style_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Calibri"
        if level == 1:
            run.font.size = Pt(18)
            run.font.color.rgb = COLOR_PRIMARY
            # Add subtle bottom border under major headings
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_PRIMARY}"/></w:pBdr>')
            p._p.get_or_add_pPr().append(pBdr)
        elif level == 2:
            run.font.size = Pt(14)
            run.font.color.rgb = COLOR_PRIMARY
        elif level == 3:
            run.font.size = Pt(12)
            run.font.color.rgb = COLOR_SECONDARY
        return p

    def add_p(text, bold_prefix="", italic=False, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10.5)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.italic = italic
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10.5)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10.5)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10.5)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    scratch_dir = "/Users/kumarutkarsh/.gemini/antigravity/brain/8243ac4a-aaad-43d5-a005-5a627a787a60/scratch"
    logo_path = os.path.join(scratch_dir, "mobrilz_logo.png")
    flow_path = os.path.join(scratch_dir, "process_flow_diagram.png")
    sig_path = os.path.join(scratch_dir, "aatish_signature.png")

    # ==================== COVER / HEADER ====================
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_logo.paragraph_format.space_after = Pt(10)
        doc.add_picture(logo_path, width=Inches(2.2))
    
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("PROPOSAL FOR PROPRIETARY CHEMICAL & GEOCHEMICAL LIMS")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("Technical & Commercial Proposal | Case Study: CCLAS EL (SGS Perú Reference)\nTurnkey Architecture, Engineering & Deployment | Standard: ISO/IEC 17025:2017 & 21 CFR Part 11")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    r_sub.font.color.rgb = COLOR_MUTED

    # Metadata Box Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    meta_data = [
        ("Prepared By:", "Mobrilz Pvt. Ltd. (Noida & Ahmedabad, India)"),
        ("Prepared For / Client:", "Executive Laboratory Management (Chemical & Geochemical Testing)"),
        ("Total Investment / Quote:", "USD $10,800 (Fixed Price Turnkey / 720 Dedicated Engineering Hours)"),
        ("Project Duration & Effort:", "90 Working Days (17 to 18 Weeks, 5 Sprint Milestones)"),
        ("Version & Date:", "Version 1.0 Final — November 2026 (Proposal Valid for 4 Weeks)")
    ]
    for idx, (k, v) in enumerate(meta_data):
        row = meta_table.rows[idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(2.2)
        cell_v.width = Inches(4.8)
        set_cell_background(cell_k, HEX_LIGHT_BG)
        set_cell_background(cell_v, "FFFFFF")
        set_cell_margins(cell_k, 60, 60, 100, 100)
        set_cell_margins(cell_v, 60, 60, 100, 100)
        p_k = cell_k.paragraphs[0]
        r_k = p_k.add_run(k)
        r_k.bold = True
        r_k.font.size = Pt(9.5)
        r_k.font.color.rgb = COLOR_PRIMARY
        p_v = cell_v.paragraphs[0]
        r_v = p_v.add_run(v)
        r_v.font.size = Pt(9.5)
        r_v.font.color.rgb = COLOR_SECONDARY

    doc.add_page_break()

    # ==================== 1. EXECUTIVE SUMMARY ====================
    style_heading("1 Executive Summary", level=1)
    
    add_p("Mobrilz is an IT service company headquartered and an active private limited company headquartered at E-160, Sector 63, Noida, Uttar Pradesh, India, with the postal code 201301, with Development centers across India in Noida and Ahmedabad with a team of 150+ in-house professionals. We are leading Mobile app development, Website Development, Game app development and Digital Marketing service provider company.")
    
    add_p("Few Advantages of using Mobrilz:", bold_prefix="")
    advantages = [
        "Quick Response Time",
        "Specialized team - Certified Professionals",
        "Proven Track Record",
        "Verifiable References",
        "SLA Based agreements",
        "Specialized and focused service area",
        "Waterfall/Agile Methodology",
        "ISO Based Processes"
    ]
    for adv in advantages:
        add_bullet(adv)

    style_heading("1.1 Project Context & Operational Blueprint (Case Study: SGS Perú CCLAS EL)", level=2)
    add_p("The Client requires a state-of-the-art, web-native Laboratory Information Management System (LIMS) engineered specifically for commercial chemical and geochemical testing laboratories. To define operational requirements, the Client shared installation files, 97 relational database tables (S2CREATE.SQL), user manuals (Manual de Usuario_CCLAS.pdf), and quality assurance algorithms from CCLAS EL, a legacy system historically deployed at SGS Peru's analytical facilities.")
    add_p("The Client specifically noted that they do not possess software activation keys or licenses for CCLAS EL ('Lamentablemente no tengo las claves'). Our architectural analysis concludes that the absence of keys is an advantage: CCLAS EL is a 20-year-old 32-bit Windows XP/2000 COM/DCOM desktop system bound to obsolete hardware dongles and legacy database engines. Modifying or cracking that legacy binary is technically and commercially unviable. Instead, Mobrilz will leverage the operational workflows, schemas, and mathematical precision models of SGS Peru to develop a modern, web-native, proprietary LIMS from scratch with 100% Client Intellectual Property (IP) ownership, zero recurring user license fees, and native ISO/IEC 17025:2017 accreditation readiness.")

    # ==================== 2. PRODUCT DELIVERABLE COMPONENTS ====================
    style_heading("2 Product Deliverable Components", level=1)
    add_p("This project scope comprises the design of the following components to deliver:")
    components = [
        ("Design and Development of a Client Portal: ", "Secure web and mobile PWA portal allowing mining and commercial clients to register assay requests, track real-time sample preparation/analysis status, securely download accredited PDF Certificates of Analysis (CoA), and export assay data into CSV/Excel formats compatible with mining software (Datamine, Vulcan, Leapfrog)."),
        ("Design and Development of Web Admin & Laboratory Management Panel: ", "Comprehensive operations dashboard providing role-based access control (RBAC), analytical method and analyte configuration, electronic job reception and barcode generation (Code128 / QR), batching/worklist assignment, high-speed keyboard spreadsheet data entry, automated calculation engine, and 3-tier validation (Analyst -> Supervisor -> Signatory)."),
        ("Design and Development of Instrument Edge Gateway: ", "Lightweight, resilient local daemon connecting directly to analytical balances via RS-232 serial ports for real-time tare/sample weight capture, and automated drop-folder watchdogs for ICP-OES, AAS, and XRF spectrometer export files."),
        ("Design and Development of QA/QC & Statistical Process Control (SPC) Engine: ", "Automated evaluation of Certified Reference Materials (CRM), method blanks, duplicate relative percent difference (% RPD), Thompson-Howarth precision tolerance modeling, Shewhart X-charts, Cusum drift tracking, and automated batch lock.")
    ]
    for c_title, c_desc in components:
        add_bullet(c_desc, bold_prefix=c_title)

    # ==================== 3. PROJECT ESTIMATION ====================
    style_heading("3 Project Estimation", level=1)
    add_p("The proposed quote is USD 10,800, and the total effort estimate would be 90 Working Days (18 Weeks). Upon your approval and confirmation, we will be working on the project delivery schedule based on our resource allocation plan.")
    
    add_p("Commercial & Resource Model Summary:", bold_prefix="")
    add_bullet("USD $10,800 (Fixed-price turnkey delivery with milestone-based disbursements).", bold_prefix="Total Investment: ")
    add_bullet("720 Dedicated Engineering Hours across a dedicated squad of 3 full-time engineers.", bold_prefix="Engineering Effort: ")
    add_bullet("USD $15.00 / hour.", bold_prefix="Effective Hourly Rate: ")
    add_bullet("90 Working Days (17 to 18 Weeks) excluding weekends and national holidays.", bold_prefix="Timeline: ")
    add_bullet("100% full source code, database DDL, API documentation, and zero per-seat licensing fees.", bold_prefix="Ownership: ")

    # ==================== 4. TOOLS & TECHNOLOGY ====================
    style_heading("4 Tools & Technology", level=1)
    add_p("The system will be constructed using modern, battle-tested technologies designed for low latency, zero desktop installation, and absolute compliance with laboratory data integrity standards:")

    tech_table = doc.add_table(rows=7, cols=2)
    tech_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tech_table.autofit = False
    tech_rows = [
        ("Development Phases", "Tools & Technology"),
        ("Requirement Analysis, Proposal Drafting", "Google Docs / Spreadsheets, JIRA, Enterprise Architect, Postman API, Git"),
        ("Development Frontend (Web Portal & Admin)", "Next.js 15 / React 19 (TypeScript), Tailwind CSS, AG Grid Enterprise, shadcn/ui, HTML5, CSS3"),
        ("Development App Frontend (Tablets / Mobile)", "Progressive Web App (PWA) with thermal barcode scanner (Zebra/Honeywell) and camera QR integration"),
        ("Development Backend (APIs & Calculations)", "Python 3.12 (FastAPI), Celery Task Queue, NumPy, SciPy, Pandas, Typst / Weasyprint Vector PDF Engine"),
        ("Development Database & Cache", "PostgreSQL 16+ (Relational schema, JSONB method params, Row-Level Security, Immutable Audit Logs) & Redis 7"),
        ("Hardware & Instrument Gateway", "Go (Golang) / Python 3 Serial RS-232 Daemon (PySerial, Watchdog) for Mettler/Sartorius Balances and Spectrometers")
    ]
    for idx, (col1, col2) in enumerate(tech_rows):
        row = tech_table.rows[idx]
        c1, c2 = row.cells[0], row.cells[1]
        c1.width = Inches(2.5)
        c2.width = Inches(4.5)
        set_cell_margins(c1, 60, 60, 100, 100)
        set_cell_margins(c2, 60, 60, 100, 100)
        if idx == 0:
            set_cell_background(c1, HEX_PRIMARY)
            set_cell_background(c2, HEX_PRIMARY)
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(col1), p2.add_run(col2)
            r1.bold = r2.bold = True
            r1.font.color.rgb = r2.font.color.rgb = RGBColor(255, 255, 255)
        else:
            set_cell_background(c1, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            set_cell_background(c2, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(col1), p2.add_run(col2)
            r1.bold = True
            r1.font.size = Pt(9.5)
            r2.font.size = Pt(9.5)

    doc.add_page_break()

    # ==================== 5. COMMERCIALS AND PAYMENT TERMS ====================
    style_heading("5 Commercials and Payment Terms", level=1)
    add_p("Payment milestones are strictly tied to tangible, verifiable software deliverables:")

    pay_table = doc.add_table(rows=7, cols=4)
    pay_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    pay_table.autofit = False
    pay_data = [
        ("Sl. No.", "Tasks & Deliverables", "Timeline / Days", "Amount (USD)"),
        ("1", "Milestone 1: Project Kickoff, Architecture Setup, Master Data Engine, Scheme & Analyte Catalog, Sample Prep SOPs (Upfront)", "Weeks 1–3\n(15 Working Days)", "USD $2,700\n(25%)"),
        ("2", "Milestone 2: Sample Reception, Job Sheet Log-in, Barcode Printing Engine (Code128/QR), Chain of Custody & Batch Creation", "Weeks 4–7\n(20 Working Days)", "USD $2,700\n(25%)"),
        ("3", "Milestone 3: High-Speed Web Spreadsheet Data Entry Grid, Dynamic Chemical Calculation Engine, Moisture & Dilutions", "Weeks 8–11\n(20 Working Days)", "USD $2,160\n(20%)"),
        ("4", "Milestone 4: Automated QA/QC Engine, Thompson-Howarth Precision Curves, Shewhart SPC Charts & Auto-Hold", "Weeks 12–15\n(20 Working Days)", "USD $1,620\n(15%)"),
        ("5", "Milestone 5: Instrument Edge Gateway (RS-232 Balances & Spectrometers), ISO 17025 PDF CoA with QR, UAT & Go-Live", "Weeks 16–18\n(15 Working Days)", "USD $1,620\n(15%)"),
        ("Total Quote", "Complete Turnkey Proprietary Chemical LIMS (720 Dedicated Engineering Hours @ $15/hr)", "90 Working Days\n(17–18 Weeks)", "USD $10,800\n(100%)")
    ]
    for idx, (s, t, d, a) in enumerate(pay_data):
        row = pay_table.rows[idx]
        cells = [row.cells[0], row.cells[1], row.cells[2], row.cells[3]]
        cells[0].width = Inches(0.8)
        cells[1].width = Inches(3.6)
        cells[2].width = Inches(1.4)
        cells[3].width = Inches(1.2)
        for c in cells:
            set_cell_margins(c, 60, 60, 80, 80)
        if idx == 0:
            for c in cells: set_cell_background(c, HEX_PRIMARY)
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = RGBColor(255, 255, 255)
        elif idx == 6:
            for c in cells: set_cell_background(c, "E2E8F0")
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = COLOR_PRIMARY
        else:
            bg = HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF"
            for c in cells: set_cell_background(c, bg)
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                if i_c in [0, 3]: r_c.bold = True
                r_c.font.size = Pt(9.5)

    add_p("**NOTE: The timeline does not include Weekends or National holidays", italic=True, space_after=2)
    add_p("*This quote is valid for 4 weeks from the proposal date.", italic=True, space_after=12)

    # ==================== 6. CASE STUDY & REVERSE ENGINEERING ====================
    style_heading("6 Case Study: Reverse Engineering of SGS Perú CCLAS EL", level=1)
    add_p("CCLAS EL (Computerised Chemical Laboratory Automation System - Enterprise Laboratory), developed by Mincom/Datamine, represents the historical operational gold standard for mineral, geochemical, and industrial testing laboratories in South America and globally. From our technical analysis of the SGS Peru files, we have reverse-engineered the entire analytical pipeline into six integrated modules:")
    
    modules = [
        ("Module 1: Analytical Schemes & Methods (SCHEME, PROCREG): ", "Full parametrization of analytical methods (e.g. FA30-AAS Fire Assay Gold, ICP40B multi-element multi-acid digestion, XRF77, Gravimetry, Titration). Manages statistical detection limits (StatDL), reportable limits (<DL, >UL), check thresholds (CHK) requiring supervisor override (IGN), and preparation SOPs (crushing, riffle splitting, pulverizing)."),
        ("Module 2: Sample Reception & Chain of Custody (PROFJOB, STJOB): ", "Job sheet registration with matrix categorization (rock, drill core, stream sediment, brine, wastewater). Auto-generation of unique laboratory identification (LID) mapped to client sample identifiers (CUID). Generates Code128 and QR barcode labels, tracks physical warehouse storage racks and retention periods, and batches samples into furnace/digestion racks."),
        ("Module 3: High-Velocity Web Spreadsheet Data Entry (DATA): ", "Ergonomic web grid designed for high-speed numerical keypad entry, matching the responsiveness of desktop FarPoint Spread 7. Features automated formula evaluation for final concentrations, dilution factors, tare/gross weights, and moisture corrections."),
        ("Module 4: Quality Control & Statistical Process Control (QCONTROL, SPC): ", "Algorithmic insertion and verification of Certified Reference Materials (CRM), method blanks, duplicates, and matrix spikes. Implements the Thompson & Howarth precision equation:\n  Tolerance (%) = (100 * StatDL / ExpectedValue) + LimRep\nGenerates real-time Shewhart X-charts (±2σ warning, ±3σ action) and Cusum drift charts, triggering automated batch holds upon QC failure."),
        ("Module 5: Hardware & Instrument Interfacing (INSTRUMENT): ", "Direct serial RS-232 capture for analytical balances (Mettler Toledo, Sartorius) eliminating transcription error, and automated drop-folder watchdogs for spectrometer output files (PerkinElmer, Thermo Fisher, Agilent)."),
        ("Module 6: Multi-Level Approval & Certificate of Analysis (REPORT): ", "Three-tier separation of duties (Analyst -> Section Supervisor -> Technical Signatory). Generates ISO/IEC 17025 compliant vector PDF Certificates of Analysis with tamper-proof cryptographic QR verification codes and multi-format data exports (CSV, XLSX, XML).")
    ]
    for m_title, m_desc in modules:
        add_bullet(m_desc, bold_prefix=m_title)

    # ==================== 7. BRD ====================
    style_heading("7 Business Requirements Document (BRD)", level=1)
    add_p("The BRD formalizes the operational and strategic drivers for the new system:")
    add_bullet("Eliminate manual data transcription errors by automating balance readings and spectrometer file ingestion.", bold_prefix="BR-01 Zero Transcription Error: ")
    add_bullet("Reduce sample turnaround time from sample receipt to certificate issuance by 40–60%.", bold_prefix="BR-02 Turnaround Time (TAT) Acceleration: ")
    add_bullet("Full compliance with ISO/IEC 17025:2017 (Clause 7.7 and 7.8) and 21 CFR Part 11 electronic records/signatures.", bold_prefix="BR-03 Regulatory Audit Readiness: ")
    add_bullet("100% Client ownership with zero ongoing software royalties or per-seat user licensing costs.", bold_prefix="BR-04 Freedom from Vendor Lock-In: ")
    add_bullet("Provide external mining/industrial clients with online sample status tracking and instant certificate verification.", bold_prefix="BR-05 Commercial Client Transparency: ")

    # ==================== 8. SOW ====================
    style_heading("8 Statement of Work (SOW)", level=1)
    add_p("Mobrilz will provide end-to-end engineering services across five structured sprints:")
    sow_items = [
        ("Architecture & Database Setup: ", "Deploy PostgreSQL 16+ schema with multi-tenant support, fine-grained RBAC, and immutable audit logging tables."),
        ("Master Method Engine: ", "Build interactive configuration interfaces for analytical schemes, analytes, units, detection limits, and preparation SOPs."),
        ("Sample Reception & Barcoding: ", "Implement Job Sheet registration, Code128/QR thermal label generation, physical storage tracking, and batch creation."),
        ("High-Speed Web Data Grid: ", "Develop AG Grid Enterprise component optimized for rapid keyboard data entry, copy/paste, and formula evaluation."),
        ("QA/QC & Statistical Engine: ", "Implement Thompson-Howarth precision algorithms, Shewhart charts, Cusum tracking, and automated batch quarantine."),
        ("Instrument Gateway Agent: ", "Develop local background service connecting to RS-232 balances and monitoring spectrometer file drops."),
        ("Reporting & Certificate Engine: ", "Build ISO 17025 compliant vector PDF Certificate of Analysis generator with cryptographic QR authenticity verification."),
        ("Deployment & Knowledge Transfer: ", "Production deployment on Client-supplied cloud or on-premise infrastructure, complete Spanish user documentation, and 30-day post-launch warranty.")
    ]
    for s_title, s_desc in sow_items:
        add_bullet(s_desc, bold_prefix=s_title)

    # ==================== 9. FRS ====================
    style_heading("9 Functional Requirements Specification (FRS)", level=1)
    frs_items = [
        ("FRS 1.0 Schemes & Analytes: ", "Support multi-element analytical schemes, storing chemical symbol, CAS number, molecular weight, units (ppm, ppb, %, g/t, mg/L), StatDL, reportable limits (<DL, >UL), and action limits (CHK/IGN)."),
        ("FRS 2.0 Reception & Barcodes: ", "Record Job Headers, auto-generate unique LID and CUID, print Code128 and QR barcodes, and manage physical storage racks."),
        ("FRS 3.0 Batching & QC Rules: ", "Group samples into analytical racks (24–50 positions) and automatically insert CRMs, blanks, and duplicates at user-defined intervals."),
        ("FRS 4.0 Spreadsheet Grid & Calculations: ", "Keyboard-driven grid computing final concentrations dynamically:\n  Concentration = ((Reading - Blank) * DilutionFactor * FinalVolume) / SampleWeight\nwith gravimetric factors, moisture corrections, and ASTM E29 rounding rules."),
        ("FRS 5.0 QA/QC Validation: ", "Verify CRM recoveries against certified ±2σ and ±3σ bounds, evaluate duplicate % RPD, flag blank contamination, and auto-lock non-conforming batches."),
        ("FRS 6.0 Instrument Edge Gateway: ", "Capture RS-232 serial balance weights upon stability, parse spectrometer output files (CSV, TXT, XML), and auto-map to batch positions."),
        ("FRS 7.0 Review & Authorization: ", "Enforce 3-tier separation of duties (Analyst -> Supervisor -> Signatory) with 21 CFR Part 11 compliant re-authentication."),
        ("FRS 8.0 Accredited PDF Reports: ", "Generate tamper-evident PDF Certificates of Analysis with cryptographic QR verification links and mining CSV data exports."),
        ("FRS 9.0 Immutable Audit Trail: ", "Log every insert, update, and delete action with timestamp, user ID, IP address, previous value, new value, and documented reason.")
    ]
    for f_title, f_desc in frs_items:
        add_bullet(f_desc, bold_prefix=f_title)

    doc.add_page_break()

    # ==================== 10. USER STORIES & FLOWCHARTS ====================
    style_heading("10 User Scenarios, First-Person User Stories & Process Flows", level=1)
    
    stories = [
        ("10.1 Sample Reception Technician: ", 
         "\"As a Sample Reception Technician, I want to scan incoming sample batches against client shipping manifests and print durable barcode labels immediately, so that no samples are mixed up or lost in the laboratory.\"",
         "[Client Manifest] ---> [Create Electronic Job] ---> [Auto-Generate LID & CUID] ---> [Print Barcode Labels] ---> [Handoff to Prep Room]"),
        
        ("10.2 Sample Preparation Operator: ", 
         "\"As a Sample Preparation Operator, I want to record tare weights, drying oven cycles, and crush/sieve test percentages, so that sample grain size meets laboratory quality standards before chemical digestion.\"",
         "[Receive in Prep] ---> [Drying Oven (105°C)] ---> [Jaw Crusher] ---> [Jones Splitter] ---> [Ring Pulverizer] ---> [Sieve Check >85% <75µm] ---> [Pulp to Lab]"),
        
        ("10.3 Analytical Chemist / Weigher: ", 
         "\"As an Analytical Chemist, I want my balance readings to stream directly into the LIMS worksheet when I press 'Print' on my Mettler Toledo balance, so that I never have to manually write down or type sample weights.\"",
         "[Open Batch Worksheet] ---> [Select Crucible Position] ---> [Place Sample on Balance] ---> [Press 'Print' on Balance] ---> [Weight Auto-Populates LIMS]"),
        
        ("10.4 Spectrometry Instrument Analyst: ", 
         "\"As an Instrument Operator, I want the ICP-OES instrument run file to be automatically parsed and ingested into the active batch, so that concentrations for 36 elements across 50 samples are populated in seconds.\"",
         "[Execute Analytical Run] ---> [Instrument Exports CSV File] ---> [Edge Agent Parses Data] ---> [Auto-Map to Samples] ---> [Calculate Final Concentrations]"),
        
        ("10.5 Quality Assurance (QA) Officer: ", 
         "\"As a QA Officer, I want the system to automatically apply Thompson-Howarth precision curves and CRM control limits, instantly quarantining any batch where a standard or blank fails.\"",
         "[Batch Run Completed] ---> [Compute CRM Recovery %] ---> [Evaluate Thompson-Howarth Tolerance] ---> [All Pass: Release to Supervisor | Fail: Auto-Lock Batch]"),
        
        ("10.6 Technical Signatory / Lab Director: ", 
         "\"As the Laboratory Technical Signatory, I want to review all QC charts, supervisor notes, and audit logs with one click before affixing my cryptographic digital signature to the final Certificate of Analysis.\"",
         "[Open Approval Queue] ---> [Inspect Batch QC Metrics] ---> [Review Supervisor Notes] ---> [Affix Digital Signature] ---> [Generate PDF CoA with QR Code]"),
        
        ("10.7 External Mining Geologist / Client: ", 
         "\"As a Mining Geologist, I want to scan the QR code on a paper assay certificate from my drill rig and instantly verify that the grades on the report match the laboratory's tamper-proof database.\"",
         "[Receive PDF CoA] ---> [Scan QR Code with Phone] ---> [Secure HTTPS Verification URL] ---> [Verify Cryptographic Hash & Grades] ---> [Download Assay CSV]")
    ]
    for s_title, s_story, s_flow in stories:
        style_heading(s_title, level=2)
        add_p(s_story, italic=True)
        add_p(s_flow, bold_prefix="Process Flow: ", space_after=8)

    # ==================== 11. ASSUMPTIONS, DEPENDENCIES & RISKS ====================
    style_heading("11 Assumptions, Dependencies, Risks & Mitigations", level=1)
    
    style_heading("11.1 Explicit Technical & Operational Assumptions", level=2)
    assumptions = [
        "The Client will provide dedicated server hardware or cloud hosting (minimum 4 vCPU, 16 GB RAM, 200 GB SSD, Ubuntu 22.04 LTS or Windows Server 2022).",
        "Laboratory balances possess operational RS-232 serial ports or USB-to-Serial converter cables connected to network workstations.",
        "Analytical spectrometers (AAS, ICP, XRF) have instrument software capable of exporting completed run sequences to a local folder in CSV, TXT, or XML format.",
        "The Client will deliver definitive lists of analytical methods, analyte detection limits, CRM certificates, and rate sheets during Milestone 1."
    ]
    for a in assumptions: add_bullet(a)

    style_heading("11.2 Risks & Engineering Mitigations Matrix", level=2)
    risk_table = doc.add_table(rows=6, cols=3)
    risk_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    risk_table.autofit = False
    risk_data = [
        ("Identified Risk", "Impact / Likelihood", "Engineering Mitigation Strategy"),
        ("Serial cable disconnection or unstable weight readings during weighing.", "High / Medium", "Edge Agent enforces strict regex parsing and Mettler/Sartorius stability flags ('ST' vs 'US'). Unstable packets are rejected with audible alerts."),
        ("Spectrometer readings falling below detection limit (<DL) or above range (>UL).", "Medium / High", "System displays raw values in audit view, formats reportable values as '< DL', and triggers automated secondary dilution workflows for over-range samples."),
        ("QC failure on a standard within a batch containing high-priority 'Rush' samples.", "High / Low", "Supervisor can perform an 'Isolated Split Re-Run' for the Rush samples bracketed with fresh QC, without invalidating the parent batch investigation."),
        ("Local laboratory Internet outage during active analytical operations.", "High / Medium", "Edge Gateway buffers balance weights and instrument files locally in an encrypted SQLite store, auto-syncing with PostgreSQL upon reconnection."),
        ("Client requests post-issuance amendment of a signed Certificate of Analysis.", "Medium / Low", "In compliance with ISO 17025 (Clause 7.8.8), the original CoA is never overwritten; an amended certificate (e.g. CoA-REV1) is issued with change rationale.")
    ]
    for idx, (col1, col2, col3) in enumerate(risk_data):
        row = risk_table.rows[idx]
        c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2]
        c1.width = Inches(2.2)
        c2.width = Inches(1.3)
        c3.width = Inches(3.5)
        for c in [c1, c2, c3]: set_cell_margins(c, 50, 50, 70, 70)
        if idx == 0:
            for c in [c1, c2, c3]: set_cell_background(c, HEX_PRIMARY)
            for i_c, text_c in enumerate([col1, col2, col3]):
                p_c = [c1, c2, c3][i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = RGBColor(255, 255, 255)
        else:
            bg = HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF"
            for c in [c1, c2, c3]: set_cell_background(c, bg)
            p1, p2, p3 = c1.paragraphs[0], c2.paragraphs[0], c3.paragraphs[0]
            r1, r2, r3 = p1.add_run(col1), p2.add_run(col2), p3.add_run(col3)
            r1.bold = True
            r1.font.size = r2.font.size = r3.font.size = Pt(9)

    doc.add_page_break()

    # ==================== 12. NOTES, HIGHLIGHTS & CLIENT REQS ====================
    style_heading("12 Contractual Notes, Highlights & Client Requirements", level=1)
    
    style_heading("12.1 Contractual Notes", level=2)
    add_bullet("The timeline doesn’t include design, feedback, and deployment phases.")
    add_bullet("The timeline given is in Working hours and doesn’t include holidays.")
    add_bullet("The client will provide all 3rd Party APIs and dependencies. Any delay will not be calculated in the timeline.")
    add_bullet("A separate Statement of Work (SOW) will be created for any additional pages or features on the website or app.")

    style_heading("12.2 Project Highlights", level=2)
    add_bullet("Project Start: Project would start within one week of awarding.")
    add_bullet("Staging server provided for interim and fast-paced delivery.")
    add_bullet("Source code protected under NDA & IPR and is owned by Client.")
    add_bullet("Project Collaboration and Management tools available for tracking.")
    add_bullet("Any third-party tool, module, or component would be paid for and owned by Client.")

    style_heading("12.3 Requirements from Client", level=2)
    add_bullet("Making choices where the choice impacts the timeline and cost towards an alternative which reduces timelines and costs, balance out on timeline and features.")
    add_bullet("Giving sign-off on designs shared. Ensuring feedback on UI and UX concepts within 2 business days. Any delay will increase the timeline by that many days.")
    add_bullet("Ensuring testing of the system development release testing by their users starting 15 working days before the system release date. Ensuring they have appropriate devices to test the website at least 7 days before the delivery date.")
    add_bullet("Feedback on system flow within 2 Business days of receiving the web and mobile system flow.")
    add_bullet("Buying servers and account details and providing Mobrilz with the credentials.")

    # ==================== 13. PROPOSED TEAM & WORK MODEL ====================
    style_heading("13 Proposed Team & Work Model", level=1)
    add_p("The proposed team to achieve the deliverables in a period of 90 Working days, comprising 35 hrs. / week is as follows:")

    team_table = doc.add_table(rows=5, cols=2)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False
    team_rows = [
        ("Designation", "Availability"),
        ("Project Manager", "Available throughout the project (Single point of contact for sprint coordination)"),
        ("Designers", "Senior UI/UX Specialist (PWA layouts, design system, thermal label templates)"),
        ("Developers", "3 Dedicated Full-Time Developers:\n• Lead Full-Stack Architect (FastAPI, PostgreSQL, Thompson-Howarth)\n• Senior Frontend Engineer (Next.js, AG Grid High-Speed Entry)\n• QA & Instrument Hardware Engineer (RS-232 Balances, File Watchdogs)"),
        ("Quality Analyst", "Dedicated QA Engineer (Test automation, calculation precision, ISO 17025 verification)")
    ]
    for idx, (d1, d2) in enumerate(team_rows):
        row = team_table.rows[idx]
        c1, c2 = row.cells[0], row.cells[1]
        c1.width = Inches(2.2)
        c2.width = Inches(4.8)
        set_cell_margins(c1, 50, 50, 80, 80)
        set_cell_margins(c2, 50, 50, 80, 80)
        if idx == 0:
            set_cell_background(c1, HEX_PRIMARY)
            set_cell_background(c2, HEX_PRIMARY)
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(d1), p2.add_run(d2)
            r1.bold = r2.bold = True
            r1.font.color.rgb = r2.font.color.rgb = RGBColor(255, 255, 255)
        else:
            set_cell_background(c1, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            set_cell_background(c2, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(d1), p2.add_run(d2)
            r1.bold = True
            r1.font.size = r2.font.size = Pt(9.5)

    style_heading("13.1 Work Model", level=2)
    add_bullet("The resources shall work from Mobrilz place of business Noida, India.")
    add_bullet("For requirement gathering, a Project Manager shall coordinate with Client as the point of contact.")
    add_bullet("The weekly meeting shall be set up for status meetings between the Client (Point of Contact) and Mobrilz Point of Contact (Project Manager).")
    add_bullet("The Project Manager & Designer shall be the point of contact for any technical issues related to the project.")

    # ==================== 14. METHODOLOGY & PROCESS FLOW DIAGRAM ====================
    style_heading("14 Project Methodology & Timelines", level=1)
    add_p("The project shall be executed on Agile Methodology, which promotes adaptive planning, evolutionary development and delivery, a time-boxed iterative system approach, and encourages rapid and flexible response to change.")
    add_p("As we gather a better understanding of the project, a project plan shall be created with tentative timelines mentioned.")

    p_flow_hdr = style_heading("Process Flow Diagram", level=2)
    add_p("Our Methodology… Best quality with the best design", italic=True)

    if os.path.exists(flow_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(12)
        doc.add_picture(flow_path, width=Inches(6.8))

    doc.add_page_break()

    # ==================== 15. TERMS AND CONDITIONS ====================
    style_heading("15 Terms and Conditions", level=1)
    tc_points = [
        "The project will be developed on our server as per the requirement. If it needs to be deployed on the client's server, Mobrilz will notify the client accordingly, and the client needs to provide a configured server to Mobrilz as per the need.",
        "Upon full payment of all project fees, the client shall obtain complete and exclusive ownership of the source code, API code, database schema, system architecture, UI/UX designs, and all deliverables created during the project.",
        "Mobrilz confirms that no ongoing royalties, usage fees, or technological dependencies will be imposed. Client will be free to host, maintain, modify, extend, or transfer the application without restrictions.",
        "Mobrilz shall not impose any technological lock-in, encryption, license checks, or control mechanisms that restrict the Client from fully using, modifying, or transferring the application.",
        "The invoice shall be raised on each milestone, to be defined at the time of the creation of the Project Plan.",
        "Free 20 hours of maintenance for CMS and 40 hours for custom projects are given after deployment. Afterwards, maintenance cost applies.",
        "In case the need to make the resource(s) available onsite for study/delivery or any other purpose, the cost shall be borne by the Client (a separate scope of work is provided by Mobrilz as the need arises).",
        "This proposal will be only valid once we receive a signed copy of the same from the Client's end.",
        "The deliverables listed in the proposal above will be referred to during the development of the project. Any new features, additional modules, major changes in workflow, or any other element that is out of scope as per the above will attract a fresh ETA and quote, which will be submitted separately by Mobrilz.",
        "All content, images, texts, videos, LOGO, third-party integration, services, API, plug-ins, etc., information will be provided by the client. If any of those attracts any cost to be acquired, the same will be borne by the Client.",
        "Mobrilz is not liable for writing or publishing the content on the project.",
        "Mobrilz is not responsible for the delay of the project if the necessary information required by the Client, like API/SDK information, third-party plug-ins, Payment gateways and shipping gateway info, etc., is not provided on time by the Client.",
        "Mobrilz will provide 1 design concept for Design work, and there will be 2-3 revisions that can be done as per the Client's remarks. If more revisions are required, then these will be billable.",
        "Mobrilz is not responsible for the delay caused by the malfunctioning of any third-party software integrated with some other system-appreciated works.",
        "General features not described in detail will be carried out as per industry standards and will be supported by open-source scripts when available.",
        "Domain Registration & Hosting Server for the installation of the final product will be bought and set up by the Client as per the project necessity and provided to Mobrilz.",
        "Neither party can hire/contact/work with either of its employees/resources/former employees directly or indirectly during the term of this contract and for 5 years without the written permission from the directors of the company.",
        "Client will ensure that the hosting service provided is compliant with the requirements for the hosting server provided by Mobrilz. Any server setup work needed to be done by MOBRILZ will be chargeable on a per-job basis.",
        "The client has to provide all the account details for Google Developer and Apple developer accounts, and Mobrilz is not responsible for that in case of Mobile App Development.",
        "If there is any rejection of the APPS due to policy issues, Mobrilz will not be responsible for that.",
        "In case of termination by the Client, the milestones paid will not be refunded. However, we will provide you with all the files of the project done until then."
    ]
    for tc in tc_points:
        add_bullet(tc)

    # ==================== 16. SIGNATURES & IN WITNESS WHEREOF ====================
    style_heading("16 Signatures & Acceptance", level=1)
    add_p("IN WITNESS WHEREOF, both parties here have to agree on the finalized scope for this project as of the date.", space_after=16)

    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    
    cell_client_top = sig_table.rows[0].cells[0]
    cell_mobrilz_top = sig_table.rows[0].cells[1]
    cell_client_top.width = cell_mobrilz_top.width = Inches(3.5)
    
    p_cl_hdr = cell_client_top.paragraphs[0]
    r_cl_hdr = p_cl_hdr.add_run("For: CLIENT / COMPANY NAME")
    r_cl_hdr.bold = True
    
    p_mb_hdr = cell_mobrilz_top.paragraphs[0]
    r_mb_hdr = p_mb_hdr.add_run("For: Director - Mobrilz Pvt. Ltd.")
    r_mb_hdr.bold = True

    # Row 1: Signature images / blank
    cell_client_mid = sig_table.rows[1].cells[0]
    cell_mobrilz_mid = sig_table.rows[1].cells[1]
    cell_client_mid.width = cell_mobrilz_mid.width = Inches(3.5)
    
    p_cl_space = cell_client_mid.paragraphs[0]
    p_cl_space.paragraph_format.space_before = Pt(36)
    
    p_mb_sig = cell_mobrilz_mid.paragraphs[0]
    p_mb_sig.paragraph_format.space_before = Pt(4)
    if os.path.exists(sig_path):
        p_mb_sig.add_run().add_picture(sig_path, width=Inches(1.8))
    
    # Row 2: Signature Lines and Titles
    cell_client_bot = sig_table.rows[2].cells[0]
    cell_mobrilz_bot = sig_table.rows[2].cells[1]
    cell_client_bot.width = cell_mobrilz_bot.width = Inches(3.5)
    
    p_cl_line = cell_client_bot.paragraphs[0]
    p_cl_line.add_run("Signature: _________________________\nName: _____________________________\nTitle: ______________________________\nDate: _____ / _____ / 2026")
    
    p_mb_line = cell_mobrilz_bot.paragraphs[0]
    p_mb_line.add_run("Signature: _________________________\nName: Aatish [Director]\nTitle: Director, Mobrilz Pvt. Ltd.\nDate: _____ / _____ / 2026")

    # Destination paths
    out_dir = "/Users/kumarutkarsh/Downloads/LIMS_Proposal_Mobrilz"
    os.makedirs(out_dir, exist_ok=True)
    out_file1 = os.path.join(out_dir, "Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx")
    out_file2 = "/Users/kumarutkarsh/Downloads/Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx"
    
    doc.save(out_file1)
    doc.save(out_file2)
    print(f"Proposal Word document successfully created at:\n  1. {out_file1}\n  2. {out_file2}")

if __name__ == "__main__":
    create_proposal()

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def create_document():
    doc = docx.Document()

    # Set standard margins (0.75 in)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = RGBColor(45, 55, 72) # Slate Dark

    # Colors
    NAVY = RGBColor(15, 34, 64)       # #0F2240
    BLUE = RGBColor(0, 102, 204)      # #0066CC
    CHARCOAL = RGBColor(40, 40, 40)
    MUTED = RGBColor(100, 116, 139)

    logo_path = '/Users/kumarutkarsh/.gemini/antigravity/brain/9afabdcd-8dca-4a4a-ae11-47fe50a4388b/mobrilz_logo_clean.png'

    # ==================== COVER PAGE ====================
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, width=Inches(2.5))
        p_logo.paragraph_format.space_after = Pt(28)

    title_p = doc.add_paragraph()
    title_run = title_p.add_run("ON-DEMAND BEDSIDE DENTAL HYGIENE PLATFORM")
    title_run.font.name = 'Calibri'
    title_run.font.size = Pt(24)
    title_run.font.bold = True
    title_run.font.color.rgb = NAVY
    title_p.paragraph_format.space_after = Pt(6)

    sub_p = doc.add_paragraph()
    sub_run = sub_p.add_run("Comprehensive Case Study, Business Requirements Document (BRD), Statement of Work (SOW), Functional Requirements Specification (FRS) & Implementation Roadmap")
    sub_run.font.name = 'Calibri'
    sub_run.font.size = Pt(13)
    sub_run.font.italic = True
    sub_run.font.color.rgb = BLUE
    sub_p.paragraph_format.space_after = Pt(24)

    # Decorative callout box for meta
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Prepared For:", "Balbir Sohi, RDH — Founder & Clinical Director, Smiles on Wheels (Canada)"),
        ("Prepared By:", "Mobrilz India (Kumar Utkarsh - Project Manager & BA | Kundan - BDM)"),
        ("Project Code / Name:", "SOW-BEDSIDE / Smiles Direct Mobile Healthcare Platform"),
        ("Commercial Scope:", "Phase 1: $8,400 USD | Phase 2: $2,400 USD | Total: $10,800 USD"),
        ("Jurisdiction / Standards:", "Ontario, Canada (CDHO Regulatory Framework, PHIPA, PIPEDA)")
    ]
    for idx, (lbl, val) in enumerate(meta_data):
        row = meta_table.rows[idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.2)
        cell_val.width = Inches(4.8)
        set_cell_background(cell_lbl, "0F2240")
        set_cell_background(cell_val, "F4F6F9")
        set_cell_margins(cell_lbl, 80, 80, 120, 120)
        set_cell_margins(cell_val, 80, 80, 120, 120)
        
        p_l = cell_lbl.paragraphs[0]
        r_l = p_l.add_run(lbl)
        r_l.font.bold = True
        r_l.font.color.rgb = RGBColor(255, 255, 255)
        r_l.font.size = Pt(9.5)
        
        p_v = cell_val.paragraphs[0]
        r_v = p_v.add_run(val)
        r_v.font.color.rgb = CHARCOAL
        r_v.font.size = Pt(9.5)
        if "Commercial Scope" in lbl:
            r_v.font.bold = True

    doc.add_page_break()

    # Helper function for Section Headings
    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = NAVY
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = BLUE
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = CHARCOAL
        return p

    def add_bullet(p_or_text, bold_prefix="", text=""):
        if isinstance(p_or_text, str):
            p = doc.add_paragraph(style='List Bullet')
            bold_prefix = p_or_text
        else:
            p = p_or_text
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.space_before = Pt(0)
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.font.bold = True
            r_b.font.color.rgb = CHARCOAL
        if text:
            r_t = p.add_run(text)
            r_t.font.color.rgb = CHARCOAL

    def create_styled_table(headers, rows_data, col_widths=None):
        t = doc.add_table(rows=len(rows_data)+1, cols=len(headers))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        # Format Header
        hdr_row = t.rows[0]
        for idx, h_text in enumerate(headers):
            cell = hdr_row.cells[idx]
            if col_widths and idx < len(col_widths):
                cell.width = col_widths[idx]
            set_cell_background(cell, "0F2240")
            set_cell_margins(cell, 100, 100, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(h_text)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9.5)
        # Format Data Rows
        for r_idx, r_data in enumerate(rows_data):
            row = t.rows[r_idx + 1]
            bg = "FFFFFF" if r_idx % 2 == 0 else "F8FAFC"
            for c_idx, val in enumerate(r_data):
                cell = row.cells[c_idx]
                if col_widths and c_idx < len(col_widths):
                    cell.width = col_widths[c_idx]
                set_cell_background(cell, bg)
                set_cell_margins(cell, 80, 80, 100, 100)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                r = p.add_run(val)
                r.font.size = Pt(9)
                r.font.color.rgb = CHARCOAL
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_after = Pt(6)
        return t

    # ==================== 1. EXECUTIVE CASE STUDY ====================
    add_h1("1. Executive Case Study & Strategic Analysis")
    
    p = doc.add_paragraph()
    p.add_run("This case study examines the digital transformation of ").font.color.rgb = CHARCOAL
    r_bold = p.add_run("Smiles on Wheels")
    r_bold.font.bold = True
    p.add_run(", a pioneering Canadian mobile oral care provider founded by Balbir Sohi, RDH (featured on Dragons' Den Canada). The objective is to evolve the legacy clinic-on-wheels operation into an agile, Uber-style decentralized bedside care platform connecting bedridden/palliative patients with localized licensed dental hygienists.")

    add_h2("1.1 The Clinical & Humanitarian Problem")
    add_bullet("Severe Health Risk for Bedridden Individuals: ", "Over 80% of elderly and terminal patients in long-term care or private homes suffer from chronic oral neglect. Oral bacterial colonization travels directly into the pulmonary tract, causing aspiration pneumonia and fatal sepsis.")
    add_bullet("Post-COVID Demographic Shift: ", "High long-term care costs and waitlists have forced families across Canada to care for aging, cancer, ALS, and bedbound relatives at home.")
    add_bullet("Total Immobility: ", "These patients cannot be transferred to a conventional dental clinic without costly medical ambulances or severe physical distress.")

    add_h2("1.2 The Bottleneck with the Physical Dental Van Model")
    add_bullet("Operational Inefficiency: ", "Specialized dental trucks are restricted to a <1-hour radius. Travel time, traffic, and high fuel costs limit a team to seeing only 2–3 patients a day versus 10+ in a brick-and-mortar office.")
    add_bullet("Labor & Overhead Spiral: ", "A truck requires a certified dental assistant who also holds a commercial driving qualification, causing high payroll overhead that forces visit prices to rise 10x, making bedside care unaffordable.")
    add_bullet("Hygienist Hesitation: ", "Licensed dental hygienists are unwilling to spend 1–2 hours commuting to a central depot to pick up and drop off a heavy vehicle daily.")

    add_h2("1.3 The Decentralized Marketplace Solution")
    add_bullet("Hyper-Local Uber-Style Dispatch: ", "Empower registered dental hygienists (including retired or part-time practitioners) to service patients within their immediate 15–30 minute neighborhood radius.")
    add_bullet("Overcoming the $10k–$20k Compliance Barrier: ", "Individual hygienists cannot justify $10,000–$20,000/year for practice management software, commercial liability, chart audits, and legal umbrella insurance just to see 2–4 patients a month. Smiles on Wheels provides the institutional umbrella, dispatch platform, and dental EHR access in exchange for a transaction commission.")
    add_bullet("Scalable Kit Logistics: ", "Hygienists carry lightweight, sterilized portable kits. Used kits are shipped back via tracked courier to Balbir's central depot for autoclave reprocessing, eliminating local sterilization burdens.")

    # ==================== 2. BUSINESS REQUIREMENTS DOCUMENT (BRD) ====================
    add_h1("2. Business Requirements Document (BRD)")

    add_h2("2.1 Project Vision & Strategic Goals")
    p = doc.add_paragraph("To build North America's leading digital platform for mobile, in-home, and bedside preventive dental hygiene care, maximizing care delivery while maintaining strict compliance with the College of Dental Hygienists of Ontario (CDHO) and Canadian privacy laws (PHIPA/PIPEDA).")

    add_h2("2.2 Key Stakeholder Personas")
    headers_personas = ["Persona", "Role / Context", "Key Motivations & Needs"]
    rows_personas = [
        ["Patient Caregiver\n(Family / Facility)", "Adult child or nursing coordinator caring for bedbound elderly/palliative patient.", "Needs an easy way to request certified bedside dental hygiene, submit medical history, and pay securely."],
        ["Dental Hygienist\n(Provider)", "Licensed RDH seeking flexible part-time income (2–6 visits/month) near home.", "Wants localized job notifications, zero software/insurance overhead, pre-screened medical charts, and instant digital charting."],
        ["Clinical Admin / Triage\n(Balbir & Team)", "Smiles on Wheels clinical director and triage receptionist.", "Needs to review high-risk medical histories (blood thinners, cardiac issues), assign/broadcast jobs, monitor status, and manage kit sterilization."],
        ["Depot Coordinator", "Sterilization and courier logistics manager.", "Tracks shipment of sterile kits to hygienists and monitors return of contaminated instruments for autoclave reprocessing."]
    ]
    create_styled_table(headers_personas, rows_personas, [Inches(1.8), Inches(2.2), Inches(3.0)])

    add_h2("2.3 Core Business Workflows")
    add_bullet("1. Patient Intake & Medical Screening: ", "Caregiver inputs patient location and completes a conditional medical history (anticoagulants, cardiovascular status, allergies, cognitive condition).")
    add_bullet("2. Clinical Triage & Clearance: ", "Clinical Admin reviews medical risk. If high-risk, requests physician clearance or prescribes pre-medication; once cleared, creates an active dispatch ticket.")
    add_bullet("3. Geolocation Matching & Broadcast: ", "System identifies active hygienists within the patient's postal code/sub-region (e.g., East Toronto, Mississauga, Brampton) and sends push notifications.")
    add_bullet("4. Acceptance & Bedside Visit: ", "First available qualified hygienist accepts the ticket, reviews summary, navigates to residence with portable kit, and completes care.")
    add_bullet("5. Seamless Bedside Charting: ", "Hygienist launches cloud-based Chrome/mobile Dental EHR directly via app to complete regulatory chart notes.")
    add_bullet("6. Logistics & Payout: ", "Used kit is sealed and courier-returned. Admin approves completed visit; payment is captured via Stripe and hygienist payout is calculated.")

    add_h2("2.4 Healthcare & Regulatory Compliance (Canada)")
    add_bullet("PHIPA / PIPEDA Compliance: ", "All Personal Health Information (PHI) encrypted using AES-256 at rest and TLS 1.3 in transit. Cloud hosting strictly pinned to Canadian data regions (AWS Montreal / ca-central-1).")
    add_bullet("CDHO Record Retention: ", "Audit logs of all medical history access, provider assignments, and clinical clearances maintained for a minimum of 10 years per Ontario dental regulations.")

    # ==================== 3. STATEMENT OF WORK (SOW) ====================
    add_h1("3. Statement of Work (SOW) & Commercial Terms")

    p = doc.add_paragraph("This Statement of Work defines the contractual scope, milestone schedule, deliverables, and commercial pricing agreed between Mobrilz India and Smiles on Wheels.")

    add_h2("3.1 Fixed Pricing Breakdown")
    headers_pricing = ["Phase", "Scope Description", "Timeline", "Fixed Investment"]
    rows_pricing = [
        ["Phase 1 (MVP)", "Core Marketplace, Patient Web Intake, Clinical Triage Admin Panel, Hygienist Mobile App (iOS/Android), Cloud EHR Deep Link, Stripe Payments, Deployment.", "12–14 Weeks", "$8,400 USD"],
        ["Phase 2 (Scale)", "Automated Courier API (Canada Post/FedEx) for Kit Tracking, Push Notification Enhancements, CDHA/ODA Insurance Receipt Generator, Advanced Analytics.", "4–6 Weeks", "$2,400 USD"],
        ["Total Project", "Complete End-to-End Enterprise Bedside Dental Hygiene Solution", "16–20 Weeks", "$10,800 USD"]
    ]
    create_styled_table(headers_pricing, rows_pricing, [Inches(1.5), Inches(3.2), Inches(1.1), Inches(1.2)])

    add_h2("3.2 Phase 1 Milestone Payment Schedule ($8,400 USD)")
    headers_ms1 = ["Milestone", "Deliverables Included", "% Due", "Amount (USD)"]
    rows_ms1 = [
        ["M1: Inception & UI/UX Design", "Final SRS/FRS approval, Clickable Figma Prototype (Patient Web, Hygienist App, Admin Panel), Architecture & Canadian DB Schema.", "25%", "$2,100 USD"],
        ["M2: Backend & Admin Triage", "Secure AWS Canada deployment, Patient Medical History Web Engine, Admin Case Management & Triage Clearance Panel.", "30%", "$2,520 USD"],
        ["M3: Mobile App & Dispatch", "Cross-Platform Hygienist App (iOS & Android), Geofenced Job Broadcast, Cloud Dental EHR Deep Link, Stripe Payment Gateway.", "30%", "$2,520 USD"],
        ["M4: UAT, Launch & App Stores", "End-to-end integration testing, PHIPA audit, App Store & Google Play Store submission, Admin Staff Training & Handover.", "15%", "$1,260 USD"]
    ]
    create_styled_table(headers_ms1, rows_ms1, [Inches(1.8), Inches(3.4), Inches(0.8), Inches(1.0)])

    add_h2("3.3 Phase 2 Milestone Payment Schedule ($2,400 USD)")
    headers_ms2 = ["Milestone", "Deliverables Included", "% Due", "Amount (USD)"]
    rows_ms2 = [
        ["M5: Courier & Logistics API", "Automated shipping label generation (Canada Post/FedEx API) for sterile kit dispatch and tracked courier return.", "50%", "$1,200 USD"],
        ["M6: Insurance & Financial Scale", "Standardized Canadian Dental Association (CDA) claim form generation, automated hygienist bank payouts, and executive metrics.", "50%", "$1,200 USD"]
    ]
    create_styled_table(headers_ms2, rows_ms2, [Inches(1.8), Inches(3.4), Inches(0.8), Inches(1.0)])

    add_h2("3.4 Technology Stack Matrix")
    headers_tech = ["Layer", "Technology Selected", "Justification & Benefits"]
    rows_tech = [
        ["Hygienist Mobile App", "Flutter (Dart) / React Native", "Single codebase for iOS & Android; high performance, camera & GPS support, offline caching."],
        ["Patient & Caregiver Web", "React.js / Next.js + Tailwind CSS", "Fast, mobile-responsive, frictionless booking without requiring caregiver app installation."],
        ["Admin Web Portal", "React.js + Ant Design / Material UI", "Enterprise dashboard for rapid medical chart triage, mapping, and ticket dispatch."],
        ["Backend API & Microservices", "Node.js (NestJS / Express) + TypeScript", "Robust REST/WebSocket API with strict typing, role-based access control, and high throughput."],
        ["Database & Security", "PostgreSQL (RDS Canada) + Redis", "Relational integrity for complex medical histories; AES-256 field-level encryption."],
        ["Cloud Hosting", "AWS Canada Central (Montreal)", "Guarantees PHIPA/PIPEDA compliance for Canadian patient health data sovereignty."]
    ]
    create_styled_table(headers_tech, rows_tech, [Inches(1.8), Inches(2.2), Inches(3.0)])

    # ==================== 4. FUNCTIONAL REQUIREMENTS (FRS) ====================
    add_h1("4. Functional Requirements Specification (FRS)")

    add_h2("4.1 Module 1: Patient & Caregiver Intake Web Portal")
    add_bullet("FR-1.1 Service Address & Postal Code Geovalidation: ", "System checks whether the patient residence falls within active Smiles on Wheels operational regions.")
    add_bullet("FR-1.2 Dynamic Medical History Questionnaire: ", "Collects mandatory health indicators: mobility level (bedbound, wheelchair, hospice), anticoagulant/blood thinner medications, artificial heart valves, joint replacements, cognitive status, and primary physician contact.")
    add_bullet("FR-1.3 Digital Informed Consent: ", "Caregiver/guardian signs electronic consent for in-home bedside dental hygiene, clinical record sharing, and cancellation terms.")
    add_bullet("FR-1.4 Payment Pre-Authorization: ", "Credit card pre-authorization via Stripe to secure the booking; final capture occurs upon treatment completion.")

    add_h2("4.2 Module 2: Admin Clinical Triage & Dispatch Engine")
    add_bullet("FR-2.1 Clinical Risk Flagging: ", "Automated classification of intake forms into 'Routine Care' or 'High Risk' (e.g., patient on high-dose warfarin or requiring antibiotic prophylaxis).")
    add_bullet("FR-2.2 Medical Clearance Gate: ", "Admin can approve, reject, or request additional physician notes before any ticket can be broadcast to hygienists.")
    add_bullet("FR-2.3 Zone-Based Job Broadcast: ", "Dispatches approved requests to hygienists filtered by postal code/regional radius (e.g., Peel Region, York Region, City of Toronto).")
    add_bullet("FR-2.4 Manual Override: ", "Dispatcher can directly assign a preferred hygienist for specific recurring or palliative cases.")

    add_h2("4.3 Module 3: Dental Hygienist Mobile Application")
    add_bullet("FR-3.1 Credentialing & Onboarding: ", "Hygienists submit CDHO license number, CPR-HCP certification, photo ID, and direct deposit info. Admin approves before account activation.")
    add_bullet("FR-3.2 Neighborhood & Radius Selection: ", "Hygienist sets service territory (e.g., 10 km, 20 km) and toggle switch for 'Available Now / On Duty'.")
    add_bullet("FR-3.3 Push Notifications & Job Acceptance: ", "Displays patient condition summary, neighborhood (exact address masked until accepted), date/time, and estimated payout. 15-minute countdown to accept.")
    add_bullet("FR-3.4 Integrated Navigation: ", "Once accepted, displays full address, emergency family contact, and one-tap launch to Google Maps / Apple Maps.")
    add_bullet("FR-3.5 Dental EHR Deep Link: ", "Dedicated action button 'Open Bedside Charting' opens the Chrome-based cloud dental software in a secure embedded webview with session pass-through.")
    add_bullet("FR-3.6 Kit Status Update: ", "Hygienist marks Kit #1 used; system prompts whether backup Kit #2 is available or replenishment is needed.")

    add_h2("4.4 Module 4: Sterilization Kit Logistics Subsystem")
    add_bullet("FR-4.1 Kit Barcode / Serial Tracking: ", "Every physical instrument kit has a unique ID barcode. Assigned kits are mapped to active hygienists.")
    add_bullet("FR-4.2 Return & Replenishment Trigger: ", "When a hygienist logs 2 completed procedures, an automated courier return bag and pre-paid shipping label are generated.")
    add_bullet("FR-4.3 Central Depot Scan-In: ", "Admin scans contaminated kit as received, logs autoclave cycle batch number, and marks kit sterile/ready for reissue.")

    # ==================== 5. USER FLOWS & SCENARIOS ====================
    add_h1("5. Detailed User Flows, Case Scenarios & User Stories")

    add_h2("5.1 First-Person User Stories")
    add_bullet("As a Family Caregiver (Simran): ", "'I want to easily book a certified bedside dental cleaning for my bedbound 82-year-old mother with dementia, fill out her cardiac medication history online, and receive text updates on when the hygienist is arriving, so that my mother avoids lung infections without the trauma of leaving her bed.'")
    add_bullet("As a Registered Dental Hygienist (Preet): ", "'I want to work 4 flexible hours on weekends near my home in Brampton, view pre-screened medical summaries so I know my patient's safety status in advance, chart notes instantly on my iPad, and receive automated direct deposits without dealing with billing or $15k software costs.'")
    add_bullet("As the Clinical Director (Balbir): ", "'I want a centralized dashboard where my team reviews medical histories, flags patients who need antibiotic pre-medication, verifies hygienist licensing, and tracks sterile instrument kits so we maintain 100% CDHO compliance while scaling across Ontario.'")

    add_h2("5.2 End-to-End Case Scenario: Palliative Patient Bedside Visit")
    p_sc = doc.add_paragraph()
    p_sc.add_run("Scenario Context: ").font.bold = True
    p_sc.add_run("Mr. Robert Henderson (78, bedbound with advanced cancer) resides in Scarborough. Daughter Karen notices bad breath and difficulty swallowing, worrying about aspiration pneumonia.")
    
    headers_flow = ["Step", "Actor", "Action & System Response"]
    rows_flow = [
        ["1. Booking Request", "Karen (Daughter)", "Visits Smiles Direct portal. Selects 'Bedside Preventive Care'. Enters address and completes medical intake (notes: palliative, bedbound, on blood thinners). Pre-authorizes payment."],
        ["2. Clinical Review", "Balbir (Admin)", "Receives notification 'High Risk Case - Anticoagulant'. Balbir reviews dosage, adds clinical protocol note 'Gentle ultrasonic + manual debridement only; suction required', and approves case."],
        ["3. Job Broadcast", "System Engine", "System calculates 4 active hygienists within 15 km of Scarborough. Sends push notification with case summary and fee."],
        ["4. Job Acceptance", "Anita, RDH", "Anita accepts job on mobile app. Unlocks patient address and care notes. Prepares portable Kit #A102."],
        ["5. Bedside Care", "Anita, RDH", "Arrives at residence, completes gentle cleaning, monitors vitals. Taps 'Open Bedside Charting' in app, completing Ontario clinical notes directly in the cloud EHR."],
        ["6. Wrap-Up & Return", "Anita & System", "Anita marks visit complete and Kit #A102 used. Stripe captures fee ($220 CAD). Anita receives $140 payout. Courier ticket generated to return Kit #A102 to depot."]
    ]
    create_styled_table(headers_flow, rows_flow, [Inches(1.5), Inches(1.5), Inches(4.0)])

    # ==================== 6. EXPLICIT ASSUMPTIONS ====================
    add_h1("6. Detailed Explicit Assumptions")

    add_h2("6.1 Clinical & Regulatory Assumptions")
    add_bullet("A-01: Independent Contractor Status: ", "Dental Hygienists operate as registered independent contractors holding active good-standing registration with the CDHO and individual or umbrella professional malpractice coverage.")
    add_bullet("A-02: Non-Surgical Preventive Scope: ", "Services dispatched through this platform are strictly preventive oral hygiene (scaling, root planing, polish, fluoride, antimicrobial irrigation). Surgical or restorative dentistry requiring a DDS is out of scope.")
    add_bullet("A-03: Sterilization Protocol: ", "Central autoclave sterilization of instrument kits meets or exceeds Public Health Ontario and CDHO Infection Prevention and Control (IPAC) guidelines.")

    add_h2("6.2 Technical & Third-Party Assumptions")
    add_bullet("A-04: Cloud Dental EHR Interface: ", "The web-based dental software procured by Smiles on Wheels is accessible via modern Chrome mobile/tablet browsers. Phase 1 provides direct embedded SSO/URL launch; Phase 2 explores bidirectional API if permitted by EHR vendor.")
    add_bullet("A-05: Payment Processing: ", "Smiles on Wheels holds an active Canadian Stripe account capable of CAD processing, pre-authorizations, and automated Stripe Connect payouts.")
    add_bullet("A-06: SMS & Push Services: ", "Twilio (for SMS alerts) and Google Firebase (for mobile push notifications) accounts will be provisioned by the client.")

    # ==================== 7. FINAL DEPENDENCIES TABLE ====================
    add_h1("7. Developer-Ready Final Dependencies Table")

    headers_dep = ["Dependency ID", "Component / Service", "Owner", "Impact on Development / Critical Path"]
    rows_dep = [
        ["DEP-01", "Cloud Dental EHR Access & URL Spec", "Client (Balbir)", "Required by Week 3 to build the embedded charting bridge and session URL generator."],
        ["DEP-02", "Canadian AWS Account (ca-central-1)", "Mobrilz / Client", "Required by Week 4 for setting up PHIPA-compliant PostgreSQL and staging servers."],
        ["DEP-03", "Stripe Canada Connect Account", "Client", "Required by Week 8 for payment gateway integration and automated contractor payouts."],
        ["DEP-04", "Apple Developer & Google Play Accounts", "Client", "Required by Week 9 for provisioning push notification certs and beta TestFlight distribution."],
        ["DEP-05", "Medical Intake Protocol Document", "Client (Clinical)", "Required by Week 2 to finalize conditional logic for blood thinners, cardiac, and dementia."],
        ["DEP-06", "Courier Logistics Partner & Rates", "Client", "Required for Phase 2 to integrate Canada Post / FedEx shipping API."]
    ]
    create_styled_table(headers_dep, rows_dep, [Inches(1.2), Inches(2.2), Inches(1.2), Inches(2.4)])

    # ==================== 8. EDGE CASES & EXCEPTION HANDLING ====================
    add_h1("8. Comprehensive Edge Cases & Exception Handling")

    headers_edge = ["Category", "Edge Case Scenario", "System & Operational Mitigation Protocol"]
    rows_edge = [
        ["Clinical Safety", "Patient has acute medical crisis or cardiac distress during treatment.", "Hygienist app features persistent red 'Medical Emergency' button: triggers 911 call prompt, alerts Smiles on Wheels clinical desk, logs incident timestamp, and suspends billing."],
        ["Clinical Safety", "Patient refuses care due to dementia agitation or extreme discomfort.", "Hygienist logs 'Incomplete - Patient Refusal'. Platform bills nominal travel assessment fee ($50 CAD) to compensate hygienist; clinical notes logged in EHR."],
        ["Hygienist Operations", "Accepted hygienist cancels <2 hours before scheduled bedside visit.", "Automated priority alert dispatched to backup on-duty hygienists with a $25 surge incentive. If unfulfilled, SMS notification sent to caregiver with instant reschedule option."],
        ["Connectivity", "Zero cellular/WiFi connectivity in basement apartment or rural facility.", "Hygienist app caches patient intake summary locally. Local visit timestamps and completion status queue in SQLite and sync automatically upon reconnection."],
        ["Logistics", "Instrument kit seal is broken or compromised upon arrival.", "Hygienist inspects kit tamper-evident indicator. If compromised, protocol forbids use. Hygienist switches to backup Kit #2; app prompts reporting of defective kit for depot audit."],
        ["Medical Intake", "Caregiver fails to disclose severe anticoagulant medication in intake.", "Hygienist conducts bedside verification checklist prior to scaling. If unrecorded blood thinners discovered, hygienist pauses procedure and calls Balbir via in-app speed dial for clearance."],
        ["Financial", "Stripe payment capture fails after treatment completion (e.g. card expired).", "System sends automated SMS/email payment link to caregiver. If unpaid after 48 hours, admin dashboard flags account; hygienist payout remains guaranteed by platform."]
    ]
    create_styled_table(headers_edge, rows_edge, [Inches(1.4), Inches(2.2), Inches(3.4)])

    # Save document
    out_file = '/Users/kumarutkarsh/.gemini/antigravity/brain/9afabdcd-8dca-4a4a-ae11-47fe50a4388b/Smiles_On_Wheels_Mobile_Dental_Hygiene_Platform_Proposal_BRD_SOW_FRS.docx'
    doc.save(out_file)
    print("Document successfully created and saved at:", out_file)

if __name__ == '__main__':
    create_document()

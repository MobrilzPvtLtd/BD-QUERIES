import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

base_doc_path = '/Users/kumarutkarsh/.gemini/antigravity/brain/9afabdcd-8dca-4a4a-ae11-47fe50a4388b/Smiles_On_Wheels_Mobile_Dental_Hygiene_Platform_Proposal_BRD_SOW_FRS.docx'
doc = docx.Document(base_doc_path)

NAVY = RGBColor(15, 34, 64)       # #0F2240
BLUE = RGBColor(0, 102, 204)      # #0066CC
CHARCOAL = RGBColor(40, 40, 40)
DARK_GREEN = RGBColor(22, 101, 52) # #166534

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(20)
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
    p.paragraph_format.space_before = Pt(14)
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
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.color.rgb = CHARCOAL
    return p

def add_bullet(bold_prefix="", text=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(0)
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.bold = True
        r_b.font.color.rgb = CHARCOAL
    if text:
        r_t = p.add_run(text)
        r_t.font.color.rgb = CHARCOAL
    return p

def create_styled_table(headers, rows_data, col_widths=None):
    t = doc.add_table(rows=len(rows_data)+1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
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
    # Rows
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

# ==================== APPEND VERSION 2.0 ====================
doc.add_page_break()

# Version Header Banner
p_ver = doc.add_paragraph()
r_ver = p_ver.add_run("========================================================================\nDOCUMENT UPDATE: VERSION 2.0 (CLIENT-ALIGNED LEAN SOW & PLAN)\n========================================================================")
r_ver.font.bold = True
r_ver.font.size = Pt(13)
r_ver.font.color.rgb = DARK_GREEN
p_ver.paragraph_format.space_after = Pt(12)

add_h1("Version 2.0: Streamlined Implementation Plan & Specification")

# Document Revision History Table
p_sub = doc.add_paragraph("Document Control & Revision History:")
p_sub.paragraph_format.space_after = Pt(4)

headers_rev = ["Version", "Release Date", "Author / Role", "Summary of Scope Changes & Client Feedback"]
rows_rev = [
    ["v1.0", "Nov 02, 2026", "Utkarsh & Kundan (Mobrilz)", "Initial Enterprise Blueprint (Full 2-Sided Marketplace, Patient Web Intake, Clinical Risk Triage, Stripe Payments, Courier APIs - $10,800). Preserved above."],
    ["v2.0", "Nov 04, 2026", "Utkarsh & Kundan (Mobrilz)", "Lean Provider App & Internal Dispatch Pivot. Removed patient portal, patient billing, complex medical intake, and courier APIs based on Balbir Sohi's feedback. Focused strictly on Hygienist Sign-up, Map Zones, Availability Calendar, Claim-based Schedule Locking, and Month-End Visit Count Payroll."]
]
create_styled_table(headers_rev, rows_rev, [Inches(0.9), Inches(1.1), Inches(1.8), Inches(3.2)])

add_h2("2.0.1 Client Feedback & Change Request Rationale")
p_quote = doc.add_paragraph()
p_quote.paragraph_format.left_indent = Inches(0.4)
p_quote.paragraph_format.right_indent = Inches(0.4)
r_q = p_quote.add_run("Client Feedback (Balbir Sohi):\n\"We need to book time to go over this as I feel this much work is not required as I have already other software. This is way too much than what I want to spend. We only need an app for hygienists to sign up, that's all. I only need an app where dental hygienists can register themselves as providers, and the app keeps them organized by geographic area, meaning it integrates a map. They can select which days they are available, and we then add the patient to the schedule for that day with very minimal information, as our software will have all the details. This will only block time on that date, and the hygienist selects who will be available to see that patient. Once selected by the hygienist, it will only show in her schedule, not to other hygienists. Once done we mark done and it will count end of month total number so we pay them.\"")
r_q.font.italic = True
r_q.font.size = Pt(9.5)
r_q.font.color.rgb = RGBColor(70, 70, 70)

add_h2("2.0.2 Scope De-scoping Matrix (What was eliminated vs retained)")
headers_elim = ["Feature / Capability", "Status in v2.0", "Technical & Operational Justification"]
rows_elim = [
    ["Patient Web Intake Portal", "ELIMINATED", "Caregivers/patients call Smiles on Wheels directly. Office staff enter records into existing dental software."],
    ["Deep Medical Risk Triage", "ELIMINATED", "Clinical screening and medical history are handled inside Balbir's existing dental software."],
    ["Patient Stripe Payments", "ELIMINATED", "Patient fee collection is managed directly through Smiles on Wheels' clinical billing system."],
    ["Courier & Autoclave Barcodes", "ELIMINATED", "Physical kit handling is managed offline by existing depot staff."],
    ["Hygienist Sign-up & Map Zones", "RETAINED & STREAMLINED", "Core requirement: RDH registration, CDHO license capture, and home-base radius on map."],
    ["Date Availability Calendar", "RETAINED & STREAMLINED", "Core requirement: Hygienists tap to select dates they are available to work."],
    ["Minimal Patient Slot Dispatch", "NEW LEAN WORKFLOW", "Admin inputs only Patient ID/Code, Neighborhood/Postal Code, and Time Window."],
    ["Claim & Schedule Locking", "NEW LEAN WORKFLOW", "First available RDH in the zone claims the visit; it immediately locks to her calendar and hides from others."],
    ["Mark Done & Monthly Payroll Tally", "NEW LEAN WORKFLOW", "Hygienist/Admin marks 'Done'; system tallies completed visits per hygienist per month for payroll."]
]
create_styled_table(headers_elim, rows_elim, [Inches(1.8), Inches(1.8), Inches(3.4)])

add_h2("2.0.3 Version 2.0 System Architecture & End-to-End Workflow")
add_bullet("1. Hygienist Registration & Map Onboarding: ", "Hygienist registers with Name, Phone, Email, CDHO License #, and pinpoints her home base and travel radius (e.g., Brampton - 15 km) on an integrated Google Map.")
add_bullet("2. Availability Declaration: ", "Hygienist opens an in-app monthly calendar and taps dates to mark 'Available' (e.g., available on Nov 10, 14, 21).")
add_bullet("3. Admin Adds Patient Slot: ", "When a patient requests bedside care, Smiles on Wheels staff creates a dispatch slot with minimal data: Date, Time Window, Patient Code/Initials, Address/Neighborhood, and Bedside Notes (e.g., ground floor entrance).")
add_bullet("4. Filtered Job Broadcast: ", "The system checks active hygienists who are (a) marked Available on that date and (b) cover that geographic radius. A push notification is sent to them.")
add_bullet("5. Self-Selection & Schedule Locking: ", "The hygienist reviews the request. When she taps 'Accept / Claim', the slot is locked to her personal schedule. It instantly disappears from the feeds of all other hygienists.")
add_bullet("6. Service Delivery & 'Mark Done': ", "The hygienist visits the patient. Upon completion, she taps 'Mark Done' (or Admin confirms).")
add_bullet("7. Month-End Payout Calculation: ", "The Admin dashboard displays the monthly count of completed visits per hygienist (e.g., Preet: 4 visits, Anita: 2 visits, Sarah: 6 visits). Includes one-click CSV export for direct bank e-transfers.")

add_h2("2.0.4 Revised 3-Week Implementation Roadmap")
headers_sprint = ["Sprint / Week", "Milestone Focus", "Target Deliverables & Milestones"]
rows_sprint = [
    ["Week 1 (Days 1–5)", "UI/UX & Core Backend", "Finalize wireframes for Hygienist App & Admin Dispatcher; setup database, auth, and Google Maps radius integration."],
    ["Week 2 (Days 6–10)", "Hygienist App Build", "Hygienist Registration, CDHO license upload, interactive Availability Calendar, and Job Feed UI."],
    ["Week 3 (Days 11–15)", "Dispatch, Locking & Payroll", "Admin slot creation, real-time push notifications, first-come schedule locking, 'Mark Done' toggle, and month-end payroll tally table."],
    ["Week 4 (Days 16–18)", "UAT, Polish & Store Release", "End-to-end testing with Balbir's team, APK/TestFlight distribution, and App Store submission."]
]
create_styled_table(headers_sprint, rows_sprint, [Inches(1.6), Inches(1.8), Inches(3.6)])

add_h2("2.0.5 Revised Commercial Proposal & Payment Schedule")
p_cost = doc.add_paragraph("Because the extraneous patient-facing and billing subsystems have been eliminated, the total investment is dramatically reduced to align with Balbir's budget and target ROI:")
p_cost.paragraph_format.space_after = Pt(4)

headers_cost_v2 = ["Milestone", "Scope Included", "% Due", "Amount (USD)"]
rows_cost_v2 = [
    ["M1: Project Kickoff & UI Wireframes", "Approval of v2.0 lean screens (Hygienist App & Admin Dispatch), Google Maps setup, and database initialization.", "35%", "$1,000 USD"],
    ["M2: Beta Build Delivery", "Functional Hygienist App (iOS/Android) with Registration, Availability Calendar, and Admin Slot Dispatch with Schedule Locking.", "40%", "$1,200 USD"],
    ["M3: Final Sign-off & Store Deployment", "Month-end visit count payroll module, 'Mark Done' logic, UAT sign-off, and production deployment.", "25%", "$700 USD"],
    ["Total Revised Investment", "Complete Lean Provider App & Admin Dispatch Solution", "100%", "$2,900 USD"]
]
create_styled_table(headers_cost_v2, rows_cost_v2, [Inches(2.2), Inches(3.0), Inches(0.8), Inches(1.0)])

add_h2("2.0.6 Edge Cases & Operational Rules (v2.0 Specific)")
add_bullet("1. Unclaimed Patient Slot: ", "If no hygienist claims an open slot within 6 hours of the appointment date, an automated alert flags Balbir's admin dashboard to manually assign or re-contact a specific hygienist.")
add_bullet("2. Hygienist Cancellation After Locking: ", "If an assigned hygienist cancels, she taps 'Release Slot' (requires 12 hours notice). The slot immediately returns to the open broadcast pool and sends a priority alert to other available hygienists in that zone.")
add_bullet("3. Dispute on 'Done' Status: ", "If a hygienist marks 'Done' by error or a visit is cut short, Admin has master override to toggle visit status between 'Completed', 'Cancelled', or 'Disputed'.")
add_bullet("4. Month-End Reporting Cut-Off: ", "System automatically freezes completed visits at 11:59 PM EST on the final calendar day of each month, generating a clean downloadable payroll summary for accountant reconciliation.")

# Save updated document
out_downloads = '/Users/kumarutkarsh/Downloads/Smiles_On_Wheels_Mobile_Dental_Hygiene_Platform_Proposal_BRD_SOW_FRS.docx'
out_brain = '/Users/kumarutkarsh/.gemini/antigravity/brain/9afabdcd-8dca-4a4a-ae11-47fe50a4388b/Smiles_On_Wheels_Mobile_Dental_Hygiene_Platform_Proposal_BRD_SOW_FRS.docx'

doc.save(out_downloads)
doc.save(out_brain)
print("Updated document saved successfully at:", out_downloads)

# MEP Contractor Maintenance Works Platform — BRD & Technical Execution Blueprint

**Client:** Creatives Electromechanical Contg LLC (Ras Al Khaimah / Dubai, UAE)  
**Corporate Website:** [creativescec.com](http://www.creativescec.com/)  
**Target Domain:** Commercial, Residential & Industrial MEP (Mechanical, Electrical, Plumbing, HVAC & Fire Safety) Maintenance & Facility Care  
**Architecture Model:** Multi-Platform Enterprise CAFM / CMMS (Web Admin Portal + Field Operations Mobile App)  
**Current Version:** v1.3.0 (Client Formal Feedback & Milestone Realignment)  

---

## 1. Requirement Analysis & Feasibility Verdict

### 1.1 What Does the Client Want?
The client (Engr. Hamdan Aly, Managing Director at **Creatives Electromechanical Contg LLC**) requires a digital platform to streamline their electro-mechanical contracting operations across the UAE. The system unifies four operational pillars:
1. **Multi-Property & Multi-Site Facility Hierarchy:** Managing MEP infrastructure across corporate towers, residential compounds, industrial facilities, and active project handover sites.
2. **Dual-Track Maintenance Operations:**
   - **Corrective Maintenance (Breakdown / Reactive):** Rapid issue ticketing, automated dispatch, diagnostic quoting, milestone payments, and resolution.
   - **Preventive Maintenance (PPM / Annual Maintenance Contracts - AMC):** Scheduled asset service routines (HVAC filter replacements, chiller condenser chemical cleaning, fire pump pressure checks, LV panel thermal imaging) with automated recurrence calendars and AMC client profiles that automatically waive call-out fees.
3. **End-to-End Financial Transactions (Integrated Payment Gateway):**
   - **Stage 1 (Advance / Mobilization Deposit):** Fixed 150 AED call-out fee (VAT-inclusive) paid upfront before technicians mobilize, generating an instant FTA Advance Tax Invoice.
   - **Stage 2 (On-Completion Balance):** The 150 AED deposit is credited/offset against the final repair bill if work is carried out. Balance settled upon customer verification and digital job completion sign-off.
4. **Client Feedback & Quality Scoring:** Star rating, multi-category review (punctuality, technical workmanship, cleanliness), and formal sign-off.
5. **Unified Role Governance:** Segregated operational dashboards for Admin/Super Admin, Supervisors/Dispatchers, Mobile Field Technicians, and Property Owners/Facility Clients.
6. **Bilingual Support from Day 1:** Full English and Arabic interfaces with Right-to-Left (RTL) layout rendering across all apps, web portals, and generated tax invoices.

### 1.2 Feasibility Verdict: Is This Doable?
**Yes, 100% doable and standard enterprise-grade practice.**
The project maps directly to modern Computerized Maintenance Management Systems (CMMS / CAFM) with embedded payment gateway capabilities. Key architectural highlights include:
- **Offline-First Mobile Sync:** Enables technicians to work in shielded basement plant rooms and concrete substations with zero connectivity.
- **Two-Stage Financial Offset Ledger:** Seamlessly credits the 150 AED call-out deposit against final repair quotations.
- **Day-1 Arabic RTL Localization:** Native mirroring for Arabic typography, navigation, forms, and FTA-compliant tax invoices.

---

## 2. Multi-Persona User Journeys (First-Person Step-by-Step Case Scenarios)

### User Type 1: The Client / Property Owner / Facility Manager
> *"I manage a commercial building or own residential properties under an MEP contract with Creatives Electromechanical Contg LLC. I need to report faults instantly, track technician arrivals, pay milestone invoices securely, and ensure my equipment is maintained without disruption."*

#### Case Scenario A: Raising a Corrective (Emergency / Reactive) Work Order
1. **Login & Language Preference:** I open the mobile app (or web portal) and choose my preferred language (**English** or **العربية**). I log in using my UAE mobile number with instant SMS OTP.
2. **Property Selection:** My registered properties appear in the drawer. I select *"Julphar Commercial Tower - Floor 14 - Office 1402"*.
3. **Fault Logging:** I tap "Request Maintenance" and select the trade: `HVAC -> Chilled Water Fan Coil Unit (FCU)`.
4. **Issue Description & Media Upload:** I specify the problem: *"FCU is leaking chilled water onto ceiling tiles and not cooling."* I snap two photos of the dripping unit and record a 10-second audio clip of the rattling fan motor.
5. **Urgency & Access Window:** I tag the priority as `High / Critical` and choose an access time window: *"Today between 2:00 PM – 5:00 PM"*.
6. **Advance Payment Authorization (150 AED VAT-Inclusive):** The app informs me that an upfront visit/call-out deposit of **150 AED** (142.86 AED + 7.14 AED VAT) is required to dispatch the engineering crew, and that *this amount will be fully deducted from the final repair cost if work is approved*. I tap "Pay 150 AED", authenticate via **Apple Pay** (or credit card), and receive an instant **FTA Tax Invoice for Advance Payment** with a QR code and ticket number `#WO-8942`.
7. **Real-Time Tracking:** I receive a push notification when a supervisor assigns a technician. I can see the assigned technician's profile (name, photo, phone, trade certification) and track their estimated arrival time.
8. **Scope & Estimate Approval (On-Site Parts Quote):** The technician inspects the unit and discovers a blown actuator valve. An itemized estimate appears on my phone:
   - Part: Honeywell 2-Way Actuator Valve = 320.00 AED
   - Labor & Testing = 180.00 AED
   - Net Repair Base = 500.00 AED
   - 5% UAE VAT = 25.00 AED
   - Gross Repair Total = 525.00 AED
   - **Less Advance Call-Out Deposit Credited = -150.00 AED**
   - **Net Balance Payable on Completion = 375.00 AED** (357.14 AED net + 17.86 AED VAT)  
   I tap **"Approve Estimate"**.
9. **Work Verification & Digital Sign-off:** Once the technician completes the repair, my phone notifies me: *"Work Completed. Please Inspect."* I inspect the cooling and dry ceiling, take the technician's phone (or open my app), and draw my signature on the screen to acknowledge completion.
10. **Balance Settlement:** The app displays the final settlement screen (Net Balance: 375 AED). I tap "Pay Balance via Apple Pay / Card". The transaction clears in 2 seconds, and a consolidated bilingual (Arabic & English) FTA PDF tax invoice is automatically emailed to my account.
11. **Feedback & Rating:** A feedback modal prompts me: I rate the service 5 stars, check tags `[On Time, Clean Worksite, High Quality]`, write *"Excellent quick response"*, and submit.

#### Case Scenario B: Diagnostic Visit Only (No Repair Carried Out)
1. If the technician inspects the unit and determines it is obsolete or if I choose not to proceed with the repair quotation:
2. The technician closes the visit as *"Inspection Only"*.
3. The 150 AED advance deposit is retained as the fixed diagnostic call-out fee.
4. The system issues a final diagnostic report attached to the initial advance tax invoice.
5. Net Balance Due = 0 AED. Ticket is closed and archived.

#### Case Scenario C: AMC Contract Client
1. If I have an active Annual Maintenance Contract (AMC), the app recognizes my property status.
2. The 150 AED call-out deposit is automatically **waived ($0 AED checkout)**.
3. The ticket is immediately dispatched with contract hours tracked against my AMC quota.

---

### User Type 2: The MEP Field Technician
> *"I am an electromechanical technician on the road. I execute repairs, check equipment health, record parts used, and obtain client sign-offs on site—even when working in basements without network connectivity."*

#### Case Scenario: Executing a Service Call with Offline Sync & Digital Checklists
1. **Morning Attendance & Biometric Clock-In:** At 7:45 AM, I open the Technician Mobile App at the workshop. The app verifies my GPS location and phone biometrics (FaceID/Fingerprint). I tap "Clock In".
2. **Reviewing Daily Queue:** My dashboard displays 4 work orders prioritized by SLA urgency. I open ticket `#WO-8942 - Julphar Tower`.
3. **Travel & Geo-Fenced Arrival:** I tap "Start Travel", which launches Google Maps navigation. Upon parking at the property, I tap "Arrived on Site". The app geo-fences my GPS to confirm I am at the building.
4. **Pre-Work Safety & Diagnostics:** I enter the tenant's space, take a "Before" photo of the leaking FCU, and tap "Start Job" (starting the live job timer).
5. **Offline Mode Functionality:** Even if I work in the plant room or basement with zero GSM bars, the app saves all inputs, checklist items, and photos locally in SQLite.
6. **Parts Requisition & Auto-Offset Quoting:** I diagnose a burned motorized 2-way valve. I search the in-app Master Spare Parts Catalog, select `Honeywell 2-Way Valve 1/2"`, specify labor, and tap "Request Client Approval". The app calculates the 150 AED offset and pushes the net estimate to the client's phone.
7. **Completing Checklists & Post-Work Media:** Once approved and replaced, I execute the mandatory 5-point checklist:
   - [x] Coil flushed and cleaned
   - [x] Condensate tray cleared
   - [x] Thermostat calibrated to 22°C
   - [x] Amperage load measured (1.8A within spec)
8. **After Photo & Client Sign-off:** I take an "After" photo showing the dry ceiling and running unit. I hand my phone to the client for their digital signature on the screen.
9. **Balance Collection Verification:** The app verifies the 375 AED balance payment status. If the client hasn't paid via their phone, my screen displays a dynamic payment QR code for them to scan. Once payment is confirmed, the ticket closes.
10. **End of Shift Clock-out:** At 5:30 PM, I review my day's completed jobs and tap "Clock Out".

---

### User Type 3: The Maintenance Supervisor / Dispatcher
> *"I supervise MEP operations, schedule teams, track SLAs, verify technical reports, approve estimates, and resolve customer escalations."*

#### Case Scenario: Triage, Dispatch & Quality Control
1. **Live Operations Dispatch Board:** I log into the Web Operations Portal on desktop. The screen displays an interactive map showing all active technicians (color-coded: Green = Available, Blue = On Job, Orange = En Route, Red = SLA Warning).
2. **Ticket Triage:** Ticket `#WO-8942` arrives from Julphar Tower with the 150 AED advance deposit confirmed. I inspect the customer's uploaded voice note and photos.
3. **Smart Allocation:** The system highlights qualified HVAC technicians. Rashid is 3 km away and finishing an inspection. I drag and drop the ticket to Rashid’s queue.
4. **Material Approval:** Rashid requests an actuator valve for 320 AED from the Master Spare Parts Catalog. I verify van stock, approve the pricing, and forward the estimate to the client.
5. **Preventive Maintenance (PPM) Scheduler:** On the 1st of each month, the automated PPM engine generates 60 scheduled maintenance visits across active AMCs. I review the auto-grouped route plans to minimize travel time and confirm the schedule.
6. **Job Auditing & Quality Check:** When a job is completed, it enters my "Audit Queue". I verify the before/after photos, checklist readings, customer signature, and payment reconciliation, then click **"Approve & Archive"**.

---

### User Type 4: The Admin / Business Owner (Managing Director)
> *"I run Creatives Electromechanical Contg LLC. I need high-level oversight over business profitability, SLA contract compliance, technician utilization, cash flow, outstanding balances, and client satisfaction."*

#### Case Scenario: Executive Oversight & Financial Governance
1. **Executive KPI Dashboard:** I log in with 2FA to view high-level business metrics:
   - Active Work Orders: 42 (36 Corrective, 6 Preventive)
   - Real-Time SLA Compliance: 96.8%
   - Today's Revenue: 18,250 AED (Advance Deposits + Balances Settled)
   - Average CSAT Rating: 4.8 / 5.0
2. **Contract & Building Configuration:** I onboard new commercial clients. I set up their building portfolio, upload asset schedules (chillers, pumps, panels), define SLA thresholds (Emergency = 2 hours, Normal = 24 hours), configure AMC billing terms, and manage the Master Spare Parts & Rates Catalog.
3. **Financial & Tax Reporting:** I export monthly financial reports. The system automatically computes 5% UAE VAT, separates labor from spare parts, and prepares files for export to our accounting software.
4. **Customer Escalations:** Any customer review of 2 stars or below triggers an executive notification on my dashboard with direct links to the job photos, technician details, and audio recordings for investigation.

---

## 3. UAE FTA VAT Treatment on the 150 AED Call-Out Fee

Under **UAE Federal Decree-Law No. (8) of 2017 on Value Added Tax** and Article 27 of Executive Regulations (which mandates all stated/advertised prices to retail consumers in the UAE be VAT-inclusive):

### 3.1 Initial Advance Call-Out Transaction:
* **Gross Amount Charged to Client:** **150.00 AED**
* **Net Base Call-Out Revenue:** **142.86 AED**
* **5% UAE Output VAT:** **7.14 AED**
* **Documentation Issued:** Upon successful payment capture via Stripe UAE, the system automatically generates an **FTA-Compliant Tax Invoice for Advance Payment** displaying the company's TRN, client details, sequential tax invoice number, and an embedded TLV QR code.

### 3.2 Final Settlement Reconciliation (When Repair is Approved):
Suppose the technician quotes a repair of 500.00 AED (Parts + Labor):
* **Gross Repair Total:** 500.00 AED + 5% VAT (25.00 AED) = **525.00 AED**
* **Less Advance Tax Invoice Already Paid:** **-150.00 AED** (Net: 142.86 AED + VAT: 7.14 AED)
* **Net Balance Payable by Client:** **375.00 AED** (Net Base: 357.14 AED + 5% VAT: 17.86 AED)
* **Final Consolidated Tax Invoice Issued:** The system issues a final tax invoice showing:
  - Total Supply: 500.00 AED Net + 25.00 AED VAT = 525.00 AED Total
  - Credit for Advance Invoice `#ADV-XXXX`: -150.00 AED
  - Net Balance Paid: 375.00 AED
  - *This ensures strict compliance with UAE FTA audit rules and eliminates any possibility of double taxation.*

---

## 4. Third-Party Infrastructure & Recurring Operational Cost Ledger

The turnkey fee of **$7,999 USD** covers 100% of custom engineering, testing, deployment, and source code transfer. External recurring service accounts are registered directly under the corporate ownership of **Creatives Electromechanical Contg LLC**:

| Service / Infrastructure | Billing Frequency | Estimated Cost | Setup & Ownership Notes |
| :--- | :--- | :--- | :--- |
| **Apple Developer Enterprise / Organization Account** | Annual | **$99 USD / year** | Paid directly to Apple under client's D-U-N-S registered corporate profile. |
| **Google Play Console Account** | One-Time | **$25 USD (one-time)** | Paid directly to Google Play under client's Google organization. |
| **Cloud Hosting & Managed PostgreSQL (AWS ME-Central UAE / DigitalOcean)** | Monthly | **~$25 to $45 USD / month** | Dedicated cloud VPS (2 vCPU, 4GB RAM, daily automated backups) hosted in UAE/Gulf region. |
| **Google Maps Platform API (Places, Geocoding, Distance Matrix)** | Monthly | **$0 USD / month** *(Within free tier)* | Google provides **$200 USD monthly free credit**. For a fleet of 20–50 technicians, usage typically falls well within this free allowance. Any excess is billed at ~$5 per 1,000 requests. |
| **SMS & WhatsApp OTP Gateway (Firebase / Twilio / Unifonic)** | Monthly | **~$10 to $25 USD / month** | Firebase Phone Auth provides **10,000 free SMS OTPs per month**. Custom branded sender IDs via Twilio or Unifonic cost ~$0.035 per domestic UAE SMS. |
| **Stripe UAE Payment Gateway** | Per Transaction | **0 AED Setup / 0 AED Monthly** | Standard merchant acquiring fee of **2.9% + 1 AED** per domestic transaction, deducted automatically on payout. |

---

## 5. Mobile Technology Stack & Cancellation/Refund Workflows

### 5.1 Mobile Stack Architecture: Flutter (Dart)
The mobile applications for both **Clients** and **Technicians** will be built using a **single unified cross-platform codebase in Flutter (Dart)**:
* **Single Codebase, Native Performance:** Compiles directly to native ARM machine code on both iOS and Android, delivering smooth 60fps performance without JavaScript bridge overhead.
* **Offline-First SQLite Engine:** Technician apps use local SQLite (`drift` / `hive`) caching. Technicians can enter equipment readings, complete inspection checklists, take before/after photos, and capture client signatures inside basement plant rooms with zero cellular signal. All changes queue locally and auto-sync via background workers upon network restoration.
* **Native Apple Pay & Google Pay:** Seamless integration using `flutter_stripe` for one-tap payments in AED.

### 5.2 Cancellation & Refund State Machine (150 AED Call-Out Fee)

```
                            [Client Pays 150 AED Call-Out]
                                          │
                                          ▼
                         [Ticket Status: Pending Dispatch]
                                          │
             ┌────────────────────────────┴────────────────────────────┐
             ▼                                                         ▼
[Scenario 1: Client Cancels PRE-Dispatch]             [Scenario 2: Technician Dispatched & En Route]
- Client taps "Cancel Request" in app.                                 │
- System checks status: Technician not yet dispatched.                 ▼
- Automated 1-click full refund triggered via Stripe.        [Technician Arrives On-Site]
- Status: "Cancelled - Full Refund Issued".                            │
- Automated Credit Note PDF emailed to client.        ┌────────────────┴────────────────┐
                                                      ▼                                 ▼
                                            [Access Granted]                  [Access Denied / No-Show]
                                            - Work continues.                 - Tech waits 15-min grace.
                                                                              - Captures photo & GPS proof.
                                                                              - Admin marks: "Denied Entry".
                                                                              - 150 AED fee forfeited for
                                                                                technician mobilization.
                                                                              - Diagnostic invoice issued.
```

*Note: The Web Admin Portal includes a manual override button allowing the Managing Director or Supervisor to issue a full or partial refund at their discretion in special customer-retention cases.*

---

## 6. SOW Amendments & Calibrated Milestone Schedule ($7,999 USD)

### Incorporated Client Modifications:
1. **Legal Entity:** All IP, licensing, and contracts issued to **Creatives Electromechanical Contg LLC**.
2. **Git Repository Handover:** Milestone 5 includes pushing documented source code, schemas, and API docs directly to a Git repository owned by Creatives Electromechanical Contg LLC.
3. **60-Day Defect Liability Period:** Includes a mandatory **60-day free warranty & bug-fix period** starting from the date both mobile apps are live on the App Store and Google Play.
4. **Master Spare Parts Catalog & AMC Logic:** Web Admin includes an editable Master Catalog with standardized pricing, and AMC client profiles automatically waive the 150 AED call-out fee.
5. **Milestone Schedule:** Calibrated to the client's preferred **20% / 25% / 20% / 15% / 20%** structure.

### Milestone Payment Table:

| Milestone | Deliverable Scope | Timeline | Share | Amount (USD) | Amount (AED approx.) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Milestone 1** | Project Kickoff, Architecture, Multi-Tenant Database, Master Asset Setup, Arabic RTL & English i18n Foundation. | Days 1–16 (Weeks 1–3) | **20%** | **$1,599.80** | ~5,875 AED |
| **Milestone 2** | Core Ticketing Engine, Supervisor Dispatch Board, Technician App & Master Spare Parts Catalog. **(Week 6 Prototype Demo)** | Days 17–32 (Weeks 4–6) | **25%** | **$1,999.75** | ~7,345 AED |
| **Milestone 3** | Stripe UAE Integration, Apple Pay, 150 AED Call-Out Offset Engine & Bilingual FTA Tax Invoices. | Days 33–48 (Weeks 7–10) | **20%** | **$1,599.80** | ~5,875 AED |
| **Milestone 4** | Preventive Maintenance (PPM) Scheduler, AMC Auto-Waiver Logic, Digital Checklists & Offline Sync Engine. | Days 49–64 (Weeks 11–13) | **15%** | **$1,199.85** | ~4,405 AED |
| **Milestone 5** | QA, Security Hardening, App Store & Google Play Live Approval, 60-Day Warranty Commencement, Full Git Source Code Handover. | Days 65–80 (Weeks 14–16) | **20%** | **$1,599.80** | ~5,875 AED |
| **Total** | **Full Turnkey Solution with 100% IP & Source Code Ownership** | **80 Working Days** | **100%** | **$7,999.00 USD** | **~29,350 AED** |

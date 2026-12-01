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


---

## Version 1.5.0 Addendum (2026-12-01) — Complete BA Specification, Live Website Audit & Cross-Repo Relevance

---

## 7. Cross-Repository Relevance & Graphify System / Ecosystem Map

### 7.1 Relevance Within `KRUTKARSHPERSONAL`
This query (`09e8c190`, `BD-QUERIES/MEP-Maintenance-App-Analysis/`) is the **UAE Electromechanical & Facility Maintenance (CAFM / CMMS)** anchor inside `KRUTKARSHPERSONAL`. It connects directly to five active patterns across the repository:
- **[Resident-App-Development-Proposal](../Resident-App-Development-Proposal/readme.md) (`5721ec22`):** Shares the multi-unit property maintenance request workflow, contractor portal access, digital sign-off, and **Flutter + Laravel/Livewire/Filament** stack.
- **[Japanese-Warehousing-And-Logistics-Market](../../CONVERSATIONS/Research-And-Market-Intel/Japanese-Warehousing-And-Logistics-Market/readme.md) (`495f5870`):** Shares field technician offline-first inspection caching, QR/asset tagging, SLA alert acknowledgment, and multi-site facility manager dashboards.
- **[Elissian-Wellness-Booking-Platform-Proposal](../Elissian-Wellness-Booking-Platform-Proposal/readme.md) (`dcab6cd2`) & [varnikaindia.com](../varnikaindia.com/readme.md) (`857e26c4`):** Shares multi-branch/multi-site scheduling, Flutter mobile + Laravel 13/Livewire 3 admin architecture, and two-stage advance/balance payment capture.
- **[AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`):** Shares GCC (Saudi/UAE) Arabic RTL localization requirements and milestone-gated turnkey commercial structuring.
- **[vacancyinsider.com](../vacancyinsider.com/readme.md) (`85751983`):** Shares the Laravel 13 + Livewire stack and Mobrilz `.docx` proposal visual asset pack (`.user_uploaded/media_1795170187763_3979bb60.jpg`).

### 7.2 Graphify System & Domain Topology

```mermaid
flowchart TD
    subgraph Client_Layer["Client Surface (English + Arabic RTL)"]
        C_APP["Client Flutter App (iOS & Android)"]
        C_WEB["Optional Client/Tenant Web View"]
    end

    subgraph Field_Layer["Field Execution Surface (Offline-First)"]
        T_APP["Technician Flutter App (SQLite / Drift Local Sync)"]
    end

    subgraph Ops_Layer["Operations & Executive Surface (Web)"]
        SUP_WEB["Supervisor Live Dispatch Board (Laravel 13 + Livewire 3 / Filament)"]
        ADM_WEB["Managing Director KPI, AMC & Catalog Portal"]
    end

    subgraph Core_API["Backend Core & Business Engines (Laravel 13 + PostgreSQL + Redis)"]
        AUTH["OTP / Biometric / 2FA Auth & RBAC"]
        TICKET["Corrective & PPM Work Order Engine"]
        LEDGER["150 AED Offset Ledger & 5% UAE VAT Engine"]
        PDF["Bilingual FTA Tax Invoice & TLV QR Generator"]
        SYNC["Offline Delta Sync & Conflict Resolver"]
    end

    subgraph External_Services["Third-Party UAE & Cloud Integrations"]
        STRIPE["Stripe UAE (Primary) / PayTabs UAE + Apple Pay"]
        MAPS["Google Maps API (Geofence, Routing, ETA)"]
        SMS["Twilio / Unifonic UAE SMS + Firebase FCM Push"]
        S3["UAE Object Storage (Before/After Photos, Audio, Signatures)"]
    end

    C_APP --> AUTH
    C_APP --> TICKET
    C_WEB --> TICKET
    T_APP --> SYNC
    SYNC --> TICKET
    SUP_WEB --> TICKET
    ADM_WEB --> LEDGER
    TICKET --> LEDGER
    LEDGER --> STRIPE
    LEDGER --> PDF
    TICKET --> MAPS
    AUTH --> SMS
    TICKET --> S3
```

---

## 8. Complete BRD, SOW & Functional Requirements Specification (FRD)

### 8.1 Statement of Work (SOW) Scope Boundaries
- **In Scope (Turnkey Phase 1 — $7,999 USD / 80 Working Days):**
  1. Bilingual (English + Arabic RTL) **Client Mobile App** (iOS & Android, Flutter).
  2. Bilingual (English + Arabic RTL) **MEP Technician Mobile App** (iOS & Android, Flutter with offline SQLite queue).
  3. Bilingual **Web Operations & Admin Portal** (Laravel 13 + Livewire 3 / Filament) for Supervisors/Dispatchers and Managing Director/Super Admin.
  4. Multi-Property, Multi-Site & MEP Asset Registry (HVAC, Electrical, Plumbing, Fire Fighting, ELV).
  5. Corrective (Reactive) Ticketing + Preventive (PPM / AMC) Automated Recurrence Scheduler.
  6. Two-Stage Payment Engine (Stripe UAE + Apple Pay/Card): **150 AED VAT-inclusive** call-out capture (auto-waived for active AMC properties) + on-site estimate approval + automatic 150 AED credit offset on final settlement + UAE FTA bilingual PDF tax invoices with TLV QR codes.
  7. Master Spare Parts & Standard Labor Catalog + Client Digital Sign-Off + Multi-Category Star Rating & Review.
  8. Full Git repository & IP handover to **Creatives Electromechanical Contg LLC** + **60-day post-launch defect warranty**.
- **Out of Scope (Phase 2 / Change Request):**
  - Direct integration with third-party ERPs (Odoo, SAP, Tally, Zoho Books) — Phase 1 provides CSV/Excel financial & VAT exports.
  - IoT/BMS live Modbus/BACnet sensor telemetry streaming (assets are serviced via tickets and scheduled PPM checklists in Phase 1).
  - Automated multi-step UAE corporate bank transfer / PDC cheque reconciliation (payments in Phase 1 are online card / Apple Pay, plus manual admin cash/bank-transfer mark-paid override).
  - Public corporate website redesign (`creativescec.com` static HTML site — optionally Phase 1 only links or embeds a "Client App / Support" CTA if client requests).

### 8.2 Functional Requirements Specification (FRD)

| ID | Module | Requirement Description (Developer-Ready) | Role(s) |
|---|---|---|---|
| `FR-AUTH-01` | Authentication | Client registers/logs in via UAE mobile number (`+971`) + 6-digit SMS OTP; profile links to approved properties/units. | Client |
| `FR-AUTH-02` | Authentication | Technician & Supervisor accounts are **admin-provisioned only** (no public self-signup); Technicians bind device biometrics (FaceID/Fingerprint) for fast shift clock-in. | Technician, Supervisor, Admin |
| `FR-AUTH-03` | Security & RBAC | Admin/Managing Director enforces mandatory 2FA (email/authenticator OTP) and granular role permissions (`Super Admin`, `Supervisor/Dispatcher`, `Technician`, `Client Owner`, `Tenant`). | Super Admin |
| `FR-PROP-01` | Multi-Site Hierarchy | CRUD for `Client Organization -> Building/Site -> Floor/Zone -> Unit -> MEP Asset` with unique Asset QR tags and trade classification (`HVAC`, `Electrical`, `Plumbing`, `Fire Safety`, `ELV`). | Admin, Supervisor |
| `FR-PROP-02` | AMC Contracts | Manage AMC contract start/end dates, covered properties/assets, SLA response tiers (`Emergency: 2h`, `High: 4h`, `Normal: 24h`), and `waive_callout_fee = true` flag. | Admin |
| `FR-WO-01` | Corrective Ticketing | Client selects Property/Unit -> MEP Trade -> Issue Description -> up to 5 photos + 1 audio note (max 60s) -> Urgency + Preferred Access Window -> submits ticket. | Client |
| `FR-WO-02` | AMC & Call-Out Gate | If property has active AMC (`waive_callout_fee = true`), ticket enters `Pending Dispatch` at 0 AED. Otherwise, ticket stays `Awaiting Advance Payment` until 150.00 AED checkout succeeds. | System, Client |
| `FR-DISP-01` | Live Dispatch Board | Web portal displays unassigned tickets alongside technician map pins (`Available`, `En Route`, `On Job`, `SLA At Risk`) filtered by trade certification (`HVAC`, `Electrical`, etc.). | Supervisor |
| `FR-DISP-02` | Concurrency Lock | Assigning a technician acquires a DB row lock (`SELECT ... FOR UPDATE`) to prevent two dispatchers from double-booking the same technician slot. | Backend |
| `FR-DISP-03` | Travel & Geofence | Technician taps `Start Travel` (opens external Maps + shares ETA) and `Arrived on Site`; app checks GPS radius (`<= 200m` of building coordinates, with supervisor override flag if underground/GPS weak). | Technician |
| `FR-WO-03` | On-Site Estimate | Technician adds parts from Master Spare Parts Catalog + labor lines; Supervisor optionally reviews/approves pricing (configurable threshold) before pushing itemized quote to Client App. | Technician, Supervisor |
| `FR-WO-04` | Client Approval & Sign-Off | Client approves/declines estimate in-app (versioned timestamp locked). On work completion, Technician captures `After` photos + mandatory trade checklist + Client on-glass signature. | Client, Technician |
| `FR-WO-05` | Denied Entry / No-Show | If client denies access or no-shows after 15-min grace, Technician uploads gate photo + GPS timestamp; Supervisor marks `Denied Entry` and 150 AED is retained as diagnostic mobilization fee. | Technician, Supervisor |
| `FR-PPM-01` | PPM Recurrence Engine | Cron scheduler generates preventive work orders (`Monthly`, `Quarterly`, `Semi-Annual`, `Annual`) from AMC asset templates 7 days ahead of due date, grouped by building/route. | System, Supervisor |
| `FR-FIN-01` | Stripe UAE & Apple Pay | Integrate Stripe UAE PaymentIntents (`AED` currency) supporting Visa/Mastercard and Apple Pay/Google Pay with idempotency keys and webhook verification. | System, Client |
| `FR-FIN-02` | 150 AED Offset Ledger | `150.00 AED` gross = `142.86 AED` net + `7.14 AED` (5% UAE VAT). On repair approval, system computes `Gross Repair Total (incl. 5% VAT) - 150.00 AED = Net Balance Payable`. | Backend |
| `FR-FIN-03` | Refund & Credit Rules | Pre-dispatch client cancellation triggers automated full 150 AED Stripe refund + Credit Note PDF. If approved repair < 150 AED, balance due = 0 AED and remainder stays diagnostic/credit per admin rule. | System, Admin |
| `FR-INV-01` | Bilingual FTA Invoices | Generate bilingual (English + Arabic) PDF invoices for (a) Advance Payment, (b) Final Consolidated Settlement, and (c) Credit Notes, showing company TRN, sequential ID, VAT split, and TLV QR code. | Backend |
| `FR-HSE-01` | HSE & Compliance Logs | Support pre-job safety checklist / Permit-to-Work (PTW) confirmation checkbox and DEWA/Civil Defence compliance test certificate uploads on PPM/repair closure (aligned with `creativescec.com` ISO 45001/9001 process). | Technician, Supervisor |
| `FR-FEED-01` | Ratings & Escalations | On final payment/closure, Client submits 1–5 star rating + category tags (`Punctuality`, `Workmanship`, `Cleanliness`) + comment. Ratings `<= 2` trigger instant Admin alert. | Client, Admin |
| `FR-I18N-01` | Day-1 Bilingual RTL | Full `en` / `ar` language switcher across Flutter apps, Web Portal, push notifications, and PDFs; Arabic mode automatically flips layout direction (`RTL`) and uses Arabic numerals/fonts cleanly. | All Users |
| `FR-OFFLINE-01` | Offline SQLite Queue | Technician app caches assigned day's tickets, asset history, parts catalog, and checklists in local SQLite (`drift`), queuing photos, readings, and signatures offline for automatic background sync upon reconnect. | Technician |

---

## 9. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    CLIENTS ||--o{ PROPERTIES : owns
    PROPERTIES ||--o{ ASSETS : contains
    CLIENTS ||--o{ AMC_CONTRACTS : holds
    AMC_CONTRACTS ||--o{ PPM_SCHEDULES : defines
    PROPERTIES ||--o{ WORK_ORDERS : receives
    ASSETS ||--o{ WORK_ORDERS : targets
    USERS ||--o{ WORK_ORDERS : "creates_or_assigned"
    WORK_ORDERS ||--o{ ESTIMATES : generates
    ESTIMATES ||--o{ ESTIMATE_ITEMS : contains
    SPARE_PARTS_CATALOG ||--o{ ESTIMATE_ITEMS : referenced_in
    WORK_ORDERS ||--o{ CHECKLIST_RESPONSES : requires
    WORK_ORDERS ||--o{ MEDIA_ATTACHMENTS : stores
    WORK_ORDERS ||--o{ PAYMENTS : settles
    PAYMENTS ||--o{ INVOICES : issues
    WORK_ORDERS ||--o| REVIEWS : receives
    USERS ||--o{ TECH_ATTENDANCE : logs

    CLIENTS {
        bigint id PK
        string company_or_owner_name
        string trn_number
        string primary_phone
        boolean is_amc_active
    }
    PROPERTIES {
        bigint id PK
        bigint client_id FK
        string name_en
        string name_ar
        string emirate
        decimal latitude
        decimal longitude
    }
    ASSETS {
        bigint id PK
        bigint property_id FK
        string qr_code
        string trade_category
        string model_serial
    }
    WORK_ORDERS {
        bigint id PK
        string ticket_no
        bigint property_id FK
        bigint asset_id FK
        bigint client_user_id FK
        bigint technician_user_id FK
        enum type "corrective|ppm"
        enum status
        boolean callout_waived
        timestamp sla_due_at
    }
    ESTIMATES {
        bigint id PK
        bigint work_order_id FK
        int version
        decimal subtotal_net
        decimal vat_amount
        decimal advance_offset
        decimal net_payable
        enum status "draft|pending_client|approved|declined"
    }
    PAYMENTS {
        bigint id PK
        bigint work_order_id FK
        enum stage "advance_150|balance|refund"
        decimal amount_aed
        string stripe_intent_id
        enum status
    }
    INVOICES {
        bigint id PK
        bigint work_order_id FK
        string invoice_no
        enum type "advance|final|credit_note"
        text qr_tlv_payload
        string pdf_path
    }
```

---

## 10. Low-Fidelity Wireframes (Mobile Apps & Web Portal)

### 10.1 Client Mobile App (Flutter — EN / AR RTL)
```text
+------------------------------------------+  +------------------------------------------+
| [AR/EN]    CREATIVES SCEC      (Bell)    |  | <-   Ticket #WO-8942   [Estimate Ready]  |
+------------------------------------------+  +------------------------------------------+
| Property: Julphar Tower - Office 1402 v  |  | Assigned: Rashid M. (HVAC)  ETA: 18 min  |
| AMC Status: [Non-AMC: 150 AED Call-Out]  |  +------------------------------------------+
+------------------------------------------+  | ITEMIZED REPAIR QUOTE (v1)               |
| + Raise New Maintenance Request          |  | 1. Honeywell 2-Way Valve     320.00 AED  |
|   Trade:  [ HVAC / Chilled Water     v ] |  | 2. Labor & Calibration       180.00 AED  |
|   Asset:  [ FCU-1402 (Scan QR)       v ] |  | ---------------------------------------- |
|   Notes:  [ Leaking onto ceiling...    ] |  | Net Base:                    500.00 AED  |
|   Media:  [+ Photo (2/5)] [+ Voice 10s]  |  | 5% UAE VAT:                   25.00 AED  |
|   Window: [ Today 14:00 - 17:00      v ] |  | Gross Total:                 525.00 AED  |
+------------------------------------------+  | Less Advance Deposit:       -150.00 AED  |
| Advance Call-Out (Incl. 5% VAT): 150 AED |  | NET BALANCE ON COMPLETION:   375.00 AED  |
| *Credited in full if repair is approved* |  +------------------------------------------+
| [   Pay 150 AED via Apple Pay / Card   ] |  | [ Decline (150 Kept) ] [ Approve Quote ] |
+------------------------------------------+  +------------------------------------------+
```

### 10.2 Technician Mobile App (Flutter Offline-First)
```text
+------------------------------------------+  +------------------------------------------+
| [OFFLINE QUEUE: 2 Sync Pending]  07:45   |  | <-  #WO-8942  |  Timer: 00:34:12 [Pause] |
+------------------------------------------+  +------------------------------------------+
| Shift: [Clocked In - GPS Verified]       |  | [1. Before Photo] [2. Safety/PTW]        |
| Today's Queue (4 Jobs):                  |  | [3. Add Parts from Catalog]              |
|  1. #WO-8942 Julphar Tower [CRITICAL]    |  |   + Honeywell 2-Way Valve  x1  320 AED   |
|     HVAC FCU Leak | 14:00-17:00 | 3.2 km |  | [4. Mandatory 5-Point Checklist]         |
|     [ Start Travel ]  [ Arrived Site ]   |  |   [x] Coil flushed  [x] Drain cleared    |
|  2. #PPM-204 Gulf Prime Plant [PPM]      |  |   [x] Amps: 1.8A    [ ] Temp calibrated  |
|     Monthly Chiller Inspection           |  | [5. After Photo]  [6. Client Signature]  |
+------------------------------------------+  | [   Verify 375 AED Paid / Show QR Pay  ] |
```

### 10.3 Supervisor Live Dispatch & Admin Web Portal (Laravel 13 + Livewire / Filament)
```text
+----------------------------------------------------------------------------------------+
| CREATIVES SCEC CAFM | [EN / AR] | Dispatch | Work Orders | PPM | Parts | Invoices | KPI|
+--------------------+-------------------------------------------------------------------+
| UNASSIGNED QUEUE   | LIVE TECH MAP (Ras Al Khaimah / Dubai)                            |
| #WO-8942 [CRIT]    |   [Pin: Rashid - Available (3km)]   [Pin: Bilal - On Job]       |
| Julphar T. | 150PD |   [Pin: Omar - En Route (12m)]      [Pin: Tariq - SLA Risk!]      |
| [Assign to Rashid] |-------------------------------------------------------------------|
|                    | SELECTED: #WO-8942 | Status: Pending Dispatch | Call-Out: 150 PAID|
| #WO-8945 [AMC-0AED]| Estimate Audit / PTW Check / Before-After Photos / FTA Invoice PDF|
+--------------------+-------------------------------------------------------------------+
```

---

## 11. Simple Arrow-Based Flowcharts / User Stories (Text & Arrows Only)

### 11.1 User Type 1: Client / Property Owner / Facility Manager
- **Corrective Request & Two-Stage Payment Flow:**
  `Open Mobile App` -> `Select Language (EN or AR)` -> `Login via UAE Mobile SMS OTP` -> `Select Property and Unit` -> `Choose MEP Trade and Asset` -> `Describe Fault + Upload Photos and Voice Note` -> `Pick Urgency and Access Window` -> `System Checks AMC Status` -> `[If Non-AMC: Pay 150 AED Advance via Apple Pay or Card -> Receive Advance FTA Tax Invoice]` OR `[If Active AMC: 150 AED Waived Automatically]` -> `Ticket Enters Pending Dispatch` -> `Receive Push Alert with Assigned Technician and ETA` -> `Review On-Site Itemized Estimate (Showing -150 AED Credit Offset)` -> `Tap Approve Estimate` -> `Inspect Completed Work` -> `Sign Digitally on Screen` -> `Pay Net Balance via Apple Pay or Card` -> `Receive Consolidated Bilingual FTA PDF Invoice` -> `Submit 1-to-5 Star Rating and Review`

- **Pre-Dispatch Cancellation / Diagnostic-Only Flow:**
  `Tap Cancel Request` -> `System Verifies Status is Pre-Dispatch` -> `Trigger Automated 150 AED Stripe Refund` -> `Email Automated Credit Note PDF` | **OR** `Technician Inspects On-Site` -> `Client Declines Repair Quote` -> `Ticket Closed as Diagnostic Only` -> `150 AED Deposit Retained as Call-Out Fee` -> `Balance Due 0 AED`

### 11.2 User Type 2: MEP Field Technician
`Open Technician App` -> `Authenticate via Biometrics (FaceID or Fingerprint)` -> `GPS Verified Clock-In` -> `View Daily Prioritized Corrective and PPM Queue` -> `Tap Start Travel (Open Maps Navigation)` -> `Arrive at Building` -> `Tap Arrived on Site (Geo-Fence Check <= 200m)` -> `Capture Before Photo and Confirm Safety Checklist` -> `Tap Start Job Timer` -> `Work Offline in Plant Room (All Inputs Saved to Local SQLite)` -> `Add Spare Parts from Master Catalog and Labor` -> `Submit Estimate for Client Approval` -> `Complete Repair and Trade Inspection Checklist` -> `Capture After Photo` -> `Collect Client Digital Signature on Screen` -> `Confirm Balance Payment or Display Dynamic Pay QR` -> `Auto-Sync Queued Offline Data on Network Restore` -> `End-of-Shift Clock-Out`

### 11.3 User Type 3: Maintenance Supervisor / Dispatcher
`Login to Web Operations Portal` -> `Monitor Live Technician Map and SLA Timers` -> `Open Incoming Paid or AMC Ticket` -> `Review Client Photos, Audio Note, and Trade Requirement` -> `Drag-and-Drop Ticket to Nearest Qualified Available Technician` -> `Receive Technician On-Site Parts Request` -> `Verify Van Stock and Catalog Pricing -> Approve Quote Forward to Client` -> `Review Monthly Auto-Generated PPM Schedule -> Confirm Route Grouping` -> `Audit Completed Jobs (Before/After Photos, Checklist Readings, Signature, Payment)` -> `Approve and Archive Ticket`

### 11.4 User Type 4: Admin / Business Owner (Managing Director)
`Login to Executive Web Portal with Mandatory 2FA` -> `Review Live KPI Dashboard (Active Jobs, SLA %, Revenue Collected, CSAT)` -> `Onboard New Commercial Client -> Configure Buildings, Assets, SLA Tiers, and AMC Auto-Waiver Rules` -> `Maintain Master Spare Parts Catalog and Standard Rates` -> `Handle Low-Rating Alerts (<= 2 Stars) with Full Photo/Audio Audit Trail` -> `Approve Manual Refund or Diagnostic Overrides` -> `Export Monthly 5% UAE VAT and Revenue Reports for Accounting`

---

## 12. Explicit Assumptions, Guesses & Success Criteria

### 12.1 Assumptions & Guesses
1. **Registration & Access Control:** Clients self-register via UAE mobile OTP (`+971`), but **building/unit ownership or tenant access requires Supervisor/Admin verification** (or pre-whitelisted tenant phone numbers) so unauthorized users cannot log tickets against commercial towers. Technicians, Supervisors, and Admins are **invite-only / admin-provisioned** (zero public signup).
2. **Approval Processes:**
   - All on-site repair estimates require **explicit in-app Client approval** (timestamped) before repair work starts; optionally, Supervisors can require dispatcher price check above a threshold (e.g., `> 500 AED`).
   - Completed jobs move to `Completed - Pending Audit` so Supervisors verify before/after photos and checklists before final archive.
3. **150 AED Offset & Financial Limitations:**
   - If a client approves a repair whose gross total is **less than 150 AED** (e.g., 105 AED), the balance payable is `0.00 AED` and the remaining 45 AED is handled per Admin configuration (retained as minimum call-out fee by default, or issued as wallet credit).
   - Stripe UAE handles **card and Apple Pay/Google Pay only**; corporate B2B AMC clients paying via bank transfer/cheque use Admin "Mark Paid / AMC Credit" offline recording.
   - Technicians do **not** collect physical cash inside the app unless Admin enables a "Cash Collected (Supervisor Verified)" fallback toggle.
4. **Offline & Media Limitations:**
   - Offline SQLite queue stores up to 5 compressed photos (`<= 2 MB` each after client-side compression) and 1 audio clip (`<= 60s`) per ticket to avoid device storage bloat.
   - Geo-fence radius defaults to `200 meters` around building pin; because underground plant rooms block GPS, arrival GPS is captured at the building entrance before descending.
5. **Bilingual Scope Assumption:** Static UI labels, system emails, and FTA invoice templates are translated in `EN/AR` by Development Team + Client review; dynamic Master Spare Parts names and custom checklist items entered by Admin support bilingual fields (`name_en`, `name_ar`).

### 12.2 Measurable Success Criteria
- **Ticketing & Payment:** Client raises a fault, pays 150 AED via Apple Pay/Card, and receives a bilingual FTA Advance Tax Invoice PDF in **under 90 seconds**.
- **Offset Math Accuracy:** `0.00 AED` rounding discrepancy across Advance VAT (`7.14 AED`), Repair 5% VAT, and Net Balance calculation (`Gross - 150.00 AED`), verified with automated unit tests.
- **Offline Reliability:** 100% of technician checklist entries, before/after photos, and client signatures survive airplane mode / app restart and sync cleanly within **30 seconds** of network recovery with zero duplicate records.
- **Dispatch Concurrency:** Zero double-assignments when two dispatchers assign the same technician simultaneously.
- **RTL Parity:** 100% of screens and PDF invoices render cleanly in Arabic RTL with zero text clipping or un-mirrored navigation icons.

---

## 13. Final Dependencies

| Dependency | Provided By |
|---|---|
| **UAE Payment Gateway Merchant Account & API Keys (Stripe UAE recommended, or PayTabs UAE)** | **Client** *(Assisted by Development Team during KYC/onboarding)* |
| **Apple Developer Organization Account ($99/yr, requires D-U-N-S number)** | **Client** |
| **Google Play Console Organization Account ($25 one-time)** | **Client** |
| **UAE SMS OTP Gateway & Registered Sender ID (Twilio / Unifonic / Firebase Phone Auth)** | **Client / Development Team** *(Client funds usage & approves UAE sender ID)* |
| **Google Maps Platform Billing & API Key (Maps, Geocoding, Places, Distance Matrix)** | **Client / Development Team** *(Client attaches corporate billing card; $200/mo free credit covers typical fleet)* |
| **Cloud Server & Managed PostgreSQL Hosting (AWS `me-central-1` UAE / DigitalOcean)** | **Client / Development Team** *(Provisioned under Client ownership by Dev Team)* |
| **Corporate Branding, Arabic Translations Review, UAE Trade License & VAT TRN Number** | **Client** |
| **Master Data Seed: Property/Building List, AMC Contracts, Spare Parts Catalog, Labor Rates & PPM Checklists** | **Client** |
| **Firebase Project (FCM Push Notifications & Crashlytics)** | **Development Team** *(Transferred to Client Google account at handover)* |
| **Client GitHub / GitLab Organization Repository for Final Code Handover** | **Client** *(Repository setup/transfer assisted by Dev Team at Milestone 5)* |

---

## 14. Platform & Technology Stack Recommendation (With Contradiction & Bottleneck Audit)

### 14.1 Best Platform per User Type

| User Type | Recommended Platform | Why |
|---|---|---|
| **Client / Property Owner / Facility Manager** | **Mobile App (iOS & Android)** *(plus optional responsive Web view link for invoice downloads)* | Instant camera photo/audio capture of leaks/faults, Apple Pay / Google Pay 1-tap 150 AED checkout, push notifications, and live tech tracking. |
| **MEP Field Technician** | **Mobile App (iOS & Android)** | Mandatory camera, GPS geo-fence, biometrics, on-glass signature capture, and **offline SQLite persistence** inside concrete basement plant rooms. |
| **Maintenance Supervisor / Dispatcher** | **Web Operations Panel (Desktop / Tablet)** | Multi-column drag-and-drop dispatch board, live technician map, side-by-side before/after photo audit, and monthly PPM route tables do not fit well on small mobile screens. |
| **Admin / Managing Director** | **Web Admin Panel (Desktop)** | Executive KPI dashboards, multi-site hierarchy setup, Master Spare Parts CSV/table management, AMC contract rules, and FTA VAT ledger exports. |

### 14.2 Technology Recommendation & Honest Contradiction on Stack Choice
1. **Mobile Apps (`Client` & `Technician`): Flutter (Dart)** — **Strongly Confirmed First Choice.**
   - Single codebase compiling to native ARM for both iOS and Android.
   - Mature **offline-first SQLite** (`drift` + background workmanager sync), native **Apple Pay / Google Pay** (`flutter_stripe`), native **Arabic RTL** (`flutter_localizations`), and clean dual-flavor builds (`client_app` + `technician_app` sharing one core models/networking/i18n package, cutting mobile UI duplication by ~35%).
2. **Backend API + Web Admin & Dispatch Panel: `Laravel 13 + Livewire 3 / Filament 3` vs. `React/Next.js + Node.js`**
   - **Recommended Stack: Laravel 13 (PHP 8.3+) + Livewire 3 (with Filament Admin) + PostgreSQL + Redis.**
   - **Why Laravel 13 + Livewire wins over React/Next.js + Node.js for THIS specific project & team:**
     - **Contradiction / Bottleneck Check on Team Structure:** You specified **`1 frontend and backend` developer** (one full-stack web developer) + `1 mobile app developer`. If we pick **React/Next.js + Node.js**, that single web developer must build and maintain two separate codebases (Next.js App Router frontend + Express/NestJS REST API + OpenAPI types + auth/RBAC boilerplate + custom data tables + PDF invoice renderer + cron scheduler), which adds **~20–25 extra working days** of overhead and risks slipping past 80 days.
     - With **Laravel 13 + Livewire 3 + Filament**, the same 1 full-stack developer gets battle-tested **Sanctum API auth, RBAC, queued jobs/PPM cron schedulers, Stripe webhook workers, RTL-ready Filament CRUD/tables, and bilingual PDF generation (Browsershot/mPDF)** out of the box—leaving real time for the hard domain logic (150 AED offset ledger, FTA QR TLV generation, dispatch locking, and offline sync conflict resolution).
   - **When React/Next.js + Node.js WOULD be better:** Only if Creatives SCEC already had an in-house Node/React engineering team or needed high-frequency WebSocket IoT telemetry dashboards (10,000+ msg/sec). They do not—their current website (`creativescec.com`) is static HTML on Apache shared hosting.

---

## 15. Parallel Mid-Level Team Timeline Breakdown (Working Days)

**Team Allocation:** `1 Full-Stack Web Developer (Laravel 13 + Livewire/Filament)` + `1 Mobile App Developer (Flutter)` + `0.5 QA Analyst` + `0.5 Project Manager` working in parallel.

| Sprint / Phase | Working Days | Web / Backend Lane (1 Dev) | Mobile Lane (1 Flutter Dev) | QA & PM (0.5 + 0.5) | Milestone Gate |
|---|---|---|---|---|---|
| **M1: Foundation & Master Data** | **Days 1–16** (16 days) | Laravel 13 + PostgreSQL schema, RBAC, 2FA, EN/AR i18n, Properties/Assets/AMC CRUD, Master Spare Parts Catalog, API contracts | Flutter monorepo (`core` + `client` + `tech` flavors), Arabic RTL theme, SMS OTP & Biometric login, offline SQLite (`drift`) schema | Test plan, Figma/wireframe sign-off, RTL & auth test cases | **M1 (20%)** |
| **M2: Core Ticketing & Dispatch (Prototype)** | **Days 17–32** (16 days) | Corrective Work Order API, AMC auto-waiver check, Supervisor Live Dispatch Board + DB row lock, Google Maps integration | Client fault logging (photos + audio), Tech daily queue, Travel/Maps launch, Geo-fenced arrival, Job timer, Before photos | End-to-end ticketing & dispatch UAT; **Week 6 Client Demo** | **M2 (25%) — Prototype Demo** |
| **M3: Payments, 150 AED Offset & FTA VAT** | **Days 33–48** (16 days) | Stripe UAE PaymentIntents + webhooks, 150 AED advance capture & refund automation, Estimate approval & offset ledger, Bilingual FTA PDF + TLV QR | Apple Pay / Card checkout in Client App, Tech parts-catalog quote builder, Client itemized estimate approval + net balance pay + dynamic Pay QR | Financial edge-case testing (<150 AED, refunds, 5% VAT rounding) | **M3 (20%)** |
| **M4: PPM Scheduler, Checklists & Offline Sync** | **Days 49–64** (16 days) | Automated PPM recurrence cron engine, Trade checklists & HSE PTW templates, Sync delta API & idempotency, Supervisor audit queue | Offline SQLite queue & background photo/signature sync, Dynamic trade checklists, On-glass client signature pad, After photos, Push alerts (FCM) | Airplane-mode / basement offline sync stress tests, PPM generation tests | **M4 (15%)** |
| **M5: Ratings, Hardening & Store Launch** | **Days 65–80** (16 days) | Admin KPI dashboard, `<=2` star escalation alerts, VAT CSV export, UAE server hardening, Git repo & API docs handover | Client star ratings & review modal, Performance & RTL polish, App Store & Play Store builds + Apple Pay verification | Full regression QA, bilingual RTL audit, store submission support, 60-day warranty start | **M5 (20%)** |
| **TOTAL** | **80 Working Days** (~16 Weeks) | **80 Dev-Days** | **80 Dev-Days** | **40 QA-Days + 40 PM-Days** | **100% ($7,999 USD)** |

> **Timeline Contradiction / Realism Note:**
> - At **80 working days**, this schedule is **achievable** with mid-level developers **ONLY IF**: (a) **Laravel 13 + Livewire/Filament** is used for the backend/admin portal, (b) **Client approves UI/brand assets and provides Stripe UAE + Apple/Google Developer accounts by Week 3**, and (c) **App Store review turnaround (3–7 days)** runs concurrently during Days 72–80.
> - If the team instead used **Next.js + Node.js** with only **1 combined Frontend+Backend developer**, add **+15 to +25 working days** (total **95–105 working days**).
> - Note also a small capacity risk on the **1 Flutter developer**: building *two* distinct mobile experiences (`Client App` + `Technician App`) in 80 days works cleanly only by sharing one Flutter core package (auth, localization, network, models) and using clean modular UI components rather than coding two unrelated apps from scratch.

---

## 16. Live Website Reverse-Engineering (`www.creativescec.com`) & Open Gaps / Clarifications Needed

### 16.1 Exact Observations from `http://www.creativescec.com/` (Audited `2026-12-01`)
1. **Company Profile & Scale:** Founded **2022**, Head Office at **Julphar Towers - 903 - Al Hisn Rd, Suhaim - Ras Al Khaimah, UAE**, serving Dubai & all Emirates with **260+ direct-hire staff** and **420+ projects** delivered (e.g., *Al Marjan Residential Tower*, *Gulf Prime Manufacturing Plant* rolling PPM since 2022, *18-building Continuous PPM Contract*).
2. **Accreditations & Authority Compliance:** Holds active licenses from **Dubai Economy & Tourism**, **DEWA**, **Dubai Civil Defence**, **TRA**, and **Dubai Municipality**, plus **ISO 9001:2015**, **ISO 45001:2018 (H&S)**, and **ISO 14001:2015** (UKAS).
3. **HSE & Quality Process Gap Discovered:** Their `/services/quality-safety-compliance.html` page highlights **Toolbox Talks**, **Permit-to-Work (PTW)** controls, and **DEWA / Civil Defence compliance test certificates**—items not explicitly mentioned in the initial email thread, which directly strengthen the Technician checklist & compliance module.
4. **Current Website Tech State:** `creativescec.com` is a **static HTML website** on Apache (`Last-Modified: 2026-07-17`) whose `/contact.html` form explicitly displays `"Thanks — this is a demo form. Connect it to your email or CRM once deployed."` There is **zero backend, zero CRM, and zero customer portal** today.

### 16.2 Open Clarifications & Gaps to Confirm Before Kickoff (Or Before Finalizing SOW)
1. **Single App vs. Two Separate Store Apps:** Do you want **two separate apps** on the App Store / Play Store (`Creatives Client Care` + `Creatives Technician`), or **one unified app** where role determines the interface after login? *(Recommendation: Two separate store apps sharing one codebase—keeps consumer branding clean and technician tools private.)*
2. **Client Registration & Property Verification:** Should residential/commercial clients self-register via OTP and manually enter property details, or should **only Admin-pre-registered buildings/tenants** be allowed to raise tickets?
3. **Technician Estimate Approval Gate:** When a technician adds spare parts on-site, should the quote go **directly to the client**, or must a **Supervisor approve it first** before the client sees it?
4. **Repair Quote < 150 AED Edge Case:** If a minor repair (e.g., tightening a loose breaker or replacing a capacitor) costs less than 150 AED total, is the 150 AED treated as the **minimum visit fee (0 AED due)** or is the unused balance credited to the client's account?
5. **HSE / Permit-to-Work & Compliance Certificates:** Based on your website's ISO 45001/9001 workflow, do technicians need a mandatory **pre-work safety / Permit-to-Work (PTW) digital sign-off** before starting the job timer, and do clients need downloadable DEWA/Civil Defence test certificates attached to PPM reports?
6. **AMC Invoicing vs. Per-Visit Payments:** For corporate AMC clients (such as 18-building PPM portfolios), is the 150 AED call-out fee waived for **both** scheduled PPM visits and reactive breakdowns, or only PPM? And are spare parts on AMC contracts billed per visit or consolidated into monthly corporate invoices?
7. **Cash / Bank Transfer Fallback:** For B2B clients who prefer corporate bank transfer (LPO/PO) or cash instead of Stripe card/Apple Pay, do you want an Admin/Supervisor **"Mark Paid via Bank Transfer / LPO"** option?
8. **Website Contact Form Integration:** Since your current `creativescec.com/contact.html` uses a static demo form, would you like us (as an optional quick add-on) to connect that website enquiry form to the new Admin Portal's lead/quote queue?

---

## 17. Recommended Client Email Replies (Ready to Send — No Meeting Pitch)

> **Note for BD Team:** Because this conversation already progressed through v1.1–v1.4, **Option A** below is for sending technical clarifications/pre-kickoff alignment *before* locking final code sprint details, while **Option B** is the formal **Proposal & SOW Confirmation Reply** aligned with the **$7,999 USD / 80 Working Days** baseline in `Creatives_Electromechanical_Platform_Proposal.docx`. Neither pitches a meeting.

### Option A — Pre-Kickoff Technical Clarification & Architecture Confirmation Email
**Subject:** Re: App Development || www.creativescec.com — Platform Architecture, Timeline & Final Clarifications

Dear Engr. Hamdan,

Thank you for confirming the payment structure (150 AED fixed call-out fee adjusted against approved repair costs), bilingual English & Arabic Day-1 requirement, and your preference for our payment gateway recommendation.

We have reviewed Creatives Electromechanical's operational model across MEP, HVAC, 24/7 reactive call-outs, PPM contracts, and your ISO/HSE compliance workflows, and confirmed that the complete platform is **100% feasible** with our recommended architecture:

1. **Client & Technician Mobile Apps (iOS & Android — Flutter):** Single high-performance cross-platform architecture with full English & Arabic RTL mirroring, native Apple Pay / Google Pay checkout, and **offline-first local storage** so technicians can complete checklists, photos, and client signatures inside basement plant rooms without signal.
2. **Supervisor Dispatch & Executive Admin Web Portal (Laravel 13 + Livewire):** Live technician map and workload dispatching, Master Spare Parts & Labor Catalog, automated PPM recurring scheduler, AMC auto-waiver rules, and bilingual UAE FTA-compliant VAT tax invoices (5% VAT with TLV QR code and automatic 150 AED credit offset).
3. **Recommended UAE Payment Gateway:** **Stripe UAE** (primary, supporting AED, Visa/Mastercard, Apple Pay, and automated pre-dispatch refunds with zero monthly setup fee) or **PayTabs UAE** as a local alternative.
4. **Estimated Delivery Timeline:** **80 working days (~16 calendar weeks)** with a dedicated parallel team, including a **working prototype demo by Week 6 (Day 32)**.

Before we lock the final technical specification and commercial schedule for your approval, please confirm these quick operational points:
1. **App Store Setup:** Do you prefer **two separate mobile apps** (one for Clients, one for Technicians) or a single login-based app? *(We recommend two separate apps so internal field tools stay separate from customer branding.)*
2. **On-Site Quote Approval:** When a technician adds spare parts on-site, should the estimate go directly to the client for approval, or require Supervisor approval first?
3. **HSE / Permit-to-Work:** Should technicians complete a quick digital safety / Permit-to-Work (PTW) check before starting the job timer, and attach periodic compliance test reports for PPM visits?
4. **AMC & B2B Payments:** For AMC contract clients, should the 150 AED call-out fee be waived on both scheduled PPM and emergency breakdown visits, and do you need an Admin option to log corporate LPO / Bank Transfer payments alongside Apple Pay/Card?
5. **Minor Repairs Under 150 AED:** If an approved repair totals less than 150 AED, should the 150 AED act as the minimum visit charge (0 AED balance due)?

Once you confirm these preferences, we will share the finalized Scope of Work, itemized milestone timeline, and commercial proposal for your sign-off.

Best regards,  
**Anand Singh**  
Sr. Business Development Manager  
Mobrilz Private Limited  
WhatsApp: +91 7827703220 | [www.mobrilz.com](https://www.mobrilz.com/)

---

### Option B — Commercial Proposal & SOW Confirmation Email ($7,999 USD / 80 Working Days)
**Subject:** Final Proposal & SOW || MEP Maintenance Platform — Creatives Electromechanical Contg LLC

Dear Engr. Hamdan,

Please find attached the formal **Master Proposal, Scope of Work (SOW), and Technical Specification** prepared for **Creatives Electromechanical Contg LLC**, incorporating all your requested terms:

- **Legal Entity & Ownership:** Issued to **Creatives Electromechanical Contg LLC**, with **100% IP ownership and Git repository source code handover** included at Milestone 5.
- **Turnkey Investment:** **$7,999.00 USD (~29,350 AED)** fixed-price delivery.
- **Timeline:** **80 working days (~16 calendar weeks)**, with a **Working Prototype Demo ready in Week 6 (Day 32)**.
- **Agreed Milestone Payment Schedule (20% / 25% / 20% / 15% / 20%):**
  1. **Milestone 1 (20% — $1,599.80):** Kickoff, Multi-Tenant Architecture, Master Asset/AMC Setup & Bilingual RTL Foundation (Days 1–16).
  2. **Milestone 2 (25% — $1,999.75):** Core Ticketing, Supervisor Dispatch Board, Technician App & Master Spare Parts Catalog — **Working Prototype Demo** (Days 17–32).
  3. **Milestone 3 (20% — $1,599.80):** Stripe UAE Integration, Apple Pay, 150 AED Call-Out Offset Engine & Bilingual FTA Tax Invoices (Days 33–48).
  4. **Milestone 4 (15% — $1,199.85):** Automated PPM Scheduler, AMC Auto-Waiver Logic, Digital Checklists & Offline Sync Engine (Days 49–64).
  5. **Milestone 5 (20% — $1,599.80):** QA, Security Hardening, App Store & Google Play Live Approval, **60-Day Post-Launch Defect Warranty**, and Full Git Source Code Handover (Days 65–80).

To initiate Milestone 1, please reply with your signed confirmation (or any remaining feedback on the open operational items listed in Section 16 of the specification), and we will share the kickoff invoice and onboarding checklist immediately.

Best regards,  
**Anand Singh**  
Sr. Business Development Manager  
Mobrilz Private Limited  
WhatsApp: +91 7827703220 | [www.mobrilz.com](https://www.mobrilz.com/)


---

## Version 1.6.0 Addendum (2026-12-01) — Client Scope Expansion (Service Modes, Civil/Cleaning, Subcontractors, Enterprise Wallet, RAK-First Rollout & Portfolio)

### Ingestion Summary of Client's 6 New Requirements
1. **Service Mode Selection:** Distinct separation between **Minor On-Demand Maintenance** (daily reactive clients) and **Bulk AMC Property Maintenance** (large-scale/multi-asset contract properties).
2. **Expanded Service Categories:** Beyond MEP (`HVAC, Electrical, Plumbing, Fire Safety, ELV`), add **General Maintenance** covering **Civil Repair Works (Plastering, Painting, Masonry/Tiling)** and a **Dedicated Cleaning Service** category.
3. **Outsourced Subcontractor Management:** Onboard external subcontractor companies/technicians, assign overflow or specialized jobs (e.g., Civil/Cleaning) directly in the app with strict client/margin isolation and settlement tracking.
4. **Enterprise Client Advance Wallet:** Preloaded corporate wallet for major clients with automatic debit for emergency call-outs (`150 AED`) and repair settlements, low-balance alerts, and monthly statements.
5. **Geographic Rollout & Expansion:** Launch operations in **Ras Al Khaimah (RAK)** first, with Admin-controlled multi-emirate zone activation (`Dubai, Sharjah, Ajman, UAQ, Fujairah, Abu Dhabi`) as Creatives SCEC scales.
6. **Portfolio & Past Work:** Verified live Mobrilz applications demonstrating field dispatch/tracking, multi-role checklists/consent, scheduled bookings, and payment workflows.

---

## 18. Updated Scope Architecture, FRDs & ERD Additions (`v1.6.0`)

### 18.1 Updated Functional Requirements (`v1.6.0` Delta)

| ID | Module | Requirement Description (Developer-Ready) | Role(s) |
|---|---|---|---|
| `FR-MODE-01` | Service Mode Selection | Client home screen presents two distinct entry cards: (1) **Minor On-Demand Maintenance** (single-unit fault, 150 AED call-out or Wallet debit) and (2) **Bulk / AMC Property Maintenance** (contracted multi-asset / bulk unit servicing, auto-waived call-out, crew dispatch). | Client |
| `FR-MODE-02` | Bulk Work Order Batching | Bulk AMC requests allow selecting multiple units/assets in one ticket (e.g., 15 FCUs across Floors 2–4) with per-asset checklist sign-off and consolidated job completion summary. | Client, Technician, Supervisor |
| `FR-CAT-01` | Dynamic Service Categories | Admin manages multi-level bilingual categories (`MEP`, `Civil Repair -> Plastering / Painting / Gypsum / Tiling`, `Cleaning -> Deep Cleaning / AC Duct Hygiene / Post-Repair Handover`), each with custom pricing model (`Diagnostic + Quote` vs. `Fixed Package / Sq.ft Rate`) and trade checklists. | Admin, Client |
| `FR-SUB-01` | Subcontractor Onboarding | Admin onboards external Subcontractor Companies (Company Name, UAE Trade License PDF + expiry alert, Emirates IDs, approved trade categories, agreed rate card/commission split). | Admin |
| `FR-SUB-02` | Scoped Subcontractor Dispatch | Supervisor can assign a work order to an internal crew OR an approved Subcontractor Company. Subcontractor Coordinator accepts/rejects job and assigns their technician(s) via a scoped portal/app view. | Supervisor, Subcontractor |
| `FR-SUB-03` | Subcontractor Data Isolation & Payout Ledger | Subcontractors see **only** assigned ticket details, site address, and technical checklists—never client billing totals, enterprise wallet balances, or other subcontractors. System logs agreed subcontractor payout (`cost_aed`) vs. client bill (`sell_aed`) for monthly settlement. | Backend, Admin, Subcontractor |
| `FR-WAL-01` | Enterprise Advance Wallet | Admin enables `Enterprise Wallet` on selected B2B client accounts. Clients can preload funds via Stripe UAE (Card/Apple Pay) or submit Bank Transfer / Cheque / LPO receipt for Admin approval & wallet credit. | Client, Admin |
| `FR-WAL-02` | Wallet Auto-Debit & Fallback | When a wallet-enabled client logs an emergency call-out (`150 AED`) or approves a repair (`Net Balance`), system atomically debits `enterprise_wallets` (`SELECT ... FOR UPDATE`). If wallet balance is insufficient, system falls back to partial wallet + card/Apple Pay or blocks dispatch until top-up. | Backend, Client |
| `FR-WAL-03` | Low-Balance Alerts & Statements | Configurable `low_balance_threshold_aed` triggers email/push alerts to Client Finance & Creatives Admin; exports monthly bilingual Wallet Statement + linked FTA Tax Invoices. | System, Client, Admin |
| `FR-GEO-01` | RAK-First Multi-Emirate Zones | Database seeds all 7 UAE Emirates + zone polygons; only **Ras Al Khaimah** is active at Day 1 (`is_active = true`). Technicians, Subcontractors, and Properties map to Emirates/Zones so expanding to Dubai/Sharjah/Abu Dhabi requires zero code changes. | Admin, Supervisor |

### 18.2 ERD Additions (`v1.6.0`)

```mermaid
erDiagram
    SERVICE_CATEGORIES ||--o{ WORK_ORDERS : classifies
    EMIRATES_ZONES ||--o{ PROPERTIES : locates
    EMIRATES_ZONES ||--o{ SUBCONTRACTORS : covers
    SUBCONTRACTORS ||--o{ USERS : employs
    SUBCONTRACTORS ||--o{ WORK_ORDERS : executes
    SUBCONTRACTORS ||--o{ SUBCONTRACTOR_PAYOUTS : earns
    CLIENTS ||--o| ENTERPRISE_WALLETS : owns
    ENTERPRISE_WALLETS ||--o{ WALLET_TRANSACTIONS : records
    WORK_ORDERS ||--o{ WORK_ORDER_ASSETS : batches

    SUBCONTRACTORS {
        bigint id PK
        string company_name_en
        string company_name_ar
        string trade_license_no
        date license_expiry_date
        decimal default_margin_pct
        enum status "pending|active|suspended"
    }
    ENTERPRISE_WALLETS {
        bigint id PK
        bigint client_id FK
        decimal balance_aed
        decimal low_balance_threshold
        boolean auto_debit_enabled
    }
    WALLET_TRANSACTIONS {
        bigint id PK
        bigint wallet_id FK
        bigint work_order_id FK
        enum type "topup_stripe|topup_bank|debit_callout|debit_repair|refund_credit"
        decimal amount_aed
        decimal closing_balance_aed
        string reference_no
    }
    EMIRATES_ZONES {
        bigint id PK
        string emirate_code "RAK|DXB|SHJ|AJM|UAQ|FUJ|AUH"
        string zone_name_en
        string zone_name_ar
        boolean is_active
    }
```

---

## 19. Additional User Flows & Arrow-Based User Stories (`v1.6.0`)

### 19.1 User Type 1 Addendum: Enterprise Client Using Service Modes, Civil/Cleaning & Advance Wallet
- **First-Person Case Scenario:**
  1. I open the app and choose between **"Minor On-Demand Maintenance"** (e.g., a wall plaster crack and repainting in Office 1402) or **"Bulk / AMC Property Maintenance"** (e.g., quarterly HVAC + post-maintenance deep cleaning across 12 residential apartments in Ras Al Khaimah).
  2. For my Civil Repair request, I select `Civil Works -> Plastering & Painting`, upload 3 photos, and confirm my RAK building.
  3. Because my company holds an **Enterprise Advance Wallet** preloaded with `15,000 AED`, I do not have to enter a credit card for the 150 AED emergency call-out—the app displays *"Wallet Balance: 15,000 AED — 150 AED will be auto-debited (or waived under AMC)"* and dispatches immediately.
  4. When my balance drops below `2,000 AED`, I receive a push/email alert and submit a bank transfer LPO receipt or top up directly via corporate card.
- **Arrow-Based User Story (Text & Arrows Only):**
  `Open App` -> `Choose Service Mode (Minor On-Demand OR Bulk AMC)` -> `Select Category (MEP OR Civil Plastering/Painting OR Cleaning)` -> `Select Single Unit OR Batch Multiple Assets` -> `Confirm RAK Zone Location` -> `System Checks AMC Waiver OR Enterprise Wallet Balance` -> `Auto-Debit Wallet (If Non-AMC) and Issue FTA Receipt` -> `Track Internal Tech OR Assigned Subcontractor` -> `Approve Quote / Sign-Off` -> `Auto-Debit Final Net Balance from Wallet` -> `Download Monthly Wallet & VAT Statement`

### 19.2 User Type 5 (New): Outsourced Subcontractor Coordinator & Field Crew
- **First-Person Case Scenario:**
  1. My company (*Al Hamra Civil & Painting Works LLC*, RAK) is onboarded by Creatives Admin with our UAE Trade License and approved rate card.
  2. When a Creatives Supervisor assigns a plastering/painting or cleaning job to us, I log into our scoped Subcontractor Portal/App, review the scope and photos (without seeing Creatives' private client margin), click **Accept Job**, and assign my painter/cleaner.
  3. My field worker executes the job in the Technician App (offline-capable, before/after photos, checklist, client signature).
  4. Once Creatives' Supervisor audits the after-photos and closes the ticket, the agreed subcontractor payout enters our monthly settlement statement.
- **Arrow-Based User Story (Text & Arrows Only):**
  `Creatives Admin Onboards Subcontractor (Trade License + Rate Card + RAK Zone)` -> `Supervisor Assigns Overflow/Civil/Cleaning Ticket to Subcontractor` -> `Subcontractor Coordinator Reviews Scoped Job Details` -> `Accept Job and Assign Subcontractor Field Worker` -> `Worker Executes via Technician App (GPS + Before/After Photos + Checklist + Client Signature)` -> `Creatives Supervisor Audits Completion` -> `System Credits Subcontractor Payout Ledger for Monthly Settlement`

---

## 20. Impact on Timeline & Commercials (Two Clear Paths)

Adding **Outsourced Subcontractor Management (with data isolation + payout ledger)**, **Enterprise Client Advance Wallet (atomic ledger + top-ups + auto-debit + statements)**, **Minor vs. Bulk AMC Service Modes**, **Civil & Cleaning Categories**, and **RAK-First Multi-Emirate Config** adds **~18–22 working days** of net engineering and QA effort over the MEP-only baseline (`$7,999 USD / 80 Working Days`).

| Option | Scope Included | Parallel Team Timeline | Working Prototype Demo | Total Turnkey Cost | Milestone Split (`20 / 25 / 20 / 15 / 20%`) |
|---|---|---|---|---|---|
| **Option 1: All-In Unified Launch (Recommended if all 6 items are mandatory for Day 1)** | Everything in v1.5.0 **PLUS** Minor vs. Bulk AMC Mode, Civil (Plastering/Painting) & Cleaning Categories, Outsourced Subcontractor Portal/App Isolation & Payout Ledger, Enterprise Advance Wallet & Auto-Debit, RAK-first Multi-Emirate Zone Config | **98–100 Working Days** (~19–20 Calendar Weeks) | **Week 6 (Day 32)** *(Core Ticketing & Dispatch)* | **$9,800 USD** (~35,990 AED) | M1: `$1,960` / M2: `$2,450` / M3: `$1,960` / M4: `$1,470` / M5: `$1,960` |
| **Option 2: Phased Launch (Protect $7,999 Day-1 Budget)** | **Phase 1 ($7,999):** Core MEP + Minor vs. Bulk AMC Mode + Civil & Cleaning Categories + RAK-First Multi-Emirate Config + Stripe/150 AED Offset.<br>**Phase 2 Add-On (+$1,800 / +20 Days):** Subcontractor Management + Enterprise Advance Wallet | **Phase 1: 80 Working Days** + **Phase 2: 20 Working Days** | **Week 6 (Day 32)** | **Phase 1: $7,999 USD**<br>**Phase 2: $1,800 USD** | Phase 1 stays at exact `$1,599.80 / $1,999.75 / $1,599.80 / $1,199.85 / $1,599.80` |

---

## 21. Verified Mobrilz Portfolio & Relevant Case Studies

The following **verified live applications and platforms** built by Mobrilz demonstrate the exact architectural pillars required for Creatives Electromechanical Contg LLC:

1. **Taxiscout24 (`https://www.taxiscout24.com/`) — Flutter Mobile + Web Dispatch & Real-Time Tracking**
   - *Relevance to Creatives SCEC:* Live mobile-to-web operational dispatch, real-time GPS fleet/field tracking, centralized order management, and automated multi-user workflows.
2. **LocaFri (`https://locafri.ch`) — Asset/Fleet Booking & Payment Platform**
   - Google Play: `https://play.google.com/store/apps/details?id=com.locafri.app`
   - Apple App Store: `https://apps.apple.com/us/app/locafri/id6749140247`
   - *Relevance to Creatives SCEC:* Multi-tier asset availability, scheduled time-window bookings, localized workflows, and end-to-end digital reservation checkout.
3. **KoreMe (`https://mykoreme.com`) — Multi-Role Workflow, Digital Consent & Scheduled Operations**
   - Google Play: `https://play.google.com/store/apps/details?id=com.koreme.app`
   - Apple App Store: `https://apps.apple.com/us/app/mykoreme/id6784136161`
   - *Relevance to Creatives SCEC:* Strict role segregation, digital consent/sign-off capture, recurring schedule/task tracking, and centralized client-specialist communication.
4. **Chalo! Reisen (`https://chalo-reisen.de`) — Customer Booking & Service Portal**
   - Google Play: `https://play.google.com/store/apps/details?id=com.chalo.reisen/`
   - Apple App Store: `https://apps.apple.com/us/app/chalo-reisen/id6800291823`
   - *Relevance to Creatives SCEC:* End-to-end multi-step customer journey from discovery/request through live status tracking.

> **Internal BD Note (Verify Before Sending):** The 4 entries above are 100% verified live links from `mobrilz.com` and existing Mobrilz proposals. If Anand/Aatish have any additional private/NDA CAFM or field-service app screenshots in internal sales decks, attach them alongside these live store links.

---

## 22. Ready-to-Send Client Email Reply (`v1.6.0` — Answering All 6 Points, No Meeting Pitch)

**Subject:** Re: Final Proposal & SOW || MEP & Facility Maintenance Platform — Creatives Electromechanical Contg LLC

Dear Engr. Hamdan,

Thank you for reviewing the specification and sharing these six clear operational requirements. Every one of them fits naturally into the platform architecture we are designing for **Creatives Electromechanical Contg LLC**.

Below is how each requirement will be accommodated, followed by two commercial options so you can choose between an all-in Day-1 launch or a phased rollout:

### 1. How We Accommodate Your 6 Requirements
1. **Service Mode Selection (Minor On-Demand vs. Bulk AMC):**
   - The Client App will open with two distinct workflows: **Minor On-Demand Maintenance** (single-unit faults subject to the 150 AED call-out fee / wallet debit) and **Bulk / AMC Maintenance** (multi-asset or building-wide requests under an active AMC contract, with automatic call-out fee waiver and multi-technician crew assignment).
2. **Expanded Service Categories (MEP + Civil Repair + Cleaning):**
   - Alongside **HVAC, Electrical, Plumbing, Fire Safety, and ELV**, the dynamic service catalog will include **Civil Repair Works** (plastering, painting, tiling/masonry touch-ups) and a dedicated **Cleaning Services** category—each with tailored checklists and pricing modes (diagnostic quoting or fixed-rate packages).
3. **Outsourced Subcontractor Management:**
   - We will add a **Subcontractor Partner Module** where your Admin team can onboard external contractors (Trade License verification + expiry alerts, approved trades, and agreed rate cards). Supervisors can route overflow, civil, or cleaning jobs directly to an approved subcontractor, who assigns their crew inside the app with **strict data isolation** (they only see assigned job details—never your client pricing or other partners) and automated monthly payout tracking.
4. **Enterprise Client Advance Wallet:**
   - Major corporate clients can hold a **Preloaded Advance Wallet** funded via Stripe UAE (Card/Apple Pay) or Admin-verified bank transfer/LPO. Emergency call-outs (150 AED) and approved repair balances automatically debit the wallet, with configurable low-balance alerts, card fallback if funds run low, and monthly bilingual statements + FTA VAT reconciliation.
5. **Geographic Rollout (Ras Al Khaimah First → UAE-Wide Scaling):**
   - Operations will launch configured for **Ras Al Khaimah** zones on Day 1, built on an Emirate-and-Zone configuration engine so expanding to **Dubai, Sharjah, Ajman, Abu Dhabi, UAQ, and Fujairah** later requires only activating the emirate and assigning local crews/subcontractors in the Admin Portal—no code changes needed.
6. **Relevant Portfolio & Live Applications:**
   - Below are live multi-role, dispatch/tracking, scheduling, and digital workflow applications delivered by our team that share the core engineering foundations of your platform:
     - **Taxiscout24** ([taxiscout24.com](https://www.taxiscout24.com/)) — Real-time GPS field/fleet dispatch, centralized order management, and mobile-to-web live tracking (Flutter + Web).
     - **LocaFri** ([Google Play](https://play.google.com/store/apps/details?id=com.locafri.app) | [App Store](https://apps.apple.com/us/app/locafri/id6749140247)) — Multi-tier asset scheduling, availability calendar, and automated payment checkout.
     - **KoreMe** ([Google Play](https://play.google.com/store/apps/details?id=com.koreme.app) | [App Store](https://apps.apple.com/us/app/mykoreme/id6784136161)) — Multi-role operational workflows, digital consent/sign-off capture, and scheduled task tracking.
     - **Chalo! Reisen** ([Google Play](https://play.google.com/store/apps/details?id=com.chalo.reisen/) | [App Store](https://apps.apple.com/us/app/chalo-reisen/id6800291823)) — End-to-end customer booking and live status tracking app.

---

### 2. Updated Timeline & Commercial Options

Because **Outsourced Subcontractor Management** (partner onboarding, strict data isolation, and payout ledger) and the **Enterprise Client Advance Wallet** (atomic ledger, bank/card top-ups, auto-debit, and statements) introduce two substantial backend/mobile modules (~18–22 additional working days of engineering and testing), we offer two transparent options:

#### **Option 1 — Full All-In Launch (All 6 Additions Included in Day-1 Release)**
- **Total Turnkey Cost:** **$9,800.00 USD (~35,990 AED)** *(100% IP & Git source code handover + 60-day warranty)*
- **Timeline:** **98–100 Working Days (~19–20 Calendar Weeks)** *(Working Prototype Demo still delivered in **Week 6 / Day 32**)*
- **Milestone Schedule (20% / 25% / 20% / 15% / 20%):**
  1. **Milestone 1 (20% — $1,960):** Foundation, Multi-Emirate RAK Zone Setup, Dynamic Categories (MEP + Civil + Cleaning), Service Modes & Bilingual RTL (Days 1–20).
  2. **Milestone 2 (25% — $2,450):** Core Ticketing (Minor & Bulk AMC), Supervisor Dispatch Board, Technician App & Spare Parts Catalog — **Working Prototype Demo** (Days 21–40).
  3. **Milestone 3 (20% — $1,960):** Stripe UAE + Apple Pay, 150 AED Offset Engine, Enterprise Advance Wallet & Bilingual FTA Tax Invoices (Days 41–60).
  4. **Milestone 4 (15% — $1,470):** Subcontractor Onboarding/Isolation/Payout Module, Automated PPM Scheduler, Checklists & Offline Sync (Days 61–80).
  5. **Milestone 5 (20% — $1,960):** QA, Security Hardening, App Store & Google Play Launch, 60-Day Warranty & Full Git Handover (Days 81–100).

#### **Option 2 — Phased Launch (Preserve $7,999 Day-1 Budget)**
- **Phase 1 ($7,999.00 USD / 80 Working Days):** Includes MEP + Civil & Cleaning Categories + Minor vs. Bulk AMC Service Mode + RAK-First Multi-Emirate Config + Core Stripe/150 AED Offset & Offline Sync *(under the existing 20/25/20/15/20% schedule)*.
- **Phase 2 Add-On ($1,800.00 USD / 20 Working Days):** Outsourced Subcontractor Management Module + Enterprise Client Advance Wallet *(executed immediately after Phase 1 or whenever you are ready to scale)*.

Please let us know whether you prefer **Option 1 (All-In Launch at $9,800 / 100 Working Days)** or **Option 2 (Phased Launch starting at $7,999 / 80 Working Days)**, and we will update and share the finalized SOW and Milestone 1 kickoff agreement accordingly.

Best regards,  
**Anand Singh**  
Sr. Business Development Manager  
Mobrilz Private Limited  
WhatsApp: +91 7827703220 | [www.mobrilz.com](https://www.mobrilz.com/)


---

### Email Dispatch Status (`v1.6.1` — 2026-12-01)
- **Status:** **Approved & Being Sent to Client (`md@creativescec.com` — Engr. Hamdan Aly)** on `2026-12-01`.
- **Quoted Options Sent:**
  - **Option 1 (All-In Unified Launch):** **$9,800.00 USD (~35,990 AED)** | **98–100 Working Days** (`20% / 25% / 20% / 15% / 20%`: `$1,960 / $2,450 / $1,960 / $1,470 / $1,960`) — includes all 6 additions (Minor vs. Bulk AMC Mode, Civil Repair + Cleaning, Outsourced Subcontractors, Enterprise Advance Wallet, RAK-first UAE rollout).
  - **Option 2 (Phased Launch):** **Phase 1: $7,999.00 USD / 80 Working Days** (MEP + Civil/Cleaning + Minor vs. Bulk AMC Mode + RAK-first Config + Stripe/150 AED Offset) + **Phase 2 Add-On: $1,800.00 USD / 20 Working Days** (Outsourced Subcontractors + Enterprise Advance Wallet).
- **Next Expected Action:** Awaiting client confirmation choosing **Option 1** or **Option 2** to issue finalized SOW and Milestone 1 invoice.

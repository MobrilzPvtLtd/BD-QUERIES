# PropMela (`propmela.in`) — Master BA, SOW, BRD, FRD, ERD, Wireframes, User Flows, Tech Stack, Timeline & Client Reply

**Prepared By:** Senior Business Analyst, SaaS Product Consultant & Solution Architect  
**Repository Folder:** `BD-QUERIES/propmela.in/`  
**Client-Facing Companion Document:** [propmela_competitive_feature_and_timeline_comparison.md](propmela_competitive_feature_and_timeline_comparison.md)  
**Live Screenshot Evidence:** [propmela_live_home_screenshot.png](propmela_live_home_screenshot.png)

---

## 1. Relevance Check, Document Audit & Live Site Reverse-Engineering

### 1.1 Cross-Repository Relevance (`KRUTKARSHPERSONAL`)
No prior folder existed for `PropMela` or `Revergent Technologies` in `BD-QUERIES/` (60 queries) or `CONVERSATIONS/` (17 threads). This is registered as **BD Query `#61`** under `BD-QUERIES/propmela.in/` and connects architecturally to:
- [PortalREU-App-Redesign-And-Features](../PortalREU-App-Redesign-And-Features/readme.md) (`ddc40c34`): Real estate B2B portal, agent networking, CRM listing import/export.
- [Custom-CRM-Development](../Custom-CRM-Development/readme.md) (`c39aa23a`): Lead capture, assignment, pipeline stages, and RBAC CRM patterns.
- [Resident-App-Development-Proposal](../Resident-App-Development-Proposal/readme.md) (`5721ec22`): Flutter mobile + Laravel/Livewire portal for owners/tenants/units and parallel mid-level team sizing.
- [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`): Multi-tenant B2B SaaS tenant isolation and plan/subscription structure.
- [paulhamilton.com](../paulhamilton.com/readme.md) (`5eb16fec`): Real estate/mortgage calculator UX and safe cutover from an existing live site.

### 1.2 Audit of Competing Vendor PDFs (Revergent Technologies, Noida)
- **Documents:** `PropMela_Software_Requirements_Specification_SRS.pdf` (`RT/RE/SRS/2026/1011`) and `PropMela_Statement_of_Work_SOW.pdf` (`RT/RE/SOW/2026/1011`), issued `30 November 2026`, tied to Quotation `RT/RE/2026/1011` (**₹2,50,000 + 18% GST = ₹2,95,000**, 40%/30%/30% milestones, **15–20 weeks**, optional SEO ₹5,000/month).
- **Exact Scope Inside Revergent's SOW/SRS:**
  1. **Single-Tenant Internal CRM & Admin:** Auth/RBAC (`CRM-001`–`004`), Dashboard, Property/Project Management (`PRP-001`–`006`), Lead & Enquiry CRM (`LED-001`–`008`), Customer Profiles, Sales & Booking (`BKG-001`–`005`), manual Payment & Installment Tracking (`PAY-001`–`004`), Channel Partner/Broker linking, Operational Reports/List Views.
  2. **Public Listing Portal:** Published listings (`WEB-001`–`005`), basic search/filters, enquiry form (`ENQ-001`–`005`), responsive layout.
  3. **Android-Only APK:** Public property browsing, detail view, search/filter, enquiry submission (`APP-001`–`005`).
- **Explicit Exclusions in Revergent SOW Section 9 & SRS Section 8.2:**
  - NO iOS app, NO Google Play Store publishing/account, NO cloud/VPS/domain/SSL/backups.
  - NO SMS, WhatsApp, email gateway, or push notifications.
  - NO online payment gateway / payment processor.
  - NO map-radius search or geocoding APIs, NO external portal feeds, NO bulk legacy data migration.
  - NO broker commission automation, NO separate broker portal, NO live chat, NO AI recommendations.
  - **Completely Missing vs. User's SaaS Prompt:** NO multi-tenant SaaS architecture, NO Super Admin console, NO Subscription/Plan billing, NO Rent & Lease management, NO Tenant/Owner management or portals, NO Staff Mobile CRM.
  - **Open Risk:** Over 45 SRS items are deferred as `"To Be Confirmed"`, creating massive change-request exposure after the client pays the 40% advance (₹1,18,000).

### 1.3 Live Reverse-Engineering (`https://propmela.in/` on `2026-12-01`)
Inspecting live `https://propmela.in/` via `obscura` browser revealed critical facts not mentioned in Revergent's PDFs:
- **Live Stack & Brand:** `propmela.in` is **already live** on Next.js (`/_next/image`) with assets served from `cdn.apnaflat.com`, operated by **Apnaflat Realtors & Developers** (Founder & Director: Mr. Hemanth; D-138, Sector 3, Noida Extension, Greater Noida 201306; `+91 7011100500`, `info@propmela.in`).
- **Live Features Already Online:** Buy, Rent, Commercial, New Launch, Projects (e.g., `/projects/greater-noida/venice-aspire` with floor plans, specifications, amenities, map button, brochure, Book Now, Contact Seller), `Apply Loan` + `EMI Calculator`, `Post Property FREE`, `Blogs`, `About`, `Contact`, `Account`.
- **Domain Check:** `https://propmela.com/` fails TLS (`CERTIFICATE_VERIFY_FAILED`).

---

## 2. What Does the Client Want? Feasibility, Contradictions & Right Approach

### 2.1 What the Client Wants
The client sits at a crossroads between two very different visions:
1. **What Revergent Quoted (Baseline Scope):** A single-company PropMela CRM + listing portal + read-only Android APK (`₹2.95L`, `15–20 weeks`).
2. **What Your Competitive Prompt Describes (Full SaaS Ecosystem Vision):** A complete **multi-tenant Real Estate Business Management SaaS** combining a public portal, internal CRM, sales/bookings, **rent & lease management**, **tenant & owner management**, **Role-Based Access Control**, **Admin + Super Admin dashboards**, **SaaS subscriptions**, **automated notifications**, and a **dedicated mobile app**—positioned to beat marketplaces like Magicbricks and 99acres.

### 2.2 Is It Doable?
**Yes — 100% doable**, provided we do **NOT** under-scope it like Revergent or blindly promise a multi-tenant enterprise SaaS for a basic portal budget/timeline.

### 2.3 Blunt Contradictions You Must Flag Before Quoting
1. **Contradiction 1 — Live `propmela.in` Already Exists:** Revergent's SOW writes as if PropMela has no website yet, while `propmela.in` is already running on Next.js with active projects on `cdn.apnaflat.com`. We must ask whether we are **(a) connecting the new CRM/SaaS backend to upgrade `propmela.in` (migrating existing listings)** or **(b) replacing `propmela.in` completely**. Building a second siloed portal would break their SEO and duplicate data entry.
2. **Contradiction 2 — Revergent's SOW Does NOT Deliver a SaaS Platform:** Revergent explicitly builds a **single-tenant** PropMela CRM without Rent Management, Tenant/Owner Portals, Subscriptions, WhatsApp/SMS/Email alerts, Payment Gateways, iOS, or Play Store publishing. If the client expects the **SaaS + Rent/Tenant/Owner** ecosystem at Revergent's ₹2.5L price point, that expectation is commercially impossible without phased delivery.
3. **Contradiction 3 — "Dedicated Mobile App" Scope Trap:** Revergent's APK is purely a guest property browser (`APP-001`–`005`). A true Real Estate SaaS mobile app needs **Buyer/Tenant discovery**, **Staff CRM lead alerts/follow-up**, and **Owner/Tenant rent views**—plus **Play Store & Apple App Store** compliance (which requires real login/account deletion flows under Apple/Google policy if accounts exist).
4. **Contradiction 4 — Multi-Tenant SaaS vs. Internal PropMela Ops:** A true multi-tenant B2B SaaS (where external real estate agencies subscribe, get isolated data, custom subdomains/branding, and plan quotas) adds ~35–40% engineering, testing, and security complexity compared to a single-tenant PropMela platform. We should confirm whether multi-tenancy is needed **Day 1** or **Phase 2** (while designing `organization_id` into the database schema from Day 1 so migration is painless!).
5. **Contradiction 5 — 1 Full-Stack Dev Team Bottleneck:** With `1 Frontend+Backend Dev` + `1 App Dev`, the web portal, CRM, SaaS Admin, rental ledger, and REST APIs all queue behind **one person**, while the mobile dev waits for APIs. Parallelism only works cleanly if we freeze API contracts in Week 1–2 and use **Laravel 13 + Livewire + Filament** (which accelerates CRM/Admin/SaaS CRUD by ~40% vs. hand-coding React/Next + Node admin screens from scratch) OR reuse the existing Next.js portal frontend connected to a Laravel 13 API/CRM backend.

### 2.4 The Right Approach (Two-Track Modular Architecture)
- **Database-Level SaaS Readiness from Day 1:** Include `organization_id` (tenant scope) on core tables even if Phase 1 launches with PropMela as Tenant #1.
- **Track A — Phase 1 Core Launch (Beats Revergent SOW on Every Dimension):** Upgraded Public Portal (or synced `propmela.in`) + Complete Lead/Customer/Property/Booking/Installment CRM + Channel Partner tracking + Email/WhatsApp lead alerts + Cross-Platform **Flutter** App (Android + iOS ready).
- **Track B — Phase 2 Full SaaS & Rental Ecosystem:** Rent & Lease Ledger + Owner & Tenant Portals + Automated Rent/Follow-up Reminders + Razorpay/UPI Online Payments + Multi-Tenant Super Admin & Subscription Billing + Staff Mobile CRM mode.

---

## 3. Graphify System & Domain Topology

```mermaid
flowchart TB
    subgraph PUBLIC["Public Discovery Channels"]
        WEB["Public SEO Listing Portal (Next.js / SSR)"]
        MOB_PUB["Flutter App: Buyer & Tenant Discovery Mode"]
    end

    subgraph AUTH_CORE["Central API, RBAC & Tenancy Core"]
        API["REST API Gateway + Sanctum/JWT Auth"]
        RBAC["Role-Based Access Control & Tenant Isolation (organization_id)"]
        NOTIFY["Notification Bus (Email, SMS, WhatsApp Business, FCM Push)"]
    end

    subgraph CRM_OPS["Internal CRM & Sales Operations"]
        PROP["Property, Project & Multi-Unit Matrix"]
        LEAD["Lead & Enquiry CRM + Auto-Routing + Reminders"]
        CUST["Customer Profiles & KYC Vault"]
        BOOK["Bookings, Installments & Payment Ledger"]
        PARTNER["Channel Partner / Broker Portal & Commissions"]
    end

    subgraph RENT_SAAS["Rental Portfolio & SaaS Control"]
        RENT["Lease & Monthly Rent Schedule Engine"]
        OWN_TEN["Owner & Tenant Self-Service Portals / App Mode"]
        SAAS["Super Admin & SaaS Subscription / Plan Quotas"]
    end

    WEB --> API
    MOB_PUB --> API
    API --> RBAC
    RBAC --> PROP
    RBAC --> LEAD
    RBAC --> CUST
    RBAC --> BOOK
    RBAC --> PARTNER
    RBAC --> RENT
    RBAC --> OWN_TEN
    RBAC --> SAAS
    LEAD --> NOTIFY
    BOOK --> NOTIFY
    RENT --> NOTIFY
    PROP -->|"Published Listings Only"| WEB
    PROP -->|"Published Listings Only"| MOB_PUB
```

---

## 4. Software Requirements Specification (BRD / SOW / FRD)

### 4.1 Functional Requirements Specification (FRD)

| Module | Req ID | Functional Requirement | Track |
|---|---|---|---|
| **Tenancy & SaaS** | `FR-SAAS-01` | Super Admin creates/suspends tenant organisations, assigns subscription plans (Starter/Growth/Enterprise), and enforces quotas (max properties, staff seats, storage). | Track B |
| **Tenancy & SaaS** | `FR-SAAS-02` | All organisation data strictly scoped by `organization_id` at API middleware & query scope level; zero cross-tenant leakage. | Track A Schema / Track B UI |
| **Auth & RBAC** | `FR-AUTH-01` | Role-based sign-in (Email/Password + optional Mobile OTP) for Super Admin, Agency Admin, Sales/CRM User, Property Manager, Broker, Owner, and Tenant. | Track A (Staff) / Track B (Ext) |
| **Auth & RBAC** | `FR-AUTH-02` | Granular permission matrix (Module CRUD + Record Visibility: Own / Team / All) plus immutable audit log on pricing, bookings, and payment edits. | Track A |
| **Property & Project** | `FR-PROP-01` | Create/edit Projects and Properties (title, description, category: Buy/Rent/Commercial/New Launch, location hierarchy, price, area, RERA ID, amenities, images, brochure PDF). | Track A |
| **Property & Project** | `FR-PROP-02` | Publish approval workflow (`Draft -> Pending Review -> Published -> Unpublished/Archived`); only `Published` records appear on Public Portal and Mobile App. | Track A |
| **Property & Project** | `FR-PROP-03` | Unit Inventory Matrix (`Available`, `On-Hold`, `Booked`, `Sold`, `Rented`) preventing double-booking of the same unit. | Track A |
| **Public Portal** | `FR-WEB-01` | Responsive SEO-friendly listing pages (`/buy/...`, `/rent/...`, `/projects/...`), detail views, EMI/Loan calculator, and multi-criteria search/filter + sorting. | Track A |
| **Public Portal** | `FR-WEB-02` | Property enquiry/callback form (`ENQ-001`–`005`) with spam protection (reCAPTCHA/rate limit), consent checkbox, and instant CRM sync preserving `property_id` & UTM source. | Track A |
| **Lead CRM** | `FR-LEAD-01` | Capture portal/app/manual/CSV leads; detect duplicates by normalized phone/email; auto-assign via round-robin or project/locality rules. | Track A |
| **Lead CRM** | `FR-LEAD-02` | Pipeline stage progression (`New -> Contacted -> Site Visit -> Negotiation -> Booked/Leased -> Lost`), follow-up notes, next-follow-up date, and overdue reminders. | Track A |
| **Customer & Booking** | `FR-BKG-01` | Convert qualified lead to Customer profile; create Booking linking Customer + Unit + Channel Partner; handle approval and cancellation states. | Track A |
| **Payments & Installments** | `FR-PAY-01` | Define milestone/installment schedules per booking; log offline/bank receipts or online gateway payments (Razorpay/UPI); auto-compute paid, pending, and overdue balances + PDF receipts. | Track A (Manual) / Track B (Gateway) |
| **Rent, Owner & Tenant** | `FR-RENT-01` | Link Property Owner & Tenant profiles to rental units; create Lease agreements (start/end date, lock-in, deposit, monthly rent, maintenance, annual escalation %). | Track B |
| **Rent, Owner & Tenant** | `FR-RENT-02` | Auto-generate monthly rent dues, record payments, track late/overdue days, send automated rent reminders, and render Owner payout statements & Tenant rent receipts. | Track B |
| **Channel Partners** | `FR-BRK-01` | Maintain Broker/Channel Partner records, unique partner codes, lead/booking attribution, and (Track B) self-service Partner Portal + commission ledger. | Track A (CRM) / Track B (Portal) |
| **Mobile App** | `FR-APP-01` | Unified Flutter app (Android + iOS): Public Buyer/Tenant discovery, filters, saved shortlists, property details, enquiry submission, and Push Notifications. | Track A |
| **Mobile App** | `FR-APP-02` | Authenticated Mobile Modes: Staff CRM companion (push lead alert, click-to-call, log follow-up) and Owner/Tenant self-service (rent ledger, receipts, renewal status). | Track B |
| **Notifications & Reports** | `FR-RPT-01` | Event-driven Email/SMS/WhatsApp/Push triggers + Role-scoped KPI dashboards and CSV/Excel/PDF exports. | Track A (Core) / Track B (Full Automation) |

---

## 5. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    ORGANIZATIONS ||--o{ SUBSCRIPTIONS : has
    SAAS_PLANS ||--o{ SUBSCRIPTIONS : defines
    ORGANIZATIONS ||--o{ USERS : employs
    ORGANIZATIONS ||--o{ PROJECTS : owns
    ORGANIZATIONS ||--o{ PROPERTIES : manages
    ORGANIZATIONS ||--o{ LEADS : receives
    ORGANIZATIONS ||--o{ CUSTOMERS : tracks
    ORGANIZATIONS ||--o{ CHANNEL_PARTNERS : registers

    PROJECTS ||--o{ PROPERTIES : contains_units
    USERS ||--o{ PROPERTIES : manages
    CHANNEL_PARTNERS ||--o{ LEADS : refers
    PROPERTIES ||--o{ LEADS : originates_from
    USERS ||--o{ LEADS : assigned_to
    LEADS ||--o{ LEAD_ACTIVITIES : logs
    LEADS ||--o| CUSTOMERS : converts_to

    CUSTOMERS ||--o{ BOOKINGS : places
    PROPERTIES ||--o{ BOOKINGS : reserved_in
    CHANNEL_PARTNERS ||--o{ BOOKINGS : credited_for
    BOOKINGS ||--o{ INSTALLMENT_SCHEDULES : defines
    BOOKINGS ||--o{ PAYMENTS : receives
    INSTALLMENT_SCHEDULES ||--o{ PAYMENTS : settles

    USERS ||--o{ PROPERTY_OWNERS : maps_to
    USERS ||--o{ TENANTS : maps_to
    PROPERTY_OWNERS ||--o{ PROPERTIES : owns_unit
    PROPERTIES ||--o{ LEASES : leased_under
    TENANTS ||--o{ LEASES : signs
    LEASES ||--o{ RENT_SCHEDULES : generates
    RENT_SCHEDULES ||--o{ PAYMENTS : paid_via
    USERS ||--o{ NOTIFICATIONS : receives
    USERS ||--o{ AUDIT_LOGS : triggers
```

---

## 6. Wireframes (ASCII Structural Blueprints)

### 6.1 Public Listing Portal (Web — Home & Property Detail)
```text
+------------------------------------------------------------------------------+
| [PropMela Logo]   Buy v   Rent v   Projects   EMI/Loan   [Post Property FREE]|
+------------------------------------------------------------------------------+
|        Search Homes, Plots & Commercial Spaces Across India                  |
|  [ City: Noida v ] [ Locality / Project... ] [ Budget v ] [ BHK v ] [Search] |
+------------------------------------------------------------------------------+
| Featured New Launches              | Property Detail (/projects/venice)      |
| +------------+ +------------+      | [Photo Gallery 1/7]   [Book Site Visit] |
| | Rs 42L+    | | Rs 85L+    |      | Price: Rs 42L - 60L | 2,3 BHK | Ready   |
| | Venice Asp | | Ved Villa  |      | [Amenities] [Floor Plan] [EMI Calc]     |
| | [Enquire]  | | [Enquire]  |      | Enquire: Name / Phone / Msg -> [Submit] |
+------------------------------------------------------------------------------+
```

### 6.2 CRM & Business Operations Workspace (Web Panel)
```text
+----------------+-------------------------------------------------------------+
| PropMela CRM   | [Org: PropMela Noida v]      [+ Add Lead]   [User: Admin v] |
+----------------+-------------------------------------------------------------+
| Dashboard      | KPIs: New Leads (24) | Follow-ups Due (9) | Rent Overdue(4) |
| Properties     +-------------------------------------------------------------+
| Leads & CRM    | Lead Pipeline [Filter: Stage | Source | Assignee | Date]    |
| Customers      | #LD-1042 | Rahul S. | Venice Aspire | Site Visit | Riya K. |
| Sales/Bookings |   -> Notes: Called 11:30 AM, visit Sat 4 PM. [Log Followup] |
| Installments   |   -> Quick Actions: [Convert to Booking] [Assign] [WhatsApp]|
| Rent & Leases  +-------------------------------------------------------------+
| Owners/Tenants | Booking #BK-209: Unit A-402 | Paid Rs 12L / Due Rs 30L      |
| Partners       | Installment #2 Due: 15 Dec | [Record Payment] [PDF Receipt] |
| Reports / RBAC +-------------------------------------------------------------+
```

### 6.3 SaaS Super Admin Console & Flutter Mobile App
```text
+--- SUPER ADMIN CONSOLE -----------------+  +--- FLUTTER MOBILE APP (390px) ---+
| Platform KPIs: 18 Orgs | 14 Paid Plans  |  | [PropMela] [City: Noida v] [Bell]|
| Tenants:                                |  | [Search properties/projects...]  |
| - Apnaflat/PropMela | Enterprise | Actv |  | [Buy] [Rent] [Projects] [NearMe] |
| - Skyline Realty    | Growth     | Trial|  | +------------------------------+ |
| Plans: Starter / Growth / Enterprise    |  | | [Img] Venice Aspire  Rs 42L+ | |
| Quotas: Max Units | Staff Seats | Usage |  | | Jalpura, Gr. Noida  [Enquire]| |
+-----------------------------------------+  | +------------------------------+ |
                                             | [Home][Saved][MyCRM/Rent][Profile]
                                             +----------------------------------+
```

---

## 7. Detailed Breakdown of All User Types (First-Person Flows, Arrow User Stories, Assumptions, Success Criteria & Final Dependencies)

### User Type 1: Prospective Buyer / Tenant (Public Web & Mobile App Visitor)

1. **First-Person User Flow (Case Scenarios):**
   - **Discovery & Search:** "I open `propmela.in` on my browser or launch the PropMela Flutter app on Android/iOS. I select `Buy` or `Rent`, pick my city (e.g., Greater Noida), filter by locality, property type (2/3 BHK Flat, Villa, Commercial), budget range, and availability (`Ready to Move` or `Under Construction`), and see only verified, published listings."
   - **Property Inspection & EMI Check:** "I tap a listing or project card to open its full detail page. I swipe through photos, check specifications, floor plans, amenities, RERA info, and use the built-in EMI calculator to estimate monthly affordability."
   - **Enquiry / Callback Submission:** "Without being forced through a long signup wall, I enter my name, phone number, email (optional), and message on the property enquiry form and click `Request Callback`. I immediately see an on-screen confirmation and receive an automated WhatsApp/email acknowledgement, while my enquiry lands in PropMela's CRM linked directly to that exact property."
   - **Optional Shortlisting:** "If I create/sign into my Buyer Account via OTP, I can shortlist properties and revisit my submitted enquiries."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Open Web Portal or Flutter App -> Select Buy / Rent / Projects -> Apply City, Locality, Price & Type Filters -> View Published Search Results -> Open Property Detail Page -> Review Photos, Specs, Floor Plan & EMI Calculator -> Click Enquire or Request Callback -> Enter Contact Details & Consent -> Pass Spam Check -> Submit Enquiry -> View Instant Confirmation -> Enquiry Saved in Central CRM Linked to Property
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Guest browsing and enquiry submission work without mandatory login; OTP/account login is optional for saving favorites; only `status = Published` listings are publicly exposed; duplicate enquiries within 24 hours for the same phone + property attach as a new activity on the existing lead rather than creating duplicate CRM rows.
   - **Success Criteria:** Search results load in under 1.5 seconds; 100% of submitted enquiries appear in CRM within 5 seconds with exact `property_id` and source (`Web` / `Android` / `iOS`); invalid phone numbers or missing mandatory fields show clear inline validation errors.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Verified property listings, prices, floor plans, brochures & photos | Client (PropMela Content Team) |
| Domain DNS (`propmela.in`), SSL & hosting environment | Client / DevOps |
| Google reCAPTCHA / Cloudflare Turnstile keys for spam prevention | Client / Development Team |
| Google Maps / Mapbox API key (if interactive map/radius search enabled) | Client (Billing Account) |
| Firebase project (FCM push notifications) & Store accounts (Play Store / Apple Developer) | Client |

---

### User Type 2: Property Owner / Landlord

1. **First-Person User Flow (Case Scenarios):**
   - **Onboarding & Property Listing Submission:** "I want to sell or rent out my flat/commercial space through PropMela. I log into the Owner Portal (Web or Flutter App Owner Mode) using OTP/credentials, submit my property details (address, unit size, expected rent/sale price, furnishing, photos, ownership proof), and submit it for CRM verification before public publishing."
   - **Portfolio & Occupancy Visibility:** "From my dashboard, I see which of my properties are `Published`, `Occupied (Leased)`, or `Vacant`, how many buyer/tenant enquiries each listing generated, and whether my property manager has scheduled inspections."
   - **Rental Ledger & Payout Tracking (Track B):** "For my rented properties, I view the active lease end date, tenant name, security deposit held, monthly rent payment status (`Paid` / `Pending` / `Overdue`), and download monthly owner payout statements or tax summaries."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Owner Login (OTP or Password) -> Open Owner Dashboard -> Submit New Property or View Existing Portfolio -> Upload Property Details & Ownership Docs -> Wait for Admin Verification & Publish -> Track Listing Views & Enquiry Count -> Review Active Tenant Lease & Deposit -> Check Monthly Rent Collection Status -> Download Monthly Owner Statement
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Owner-submitted listings enter `Pending Review` status and never auto-publish without internal Admin/Property Manager approval; owners see only their own properties and never see raw unassigned CRM lead phone numbers unless permitted by agency policy.
   - **Success Criteria:** Owner can submit a property in under 5 minutes; rent status updates immediately on the Owner dashboard as soon as the agency/payment gateway marks a monthly installment as paid.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Owner KYC & property verification rules (Aadhaar/PAN/Deed requirements) | Client (PropMela Policy) |
| Payout statement template & commission/management fee deduction rules | Client (PropMela Finance) |
| Cloud object storage (AWS S3 / DigitalOcean Spaces) for photos & KYC docs | Client / Infrastructure |
| SMS / WhatsApp OTP & notification gateway credentials | Client (Third-Party Account) |

---

### User Type 3: Broker / Channel Partner

1. **First-Person User Flow (Case Scenarios):**
   - **Partner Registration & CRM Linkage:** "As an external channel partner working with PropMela, my agency profile, RERA number, and unique Partner Code (`CP-XXXX`) are registered in the CRM (or I apply via the Partner Portal)."
   - **Lead Protection & Submission:** "When I bring a prospective buyer to a PropMela project, I log into my Partner view (Track B) or inform my CRM coordinator so the lead is tagged with my `partner_id` and timestamped—protecting my attribution against duplicate claims."
   - **Deal & Commission Tracking:** "I check the status of my referred leads (`Site Visit Done`, `Booked`, `Cancelled`) without accessing other brokers' clients, and once a booking hits the agreed payment milestone, I view my approved commission amount and payout reference."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Partner Registered by Admin with Partner Code -> Log Into Partner Portal (or Submit via Coordinator) -> Register Prospect Lead with Project Interest -> System Checks Duplicate Window & Locks Attribution -> Track Lead Stage & Booking Confirmation -> Booking Reaches Payment Threshold -> Commission Calculated -> View Approved Payout & Settlement Reference
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Channel Partner portal login is Track B (in Track A, internal CRM staff create partner records and tag leads/bookings manually); duplicate lock window (e.g., 30/45 days) and commission % rules are defined by PropMela before build.
   - **Success Criteria:** 100% of partner-tagged leads carry `partner_id` through customer conversion and booking; zero visibility of other partners' leads or internal staff notes.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Channel partner onboarding fields, RERA requirements & duplicate-lock days | Client |
| Commission slab rules (% per project, payout trigger milestone, TDS/GST rules) | Client |
| Partner Portal UI & API integration | Development Team |

---

### User Type 4: PropMela / Agency CRM & Sales User

1. **First-Person User Flow (Case Scenarios):**
   - **Daily Dashboard & Lead Triage:** "I sign into the Web CRM (or Staff Mobile Companion Mode) and immediately see today's KPIs: newly assigned enquiries, overdue follow-ups, scheduled site visits, and active bookings."
   - **Lead Follow-Up & Conversion:** "I open an enquiry from `propmela.in` or the Flutter app, see which project/unit the prospect enquired about, call/WhatsApp them, update the lead stage (`New` -> `Contacted` -> `Site Visit`), log follow-up notes, and set my next reminder date. I can also manually log phone/walk-in leads."
   - **Booking & Installment Recording:** "When my prospect decides to buy, I convert the lead into a Customer profile, select the available Unit from the inventory matrix, create a Booking record (linking any Channel Partner), define the installment schedule, and submit payment receipt references as installments arrive—letting the system auto-calculate paid and outstanding balances."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Staff Sign In -> View Assigned Leads & Due Follow-Ups on Dashboard -> Open Lead Record -> Review Source Property & History -> Contact Prospect -> Log Follow-Up Note & Update Stage -> Set Next Reminder -> Prospect Agrees to Buy -> Convert Lead to Customer -> Select Available Unit -> Create Booking -> Attach Installment Schedule -> Record Payment & Receipt Ref -> System Updates Paid & Outstanding Balances
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Sales users see only their assigned leads/bookings (unless granted Team Lead visibility); unit status automatically locks to `Reserved`/`Booked` upon booking creation to prevent double-selling.
   - **Success Criteria:** Lead status and follow-up logs save with timestamp and `user_id` audit trail; paid + outstanding always equals total booking value; zero double-bookings on the same unit.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Final lead stages, mandatory CRM fields & auto-assignment rules | Client |
| Booking form fields, cancellation workflow & receipt numbering format | Client |
| WhatsApp Business API / Telephony click-to-call provider (if automated) | Client (Third-Party Account) |
| CRM Web Interface, RBAC Middleware & Inventory Locking Logic | Development Team |

---

### User Type 5: Tenant / Resident (Active Leaseholder — Track B)

1. **First-Person User Flow (Case Scenarios):**
   - **Lease & Move-In Access:** "After my rental deal closes, the agency onboards me as a Tenant. I log into the Tenant Portal / Flutter App using my registered phone OTP or email and view my digital lease summary (monthly rent, maintenance charges, security deposit, lock-in period, and renewal date) along with my signed rent agreement PDF."
   - **Rent Payment & Receipts:** "Each month I receive an automated rent due reminder via Push/WhatsApp/Email. I view the current invoice breakdown, pay online via UPI/Card (if payment gateway is enabled) or upload my bank transfer UTR reference, and immediately download my rent receipt PDF."
   - **Renewal & Exit Notice:** "Before lease expiry, I receive a renewal prompt and can request renewal or submit move-out notice directly from my dashboard."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Tenant Activated on Lease Creation -> Sign In via OTP or Email -> View Active Lease, Deposit & Agreement PDF -> Receive Monthly Rent Due Reminder -> Open Rent Invoice -> Pay via Gateway or Upload Bank UTR Reference -> Payment Verified / Reconciled -> Download PDF Rent Receipt -> Receive Renewal Alert Before Lease End -> Request Renewal or Submit Notice
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Tenant module belongs to Track B (Rent & Lease Management); if online gateway is excluded initially, tenant uploads UTR/receipt proof for admin verification.
   - **Success Criteria:** Recurring monthly rent invoices generate accurately on the configured billing day; tenant can access 100% of past rent receipts and lease terms in under 3 taps.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Rental billing rules (due date, grace period, late fee formula, escalation %) | Client |
| Payment gateway merchant KYC & API keys (Razorpay / Cashfree / Stripe) if online pay enabled | Client (Third-Party Account) |
| Rent receipt PDF format & GST/TDS rules (if commercial rentals apply) | Client |
| Rent schedule cron engine & Tenant Portal/App views | Development Team |

---

### User Type 6: Agency / Organisation Admin (Property Manager & Business Admin)

1. **First-Person User Flow (Case Scenarios):**
   - **User & Role Governance:** "I manage my organisation's PropMela workspace. I create staff accounts (Sales Executives, Property Managers, Accountants), assign granular RBAC roles, and deactivate departing employees immediately."
   - **Catalog & Publish Approval:** "I create Projects and Properties (or bulk-import inventory), review listings submitted by staff or Owners, verify pricing/images/RERA details, and toggle `Publish to Web & App` so only vetted inventory goes live."
   - **Operations, Approvals & Reporting:** "I approve booking cancellations or payment reversals, monitor team lead conversion funnels, track overdue installments and overdue rents, and export filtered Excel/PDF reports for management reviews."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Agency Admin Sign In -> Manage Staff Accounts & RBAC Roles -> Create Projects or Review Pending Property Listings -> Approve & Toggle Public Display -> Monitor Team Lead Pipeline & Reassign Stale Leads -> Approve Booking Modifications, Cancellations & Lease Terms -> Review Revenue, Installment & Rent Aging Reports -> Export CSV or PDF Reports
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Deactivating a staff user immediately revokes active API tokens and prevents sign-in while preserving historical lead/booking audit trails and prompting lead reassignment.
   - **Success Criteria:** Publish/unpublish updates reflect on the public portal and mobile app immediately (or within cache TTL < 60 seconds); exports respect tenant boundaries and role permissions.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| Finalised RBAC permission matrix & publish approval policy | Client |
| Report catalogue, column specifications & export formats (CSV/XLSX/PDF) | Client |
| Legacy property/customer Excel sheets (if initial data import is requested) | Client |
| Admin Web Panel, RBAC Policy Engine & Export Jobs | Development Team |

---

### User Type 7: Platform Super Admin (SaaS Owner — Track B)

1. **First-Person User Flow (Case Scenarios):**
   - **Tenant Organisation Onboarding:** "As the SaaS platform owner, I onboard new real estate agencies, builders, or property management firms onto the platform. I create their organisation workspace, assign their initial Admin user, and optionally map a custom domain/subdomain."
   - **Subscription & Quota Enforcement:** "I configure SaaS subscription plans (`Starter`, `Growth`, `Enterprise`) defining monthly/annual pricing, max active properties, max staff users, SMS/WhatsApp credit limits, and enabled modules (e.g., CRM-only vs. CRM + Rent Management). When an agency upgrades or misses renewal, I activate, grace-period, or suspend their tenant access."
   - **Global Platform Monitoring:** "I view platform-wide MRR/active tenant counts, storage consumption, API error health, and security audit logs across tenants without exposing confidential client deal notes unnecessarily."

2. **Simple Arrow-Based Flowchart / User Story (Icon-Free):**
```text
Super Admin Sign In (2FA) -> Define SaaS Plans, Feature Flags & Quotas -> Onboard New Tenant Organisation -> Provision Tenant Admin & Subdomain -> Monitor Subscription Status & Usage Quotas -> Handle Plan Upgrade, Renewal or Suspension -> Review Global System Health & Audit Logs
```

3. **Assumptions & Success Criteria:**
   - **Assumptions:** Multi-tenant SaaS Super Admin is required only if PropMela operates as a multi-organisation B2B SaaS (Track B); in Track A, PropMela runs as Tenant #1 with `organization_id` baked into the schema so Track B activates cleanly without rewriting tables.
   - **Success Criteria:** Quota limits (e.g., max users or max properties) enforce automatically at API level; suspending a tenant blocks all tenant logins and unpublishes tenant listings immediately without deleting data.

4. **Final Dependencies:**

| Dependency | Provided By |
|---|---|
| SaaS tenancy model confirmation (Single-Company Multi-Branch vs. Commercial Multi-Tenant B2B) | Client |
| Subscription plan tiers, feature entitlements, trial days & billing gateway | Client |
| Wildcard SSL & subdomain DNS routing (`*.propmela.in` / custom domains) | Client / DevOps |
| Multi-tenant middleware, Plan Enforcement & Super Admin Console | Development Team |

---

## 8. Platform & Technology Stack Recommendation

### 8.1 Recommended Platform Per User Type

| User Type | Primary Platform | Secondary Platform | Rationale |
|---|---|---|---|
| **Prospective Buyer / Tenant** | **Public SEO Web Portal + Flutter Mobile App (Android & iOS)** | — | Buyers discover on Google Search (`propmela.in`) and browse/save on mobile apps. |
| **Property Owner / Landlord** | **Responsive Web Portal + Flutter App (Owner Mode)** | — | Web for uploading documents/statements; mobile for instant rent & enquiry alerts. |
| **Tenant / Resident** | **Flutter Mobile App (Tenant Mode)** | Responsive Web Portal | Rent reminders, UPI payments, and receipts happen predominantly on mobile. |
| **Broker / Channel Partner** | **Responsive Web Portal** | Flutter Mobile (Optional) | Quick mobile-friendly web portal for field lead submission & commission tracking. |
| **CRM & Sales Staff** | **Web CRM Workspace (Desktop/Tablet)** | **Flutter App (Staff Companion Mode)** | Heavy data entry on Web; field site-visits & instant lead push alerts on Mobile. |
| **Agency Admin & Super Admin** | **Web SaaS Admin Console (Desktop)** | — | Dense tables, RBAC matrices, installment ledgers, and SaaS billing require desktop UI. |

### 8.2 Tech Stack Evaluation (Contradicting Weak Options Honestly)

| Option | Stack | Verdict | Honest Architectural Trade-Offs |
|---|---|---|---|
| **Mobile App** | **Flutter (Dart)** *(vs. Native Kotlin Android-only)* | **Strongly Recommended** | Revergent's native Android-only APK locks PropMela out of iOS and doubles future cost. **Flutter** delivers Android (APK + Play Store) and iOS (App Store) from **1 codebase** with near-native performance, FCM push, and clean role switching. |
| **Option 1 (Unified Speed)** | **Laravel 13 + Livewire 3 / Filament + MySQL/PostgreSQL + Redis + Flutter** | **Best for CRM + SaaS + Portal Speed with 1 Fullstack Dev** | Built-in multi-tenancy packages, Sanctum auth, Spatie RBAC, Queue workers (WhatsApp/Email/Rent crons), PDF generation, and Filament/Livewire admin panels cut CRM/SaaS build time by **35–40%**. *Caveat:* Public portal uses Laravel SSR/Blade + Alpine/Livewire (fast SEO, though less flashy than Next.js SPA transitions). |
| **Option 2 (Best SEO + Live Continuity)** | **Next.js (Public SEO Portal) + Laravel 13/Livewire (CRM, SaaS, API) + PostgreSQL + Flutter** | **Best Architectural Fit If Retaining `propmela.in` Next.js Frontend** | Since `propmela.in` is **already live on Next.js**, keeping/upgrading Next.js for the public SEO portal while running **Laravel 13 + Livewire** for the CRM/SaaS/Rental API gives best-in-class Google SEO + blazing-fast CRM development. *Contradiction:* With only **1 frontend+backend dev**, maintaining Next.js + Laravel simultaneously adds context-switching overhead unless existing `propmela.in` source code is provided and clean. |
| **Option 3 (All-JS Stack)** | **Next.js + Node.js (NestJS/Express + Prisma) + PostgreSQL + Flutter** | **Viable Only If Existing `propmela.in` Backend Is Node.js** | Good unified TypeScript typing, *but* building complex RBAC, multi-tenant CRM tables, PDF receipts, installment schedules, and SaaS subscription panels from scratch in Node/React takes **25–35% longer** for a single fullstack developer than Laravel 13 + Livewire/Filament. |

**Recommendation:** Use **Flutter** for Mobile + **Laravel 13 + Livewire** for the Backend API, Multi-Tenant SaaS Admin, CRM, and Rent/Tenant/Owner Engine—and either **Laravel SSR** for a unified single-stack portal OR connect cleanly to the **existing Next.js `propmela.in` codebase** if PropMela hands over clean source code.

---

## 9. Approximate Timeline in Working Days (Parallel Mid-Level Team)

**Assumed Team Composition:** `1 Mid-Level Fullstack Dev (Frontend + Backend)` + `1 Mid-Level Flutter App Dev` + `1 Part-Time QA Tester` + `1 Part-Time PM`.

> **Critical Bottleneck Contradiction:** Having only **1 developer** handling **all** Frontend Web (Public Portal + CRM + SaaS Admin + Owner/Tenant portals) AND **all** Backend APIs/Database/Integrations creates a sequential queue on web + backend tasks. The App Developer works in parallel on UI/state, *but* blocks whenever backend APIs lag. Therefore, below are **honest, realistic working-day estimates** (5 working days/week, excluding external client approval delays):

### 9.1 Track A — Core Launch (Revergent Scope Parity+ : Upgraded Portal + Full Sales/Booking/Installment CRM + Channel Partner Records + Core Alerts + Flutter Android/iOS App)
- **Total Estimate:** **60–70 Working Days (12–14 Calendar Weeks)** — *vs. Revergent's 15–20 weeks for Android-only APK + manual CRM.*
  - **Days 1–10 (Weeks 1–2):** Discovery, resolving open SRS decisions, ERD/API contract freeze, UI/UX wireframes & Figma, Laravel 13 + Flutter project scaffolding.
  - **Days 11–30 (Weeks 3–6):**
    - *Fullstack Dev:* Auth/RBAC, `organization_id` foundation, Property/Project Inventory & Publish Workflow, Lead CRM (capture, assign, stages, notes), Customer & Booking/Installment modules, Channel Partner CRM.
    - *Flutter Dev (Parallel):* App UI screens, navigation, search/filter UX, property detail & EMI screens, mock-API integration.
  - **Days 31–48 (Weeks 7–10):**
    - *Fullstack Dev:* Public SEO Listing Portal (or integrating existing Next.js `propmela.in`), Enquiry sync + reCAPTCHA, Operational Reports/Exports, Email/WhatsApp trigger hooks.
    - *Flutter Dev (Parallel):* Live API integration, Enquiry sync, Push notifications, Android + iOS builds.
  - **Days 49–60 (Weeks 11–12):** Integrated QA (PT Tester), Staging UAT, Bug fixes, Play Store/App Store/APK + Production Deployment & Handover *(+5–10 buffer days if legacy `propmela.in` migration is heavy)*.

### 9.2 Track B — Complete Real Estate SaaS Ecosystem (Track A + Multi-Tenant Super Admin + SaaS Subscriptions + Rent & Lease Engine + Owner & Tenant Portals + Online Payment Gateway + Staff CRM Mobile Mode)
- **Total Estimate:** **100–115 Working Days (20–23 Calendar Weeks)** with `1 Fullstack + 1 App Dev` *(reducible to **75–85 Working Days / 15–17 Weeks** if you add a 2nd Backend/Frontend Web developer in parallel)*.
  - **Days 1–60 (Weeks 1–12):** Track A Core Foundation, Sales CRM, Public Portal & Flutter Buyer App.
  - **Days 61–85 (Weeks 13–17):**
    - *Fullstack Dev:* Rent & Lease Schedule engine, Owner & Tenant Web Portals, Razorpay/UPI Gateway + PDF receipts, Automated WhatsApp/SMS/Email Rent & Follow-up Cron Engine, Multi-Tenant Super Admin + SaaS Subscription/Quota enforcement, Partner Portal.
    - *Flutter Dev (Parallel):* Authenticated Staff CRM Companion Mode (lead push, follow-up logging) + Owner/Tenant Mobile Mode (rent status, UPI pay, PDF receipts).
  - **Days 86–105 (Weeks 18–21):** End-to-end multi-tenant security & regression QA (PT Tester), UAT, Production Cutover, Store Publishing & Full IP Handover *(+10 days contingency for third-party Meta WhatsApp/DLT SMS/Payment Gateway KYC delays)*.

---

## 10. Clarification Questions & Missed Gaps (Before Final Proposal / Build)

Before locking cost and starting development, please clarify these critical points:

1. **Existing `propmela.in` Website Ownership & Codebase:** We saw `https://propmela.in/` is already live on Next.js (`cdn.apnaflat.com`, Apnaflat Realtors & Developers). Do you have full source code and database access to `propmela.in`, and should we **integrate/upgrade** it or **replace** it completely (migrating existing projects/listings)?
2. **Single-Company vs. Commercial Multi-Tenant SaaS:** Should Phase 1 run purely for **PropMela's internal team/branches**, or are you planning to sell subscriptions to **other real estate agencies/builders** from Day 1 (requiring Super Admin + Plan Billing + Subdomains)?
3. **Rent & Tenant Management Priority:** Revergent's SRS/SOW covers *Sales & Bookings (installments)* only, with zero Rent/Lease/Tenant/Owner features. Do you want **Rent, Tenant & Owner Management** in Phase 1 or as Phase 2?
4. **Mobile App Scope & Platforms:** Do you need **Android + iOS** (Flutter) published on Google Play Store & Apple App Store, or Android-only first? Also, should the app serve **Buyers/Tenants only**, or also include **Staff CRM + Owner/Tenant logins**?
5. **Notifications & Payment Gateway:** Do you want automated **WhatsApp Business API / SMS (DLT) / Email / Push** notifications and **Razorpay/UPI online payments** included in Phase 1 (requiring your business KYC & third-party gateway accounts)?
6. **Mandatory SRS Decisions Deferred by Revergent (~45 items):** What are your exact rules for:
   - Role names & record visibility (own leads vs. all leads)?
   - Project -> Tower -> Unit hierarchy vs. standalone properties?
   - Lead pipeline stages, duplicate handling, and booking cancellation/refund rules?
   - Channel partner commission slabs and duplicate-protection window?

---

## 11. Recommended Client Email Reply (Ready to Send)

> **Subject:** PropMela Platform Review — SRS/SOW Gap Audit, Competitive Comparison & Recommended Architecture

Hi [Client Name / Mr. Hemanth],

Thank you for sharing the existing SRS (`RT/RE/SRS/2026/1011`) and SOW (`RT/RE/SOW/2026/1011`) documents for PropMela.

We conducted a detailed Business Analysis and Solution Architecture audit of both documents alongside your live platform (`propmela.in`) and benchmarked the proposed capabilities against leading Indian PropTech platforms (**Magicbricks**, **99acres**, **NoBroker/NoBrokerHood**, **Housing.com**, and **Sell.Do**).

### Key Observations from Our Audit
1. **Live `propmela.in` Continuity:** Since `propmela.in` is already live with active NCR projects and SEO structure, any new CRM and mobile ecosystem should either integrate cleanly with it or migrate your existing listings seamlessly—rather than rebuilding an isolated portal from scratch.
2. **Critical Gaps in the Reference SRS/SOW:** While the reference SOW covers a basic single-company CRM, public portal, and a browse-only Android APK, it **excludes** several capabilities that make a modern real estate platform truly competitive and scalable:
   - **No iOS App or Store Publishing** (Android APK only, no staff/owner/tenant mobile workflows).
   - **No Automated Notifications** (SMS, WhatsApp, email, and push reminders are excluded).
   - **No Rent, Lease, Tenant, or Owner Management** (only property sales/installment tracking is included).
   - **No Multi-Tenant SaaS Architecture or Subscription Management** (single-company setup only).
   - **No Online Payment Gateway** and over **45 open `"To Be Confirmed"` items** that risk turning into costly post-kickoff change requests.
3. **Why an Owned Real Estate SaaS Ecosystem Wins Over Marketplaces:** Unlike Magicbricks or 99acres—where listings sit beside competitors and advanced CRM/rental workflows require recurring ad spend or third-party tools—our recommended architecture gives PropMela **100% platform and data ownership**, unifying public discovery, end-to-end lead CRM, bookings/installments, rental/tenant/owner workflows, and cross-platform Android + iOS apps on one central backend.

I have attached our detailed **Real Estate SaaS Platform Analysis & Competitive Feature Comparison** document covering the full feature breakdown, factual competitor comparison matrix, competitive advantages, and phased delivery roadmap.

### Quick Confirmations Needed to Finalise Your Proposal
To prepare an exact **timeline, milestone plan, and commercial quotation** tailored to your goals, could you confirm:
1. **Existing Website (`propmela.in`):** Do you have the existing codebase/database access, and would you like us to **connect and upgrade** the live site or **replace/migrate** it onto the new unified platform?
2. **Scope Preference:** Would you prefer starting with **Phase 1 Core Ecosystem** (Upgraded Portal + Full Sales/Lead/Booking CRM + Notifications + Android & iOS Flutter App) followed by **Phase 2 SaaS & Rental Expansion** (Rent/Lease/Tenant/Owner Portals + Multi-Tenant Super Admin + Subscriptions + Online Payments), or building the **complete SaaS ecosystem** together?
3. **Mobile App Access:** Should the mobile app support **Prospective Buyers/Tenants only** in Phase 1, or also **Internal Sales Staff / Owners / Tenants**?
4. **Third-Party Services:** Do you plan to enable **WhatsApp Business API / SMS alerts** and **Razorpay/UPI online payments** at launch?

Once you confirm these four points, we will immediately put together the exact **timeline, technical roadmap, and transparent fixed-price proposal** aligned to your priorities.

Best regards,  
**[Your Name]**  
[Your Title / Company]

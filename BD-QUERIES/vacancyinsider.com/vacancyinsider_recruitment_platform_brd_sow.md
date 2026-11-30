# Vacancy Insider (`vacancyinsider.com`) — Complete BA, SOW, FRD, ERD, Architecture & Proposal Analysis

- **Client:** Vacancy Insider ([https://vacancyinsider.com/](https://vacancyinsider.com/))
- **Location & Contact:** Jal El Dib, Beirut, Lebanon | `info@vacancyinsider.com` | `+961 03163 182`
- **Target Markets:** Lebanon, Levant, GCC, MENA Region, and Africa
- **Core Services:** Executive Search, Permanent & Temporary Placement, Medical Recruitment, IT Recruitment, HR & Business Consultancy (Salary Scales, Profile Building & Assessment, Career Coaching)
- **Date:** 2026-11-30

---

## 1. Executive Summary: What the Client Wants, Feasibility & Right Approach

### 1.1 Reverse Engineering of Current Website (`https://vacancyinsider.com/`)
Based on live inspection of `https://vacancyinsider.com/` (see [vacancyinsider_home_screenshot.png](vacancyinsider_home_screenshot.png)):
- **Current Platform:** WordPress using the Zakra theme (`#zak-content`) and Jetpack CDN (`i0.wp.com`).
- **Current Structure:** Single-page informational site with anchor navigation (`#about-section`, `#services-section`, `#contact-section`) plus a standalone `Privacy Policy` page (`/privacy-policy/`).
- **Current Capabilities:** Static company overview, mission/vision, team profile, 5 service cards (Executive search, Permanent & temp placement, Medical, HR & Business consultancy, IT), and a basic contact form.
- **Current Gaps:** Zero job board, no candidate registration, no CV upload or structured candidate database, no recruiter ATS/search, and no client portal or paid CV-search monetization.

### 1.2 What the Client Wants (From Email Thread)
1. **Website Redesign & Service Presentation:** Modernize the corporate website, dedicated service pages, clearer enquiry flows, SEO structure, and mobile usability.
2. **Job Posting & Management:** Publish open roles by industry, location, and contract type.
3. **Candidate Registration & CV Submission:** Allow job seekers to register, build a profile, upload CVs (PDF/DOCX), and apply for jobs (or submit CVs generally).
4. **Recruiter Functionality (ATS):** Internal recruiter dashboard to manage jobs, review applicants, and **search across all CVs** when a new job opens.
5. **Paid Client CV Search (Monetization Feature):** Allow corporate clients/employers to search among CVs for a fee (e.g., anonymized preview + paid credit/subscription unlock to view full contact details and download the CV).
6. **Phasing:** Start with the **Website + Web Portals** (Phase 1), with a **Mobile App** as a future collaboration (Phase 2).

### 1.3 Is This Doable?
**Yes — 100% doable.** This is a classic **Recruitment Portal + Applicant Tracking System (ATS) + Paid CV-Database Marketplace**.

### 1.4 The Right Approach (And What to Avoid)
- **Avoid trying to bolt this onto the existing WordPress brochure site.** WordPress job-board plugins struggle with multi-role security (protecting private CV files from direct URL access), fast full-text CV indexing, anonymized-to-paid CV unlocking, and clean API readiness for a future mobile app.
- **Right Approach:** Build a **modular, API-ready Web Platform** in Phase 1:
  1. **Public Corporate Website & Job Board** (SEO-friendly, fast, responsive, preserves/upgrades all existing Vacancy Insider corporate & service pages).
  2. **Candidate Self-Service Portal** (registration, profile, CV upload, application tracking).
  3. **Client / Employer Portal (Paid CV Search)** (company registration, subscription/credit purchase, anonymized CV search, paid CV unlock).
  4. **Internal Recruiter & Super Admin Panel** (job management, applicant pipeline, full-text CV search, client approval, revenue & credit management).
  5. **Phase 2 Ready API Layer:** Expose clean REST JSON endpoints from day one so a future **Flutter** mobile app plugs straight into the same backend without rewriting business logic.

---

## 2. Graphify System & Domain Architecture Map

```mermaid
flowchart LR
    subgraph USERS["User Types"]
        U1["1. Guest / Job Seeker"]
        U2["2. Registered Candidate"]
        U3["3. Client / Employer"]
        U4["4. Recruiter (Internal)"]
        U5["5. Super Admin"]
    end

    subgraph WEB["Phase 1: Web Platform (Laravel 13 + Livewire / PostgreSQL)"]
        PUB["Public Corporate Site & Job Board"]
        CAND["Candidate Portal"]
        CLI["Client Paid CV-Search Portal"]
        ADMIN["Recruiter & Admin ATS Panel"]
        SEARCH["CV Text Extractor & Search Index"]
        PAY["Payment & Credit Engine"]
        VAULT["Private S3 CV Storage (Signed URLs)"]
    end

    subgraph FUTURE["Phase 2: Future Expansion"]
        API["REST JSON API (Sanctum)"]
        APP["Flutter Mobile App (iOS & Android)"]
    end

    U1 --> PUB
    U2 --> PUB
    U2 --> CAND
    U3 --> PUB
    U3 --> CLI
    U4 --> ADMIN
    U5 --> ADMIN

    CAND --> VAULT
    CAND --> SEARCH
    CLI --> SEARCH
    CLI --> PAY
    CLI --> VAULT
    ADMIN --> SEARCH
    ADMIN --> VAULT
    ADMIN --> PAY

    WEB --> API
    API --> APP
```

---

## 3. Scope of Work (SOW), BRD & FRD Breakdown

### 3.1 Phase 1 Scope (Website + Portals + ATS + Paid CV Search)
- **Corporate Website Redesign:** Home, About Us, Dedicated Service Pages (Executive Search, Permanent & Temp Placement, Medical, IT, HR & Business Consultancy), Contact/Enquiry Form, Privacy Policy, SEO metadata, XML sitemap.
- **Job Board:** Filterable job listings (Industry, Country/City across Lebanon/MENA/GCC/Africa, Job Type, Experience Level, Salary Range) + Job Detail pages + Apply flow.
- **Candidate Module:** Email/password registration + email verification, profile form (skills, experience, education, languages, expected salary, availability), CV upload (PDF/DOCX up to 5 MB), text extraction from uploaded CVs for search indexing, application history.
- **Recruiter ATS Module:** Create/edit/close jobs, view applicants per job, move candidates across pipeline stages (New, Screened, Shortlisted, Interview, Offered, Rejected), add internal recruiter notes, **full-text + filter CV search** across the entire candidate database, download CVs.
- **Paid Client CV Search Module:** Client company registration + Admin approval, browse pricing plans (credit packs or monthly/annual subscriptions), online payment integration, **anonymized CV search** (shows skills, years of experience, industry, city, summary — hides name, phone, email, and current employer), **1-click paid unlock** (deducts 1 credit or uses active subscription to reveal full contact details and allow CV download), unlock history & invoices.
- **Super Admin Module:** Manage recruiters and permissions, approve/suspend client accounts, configure CV-search pricing plans/credits, view payment transactions, audit logs, and CMS content for corporate pages.

### 3.2 Out of Scope for Phase 1 (Deferred to Phase 2)
- Native/Flutter Mobile Apps (iOS & Android).
- AI-powered semantic CV matching / automated interview scheduling bots (Phase 1 uses reliable keyword + structured filter search).
- Multi-currency payroll/ERP integrations.

---

## 4. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS ||--o| CANDIDATE_PROFILES : has
    USERS ||--o| CLIENT_COMPANIES : owns
    USERS ||--o{ JOBS : posts
    CANDIDATE_PROFILES ||--o{ CVS : uploads
    CANDIDATE_PROFILES ||--o{ JOB_APPLICATIONS : submits
    JOBS ||--o{ JOB_APPLICATIONS : receives
    CLIENT_COMPANIES ||--o{ CLIENT_SUBSCRIPTIONS : purchases
    SUBSCRIPTION_PLANS ||--o{ CLIENT_SUBSCRIPTIONS : defines
    CLIENT_COMPANIES ||--o{ CLIENT_CV_UNLOCKS : unlocks
    CANDIDATE_PROFILES ||--o{ CLIENT_CV_UNLOCKS : unlocked_in
    CLIENT_COMPANIES ||--o{ CV_SEARCH_LOGS : performs
    USERS ||--o{ ENQUIRIES : submits

    USERS {
        bigint id PK
        string name
        string email UK
        string password_hash
        enum role "candidate|client|recruiter|super_admin"
        enum status "active|pending|suspended"
        timestamp email_verified_at
    }
    CANDIDATE_PROFILES {
        bigint id PK
        bigint user_id FK
        string phone
        string country
        string city
        string industry
        int years_experience
        text skills_csv
        text summary
        boolean is_searchable
    }
    CVS {
        bigint id PK
        bigint candidate_id FK
        string file_path
        string original_name
        longtext extracted_text
        boolean is_primary
        timestamp uploaded_at
    }
    JOBS {
        bigint id PK
        bigint created_by FK
        string title
        string slug UK
        string industry
        string location
        enum employment_type "permanent|temporary|executive|contract"
        text description
        enum status "draft|published|closed"
    }
    JOB_APPLICATIONS {
        bigint id PK
        bigint job_id FK
        bigint candidate_id FK
        bigint cv_id FK
        enum stage "new|screened|shortlisted|interview|offered|rejected"
        text recruiter_notes
        timestamp applied_at
    }
    CLIENT_COMPANIES {
        bigint id PK
        bigint user_id FK
        string company_name
        string industry
        string country
        enum approval_status "pending|approved|rejected"
        int credit_balance
    }
    SUBSCRIPTION_PLANS {
        bigint id PK
        string name
        enum type "credit_pack|subscription"
        decimal price_usd
        int cv_credits
        int duration_days
        boolean is_active
    }
    CLIENT_CV_UNLOCKS {
        bigint id PK
        bigint client_company_id FK
        bigint candidate_id FK
        bigint subscription_id FK
        timestamp unlocked_at
    }
```

---

## 5. Low-Fidelity Wireframes (Developer Reference)

### 5.1 Public Homepage & Job Board
```text
+-------------------------------------------------------------------+
| [Vacancy Insider Logo]   About | Services | Jobs | For Clients    |
|                          [Candidate Login]  [Client CV Search]    |
+-------------------------------------------------------------------+
| HERO: "THE INSIDE TRACK TO GET YOU HIRED"                         |
| [Keyword / Job Title] [Country/Region v] [Industry v] [Search]    |
| [Browse Open Jobs]   [Submit Your CV]   [Hire Talent (Clients)]   |
+-------------------------------------------------------------------+
| SERVICES (5 Dedicated Pages):                                     |
| [Executive Search] [Perm & Temp] [Medical] [IT] [HR Consultancy]  |
+-------------------------------------------------------------------+
| LATEST OPENINGS (Preview Cards -> Click to View & Apply)          |
| - Senior Network Engineer | Beirut, Lebanon | Full-Time | [Apply] |
| - Medical Sales Lead      | Riyadh, KSA     | Permanent | [Apply] |
+-------------------------------------------------------------------+
```

### 5.2 Client Paid CV Search (Anonymized -> Paid Unlock)
```text
+-------------------------------------------------------------------+
| Client Portal | Credits Remaining: 14 | [Buy Credits] [Unlocks]   |
+-------------------------------------------------------------------+
| Search CVs: [Keyword: "Telecom Engineer"] [Country v] [Exp: 5+ y] |
+-------------------------------------------------------------------+
| RESULT #1 (LOCKED - ANONYMIZED)                                   |
| Candidate #VI-4092 | Telecom Engineer | 7 yrs exp | Beirut        |
| Skills: Cisco, 5G Core, Fiber, Project Mgmt                       |
| Summary: "Led regional rollout across Levant..."                  |
| Name/Phone/Email: [HIDDEN]        [Unlock Full CV - Uses 1 Credit]|
+-------------------------------------------------------------------+
| RESULT #2 (ALREADY UNLOCKED)                                      |
| Candidate #VI-3811 - Rami Khoury | +961 70 XXX XXX | rami@...     |
| [View Full Profile]   [Download Original CV (PDF)]                |
+-------------------------------------------------------------------+
```

### 5.3 Recruiter ATS & Internal CV Search
```text
+-------------------------------------------------------------------+
| Recruiter Panel | Dashboard | Jobs | All CVs Search | Pipeline    |
+-------------------------------------------------------------------+
| Job: Senior IT Manager (18 Applicants)                            |
| [New: 6] -> [Screened: 5] -> [Shortlisted: 4] -> [Interview: 3]   |
+-------------------------------------------------------------------+
| Quick CV Database Match for this Job:                             |
| Search all stored CVs: [Keyword + Skills] -> [Shortlist to Job]   |
+-------------------------------------------------------------------+
```

---

## 6. Detailed User Flows, Arrow Stories, Assumptions & Success Criteria

### 6.1 User Type 1: Guest / Public Visitor & Job Seeker

#### First-Person Flow (Case Scenarios)
- **Scenario A — Exploring Corporate Services:**
  1. I land on `vacancyinsider.com` from Google or LinkedIn.
  2. I read the company overview and click into dedicated service pages (e.g., Executive Search or HR Consultancy).
  3. If I am a corporate lead wanting recruitment help, I fill out the Service Enquiry form (Name, Company, Email, Phone, Service Needed, Message) and submit it. I see an immediate confirmation message and receive an acknowledgement email.
- **Scenario B — Browsing Jobs Before Registering:**
  1. I click "Jobs" in the top navigation.
  2. I filter open roles by keyword, industry (IT, Medical, Engineering, Hospitality, etc.), country/region (Lebanon, UAE, KSA, Africa), and job type.
  3. I open a job detail page to read the full description, requirements, and location.
  4. When I click "Apply Now", the system prompts me to log in or create a Candidate Account (so my CV and application can be tracked).

#### Arrow-Based Flowchart / User Story
`Guest visits homepage -> Browses corporate service pages or opens Job Board -> Filters jobs by keyword, industry, and location -> Opens job detail -> Clicks Apply Now -> Prompted to Register or Login -> Transitions to Registered Candidate flow`
*(Alternate enquiry path)*: `Guest visits Service page -> Opens Enquiry form -> Enters contact details and message -> Submits form -> System saves enquiry and emails Vacancy Insider admin`

#### Assumptions & Success Criteria
- **Assumptions:** Public job listings are visible without login to maximize SEO indexing and candidate conversion. Enquiry forms use spam protection (reCAPTCHA or Turnstile).
- **Success Criteria:** Visitor can filter jobs in under 2 seconds, view dedicated service pages, and submit an enquiry without errors.

---

### 6.2 User Type 2: Registered Candidate

#### First-Person Flow (Case Scenarios)
- **Scenario A — Registration & Profile Setup:**
  1. I click "Register as Candidate", enter my Full Name, Email, Phone, and Password, and accept the Privacy Policy.
  2. I receive a verification email, click the link, and my account becomes active.
  3. I complete my Candidate Profile: Country, City, Industry, Years of Experience, Key Skills, Languages (e.g., Arabic, English, French), and Career Summary.
  4. I toggle whether my profile is searchable by Recruiters and Paid Clients ("Visible in CV Search: Yes/No").
- **Scenario B — CV Submission (General or Job-Specific):**
  1. I upload my CV in PDF or DOCX format (max 5 MB).
  2. The system stores my file securely and automatically extracts text from my CV so recruiters and clients can find me by keywords inside my CV.
  3. I can upload a new CV version anytime and mark one as my Primary CV.
- **Scenario C — Applying for a Job & Tracking Status:**
  1. While logged in, I open a job listing and click "Apply Now".
  2. I confirm my Primary CV (or upload a tailored CV for this role) and optionally add a short cover note.
  3. I submit my application and see it appear under "My Applications" with live status updates (Applied, Screened, Shortlisted, Interview, etc.).

#### Arrow-Based Flowchart / User Story
`Candidate clicks Register -> Submits name, email, phone, password -> Verifies email -> Logs into Candidate Portal -> Fills profile fields and sets search visibility -> Uploads PDF or DOCX CV -> System extracts text and indexes CV -> Candidate browses Jobs -> Clicks Apply Now -> Selects CV and submits -> Views application status in My Applications`

#### Assumptions & Success Criteria
- **Assumptions:** Standard email + password registration with email verification (optional LinkedIn/Google OAuth can be added if client provides OAuth keys). Only PDF and DOCX files are accepted for reliable text extraction.
- **Success Criteria:** 100% of uploaded CVs are stored in private storage (not publicly guessable URLs), text is extracted and searchable within seconds, and duplicate applications to the same job are prevented.

---

### 6.3 User Type 3: Client / Employer (Free Enquiry & Paid CV Search)

#### First-Person Flow (Case Scenarios)
- **Scenario A — Client Registration & Approval:**
  1. I am an HR Manager at a company in Beirut or Riyadh looking to source candidates.
  2. I click "For Employers / Search CVs" and register my Company Account (Company Name, Contact Person, Work Email, Phone, Industry, Country).
  3. My account starts in "Pending Approval" status so Vacancy Insider can verify I am a legitimate employer (preventing competitors or scrapers from accessing the CV pool).
  4. Once approved by Vacancy Insider Admin, I receive an activation email and log into the Client Portal.
- **Scenario B — Purchasing CV Search Access (Credits or Subscription):**
  1. I view available packages (e.g., Starter Pack: 10 CV Unlocks, Growth Pack: 50 CV Unlocks, or Monthly Unlimited Search with cap).
  2. I select a package and pay online via credit/debit card (or request an invoice/bank transfer for Admin manual activation).
  3. My Credit Balance or active Subscription updates immediately upon payment confirmation.
- **Scenario C — Searching Anonymized CVs & Unlocking Full Profiles:**
  1. I enter keywords (e.g., "Civil Engineer", "SAP", "Bilingual Arabic") and filter by Country, Industry, and Years of Experience.
  2. I see matching candidate cards in **anonymized mode** (Candidate ID, Title, Skills, Experience, City, Summary — NO name, email, phone, or CV file download yet).
  3. When I find a strong match, I click "Unlock Full CV (1 Credit)".
  4. The system confirms the credit deduction, permanently unlocks that candidate for my company, reveals their full Name, Phone, Email, and enables the "Download Original CV" button.
  5. I can revisit all previously unlocked candidates anytime in my "Unlocked CVs" tab without paying a second time.

#### Arrow-Based Flowchart / User Story
`Client clicks Register as Employer -> Submits company and contact details -> Account waits in Pending status -> Admin approves Client -> Client logs into Client Portal -> Selects Credit Pack or Subscription -> Completes online payment -> System adds CV credits -> Client searches CV database -> Views anonymized candidate summaries -> Clicks Unlock Full CV -> System deducts 1 credit and logs unlock -> Client views contact details and downloads original CV`

#### Assumptions & Success Criteria
- **Assumptions:** Admin approval is required before a client can search CVs (protects candidate privacy and Vacancy Insider's business model). Re-viewing an already unlocked CV does not deduct another credit.
- **Success Criteria:** Anonymized results never leak PII (name/email/phone/company) in HTML or API responses before unlock; paid unlocks are atomic (no double-charging); invoices/receipts are recorded.

---

### 6.4 User Type 4: Recruiter (Internal Vacancy Insider Staff)

#### First-Person Flow (Case Scenarios)
- **Scenario A — Posting & Managing Jobs:**
  1. I log into the Recruiter ATS Panel.
  2. I create a new job posting (Title, Industry, Country/City, Employment Type, Salary Range optional, Description, Requirements) and publish it to the live website.
  3. I can edit, pause, or close a job when the role is filled.
- **Scenario B — Reviewing Job Applicants:**
  1. I open an active job and see all candidates who applied.
  2. I open each candidate's profile, preview/download their CV, and move them through pipeline stages (New -> Screened -> Shortlisted -> Interview -> Offered -> Rejected).
  3. I add internal private notes (visible only to Vacancy Insider recruiters, never to candidates or external clients).
- **Scenario C — Searching Across All CVs When a New Job Opens:**
  1. A corporate client gives us a new mandate (even before/without posting it publicly).
  2. I open the "All CVs Search" tool, enter keywords, skills, industry, country, and experience range.
  3. The system searches both structured profile fields AND extracted text inside every stored CV PDF/DOCX.
  4. I view full candidate details (recruiters have full access without paying credits), download CVs, and link/shortlist matching candidates directly to the open job.

#### Arrow-Based Flowchart / User Story
`Recruiter logs into ATS Panel -> Creates and publishes Job -> Opens Job Applicants list -> Reviews candidate profiles and CVs -> Moves candidates across pipeline stages and saves internal notes -> Opens Global CV Search -> Filters by keywords, CV text, skills, location, and experience -> Views full CVs -> Shortlists matching candidates to active jobs`

#### Assumptions & Success Criteria
- **Assumptions:** Recruiters are created by the Super Admin (no public recruiter sign-up). Recruiters can see all searchable CVs and all job applications.
- **Success Criteria:** Full-text CV search returns accurate ranked results across thousands of CVs in under 1 second; recruiters can shortlist passive candidates from the CV database into any job pipeline.

---

### 6.5 User Type 5: Super Admin (Vacancy Insider Management)

#### First-Person Flow (Case Scenarios)
- **Scenario A — Managing Team & Client Approvals:**
  1. I log into the Admin Panel with full system privileges.
  2. I create/deactivate Recruiter accounts and assign permissions.
  3. I review pending Client Company registrations, verify their business details, and click Approve or Reject.
- **Scenario B — Managing Monetization, Pricing & Content:**
  1. I create or update CV-Search Pricing Plans (e.g., 10 Credits for \$X, 50 Credits for \$Y, Monthly Plan).
  2. If a corporate client pays offline via bank transfer, I can manually credit their account and record a reference note.
  3. I monitor revenue reports, total CV unlocks, active jobs, and enquiry submissions.
  4. I edit corporate website text (About Us, Services, Contact details) via simple CMS fields without needing a developer.

#### Arrow-Based Flowchart / User Story
`Super Admin logs into Admin Panel -> Manages Recruiter accounts and roles -> Reviews pending Client registrations and approves or rejects -> Configures CV-Search pricing plans and credit packs -> Manually credits offline payments if needed -> Reviews revenue, CV unlock logs, and enquiries -> Updates corporate website CMS pages`

#### Assumptions & Success Criteria
- **Assumptions:** Only Super Admin can edit pricing plans, approve clients, or issue manual credits. All admin credit adjustments are recorded in an audit log.
- **Success Criteria:** Complete audit trail of all financial transactions, client approvals, and credit adjustments; zero developer intervention needed for routine content or pricing updates.

---

## 7. Final Dependencies

| Dependency | Provided By |
|---|---|
| Domain DNS access (`vacancyinsider.com`) & SSL configuration | Client (Vacancy Insider) |
| Production Cloud Hosting / VPS (e.g., DigitalOcean / AWS / Hetzner) & Private Object Storage (S3 / Spaces) | Client (with Development Team setup) |
| Brand assets (high-res logo, brand colors, typography guidelines, team/service imagery) | Client |
| Approved copy for redesigned About Us, 5 Service Pages, and updated Privacy Policy / Terms & Conditions | Client |
| CV-Search Pricing Model & Package Rules (Credit packs vs subscriptions, pricing in USD/LBP/AED, unlock limits) | Client |
| Online Payment Gateway Merchant Account & API Keys (e.g., Stripe, Checkout.com, Tap Payments, or PayFort for MENA/Lebanon) | Client (with Third-Party Payment Provider) |
| Transactional Email Service & Domain Verification (SPF/DKIM via AWS SES, Postmark, or Resend) | Third-Party Service (configured by Development Team) |
| Full-Text Search & CV Parsing Libraries (e.g., `smalot/pdfparser`, `phpoffice/phpword`, PostgreSQL FTS / Meilisearch) | Development Team (Open-Source / Self-Hosted) |
| Spam / Bot Protection Keys (Cloudflare Turnstile or Google reCAPTCHA v3) | Third-Party Service (Client/Dev Team account) |
| Existing Candidate CVs or Job Data (if any historical CVs exist to be bulk-imported) | Client |
| Phase 2 Only: Apple Developer Account (\$99/yr) & Google Play Console Account (\$25 one-time) | Client |

---

## 8. Platform & Technology Recommendation (With Contradictions & Assumptions)

### 8.1 Recommended Platforms per User Type
| User Type | Phase 1 Platform | Phase 2 Platform (Future) |
|---|---|---|
| **Guest / Job Seeker** | Responsive Public Website & Job Board | Mobile App (Browse & Apply) |
| **Registered Candidate** | Responsive Web Portal (Mobile-first) | Flutter Mobile App (iOS & Android) |
| **Client / Employer (Paid CV Search)** | Desktop/Tablet Web Portal | Optional Web-first (HR teams search CVs on desktop) |
| **Recruiter (Internal)** | Web ATS Dashboard | Web-first (ATS workflows are desktop-heavy) |
| **Super Admin** | Web Admin Panel | Web-first |

### 8.2 Recommended Technology Stack
- **Phase 1 Web Platform (Recommended): `Laravel 13 + Livewire` (with Filament for the Recruiter/Admin ATS Panel) + `PostgreSQL` + `Redis` + `S3-compatible private storage`**
  - **Why this fits best:**
    1. **Speed & Cost Efficiency:** Laravel 13 + Livewire + Filament gives you authentication, role-based access, queues (for CV text extraction), private signed URLs for CV downloads, and a rich Recruiter ATS / Super Admin dashboard in roughly **35–40% fewer days** than building a separate React/Next.js SPA + Node.js API from scratch.
    2. **SEO & Performance:** Server-rendered Blade/Livewire pages give instant SEO indexing for all corporate service pages and public job listings.
    3. **Future Mobile App Ready:** Laravel 13 includes `Sanctum` API authentication out of the box—the exact same business logic services can expose REST JSON endpoints for Phase 2.
- **Alternative Stack (`Next.js + Node.js`):** Use only if the client specifically mandates a JavaScript/TypeScript-only codebase or plans to hire an in-house JS team. It requires maintaining two separate codebases (frontend + backend) and adds ~25–35% more development days for the same Phase 1 features.
- **Phase 2 Mobile App (Recommended): `Flutter` (iOS + Android)**
  - Single codebase for both iOS and Android, fast UI development, and connects directly to the Laravel 13 REST API built in Phase 1.

### 8.3 Contradictions & Reality Checks
1. **Contradiction 1 — "Just upgrade WordPress":** Do **not** build Paid CV Search + Recruiter ATS on WordPress. WordPress media uploads are public by default (a severe privacy risk for candidate CVs), and complex credit-gating/anonymization logic becomes fragile and expensive to maintain.
2. **Contradiction 2 — "1 App Developer" in Phase 1:** The client explicitly stated *"We will start with website but also open for future collaboration for application."* Therefore, allocating a **Flutter App Developer in Phase 1 is unnecessary** and would waste budget. Keep Phase 1 focused on the Web Team, and bring in the Flutter App Developer in Phase 2 once the web platform and APIs are live.
3. **Contradiction 3 — "1 Frontend and Backend":** If this means **1 Full-Stack developer** (1 person doing both FE & BE), the timeline will be ~40% longer than **1 Frontend + 1 Backend working in parallel**. Both estimates are provided below so there is zero ambiguity.

### 8.4 Key Assumptions Made
- Primary language in Phase 1 is **English** (current `vacancyinsider.com` is English-only; Arabic/French RTL can be added if requested).
- Paid CV search uses **anonymized preview + credit/subscription unlock**, which is the industry standard for recruitment agencies.
- Payment gateway is **Stripe** or a MENA-supported gateway (**Tap / Checkout.com**) depending on where Vacancy Insider's merchant bank account is registered (Lebanon vs UAE/GCC).
- Automated CV parsing in Phase 1 means **full-text extraction** (reading text from PDF/DOCX for keyword search) + candidate-entered structured fields (skills, years, country), rather than expensive third-party AI CV-to-JSON parsing APIs (though an LLM parser can be plugged in later if desired).

---

## 9. Approximate Timeline in Days (Mid-Level Team Working in Parallel)

**Assumed Team:**
- **1 Mid-Level Frontend Developer** (UI, Responsive Redesign, Livewire/Blade or Next.js views)
- **1 Mid-Level Backend Developer** (Database, Auth/Roles, CV Text Extraction & Search, Payment & Credit Engine, ATS Logic)
- **1 Part-Time QA Tester** (Test cases, cross-browser/mobile QA, payment & permission edge cases)
- **1 Part-Time PM** (Sprint tracking, client demos, dependency coordination)
- *(Note: 0 App Developers in Phase 1 since Mobile App is Phase 2)*

| Milestone / Workstream | Parallel Duration (Working Days) | Key Deliverables |
|---|---|---|
| **1. Discovery, Wireframes & Architecture** | **4 Days** | Finalize SOW, DB schema (ERD), UI wireframes, and hosting/gateway setup |
| **2. Core Foundation & Corporate Website Redesign** | **7 Days** | Auth/RBAC (5 roles), redesigned Home, About, 5 Service pages, Contact/Enquiry, SEO |
| **3. Job Board & Candidate Portal** | **8 Days** | Public job filters, job detail pages, candidate registration, profile, private CV upload & text extraction |
| **4. Recruiter ATS & Global CV Search** | **7 Days** | Job CRUD, applicant pipeline stages, internal notes, full-text + filter CV search across all CVs |
| **5. Client Portal & Paid CV Search** | **8 Days** | Client registration/approval, anonymized CV search, payment gateway, credit/subscription unlock, invoices |
| **6. Super Admin Panel & CMS** | **4 Days** | Recruiter management, plan configuration, manual credit adjustments, audit logs, CMS pages |
| **7. End-to-End QA, Security & Launch** | **5 Days** | Privacy/permission testing (no leaked CVs), payment sandbox-to-live, UAT fixes, DNS cutover |
| **TOTAL (1 FE + 1 BE Parallel)** | **~43 Working Days (~8.5 Weeks)** | Production-ready Phase 1 Web Platform |

- **Buffer Recommendation:** Add **5 working days** (~1 week) for client content/payment-gateway review delays → **43–48 Working Days (~9 to 9.5 Weeks)**.
- **If "1 Frontend and Backend" means 1 Single Full-Stack Developer (No Parallelism):** Expect **~62–68 Working Days (~12.5 to 13.5 Weeks)**.
- **Phase 2 (Future Flutter Mobile App for Candidates):** **~22–28 Working Days (~4.5 to 5.5 Weeks)** with 1 Mid-Level Flutter Developer once Phase 1 APIs are ready.

---

## 10. Clarifications Needed & Gaps to Confirm Before Locking Proposal

### Questions for Client / Internal BD Clarification
1. **Payment Gateway & Merchant Country:** Is Vacancy Insider's business bank account in **Lebanon**, **UAE/GCC**, or **Europe/US**? (This determines whether we use Stripe, Tap Payments, Checkout.com, or offline/bank transfer + manual activation—critical for Lebanon-based businesses due to banking restrictions).
2. **Paid CV Search Business Model:** Do clients buy **Pay-Per-Unlock Credit Packs** (e.g., 10 CVs for \$X), **Monthly/Annual Subscriptions** (e.g., X unlocks/month), or **both**?
3. **Candidate Consent & Anonymization:** Before a client pays to unlock a CV, should we hide **Name, Email, Phone, LinkedIn, and Current Employer**? Also, should candidates be able to opt out of appearing in Client CV Search while still applying for jobs?
4. **Languages:** Should Phase 1 stay **English-only** (like the current site), or do you need **Arabic (RTL)** and/or **French**?
5. **Existing Data:** Do you already have an existing database or folder of CVs (e.g., in email/Google Drive) that needs to be imported at launch?
6. **CV Parsing Depth:** Is **keyword search inside uploaded PDF/DOCX files + candidate-filled profile fields** sufficient for Phase 1, or do you want **AI-powered auto-fill** when a candidate uploads a CV?
7. **Client Job Posting:** In Phase 1, do **only Vacancy Insider Recruiters** post jobs, or should **paid Clients** also be allowed to post their own jobs?

---

## 11. Recommended Client Email Reply (Ready to Send)

> **Subject:** Re: Vacancy Insider — Website Redesign, Recruitment Portal & Paid CV Search
>
> Hi [Client Name],
>
> Thank you for clarifying your requirements. Everything you described—redesigning the corporate website, adding job postings, candidate registration, CV submission, internal recruiter CV search, and a paid client CV-search portal—is completely doable, and starting with the web platform while keeping the architecture ready for a future mobile app is the smartest approach.
>
> To build this securely and reliably (especially protecting candidate CV privacy and supporting fast CV search and paid client unlocks), we recommend moving away from a basic informational WordPress setup to a dedicated, scalable recruitment web platform with four connected areas:
> 1. **Redesigned Public Website & Job Board:** Dedicated service pages, clear enquiry flows, SEO structure, and searchable job listings.
> 2. **Candidate Portal:** Registration, profile management, secure CV upload (PDF/DOCX), and application status tracking.
> 3. **Internal Recruiter & Admin Panel:** Job management, applicant pipeline tracking, and full-text CV search across your entire candidate database.
> 4. **Client Paid CV-Search Portal:** Verified employer accounts, anonymized CV search previews, and credit/subscription-based unlocking to view full contact details and download CVs.
>
> Before we prepare a detailed timeline and cost breakdown, could you please confirm a few quick details?
> 1. **Online Payments:** Which country is your business bank/merchant account registered in (e.g., Lebanon, UAE, or another region), and would you prefer online card payments, bank-transfer credit top-ups, or both?
> 2. **Client CV-Search Pricing Model:** Would you like to charge clients via **credit packs** (e.g., pay per CV unlock), **monthly/annual subscriptions**, or both?
> 3. **Job Posting Permissions:** Should **only your internal Vacancy Insider team** post jobs, or should approved clients also be able to post jobs?
> 4. **Languages:** Should the platform launch in **English only** (matching your current site), or do you also require **Arabic / French**?
> 5. **Existing CVs:** Do you have an existing pool of CVs you would like imported at launch?
>
> Once you confirm these points, we will share a clear **phase-by-phase timeline, technical plan, and cost proposal** tailored to your requirements.
>
> Best regards,  
> [Your Name]


---

## 12. Locked Phase 1 Scope (Post-Client Confirmation — 2026-11-30)

The client confirmed all 5 open items:
1. **Country & Payment Method:** **Lebanon — Bank Transfer**
2. **Client CV-Search Pricing Model:** **Both** (Pay-per-unlock Credit Packs + Monthly/Annual Subscriptions)
3. **Job Posting Permissions:** **Only internal Vacancy Insider team** (Recruiters / Super Admin)
4. **Languages:** **English only**
5. **Existing CVs:** **Yes** (existing CV pool to be imported at launch)

### 12.1 Architecture & Workflow Deltas (What Changes from Section 3–9)
1. **Bank-Transfer Payment & Activation Workflow (Replaces Live Card Gateway in Phase 1):**
   - No Stripe/Tap/Checkout.com webhook integration is required for Phase 1.
   - **Client Flow:** `Client selects Credit Pack or Subscription -> Views Vacancy Insider Lebanon bank/wire details & unique Order Reference -> Transfers funds via bank -> Uploads transfer receipt (PDF/JPG/PNG) & enters reference number -> Order enters "Pending Verification" -> Super Admin verifies bank receipt and clicks "Approve & Activate" -> System credits Client account or activates Subscription + sends confirmation email`.
   - **Dependency Update:** Online Payment Gateway Merchant Account is **removed from Phase 1 critical path** (saving gateway onboarding delays). Client only needs to provide their **Lebanon Bank Transfer Instructions** (Bank Name, IBAN/Account Number, Beneficiary Name, Currency).
2. **Dual Monetization Logic (Credit Packs + Subscriptions):**
   - Client accounts support **both** an active **Subscription** (with a monthly/annual unlock cap and expiry date) and a **Credit Balance** (non-expiring or pack-validity unlocks).
   - **Unlock Deduction Rule:** When a client clicks `Unlock Full CV`, the system checks for an active Subscription with remaining quota first; if none/exhausted, it deducts `1` from the Client's Credit Balance.
3. **Internal-Only Job Posting:**
   - Public visitors and registered Clients **cannot** post jobs. Only Recruiters and Super Admins can create, edit, and publish jobs.
4. **English-Only UI:**
   - No Arabic RTL or French multi-language switching needed in Phase 1 (keeps UI/QA lean).
5. **Legacy CV Bulk Import & Indexing Pipeline:**
   - **New Deliverable:** An Admin/CLI Bulk CV Importer that ingests the client's existing CV archive (PDF/DOCX files), extracts full text, creates searchable `CandidateProfile` + `CV` records (tagged as `Legacy Import` with source filename/folder), and indexes them into PostgreSQL FTS / Meilisearch so they are immediately searchable by Recruiters and Paid Clients at launch.
   - **Clarification to confirm during kickoff:** Format of existing CVs (ZIP/Google Drive of PDF/DOCX files vs Excel/CSV spreadsheet + files) and whether legacy candidates should have anonymization enabled by default.

---

## 13. Updated Parallel Timeline in Days (Locked Phase 1 Scope)

**Assumed Team:** 1 Mid-Level Frontend + 1 Mid-Level Backend + 1 Part-Time QA Tester + 1 Part-Time PM (0 App Developers in Phase 1).

| Milestone / Workstream | Original Est. | Locked Est. | Delta Reason |
|---|---:|---:|---|
| 1. Discovery, Wireframes & Architecture | 4 Days | **4 Days** | — |
| 2. Foundation & Corporate Website Redesign (English-only) | 7 Days | **7 Days** | Confirmed English-only |
| 3. Job Board & Candidate Portal | 8 Days | **8 Days** | — |
| 4. Recruiter ATS, Global CV Search & **Legacy CV Bulk Import** | 7 Days | **9.5 Days** | **+2.5 days** for bulk CV ingestion, deduplication & text indexing |
| 5. Client Portal, Dual Credit/Sub Engine & **Bank-Transfer Approval** | 8 Days | **7 Days** | **-1 day** (replaces live card gateway with bank-transfer receipt + admin approval) |
| 6. Super Admin Panel, CMS & Bank Verification Queue | 4 Days | **4.5 Days** | **+0.5 days** for bank-transfer receipt verification queue |
| 7. End-to-End QA, Security, Legacy Data Validation & Launch | 5 Days | **5 Days** | Includes testing imported CVs & anonymization |
| **TOTAL (1 FE + 1 BE Parallel)** | **43 Days** | **55–60 Working Days (~11–12 Weeks)** | **Updated commercial delivery window including 5–10 day UAT, legacy CV validation & buffer** |

- **Commercial Quote (Locked):** **USD 7,200** (5 milestones × **USD 1,440** each).

- **If 1 Single Full-Stack Developer (No Parallelism):** **~65–72 Working Days (~13–14.5 Weeks)**.
- **Phase 2 (Future Flutter Mobile App for Candidates):** **~22–28 Working Days (~4.5–5.5 Weeks)** once Phase 1 is live.

---

## 14. Recommended Client Email Reply (Post-Confirmation — Ready to Send)

> **Subject:** Re: Vacancy Insider — Locked Phase 1 Scope & Next Steps
>
> Hi [Client Name],
>
> Thank you for the quick confirmation! Everything is now crystal clear:
> - **Payments:** Lebanon bank-transfer workflow (clients select a package, upload their transfer receipt/reference, and your team verifies and activates access in the Admin panel—no third-party card gateway blockers).
> - **CV-Search Pricing:** Both **pay-per-unlock credit packs** and **subscriptions** supported.
> - **Job Posting:** Restricted to your **internal Vacancy Insider team** only.
> - **Language:** **English only** for Phase 1.
> - **Existing CVs:** We will include a **bulk CV import & text-indexing pipeline** so your existing CV database is searchable from day one.
>
> With this scope locked, we estimate Phase 1 (redesigned corporate website, job board, candidate portal, internal recruiter ATS + global CV search, paid client CV-search portal with bank-transfer approval, and existing CV import) at approximately **11 to 12 weeks** (55–60 working days).
>
> We are now preparing the **detailed milestone-by-milestone timeline and cost proposal** based on this exact scope and will share it with you shortly. In the meantime, if you can let us know roughly **how many existing CVs** you have and how they are currently stored (e.g., Google Drive folder, ZIP of PDFs/Word docs, or an Excel sheet + files), that will help us finalize the data migration plan.
>
> Best regards,  
> [Your Name]

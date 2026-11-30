# Business Requirements Document (BRD) & Scope of Work (SOW)
## Project: Aaviza Electronics Website Revamp & B2B Lead Engine

---

### Executive Summary & Reverse Engineering Findings

- **Live URL Analyzed:** `https://aaviza.com/`
- **Current Architecture:** WordPress (v6.9.x), PHP 8.3, LiteSpeed Web Server, Elementor Theme (`inusti` by Gavias Theme), Revolution Slider (`revslider`), Contact Form 7 (`wpcf7`), Google Tag Manager.
- **Client/Business Identity:** Aaviza Electronics (along with 100% subsidiary *Viccacia Global Technologies*), Bengaluru & Coimbatore, India. An emerging Electronic System Design & Manufacturing (ESDM) enterprise specializing in:
  - Custom Wiring Harnesses (Aerospace, Defense, Automotive/EV, Railways, Medical, Industrial)
  - Box Build / Electro-Mechanical Assemblies
  - Magnetics & PCB Assemblies
  - High-compliance standards: AS 9100 Rev D, IATF 16949, ISO 13485, ISO 9001:2015, ISO 14001, ISO 45001, UL ZPFW2.
- **Key Current Pain Points:**
  1. *Template Clutter & Generic UI:* The site runs on a generic industrial WordPress theme with orphaned demo links (e.g., links pointing to `gavias-theme.com`).
  2. *Performance & Bloat:* Heavy DOM weight due to Elementor + Slider Revolution + multiple heavy JS/CSS bundles.
  3. *Unsecured / Basic Lead Ingestion:* Contact Form 7 is used with open file uploads (`upload-your-drawings` and `resume`) without virus scanning, automated CRM syncing, or instant quoting/tracking mechanisms.
  4. *Lack of Dynamic Capabilities & Defense-grade Trust:* For aerospace & defense clients, high-security CAD/drawing file ingestion, non-disclosure agreements (NDA workflows), capability configurators, and modern interactive showcase are missing.

---

### What Does the Client Want? Is This Doable?

**What the Client Wants:**
The client requested: *"Please prepare a website revamp proposal for the website: https://aaviza.com/, Technology: Core PHP"*.
The client wants to modernize their online brand presence, upgrade the UI/UX to match global tier-1 ESDM & aerospace manufacturing suppliers, improve site speed and security, streamline customer RFQ (Request for Quote) submissions with engineering drawings, and manage job applications.

**Is This Doable?**
**Yes, 100% doable.** 
However, **we strongly recommend against building in "Core PHP" (vanilla PHP without a framework)**. We explain the critical reasons and provide a future-proof alternative below (Laravel + Livewire or modern modular stack).

---

### Technology Recommendation & Evaluation (Contradiction & Justification)

| Criteria | Core PHP (Client's Prompt) | Laravel 11/12/13 + Livewire (Our Top Recommendation) | React / Next.js + Node.js (Alternative) | WordPress Clean Headless / Bedrock |
| :--- | :--- | :--- | :--- | :--- |
| **Security & File Uploads (CAD/PDF)** | ⚠️ **High Risk:** Manual sanitization, vulnerability to SQLi, XSS, CSRF, insecure file execution unless hand-coded from scratch. | ✅ **Built-in Security:** Native CSRF tokens, strict MIME type checks, secure S3/storage drivers, hashed routing. | ✅ **High Security:** API decoupling, token authentication. | ⚠️ **Medium:** Vulnerable to plugin exploits if not strictly maintained. |
| **SEO & Lead Ingestion** | ⚠️ Cumbersome to build dynamic sitemaps, OpenGraph tags, and meta management. | ✅ **Exceptional:** Fast SSR/Blade, dynamic SEO tags, rapid Livewire form submission without page reload. | ✅ **Exceptional:** Next.js Server Components, SSR/SSG. | ✅ **Built-in:** Yoast / RankMath. |
| **CMS & Content Management** | ❌ Must write custom admin CRUD for every single product, certificate, and job listing. | ✅ **Filament v3 / Livewire CMS:** Beautiful, enterprise-grade admin panel out of the box in hours. | ⚠️ Requires Strapi, Sanity, or custom admin panel built from scratch. | ✅ Standard WP Admin. |
| **Maintenance & Developer Handover** | ❌ "Spaghetti code" risk. Difficult for future developers to maintain. | ✅ **Industry Standard:** MVC structure, composer ecosystem, standardized migrations & seeders. | ✅ Clean components, but requires 2 stacks (frontend + backend). | ⚠️ Plugin bloat over time. |
| **Cost & Speed to Market** | High engineering hours spent reinventing the wheel (auth, sessions, validation). | **Optimal (Lowest cost, fastest time to market, robust security).** | Moderate-High (Higher dev cost, 2 separate developers needed). | Low initial cost, high technical debt. |

> **Recommendation to Client:**
> If the client explicitly insists on PHP backend, we strongly recommend **Laravel (PHP MVC)** over Core PHP, backed by **Filament PHP Admin** for dynamic content management. If they need an interactive single-page feel with zero complexity, **Laravel + Livewire** gives reactive frontend behavior without the overhead of dual API maintenance. A mobile app is **not necessary** for phase 1 of a B2B aerospace/defense website, but if ever needed in the future, Flutter with the Laravel REST API is the exact fit.

---

### Detailed User Flows & Case Scenarios

#### User Type 1: Enterprise B2B Buyer / OEM Procurement Engineer
*Persona:* Works at an Aerospace, Defense, Automotive OEM, or Industrial machinery firm looking for a specialized wire harness, box build, or PCB manufacturing partner.

##### 1. First-Person Scenario
> "I am an engineering procurement lead at an aerospace firm. I land on Aaviza's revamped website looking for an AS9100 Rev D certified wire harness manufacturer. I immediately see clear industry filter tags (Aerospace, Defense, EV). I click on 'Capabilities & Certifications' and view high-resolution photos and technical specifications of their crimping machines, testing equipment, and downloaded AS9100/IATF certificates. 
> Convinced of their credentials, I click 'Request for Technical Quote / RFQ'. The interactive form prompts me to select my industry, production volume, and target delivery window. I drag and drop our encrypted CAD/PDF drawing files. I check a box requesting a mutual NDA, submit my business email, and instantly receive a confirmation email with a unique RFQ Tracking ID and a message stating their engineering team will respond within 24 business hours."

##### 2. User Journey Flowchart
```
[Lands on Homepage] 
  --> [Filters by Industry: Aerospace & Defense] 
  --> [Views Wiring Harness & Box Assembly Specs]
  --> [Verifies Certifications (AS9100 / ISO / UL)] 
  --> [Clicks "Request a Quote (RFQ)"] 
  --> [Fills Project Specs & Attaches Technical Drawings] 
  --> [Receives Instant RFQ ID & Email Confirmation]
```

##### 3. Assumptions & Success Criteria
- **Assumptions:** The buyer has engineering schematics (PDF, DWG, DXF, STEP, ZIP up to 50MB). The buyer requires confidentiality (NDA).
- **Success Criteria:** RFQ submitted in under 90 seconds. Instant email dispatched to user and notification pushed to Aaviza's sales engineering team with secure file download link.

---

#### User Type 2: Job Seeker / Engineering Candidate
*Persona:* Diploma/B.E. in Electronics or Mechanical engineering seeking technician, assembly operator, quality inspector, or R&D roles in Bengaluru or Coimbatore.

##### 1. First-Person Scenario
> "I am an electronics technician looking for jobs in Coimbatore. I visit Aaviza's Career page. I see active job openings categorized by location (Bengaluru vs. Coimbatore) and department (Assembly, Quality, SCM). I click on 'Wire Harness Assembly Technician', read the job description and required qualifications. I click 'Apply Now', enter my name, contact number, years of experience, current location, and upload my PDF resume. The system validates my phone number and file format, shows an application success screen, and sends me an acknowledgment SMS/Email."

##### 2. User Journey Flowchart
```
[Visits Careers Page] 
  --> [Filters Jobs by Location: Bengaluru / Coimbatore] 
  --> [Reviews Job Requirements] 
  --> [Clicks "Apply Now"] 
  --> [Fills Candidate Details & Uploads Resume] 
  --> [System Validates Data & Checks Resume for Safe Format] 
  --> [Candidate Receives Application ID & Success Notice]
```

##### 3. Assumptions & Success Criteria
- **Assumptions:** Candidates apply mostly on mobile devices; resume files are in PDF/DOCX format under 5MB.
- **Success Criteria:** Candidate submits application seamlessly on mobile in < 2 minutes; HR receives the structured profile in the admin portal.

---

#### User Type 3: Marketing & Sales Admin (Aaviza Internal Staff)
*Persona:* Business Development Executive or Sales Lead responsible for reviewing inbound inquiries, downloading RFQ drawings, and updating the public site.

##### 1. First-Person Scenario
> "I am the sales manager at Aaviza. When a new RFQ comes in, I receive an instant email alert. I log in to the administrative portal using 2-Factor Authentication. On my dashboard, I see 4 new RFQs categorized as 'New'. I click on the lead from an aerospace buyer, review the specifications, download the sanitized drawing files, and update the lead status to 'In Engineering Review'. I assign the lead to our technical estimator. 
> Later, I go to the 'Products & Capabilities' module to upload pictures of our newly acquired automated terminal crimping machine and publish an announcement."

##### 2. User Journey Flowchart
```
[Logs in with 2FA to Admin Panel] 
  --> [Views Dashboard Metrics: New RFQs, Recent Job Applications, Page Views] 
  --> [Navigates to "RFQ Inquiries"] 
  --> [Reviews Buyer Details & Downloads CAD/Drawing Package] 
  --> [Updates Status: New -> Under Review -> Quoted -> Closed] 
  --> [Navigates to "Content Manager" to update Products / Certifications / Jobs] 
  --> [Publishes Changes Immediately to Live Website]
```

##### 3. Assumptions & Success Criteria
- **Assumptions:** Admin needs a simple, responsive dashboard that does not require HTML/coding skills to update text, photos, job postings, or certificates.
- **Success Criteria:** Zero code needed to update the site; leads can be exported to Excel/CSV in 1 click or synced to a CRM.

---

#### User Type 4: Super Admin / IT & Compliance Officer
*Persona:* Head of IT/Operations managing security, access control, audit logs, and data retention policies.

##### 1. First-Person Scenario
> "I am the IT administrator. I need to ensure that client technical drawings uploaded to our portal are securely stored and accessible only by authorized personnel. I log into the Super Admin console, manage user roles (Admin, Sales Viewer, HR), enforce password policies, review audit logs of who accessed which customer drawing, and configure automated backups for database and file storage."

##### 2. User Journey Flowchart
```
[Logs in to Super Admin Portal] 
  --> [Navigates to Role-Based Access Control (RBAC)] 
  --> [Creates/Suspends User Accounts (Sales, HR, Marketing)] 
  --> [Inspects Security Audit Logs (Drawing Downloads, Failed Logins)] 
  --> [Configures Storage Retention, S3 Encryption & SMTP Settings]
```

##### 3. Assumptions & Success Criteria
- **Assumptions:** Stringent data security compliant with aerospace & defense confidentiality expectations.
- **Success Criteria:** Full audit trail for all downloaded customer files; zero unauthorized access incidents.

---

### Final Dependencies Table

| Final Dependencies | Provided By | Notes / Responsibility |
| :--- | :--- | :--- |
| **Domain & DNS Access (aaviza.com)** | Client | Access to Cloudflare / GoDaddy / Hostinger DNS to point to the revamped server. |
| **Existing Hosting & CPanel/SSH Access** | Client | Current LiteSpeed / Hostinger credentials to inspect database or migrate media. |
| **Branding Assets (High-Res Logo, Brand Guidelines)** | Client | Vector SVG logos for Aaviza and Viccacia, font families, and color hex codes. |
| **High-Resolution Facility & Product Photos** | Client | Real factory floor photos from Bengaluru & Coimbatore (avoiding generic stock imagery). |
| **Certificates in High-Res PDF** | Client | Latest AS 9100, IATF 16949, ISO 13485, ISO 9001 certificates for download links. |
| **Corporate Email / SMTP Server** | Client / Third-Party | Google Workspace or Microsoft 365 credentials for transactional emails (RFQ alerts). |
| **CAD/Drawing File Storage (AWS S3 or DigitalOcean Spaces)** | Development Team / Client | Cloud object storage bucket with server-side encryption for secure drawing uploads. |
| **Google Analytics 4 & GTM Access** | Client | Access to maintain marketing tracking continuity. |
| **SSL Certificate (HTTPS)** | Development Team | Let's Encrypt or Cloudflare Free/Pro SSL automated provisioning. |
| **reCAPTCHA v3 or Cloudflare Turnstile Keys** | Development Team / Client | Bot prevention for forms without degrading user UX. |

---

### Platform & Technology Suggestion

1. **User Platforms:**
   - **Public Website:** Responsive Web Application (optimized for Desktop 70% / Mobile 30% — typical B2B engineering ratio).
   - **Admin Management Panel:** Web Dashboard (Tailwind CSS + Filament / Livewire, responsive for mobile tablets & desktop).
   - **Mobile App:** **Not Recommended** at this stage. B2B procurement officers and engineers do not install mobile apps to buy wire harnesses. Spending money on a mobile app would be waste of client budget. If later an internal inventory/shop-floor app is needed, **Flutter** with the Laravel REST API will be the choice.

2. **Backend & Architecture Choice:**
   - **Primary Recommendation:** **Laravel 11/12 (PHP 8.3+) + Livewire 3 + Tailwind CSS + Filament v3 Admin**.
     - *Why:* Gives the client the exact PHP ecosystem they asked for, but with enterprise-grade security, instant form validation, built-in CSRF protection, clean MVC architecture, and a zero-code admin panel.
   - **Alternative (if client strictly mandates decoupled modern JS):** **Next.js (React) + Node.js/Nest.js**. Excellent for headless speed, but higher ongoing operational cost and requires two separate codebases.

---

### Project Timeline & Resource Allocation

**Assumed Team Composition:**
- 1 Full-Stack / Backend Developer (PHP / Laravel / Database)
- 1 Frontend UI/UX Developer (Tailwind CSS, Responsive Design, Animations)
- 1 Part-Time QA / Testing Engineer
- 1 Part-Time Project Manager

*Total Working Days:* **22 to 26 Working Days (~4 to 5 Weeks)**

| Sprint / Phase | Duration | Scope & Deliverables |
| :--- | :--- | :--- |
| **Phase 1: Discovery, Wireframes & Information Architecture** | 4 Days | Sitemap, high-fidelity Figma UI/UX screens for all key pages, RFQ flow, client approval. |
| **Phase 2: Database Design, Backend Setup & Filament Admin** | 6 Days | Laravel setup, schema migrations, RBAC, Products, Capabilities, Certificates, Career CRUD, Secure S3 file upload integration. |
| **Phase 3: Frontend Implementation & Responsive UI** | 7 Days | Modernized homepage, industry pages, interactive RFQ multi-step form with file upload, career portal, dynamic SEO. |
| **Phase 4: Testing, Security Hardening & Performance Optimization** | 4 Days | Cross-browser & device testing, file upload sanitization, load time optimization (Lighthouse score 90+), SEO tags audit. |
| **Phase 5: UAT, Content Migration, DNS Cutover & Launch** | 3 Days | Final content migration, client review sign-off, live DNS switch, SSL verification, post-launch monitoring. |

---

### Gaps, Missing Information & Clarification Questions for the Client

To ensure a waterproof proposal and avoid scope creep, here are the essential questions to ask:

1. **Brand Identity & Imagery:** Do you have original high-resolution photography and video clips of your manufacturing machinery and facilities in Bengaluru and Coimbatore, or will photography/stock asset sourcing be in our scope?
2. **CAD / Technical Drawing File Types & Size:** What maximum file sizes and extensions do your enterprise buyers typically upload (e.g., .STEP, .DWG, .DXF, .PDF, .ZIP up to 100MB)?
3. **CRM / Lead Destination:** Where should incoming RFQs go? Directly to email inboxes (e.g., `commercial@aaviza.com`), or do you use a CRM like HubSpot, Zoho, or Salesforce?
4. **Viccacia Global Technologies Integration:** Should Viccacia have a dedicated multi-page sub-section or separate micro-site branding, or remain a featured section within Aaviza?
5. **Multi-lingual Requirements:** Is the website English-only, or do you plan to support other languages (e.g., German/Japanese for global aerospace/automotive export)?
6. **Hosting Preference:** Would you prefer keeping the site on your existing Hostinger/LiteSpeed server, or moving to a managed cloud VPS (e.g., DigitalOcean / AWS Lightsail) for better speed and isolated security?

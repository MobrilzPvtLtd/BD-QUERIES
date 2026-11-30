# Master Project Plan: Private AI Accounting & Import ERP Application
**Document Version:** 1.0 (Initial Proposal & Feasibility Architecture)  
**Date:** November 2026  
**Status:** Under Review  

---

## 1. Executive Summary & Feasibility Assessment

### Is this Doable?
**Yes, 100% doable and highly viable.**  
Modern multimodal AI models (e.g., Gemini Flash / Vision document parsers) combined with established accounting patterns make building a dedicated internal corporate accounting, landed cost calculation, and document ingestion system significantly faster and more reliable than it was a few years ago.

However, **accounting and tax calculations require deterministic precision** (zero tolerance for mathematical hallucination). Therefore, the system must follow a **hybrid architecture**:
1. **Deterministic Core:** Traditional relational database and strict double-entry ledger math (Laravel / Node engine handles ledger, balance sheets, tax rules, and currency conversion).
2. **Probabilistic AI Layer:** AI handles unstructured tasks (OCR receipt extraction, unstructured query interpretation, categorization assistance, and anomaly scanning), always passing data through human verification before committing to general ledger.

---

## 2. Platforms Per User Type & Recommendation

| User Persona | Primary Device / Platform | Recommended UI | Why This Platform? |
| :--- | :--- | :--- | :--- |
| **Field Employees / Drivers / Logistics** | Smartphone (iOS / Android) | **Mobile App (Flutter)** | On-the-go receipt snapping via camera, quick fuel/port fee logging, customs receipt upload, offline-first syncing. |
| **Accountant / Bookkeeper** | Desktop / Laptop (Large screen) | **Responsive Web Panel** | Dense data tables, multi-column bank reconciliations, split tax calculations, batch landed cost allocations, Excel exports. Unusable on small mobile screens. |
| **Admin / Business Owner (CEO)** | Laptop & Mobile Smartphone | **Web Panel + Mobile App** | Web for strategic landed-cost analysis & reports; Mobile App for executive snapshot dashboard, push notifications for anomalous expenses, and 1-tap invoice approvals. |
| **External Tax Auditor (Optional)** | Desktop | **Restricted Web Portal** | Read-only audit trail and downloadable general ledger + tax packs. |

> **Recommendation on "Website" vs "Web Panel":**  
> Since this application is **strictly private and internal to your company**, there is **no need for a public marketing website**. Deploying a single secured Web Application (Web Panel) behind corporate auth/VPN and a companion Mobile App yields the cleanest security boundary and lowest maintenance cost.

---

## 3. Technology Stack Comparison & Recommendation

### Stack Option A: Laravel 11 + Livewire 3 + FilamentPHP / Tailwind (Recommended for Back-office)
* **Backend & Web Panel:** PHP 8.3+, Laravel 11, Livewire 3 / Alpine.js, FilamentPHP (admin/accounting panel).
* **Mobile App:** Flutter (Dart) connecting to Laravel REST/JSON API with Laravel Sanctum tokens.
* **Database:** PostgreSQL 16 (superior handling of multi-currency decimals, JSONB metadata, audit logging).
* **AI & Document Processing:** Gemini Flash API (Multimodal Structured Outputs) + Python/Node lightweight worker queue or native Laravel HTTP queue with `pgvector` for RAG financial assistant.

**Why Laravel + Livewire/Filament is the strongest candidate here:**
1. **Built-in Accounting Strengths:** Laravel's ecosystem offers rock-solid packages for double-entry bookkeeping, financial audit trails, queue management (background report generation, PDF invoices), and role-based permissions (Spatie).
2. **Speed of Delivery:** Filament 3 / Livewire provides out-of-the-box data tables with sorting, filtering, bulk actions, modal viewports, and multi-tenancy/roles at 3x the speed of building custom React tables from scratch.
3. **Flutter Parity:** Laravel exposes clean REST/GraphQL APIs with authentication out of the box for Flutter.

---

### Stack Option B: Node.js (NestJS / Fastify) + Next.js 15 (React) + Flutter
* **Backend:** Node.js (NestJS / TypeScript) or Next.js Server Actions.
* **Web Frontend:** Next.js (App Router, Shadcn UI, TanStack Table).
* **Mobile App:** Flutter (Dart).
* **Database:** PostgreSQL with Prisma or Drizzle ORM.
* **AI:** LangChain / Vercel AI SDK with OpenAI or Gemini API.

**When to choose Option B:**
* If your mid-level developers have deep TypeScript/React mastery and weak PHP knowledge.
* **Trade-off:** Custom React accounting tables (invoicing grids, landed cost allocation sheets) take significantly more hours to build, test, and style compared to Laravel Filament/Livewire.

---

## 4. Key Assumptions & Boundary Conditions

1. **Surinamese Tax Framework:**
   - Suriname uses **Omzetbelasting (OB / Sales Tax / VAT)** typically at standard rates (e.g., 10% on goods, 12% on services or current 2023–2026 VAT law updates) and **Inkomstenbelasting / Vennootschapsbelasting (Corporate Income Tax)**.
   - *Assumption:* The app will calculate *estimates* and generate Surinamese tax filing summaries, but final sign-off is done by a certified accountant. Tax rules will be configurable via a dynamic tax rate table.
2. **Currency Fluctuation & Multi-Currency (SRD, USD, EUR):**
   - The Central Bank of Suriname (CBvS) exchange rates fluctuate frequently.
   - *Assumption:* The system will allow daily official exchange rate entry or automated CBvS API scraping, locking the transaction-date exchange rate onto each invoice and landed-cost calculation to prevent retrospective accounting distortion.
3. **Landed Cost Methodology for Imports:**
   - *Assumption:* Vehicle and container imports require cost distribution based on CIF (Cost, Insurance, Freight) + clearing + terminal storage. Costs will be allocated either per specific vehicle VIN or weighted by value/volume across container shipments.
4. **Data Privacy & AI:**
   - *Assumption:* Using enterprise cloud APIs (e.g., Google Cloud Gemini with Zero Data Retention/opt-out of training) or self-hosted OCR (e.g., DocTR / Tesseract + local LLM if air-gapped security is strictly demanded). Enterprise Cloud API is recommended for quality.

---

## 5. Team Composition & Resource Allocation

* **Full-time:**
  - 1x Backend & Web Engineer (Laravel/Livewire or Node/Next.js)
  - 1x Mobile App Developer (Flutter iOS/Android)
* **Part-time:**
  - 0.5x QA / Automation Tester
  - 0.5x Project Manager / Product Owner (Sprint tracking, business requirements, Surinamese tax verification)

---

## 6. Work Breakdown & Timeline Estimate (In Working Days)

Assuming a team of mid-level developers working in parallel:

```
Total Elapsed Calendar Timeline: ~13 to 15 Weeks (approx. 65 - 75 Working Days)
Total Developer-Days Effort: ~130 - 150 Dev Days
```

| Phase | Sprint / Module | Core Deliverables | Web/Backend Days | Flutter Days | QA & PM Days |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phase 1** | **Foundations, Auth & Ledger Engine** | DB schema (PostgreSQL), RBAC (Admin, Employee, Accountant), Multi-currency ledger (SRD/USD/EUR), Exchange rate management, API auth. | 12 days | 10 days | 6 days |
| **Phase 2** | **Daily Accounting & Invoicing** | Income & Expense forms, customer/supplier directory, payment methods, invoice generator (PDF), Web & Flutter transaction logging. | 12 days | 12 days | 6 days |
| **Phase 3** | **AI Receipt Parser & Expense Scanner** | Receipt capture & upload, multimodal vision OCR (date, merchant, total, tax extraction), review/confirmation modal, auto-categorization. | 12 days | 10 days | 7 days |
| **Phase 4** | **Import & Landed Cost Module** | Vehicle & Product inventory, VIN tracking, Bill of Lading, shipping & customs duty allocation, landed cost calculation engine. | 14 days | 8 days | 8 days |
| **Phase 5** | **Financial Dashboards & Reports** | Real-time metrics (Revenue, Profit, Cash Flow, Accounts Receivable/Payable), Surinamese Tax/VAT export, Excel & PDF report pack. | 12 days | 10 days | 8 days |
| **Phase 6** | **AI Financial Assistant (Chat) & Anomaly Scanner** | RAG engine on financial database, conversational Q&A ("What was our fuel spend last month?"), expense anomaly alerts. | 8 days | 6 days | 5 days |
| **Phase 7** | **Audit Trail, Testing, Hardening & Deployment** | Full end-to-end reconciliation, penetration testing, automated backups, staging to private production VPS deployment. | 8 days | 6 days | 8 days |
| **Total** | | *(Parallel working sprints)* | **~78 days** | **~62 days** | **~48 days** |

---

## 7. Version History

- **v1.0:** Initial project scope breakdown, platform mapping, technology tradeoff evaluation, and sprint estimate.
- **v1.1:** Generated executive Word document (`Private_AI_Accounting_App_Master_Plan.docx`) incorporating the **Mobrilz** brand identity, logo, executive card styling, visual callout blocks, and formatted sprint effort tables.
- **v2.0 (Current):** Budget-Optimized Strategic Re-alignment ($1,000 USD Max Budget). Introduced Lean MVP Scope, platform reduction (PWA/Responsive Web replacing native Flutter), feature triage (essential vs. deferred), and a 10-to-12 working day delivery sprint.

---

# Version 2.0: Budget-Constrained Strategy ($1,000 USD Max)

## 8. Reality Check & Budget Analysis

### 8.1 The Financial Reality of $1,000 USD
* At typical mid-level agency/freelance development rates ($20 – $25/hour), a **$1,000 USD budget covers approximately 40 to 50 engineering hours** (equivalent to **8 to 10 working days of 1 full-time developer**).
* **What cannot be built for $1,000 USD from scratch:**
  - A separate native Flutter mobile app + backend + web admin panel.
  - A complete custom double-entry engine + multi-currency landed cost simulator + AI RAG chatbot + Surinamese tax filing generator.
  - Attempting to build the full v1.0 scope for $1,000 from scratch guarantees an abandoned or buggy prototype.

### 8.2 What CAN Be Delivered for $1,000 USD
A client with $1,000 can still get an **exceptionally useful, private, AI-powered accounting and receipt management tool** if we apply ruthless prioritization:

1. **Eliminate Native Flutter App:** Replace with a **Mobile-Optimized Web App (PWA)**. Users can access it from Safari/Chrome on their smartphones, take photos of receipts directly through the browser camera, and install it to their home screen like an app—saving 50% of the entire development cost.
2. **Prioritize the Core Value (The AI Receipt Engine):** Focus on the #1 daily operational bottleneck: snapping receipts, using AI to extract vendor/amount/date/category, and recording transactions with zero manual data entry.
3. **Streamline Reporting:** Provide clean real-time financial dashboards and one-click Excel/CSV data exports that the client's accountant can use immediately.

---

## 9. Feature Triage: In-Scope vs. Deferred (Phase 2)

| Module / Feature | Original v1.0 Scope | $1,000 USD Lean MVP (In-Scope) | Status in v2.0 |
| :--- | :--- | :--- | :--- |
| **User Platforms** | Flutter iOS + Android App + Web Panel | **Responsive Web Panel (Mobile PWA with Camera)** | **Consolidated to 1 Codebase** |
| **Daily Transactions** | Full double-entry general ledger | **Simplified Income & Expense Ledger with Receipt Attachment** | **Included** |
| **AI OCR Processing** | Multi-page batch background queue | **Real-time AI Receipt Scanner via Gemini Flash** (vendor, date, total, tax, category) | **Included (Core Value)** |
| **Multi-Currency** | Real-time automated CBvS scraping | **Manual/Daily Exchange Rate Input (SRD, USD, EUR)** | **Simplified** |
| **Financial Dashboard** | Complex forecasting & cash flows | **Real-Time Revenue, Expense, Net Margin & Category Totals** | **Included** |
| **Data Export** | Complex Surinamese PDF Tax Packs | **Clean Excel (.xlsx) & CSV export for Accountant Review** | **Included** |
| **User Roles** | Admin, Employee, Accountant, Auditor | **Admin (Full Access) + Staff (Entry & Receipt Upload Only)** | **Simplified** |
| **Vehicle Import & Landed Cost** | Multi-container CIF cost-distribution engine | Basic Landed Cost Input fields per vehicle (Purchase + Freight + Customs) | **Simplified to Field Tracking** |
| **AI Conversational Chatbot** | RAG vector search on database | Deferred to Phase 2 (Once initial data accumulates) | **Deferred** |
| **Automated Tax Filing Submission** | Automated Surinamese Belastingdienst forms | Exportable P&L and VAT summary spreadsheet for their CPA | **Replaced with CPA Export** |

---

## 10. Recommended Architecture for the $1,000 Budget

### Recommended Stack: Laravel 11 + FilamentPHP 3 + Gemini Flash API
* **Why this is the ONLY stack that can hit the $1,000 budget:**
  1. **Filament 3** provides mobile-responsive CRUD tables, authentication, user permissions, and receipt file uploads with zero custom CSS/React work.
  2. A developer can build the database schema and UI in **3 to 4 days**, leaving **4 to 5 days** to focus entirely on the AI OCR receipt parsing and dashboard calculations.
  3. Uses **PostgreSQL / MySQL** on a simple $6/month VPS (DigitalOcean/Hetzner) or free tier on Supabase/Railway.

---

## 11. 10-Day Lean Implementation Sprint ($1,000 Package)

**Team:** 1 Mid-Level Full-Stack Developer (10 to 12 Working Days)

```
[Day 1-2]   Project Setup, PostgreSQL Schema, Auth (Admin vs Staff), Currency Rates Table (SRD/USD/EUR)
[Day 3-4]   Income & Expense Logging UI (Mobile-Responsive for Phones & Desktop), Receipt Upload
[Day 5-7]   Gemini Flash Vision OCR Integration (Auto-extract: Vendor, Date, Amount, Currency, Category into Draft)
[Day 8-9]   Vehicle / Product Purchase Tracking (VIN, CIF Costs, Landed Cost Calculation) + Dashboard Metrics
[Day 10]    Excel/CSV Export Engine (Monthly summary for Accountant), Testing, VPS Deployment & Handover
```

---

## 12. Alternative: Turnkey Open-Source ERP Customization (Akaunting)
If the client insists on having a full-blown double-entry accounting suite (invoicing, banking, customers, inventory) for $1,000:
* Deploy **Akaunting** (Open-Source self-hosted PHP accounting software).
* Build a **custom AI receipt ingestion webhook / microservice** that connects to their mobile phones and injects bills automatically.
* Configure multi-currency and vehicle inventory fields.
* This gives them an enterprise-grade accounting portal on day 1 within their $1,000 budget.



# PropMela (`propmela.in`) — Real Estate SaaS Platform, CRM, Listing Portal & Mobile App

## Query Metadata
- **Query Name:** PropMela (`propmela.in`) — Real Estate SaaS Platform & Competitive Analysis
- **Folder:** `BD-QUERIES/propmela.in/`
- **Antigravity Conversation ID:** `5970ffe1-5111-46ff-8cd7-ca03e8794d04`
- **Client Entity:** PropMela / Apnaflat Realtors & Developers (Mr. Hemanth, Founder & Director — D-138, Sector 3, Noida Extension, Greater Noida, 201306; `+91 7011100500`, `info@propmela.in`)
- **Competing Vendor Documents Audited:**
  - `PropMela_Software_Requirements_Specification_SRS.pdf` (`RT/RE/SRS/2026/1011`, Version 1.0, Issue Date `30 November 2026`, prepared by **Revergent Technologies, Noida**)
  - `PropMela_Statement_of_Work_SOW.pdf` (`RT/RE/SOW/2026/1011`, Version 1.0, Related Quotation `RT/RE/2026/1011`, ₹2,50,000 + 18% GST = ₹2,95,000, `15–20 weeks`)
- **Last Modified:** `2026-12-01`
- **Transcript Exported:** No (Active session `5970ffe1-5111-46ff-8cd7-ca03e8794d04`)

## Summary / Preview
Pre-sales Business Analysis, SOW/SRS Gap Audit, Competitive Feature Comparison (against Magicbricks, 99acres, NoBroker/NoBrokerHood, Housing.com, Sell.Do, and Square Yards), Full Real Estate SaaS Ecosystem Architecture (BRD, SOW, FRD, ERD, ASCII Wireframes, 7 User-Type First-Person Flows & Icon-Free Arrow User Stories, Structured `Final Dependencies` Tables, Tech Stack Evaluation, Parallel Mid-Level Team Timeline in Working Days, Clarifications/Contradictions, and Ready-to-Send Client Email Reply).

## Live Reverse-Engineering & External Verification (`2026-12-01`)
- **Live Site Verified (`https://propmela.in/`):** `PropMela.in` is **already live** in production as a Next.js web application (`/_next/image`, media CDN `cdn.apnaflat.com`) operated by **Apnaflat Realtors & Developers** (Noida Extension / Greater Noida), featuring Delhi NCR listings (Venice Aspire, KRISHNA ELITE, Sorrel homes, Ved villa, The Royal Estate, Ambesten, Palm velly, Wow monk), `Buy`, `Rent`, `Commercial`, `New Launch`, `Projects`, `Apply Loan` + `EMI Calculator`, `Post Property FREE`, `Blogs`, `About`, `Contact`, and `Account`.
- **Domain Anomaly (`https://propmela.com/`):** Fails TLS connection (`CERTIFICATE_VERIFY_FAILED`); primary brand operations reside on `propmela.in`.
- **Revergent Technologies Baseline Audit (`RT/RE/SOW/2026/1011` & `RT/RE/SRS/2026/1011`):**
  - Scopes a **single-tenant** internal CRM (User Access, Property/Project, Lead/Enquiry, Customer, Sales & Booking, manual Payment/Installment Tracking, Channel Partner records, Operational Reports), a **public listing portal**, and an **Android-only APK** limited to browsing/searching/enquiries.
  - **Major Gaps vs. Prompt's SaaS Vision:** Revergent explicitly **excludes** iOS app, Play Store publishing, SMS/WhatsApp/Email/Push notifications, online payment gateways, map-radius search, broker portal/commission automation, and **completely omits** Multi-Tenant SaaS architecture, Super Admin/Subscription Management, Rent & Lease Management, Tenant/Owner Portals, and Staff Mobile CRM. Over 45 SRS items are left `"To Be Confirmed"`.
- **Screenshot Saved:** [propmela_live_home_screenshot.png](propmela_live_home_screenshot.png)

## Cross-Repository Relevance
- [PortalREU-App-Redesign-And-Features](../PortalREU-App-Redesign-And-Features/readme.md) (`ddc40c34`) — Real estate B2B property portal, agent networking, CRM listing import/export, and AI search patterns.
- [Custom-CRM-Development](../Custom-CRM-Development/readme.md) (`c39aa23a`) — Custom CRM architecture, lead assignment, pipeline stages, and role-based permissions.
- [Resident-App-Development-Proposal](../Resident-App-Development-Proposal/readme.md) (`5721ec22`) — Flutter + Laravel/Livewire residential property & tenant/owner management, bookings, and parallel mid-level team sizing.
- [Tratara-Ltd-Internal-OS-CRM](../Tratara-Ltd-Internal-OS-CRM/readme.md) (`6a4ba463`) — Internal business OS & CRM workflow automation.
- [Website-Upgrade-And-CRM-Strategy](../Website-Upgrade-And-CRM-Strategy/readme.md) (`d31287c1`) — Website modernization paired with backend CRM consolidation.
- [paulhamilton.com](../paulhamilton.com/readme.md) (`5eb16fec`) — Real estate / mortgage portal lead capture, EMI/mortgage calculators, and live-site replacement cutover.
- [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`) — Multi-tenant B2B SaaS schema isolation and subscription-tier architecture.

## Graphify System & Ecosystem Map
```mermaid
flowchart LR
    PM["PropMela Ecosystem (propmela.in)"] --> TRACK_A["Track A: Revergent Baseline Upgrade (Single-Tenant CRM + Portal Sync + Flutter App)"]
    PM --> TRACK_B["Track B: Full Multi-Tenant Real Estate SaaS (Prompt Vision)"]
    TRACK_B --> SAAS["Super Admin & SaaS Subscriptions"]
    TRACK_B --> CRM["Multi-Tenant CRM (Leads, Customers, Bookings, Brokers, Installments)"]
    TRACK_B --> RENT["Rent, Lease, Tenant & Owner Management"]
    TRACK_B --> PORTAL["Public SEO Listing Portal (Next.js / SSR)"]
    TRACK_B --> APP["Flutter Cross-Platform App (Android + iOS)"]
    PM -.->|"Real Estate Portal & CRM Import"| REU["PortalREU (C4)"]
    PM -.->|"Custom CRM & RBAC"| CRM_REF["Custom CRM (C2)"]
    PM -.->|"Tenant/Owner App & Flutter+Laravel"| RES["Resident App (M8)"]
    PM -.->|"Multi-Tenant SaaS Isolation"| SAAS_REF["AI E-Commerce SaaS (E1)"]
```

## Deliverables
- [propmela_competitive_feature_and_timeline_comparison.md](propmela_competitive_feature_and_timeline_comparison.md) — **Client-Facing Document:** Real Estate SaaS Platform Analysis, Competitive Feature Comparison (vs. Magicbricks, 99acres, NoBroker/NoBrokerHood, Housing.com, Sell.Do, Square Yards), and Delivery Timeline in Weeks (**Zero Pricing**).
- [propmela_ba_sow_frd_erd_and_reply.md](propmela_ba_sow_frd_erd_and_reply.md) — **Internal BA & Solution Architect Specification:** Relevance & Live Audit, Contradictions, Graphify Topology, BRD/SOW/FRD, ERD, ASCII Wireframes, All 7 User Types (First-Person Flows, Icon-Free Arrow Stories, Assumptions/Success Criteria, `Final Dependencies` Tables), Tech Stack Evaluation, Parallel Mid-Level Team Timeline in Days, Clarifications, and Ready-to-Send Client Email Reply.

## Version History

### Version 1.0 (2026-12-01) — Initial Audit, Competitive Analysis & Full BA/SaaS Specification
- **I (Input):** Competitor-prepared `PropMela_Software_Requirements_Specification_SRS.pdf` (`RT/RE/SRS/2026/1011`) and `PropMela_Statement_of_Work_SOW.pdf` (`RT/RE/SOW/2026/1011`) from Revergent Technologies, Noida; user prompt for a Real Estate SaaS Platform Analysis & Competitive Feature Comparison (vs. Magicbricks, 99acres, and peers) plus full BA/BRD/FRD/ERD/Wireframes/User-Flows/Dependencies/Tech/Timeline/Clarifications/Client-Reply analysis; live reverse-engineering of `https://propmela.in/` and `https://propmela.com/`; repository cross-check against `BD-QUERIES/` and `CONVERSATIONS/`.
- **M (Mission):** Register `BD-QUERIES/propmela.in/`, preserve live screenshot evidence, author both the client-facing zero-pricing competitive comparison document and the comprehensive internal BA/Solution Architect specification (exposing the live `propmela.in` overlap and Revergent SOW vs. SaaS scope gaps), and synchronize `BD-QUERIES/INDEX.md`, root `readme.md`, and OmniRoute memory.
- **E (Execute):**
  - **Task 1:** Saved `propmela_live_home_screenshot.png` and initialized `BD-QUERIES/propmela.in/readme.md` (`Version 1.0`).
  - **Task 2:** Authored `propmela_competitive_feature_and_timeline_comparison.md` (10 required client-facing sections, evidence-based competitor comparison, zero pricing).
  - **Task 3:** Authored `propmela_ba_sow_frd_erd_and_reply.md` (full BA/SOW/FRD/ERD/Wireframes, 7 user types, `Final Dependencies` tables, Flutter + Laravel 13/Livewire vs. Next.js+Node comparison, parallel mid-level timeline in days, contradictions/clarifications, and ready-to-send client email reply).
  - **Task 4:** Synchronized `BD-QUERIES/INDEX.md` (`61` queries, `C12`), root `readme.md` (`Version 2.13`), and OmniRoute memory.
- **T (Testing):** Verify screenshot and all `.md` files exist and are non-empty, confirm zero pricing/budgets in `propmela_competitive_feature_and_timeline_comparison.md`, confirm zero icons in arrow flowcharts, verify balanced Mermaid blocks, confirm relative links resolve across all touched files, and verify all prior versions in root `readme.md` remain intact.

### Version 1.1 (2026-12-01) — Word (.docx) Deliverables Generated in Downloads
- **I (Input):** User request to export both [propmela_competitive_feature_and_timeline_comparison.md](propmela_competitive_feature_and_timeline_comparison.md) (Zero Pricing) and [propmela_ba_sow_frd_erd_and_reply.md](propmela_ba_sow_frd_erd_and_reply.md) into Microsoft Word (`.docx`) format inside `/Users/ashu/Downloads/`.
- **M (Mission):** Build styled, executive-ready `.docx` versions of both deliverables in `/Users/ashu/Downloads/` (embedding [propmela_live_home_screenshot.png](propmela_live_home_screenshot.png) in the internal BA/SOW `.docx` and preserving strict zero-pricing compliance in the client comparison `.docx`) and synchronize folder/root `readme.md` and OmniRoute memory.
- **E (Execute):**
  - **Task 1:** Authored reusable Markdown-to-DOCX generator (`md_to_docx.py` in conversation scratch) and generated `/Users/ashu/Downloads/PropMela_Competitive_Feature_and_Timeline_Comparison.docx` (`59,567` bytes, `174` paragraphs, `9` tables).
  - **Task 2:** Generated `/Users/ashu/Downloads/PropMela_BA_SOW_FRD_ERD_and_Client_Reply.docx` (`242,966` bytes, `214` paragraphs, `25` tables, `1` embedded screenshot).
  - **Task 3:** Appended `Version 1.1` to `BD-QUERIES/propmela.in/readme.md`, appended `Version 2.14` to root `readme.md`, and persisted memory in OmniRoute.
- **T (Testing):** Verified both `.docx` files open cleanly via `python-docx`, confirmed `Pricing_hits: []` in the client comparison `.docx`, confirmed `1` embedded image in the BA/SOW `.docx`, and verified `Version 1.0` in `BD-QUERIES/propmela.in/readme.md` and `Version 1.0`–`Version 2.13` in root `readme.md` remain intact.

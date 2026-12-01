# Yük Deposu (`yukdeposu.com`) — Mobile App Conversion (Android & iOS) Proposal & BA

## Query Metadata
- **Query Name:** Yük Deposu (`yukdeposu.com`) — AI-Powered Logistics Platform to Android & iOS Mobile Apps
- **Folder:** `BD-QUERIES/yukdeposu.com/`
- **Antigravity Conversation ID:** `b2596e17-8523-4a17-9827-6c89a532a10c`
- **Client Entity:** Yük Deposu / Benda Endüstriyel Ltd. Şti. (Turkey — Admin Tel: `+90 532 230 00 31`)
- **Live URL Audited:** `https://yukdeposu.com/`
- **Last Modified:** `2026-12-01`
- **Transcript Exported:** No (Active session `b2596e17-8523-4a17-9827-6c89a532a10c`)

## Summary / Preview
Pre-sales Business Analysis, Live Reverse-Engineering Audit, Feasibility Evaluation, SOW, BRD, FRD, ERD, ASCII Wireframes, 5 User-Type First-Person Case Scenarios & Icon-Free Arrow User Stories, Structured `Final Dependencies` Tables, Platform & Tech Stack Evaluation (Flutter + Supabase vs. Laravel 13/Livewire vs. Next/Node), Parallel Mid-Level Team Timeline in Working Days, Clarification Questions, and Ready-to-Send Client Email Reply (no meeting pitch).

## Live Reverse-Engineering & External Verification (`2026-12-01`)
- **Platform Origin & Hosting (`Atoms.dev / MGX`):**
  - HTTP header `mgx-application: 8fb729d6a-1387198.prod-gateway.atoms.dev` (`Via: 1.1 kong/3.9.1`, `nginx/1.29.4`) and `https://atoms.dev/api/v1/public/domains?domain=yukdeposu.com` confirm the web app was built and deployed on **Atoms.dev (MetaGPT X)** (`pricing_plan: "pro20"`, `version: "v18"`, `is_mobile_app: false`, `config.project.mode: "web"`).
- **Frontend & PWA Architecture:**
  - React + Vite + TanStack Router / Start SPA (`index-CFnzHouD.js`, `1.59 MB`), Leaflet maps, `jsPDF` / `html2pdf` client-side contract PDF export, and a built-in PWA install prompt (`beforeinstallprompt` + iOS Safari instruction banner).
  - **Defect Detected:** Direct navigation to `https://yukdeposu.com/auth?mode=register` returns HTTP `404 Not Found` (missing nginx SPA rewrite fallback), while client-side navigation from `/` works.
- **Backend & Database (`Supabase`):**
  - Connected to Supabase project `https://gbbrxujmclzicpatzxnv.supabase.co` with **15 PostgreSQL tables**: `profiles`, `user_roles`, `role_audit_log`, `custom_departments`, `drivers`, `vehicles`, `load_requests`, `offers`, `assignments`, `contracts`, `live_locations`, `invoices`, `admin_ledger`, `leads`, `push_subscriptions`.
  - Uses **12 Supabase Realtime channels** (`admin-live-locations`, `admin-vehicles-*`, `contract-*`, `incoming-offers-*`, `load-*`, `loads-list`, `loc-*`, `nearby-*`, `negotiation-*`, `notifications-*`, `panel-loc-*`, `tasiyici-*`), **1 Storage bucket** (`driver-licenses`), RPC `has_role`, Supabase Auth (Email/Password + Google OAuth), and Web Push VAPID endpoints (`/api/public/vapid-public-key`, `/api/public/notification-push`, `/api/broadcast`).
- **Critical Reality Checks & Gaps Found:**
  1. **"AI-Powered" Status:** Alongside being built via the Atoms.dev AI builder, the app includes an in-app AI Assistant widget (`Müşteri` & `Taşıyıcı` quick prompts), **but its server handler currently throws an error:** `"AI API anahtarı bulunamadı — .env dosyasına VITE_AI_API_KEY ekleyin."` (unconfigured API key, plus unsafe `VITE_*` naming convention).
  2. **U-ETDS Claim:** Hero badge advertises `"U-ETDS entegrasyonu"`, but **zero U-ETDS API integration code** exists in the live bundle.
  3. **No Payment Gateway:** `invoices` and `admin_ledger` track records manually inside the `muhasebe` admin module; no iyzico / PayTR / Stripe checkout or escrow exists yet.
  4. **Browser Geolocation & Web Push Failure on Mobile:** Tracking uses `navigator.geolocation.watchPosition` (halted when drivers lock phones or switch to navigation apps) and Web Push VAPID (unreliable on iOS backgrounded PWAs).
  5. **No Separate Driver Login:** `user_roles` only supports `musteri`, `tasiyici`, `admin`; `drivers` are fleet records owned by `tasiyici` with no standalone driver credentials.
  6. **Missing Apple Sign-In:** Web offers Google OAuth, so iOS App Store Guideline 4.8 requires adding Sign in with Apple before App Store submission.
- **Screenshots Saved:**
  - [yukdeposu_home_screenshot.png](yukdeposu_home_screenshot.png)
  - [yukdeposu_auth_screenshot.png](yukdeposu_auth_screenshot.png)

## Cross-Repository Relevance
- [WestwoodWay-Food-Delivery-App](../WestwoodWay-Food-Delivery-App/readme.md) (`a8e6199c`) — Multi-sided dispatch marketplace, live GPS tracking, Flutter + backend API patterns.
- [MEP-Maintenance-App-Analysis](../MEP-Maintenance-App-Analysis/readme.md) (`09e8c190`) — Field operator mobile dispatch, live status updates, dual-role workflows, and parallel Flutter team sizing.
- [Dealer-Network-Mobile-App-Plan](../Dealer-Network-Mobile-App-Plan/readme.md) (`aa09b448`) — B2B network mobile app conversion and role-based workflows.
- [Prestashop-Mobile-App-Analysis](../Prestashop-Mobile-App-Analysis/readme.md) (`133f5260`) — Turning an existing live web platform into Android & iOS mobile apps.
- [Smart-Locker-App-Development](../Smart-Locker-App-Development/readme.md) (`be41d16e`) — Logistics/parcel handover, mobile app + backend sync, and verification flows.
- [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`) — LLM assistant integration, prompt routing, and API key security.
- [Cargosent.com](../../CONVERSATIONS/Client-Projects-Delivery/Cargosent.com/readme.md) (`16780f9d`) — Cargo/freight web platform domain context.
- [dacpacifichk.com](../../CONVERSATIONS/Client-Projects-Delivery/dacpacifichk.com/readme.md) (`692b6c8d`) — Logistics SOW and freight operations workflow.
- [Japanese-Warehousing-And-Logistics-Market](../../CONVERSATIONS/Research-And-Market-Intel/Japanese-Warehousing-And-Logistics-Market/readme.md) (`495f5870`) — Logistics/warehouse B2B BA/SOW/FRD/ERD structure and Flutter field app patterns.

## Graphify System & Ecosystem Map
```mermaid
flowchart LR
    YD["Yük Deposu Ecosystem (yukdeposu.com)"] --> WEB_EXIST["Existing Web App (Atoms.dev + React/TanStack + Supabase)"]
    YD --> TRACK_A["Track A: Native Flutter Mobile Apps (Android + iOS) over Existing Supabase"]
    YD --> TRACK_B["Track B: Track A + Driver Mode + AI Activation + Payment / U-ETDS Prep"]
    WEB_EXIST --> SUPA["Supabase Backend (15 Tables, 12 Realtime Channels, Auth, driver-licenses Bucket)"]
    TRACK_A --> SUPA
    TRACK_A --> SHIPPER["Flutter Shipper Flow (Müşteri: Loads, Bids, Contracts, Live Map)"]
    TRACK_A --> CARRIER["Flutter Carrier Flow (Taşıyıcı: Load Board, Bids, Fleet, Background GPS, POD)"]
    TRACK_A --> PUSH["FCM + APNs Native Push + Apple/Google Sign-In"]
    WEB_EXIST --> ADMIN["Web Admin Panel (Müdür, Muhasebe, Yazılım, Pazarlama, Satış)"]
    YD -.->|"Live GPS Dispatch & Flutter"| WW["WestwoodWay (M19)"]
    YD -.->|"Field Dispatch & Parallel Sizing"| MEP["MEP Maintenance (M4)"]
    YD -.->|"Web-to-Mobile App Conversion"| PS["Prestashop Mobile (E3)"]
    YD -.->|"AI Assistant Key & Routing"| AI_E["AI E-Commerce Assistant (E1)"]
    YD -.->|"Logistics & Freight Domain"| CS["Cargosent / DacPacific (CONVERSATIONS)"]
```

## Deliverables
- [yukdeposu_mobile_app_brd_sow.md](yukdeposu_mobile_app_brd_sow.md) — Complete Business Analysis, Live Reverse-Engineering Audit, Feasibility & Architecture Options, Graphify Map, BRD/SOW/FRD, ERD, ASCII Wireframes, 5 User-Type First-Person Flows & Icon-Free Arrow User Stories, `Final Dependencies` Tables, Tech Stack & Contradictions, Parallel Mid-Level Timeline in Working Days, Clarifications, and Ready-to-Send Client Email Reply.

## Version History

### Version 1.0 (2026-12-01) — Initial Reverse-Engineering, BA/SOW/ERD/Wireframes & Client Reply
- **I (Input):** Client inquiry requesting a proposal to convert `https://yukdeposu.com/` ("AI-powered application I've developed") into Android & iOS mobile apps; live Obscura browser audit and JS bundle reverse-engineering (`15` Supabase tables, `12` Realtime channels, `1` storage bucket, Atoms.dev hosting, broken `VITE_AI_API_KEY` handler, marketing-only U-ETDS badge, 404 direct route issue); repository cross-check.
- **M (Mission):** Initialize `BD-QUERIES/yukdeposu.com/`, capture live screenshots, author the complete BA/SOW/FRD/ERD/Wireframes/5-User-Flow/Dependencies/Tech/Timeline/Clarifications/Client-Reply specification, and synchronize `BD-QUERIES/INDEX.md`, OmniRoute memory, and root `readme.md`.
- **E (Execute):**
  - **Task 1:** Created `BD-QUERIES/yukdeposu.com/`, saved `yukdeposu_home_screenshot.png` and `yukdeposu_auth_screenshot.png`, and initialized `BD-QUERIES/yukdeposu.com/readme.md` (`Version 1.0`).
  - **Task 2:** Author `yukdeposu_mobile_app_brd_sow.md` (pending next step).
- **T (Testing):** Verified folder creation, non-empty PNG screenshots (`yukdeposu_home_screenshot.png`, `yukdeposu_auth_screenshot.png`), balanced Mermaid fences, and valid relative links in `readme.md`.

### Version 1.1 (2026-12-01) — Full BA/SOW Specification, Index #64 & Root/Memory Sync Complete
- **I (Input):** Completed `yukdeposu_mobile_app_brd_sow.md`, `BD-QUERIES/INDEX.md` registration (`#64`, `M22`), and OmniRoute persistent memory entry (`yukdeposu-com-2026-12-01-analysis-and-reply-ready`).
- **M (Mission):** Finalize `BD-QUERIES/yukdeposu.com/readme.md` and synchronize root `readme.md` (`Version 2.17`) after full cross-file verification.
- **E (Execute):**
  - Completed `yukdeposu_mobile_app_brd_sow.md` (aligned to BD Query `#64`, 5 user types with first-person scenarios & icon-free arrow stories, 5 `Final Dependencies` tables, ERD, ASCII wireframes, Flutter + Supabase vs. Laravel 13/Livewire vs. Next/Node evaluation, 35–40 WD Track A / 55–68 WD Track B parallel timeline, 8 clarifications, and ready-to-send client reply with no meeting pitch).
  - Updated `BD-QUERIES/INDEX.md` (`64` total queries, `MOBILE (22)`, `M22` + 6 cross-links, row `#64`) and saved OmniRoute memory.
  - Appended `Version 1.1` here and `Version 2.17` in root `readme.md`.
- **T (Testing):** Verified all relative links resolve, Mermaid fences are balanced, arrow flowcharts contain zero icons, OmniRoute memory recalls cleanly, and `Version 1.0` remains untouched.

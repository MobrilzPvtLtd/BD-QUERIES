# Yük Deposu (`yukdeposu.com`) — Mobile App Conversion (Android & iOS)
**Business Analysis, Live Reverse-Engineering Audit, SOW, BRD, FRD, ERD, Wireframes, User Flows, Dependencies, Tech Stack, Parallel Timeline & Client Reply**

- **Client:** Yük Deposu / Benda Endüstriyel Ltd. Şti. (Turkey — Admin Tel: `+90 532 230 00 31`)
- **Live Website Audited:** `https://yukdeposu.com/`
- **Date:** `2026-12-01`
- **Status:** Discovery & Pre-Sales Technical Audit Complete — Clarification / Proposal-Readiness Reply Ready

---

## 1. Repository Relevance & Context Mapping

### 1.1 Is This Lead Previously Tracked?
A full search across [`BD-QUERIES/INDEX.md`](../INDEX.md), [`CONVERSATIONS/INDEX.md`](../../CONVERSATIONS/INDEX.md), root [`readme.md`](../../readme.md), and OmniRoute persistent memory confirmed **no prior folder or conversation** for `yukdeposu.com`. It is registered as **BD Query #64** under `BD-QUERIES/yukdeposu.com/`.

### 1.2 Cross-Repository Relevance (`KRUTKARSHPERSONAL`)
| Related Entry | Link | Shared Pattern / Reuse Value |
|---|---|---|
| WestwoodWay Food Delivery | [WestwoodWay-Food-Delivery-App](../WestwoodWay-Food-Delivery-App/readme.md) | Multi-sided dispatch marketplace, live GPS tracking, Flutter + backend API architecture |
| MEP Maintenance App | [MEP-Maintenance-App-Analysis](../MEP-Maintenance-App-Analysis/readme.md) | Field worker mobile dispatch, live status updates, dual-role mobile + web admin sizing |
| Prestashop Mobile App | [Prestashop-Mobile-App-Analysis](../Prestashop-Mobile-App-Analysis/readme.md) | Converting an existing live web platform into native Android & iOS store apps |
| Dealer Network Mobile App | [Dealer-Network-Mobile-App-Plan](../Dealer-Network-Mobile-App-Plan/readme.md) | B2B trade network mobile app conversion and role-based workflows |
| Smart Locker App | [Smart-Locker-App-Development](../Smart-Locker-App-Development/readme.md) | Parcel/cargo handover verification and real-time mobile notifications |
| AI E-Commerce Assistant | [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) | LLM assistant wiring, prompt routing, and server-side API key security |
| Cargosent.com | [Cargosent.com](../../CONVERSATIONS/Client-Projects-Delivery/Cargosent.com/readme.md) | Cargo/freight logistics web domain patterns |
| DacPacific HK | [dacpacifichk.com](../../CONVERSATIONS/Client-Projects-Delivery/dacpacifichk.com/readme.md) | Logistics SOW and freight operations tracking |
| Japanese Warehousing & Logistics | [Japanese-Warehousing-And-Logistics-Market](../../CONVERSATIONS/Research-And-Market-Intel/Japanese-Warehousing-And-Logistics-Market/readme.md) | Logistics B2B BA/SOW/FRD/ERD standards and Flutter field-operator patterns |

---

## 2. Live Reverse-Engineering Audit (`https://yukdeposu.com/`)

> **Evidence Note:** All facts below were directly observed on `2026-12-01` via live browser navigation (Obscura), HTTP response headers, public Atoms.dev metadata, and static inspection of the production JS bundle (`assets/index-CFnzHouD.js`, `1,588,669` bytes).

### 2.1 What the Client Actually Has Today
1. **Origin & Hosting (`Atoms.dev / MetaGPT X`):**
   - HTTP headers show `mgx-application: 8fb729d6a-1387198.prod-gateway.atoms.dev`, `Via: 1.1 kong/3.9.1`, `Server: nginx/1.29.4`.
   - Public metadata endpoint (`https://atoms.dev/api/v1/public/domains?domain=yukdeposu.com`) confirms: `pricing_plan: "pro20"`, `version: "v18"`, `is_mobile_app: false`, `config.project.mode: "web"`, `agent_mode: "full"`.
   - This explains why the client refers to it as *"this AI-powered application I've developed"*: it was generated via the Atoms.dev AI app builder **and** includes an in-app AI Assistant widget.
2. **Frontend Stack:**
   - React + Vite + TanStack Router / TanStack Start SPA (`index-CFnzHouD.js`) with Tailwind CSS, Leaflet maps, `jsPDF` / `html2pdf` client-side contract PDF generation, and a built-in PWA install prompt (`beforeinstallprompt` + iOS Safari manual "Add to Home Screen" instructions).
   - **Turkish-only UI** (`tr_TR`), supporting 9 transport modes: `Motosiklet`, `Otomobil`, `Kamyonet`, `Minibüs`, `Kamyon`, `Tır`, `Tren`, `Gemi`, `Uçak` (plus vehicle body subtypes like `acik_kasa`, `pickup`, etc.).
3. **Backend & Database (`Supabase`):**
   - Connected directly to **Supabase** (`https://gbbrxujmclzicpatzxnv.supabase.co`).
   - **15 PostgreSQL Tables:** `profiles`, `user_roles`, `role_audit_log`, `custom_departments`, `drivers`, `vehicles`, `load_requests`, `offers`, `assignments`, `contracts`, `live_locations`, `invoices`, `admin_ledger`, `leads`, `push_subscriptions`.
   - **12 Supabase Realtime Channels:** `admin-live-locations`, `admin-vehicles-${id}`, `contract-${id}`, `incoming-offers-${id}`, `load-${id}`, `loads-list`, `loc-${carrier_id}`, `nearby-${id}`, `negotiation-${id}`, `notifications-${id}`, `panel-loc-${id}`, `tasiyici-${id}`.
   - **1 Storage Bucket:** `driver-licenses` (stores carrier-uploaded driver license images).
   - **Auth & Roles:** Email/Password + Google OAuth (`signInWithOAuth({provider: "google"})`), RPC `has_role`, and Manager (`müdür`) approval code flow for Admin registration.
   - **Server Routes / Push:** `/api/broadcast`, `/api/public/notification-push`, `/api/public/vapid-public-key`.
4. **Admin RBAC & Departments:**
   - Hardcoded department presets: `mudur` (Manager — full access), `yazilim` (Software/IT — full access), `muhasebe` (Accounting — `invoices` and `ledger` only), `pazarlama` (Marketing — `overview`, `customers`, `carriers`, `livemap`, `leads`), `satis` (Sales), plus dynamic `custom_departments` stored in Supabase.

### 2.2 Critical Gaps, Bugs & Contradictions Discovered
| # | Finding | Impact on Mobile App Proposal |
|---|---|---|
| 1 | **AI Assistant Handler Is Currently Broken:** Server function `JH` immediately throws `Error("AI API anahtarı bulunamadı — .env dosyasına VITE_AI_API_KEY ekleyin.")`. Also, `VITE_*` is a client-exposed prefix in Vite. | Cannot market/ship a working "AI Assistant" in the mobile apps unless the LLM API key is configured server-side (e.g., Supabase Edge Function or Node/Laravel proxy) and tested. |
| 2 | **U-ETDS Integration Is Marketing-Only:** Homepage hero badge says `"U-ETDS entegrasyonu"`, but zero U-ETDS API code exists in the bundle. | Must clarify if U-ETDS (Turkey Ministry of Transport e-waybill reporting) is required in Phase 1 or Phase 2, because government SOAP/REST integration requires registered company credentials and compliance testing. |
| 3 | **Direct Deep-Link 404 Bug on Web:** Direct GET to `https://yukdeposu.com/auth?mode=register` returns HTTP `404 Not Found` (`nginx/1.29.4`), whereas navigating inside the SPA works. | Indicates Atoms.dev gateway SPA fallback / routing config issue; deep links (`yukdeposu://` / Universal Links) for mobile OAuth callbacks and push notifications must be configured carefully. |
| 4 | **Browser Geolocation & Web Push Fail on Real Phones:** Current carrier tracking uses `navigator.geolocation.watchPosition` in a browser tab and Web Push VAPID. | On Android and especially iOS, browser GPS stops when the driver locks the screen or opens Google Maps/Yandex Navigation, and Web Push is unreliable when Safari/PWA is closed. **This is the strongest real business case for native Flutter apps.** |
| 5 | **No Online Payment Gateway / Escrow:** `invoices` and `admin_ledger` are manual back-office records (`muhasebe`), with no iyzico, PayTR, or Stripe checkout. | Must confirm whether payments stay offline/invoice-based (B2B bank transfer) or require in-app card/escrow integration (iyzico/PayTR in Turkey). |
| 6 | **No Separate Driver (`Sürücü`) Login:** `user_roles` only supports `musteri`, `tasiyici`, `admin`. `drivers` are just static records created by the Carrier (`tasiyici`). | If a fleet company has 10 truck drivers, either the fleet owner shares their own login (security risk + broken per-truck GPS!) or we add a dedicated Driver login/PIN sub-role in Phase 1/2. |
| 7 | **Missing Sign in with Apple:** The web app uses Google OAuth. | **Apple App Store Review Guideline 4.8 strictly rejects** iOS apps that offer Google Sign-In without also offering **Sign in with Apple**. |
| 8 | **Atoms.dev Source Code Ownership:** Web app runs on `prod-gateway.atoms.dev`. | Before starting, the client must confirm they can export the source repository and provide Supabase **Owner/Admin** keys (`SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, RLS policies, database schema). |

---

## 3. Client Intent, Feasibility & Right Architectural Approach

### 3.1 What Does the Client Want?
The client wants to convert their existing AI-assisted Turkish logistics marketplace (`https://yukdeposu.com/`) into **native mobile applications for Android (Google Play) and iOS (Apple App Store)** so shippers (`Müşteri`) and carriers/drivers (`Taşıyıcı`) can post loads, bid, negotiate, sign contracts, receive instant alerts, and share/track live GPS reliably on the road.

### 3.2 Is This Doable?
**Yes — 100% doable, and architecturally well-suited for mobile**, because the backend data model (`Supabase` PostgreSQL + Realtime + Auth + Storage) already exists and decouples cleanly from the React frontend.

### 3.3 Approach Comparison: What Is the RIGHT Approach?
| Approach | Verdict | Why |
|---|---|---|
| **Option 1: WebView / PWA Wrapper (Capacitor / Median / WebView APK)** | **Reject** | Apple App Store frequently rejects thin WebView wrappers (Guideline 4.2 Minimum Functionality). Browser geolocation & Web Push still die in the background on locked phones. |
| **Option 2: Native Flutter Mobile Apps (Android + iOS) Connecting Directly to Existing Supabase + Dedicated Edge/API Proxy (RECOMMENDED)** | **Best Approach** | Reuses all 15 existing Supabase tables, 12 Realtime channels, Auth, and Storage so **web and mobile stay 100% synced in real time**. Adds native background GPS (`foreground service` on Android, `always/when-in-use` background location on iOS), FCM + APNs push notifications, Apple Sign-In, native camera for license/POD capture, and fixes the broken AI assistant via a secure server-side Supabase Edge Function (or lightweight Node/Laravel microservice). |
| **Option 3: Full Backend + Web Rewrite in Laravel 13 + Livewire (or Next.js + Node) + Flutter Apps** | **Only if Client Wants to Leave Atoms.dev/Supabase** | Rebuilding a working 15-table Supabase backend in Laravel 13 or Node adds 25–35 unnecessary days and forces data migration. Only recommended if the client cannot access/export their Supabase project or explicitly wants self-hosted SQL + full Laravel/Livewire Admin Panel ownership. |

---

## 4. Graphify System & Ecosystem Topology

```mermaid
flowchart TB
    subgraph Clients["Client Surfaces"]
        IOS["iOS App (Flutter + APNs + Apple Sign-In)"]
        AND["Android App (Flutter + FCM + Foreground GPS)"]
        WEB_PUB["Public Website & SEO Landing (Existing React / Next.js)"]
        WEB_ADM["Admin Operations Web Panel (Existing React Admin OR Laravel 13 + Livewire)"]
    end

    subgraph Backend["Shared Backend & Data Layer (Supabase + Server Edge)"]
        AUTH["Supabase Auth (Email, Google, Apple, Role Check)"]
        DB["PostgreSQL (15 Core Tables + Mobile Device Tokens & POD Extensions)"]
        RT["Supabase Realtime (Live Offers, Negotiation, Carrier GPS, Notifications)"]
        STR["Supabase Storage (driver-licenses, pod-photos, signed-contracts)"]
        EDGE["Serverless Edge / API Service (AI Assistant LLM Proxy, Push Dispatcher, PDF/U-ETDS)"]
    end

    subgraph ThirdParty["External Services"]
        FCM["Firebase Cloud Messaging / APNs"]
        MAPS["Google Maps / Mapbox / OpenStreetMap Tiles"]
        LLM["OpenAI / Gemini API (Server-Side Key)"]
        PAY["iyzico / PayTR (Optional Phase 2)"]
        UETDS["U-ETDS Gov API (Optional Phase 2)"]
    end

    IOS --> AUTH
    IOS --> DB
    IOS --> RT
    IOS --> STR
    IOS --> EDGE
    AND --> AUTH
    AND --> DB
    AND --> RT
    AND --> STR
    AND --> EDGE
    WEB_PUB --> AUTH
    WEB_PUB --> DB
    WEB_ADM --> AUTH
    WEB_ADM --> DB
    WEB_ADM --> RT
    EDGE --> FCM
    EDGE --> LLM
    EDGE -.-> PAY
    EDGE -.-> UETDS
    IOS --> MAPS
    AND --> MAPS
```

---

## 5. Business Requirements Document (BRD) & Scope of Work (SOW)

### 5.1 Business Objectives
1. Eliminate mobile browser limitations (killed background GPS, missed offer notifications, clunky mobile web tables).
2. Enable **real-time bidirectional marketplace sync** between existing `yukdeposu.com` web users and new Android/iOS app users.
3. Activate and secure the **AI Logistics Assistant** for both Shippers and Carriers (fixing the broken `VITE_AI_API_KEY` server error).
4. Meet **Google Play Store** and **Apple App Store** strict technical & compliance requirements (Sign in with Apple, KVKK/GDPR privacy consent & account deletion, background location disclosure).

### 5.2 SOW — Two Clear Delivery Tracks
- **Track A (Core Mobile Conversion — Recommended MVP):**
  - Single-codebase **Flutter** app for Android & iOS supporting **Müşteri (Shipper)** and **Taşıyıcı (Carrier)** roles (role-based navigation after login).
  - Direct integration with existing **Supabase** (`Auth`, `PostgreSQL`, `Realtime`, `Storage`), plus **Sign in with Apple**, **Account Deletion** (App Store mandate), and **KVKK consent**.
  - Native **FCM + APNs Push Notifications** (replacing Web Push VAPID on mobile, using `push_subscriptions` or a clean `device_tokens` table).
  - Native **Background GPS Tracking** for active carrier jobs (`assigned` / `in_transit`) feeding `live_locations` reliably even when screen-locked.
  - Native Camera/Gallery upload for Carrier Driver Licenses (`driver-licenses`) and Proof of Delivery (recipient confirmation).
  - Secure server-side **AI Assistant** activation (moving LLM API key out of `VITE_*` into Supabase Edge Function / server proxy).
  - In-app **Contract Review, Dual Digital Approval & PDF Download/Share** (via native share sheet).
  - Store build & submission support for Google Play Console and Apple App Store Connect.
- **Track B (Extended Ecosystem — Optional / Phase 2):**
  - Dedicated **Driver (`Sürücü`)** mobile login/PIN mode so fleet owners assign trips directly to a driver's own phone.
  - **iyzico / PayTR** Turkish payment gateway integration & escrow/commission automation.
  - Official **U-ETDS** Ministry of Transport API integration.
  - Full standalone **Laravel 13 + Livewire** Admin & Web migration (only if departing Atoms.dev/Supabase).
- **Explicitly Out of Scope in Track A:**
  - Rebuilding the existing web landing pages or Admin panel (unless Track B is selected).
  - Real-time in-app voice/video calling (native `tel:` dialer handoff is used).
  - U-ETDS government filing and online card payments (unless added in Track B).

---

## 6. Functional Requirements Document (FRD)

### 6.1 Module 1: Authentication, Roles & Store Compliance
- **FR-1.1:** Email + Password Login and Registration with explicit role selection (`musteri` = Shipper, `tasiyici` = Carrier). Note: `admin` self-registration with Manager approval code remains restricted to the Web Admin Auth portal (`/auth/admin`) for mobile security hygiene.
- **FR-1.2:** Google OAuth + **Sign in with Apple** (mandatory for iOS), linking cleanly to `profiles` and `user_roles`.
- **FR-1.3:** Password recovery (`/recovery` equivalent via Supabase reset deep link `yukdeposu://reset-password`).
- **FR-1.4:** In-app **KVKK Privacy Policy**, **Terms**, and **"Delete My Account"** self-service flow (mandatory for Apple & Google store approval).

### 6.2 Module 2: Guest / Public Discovery (Pre-Login)
- **FR-2.1:** Onboarding carousel explaining Yük Deposu's 9 transport modes (`Motosiklet`, `Otomobil`, `Kamyonet`, `Minibüs`, `Kamyon`, `Tır`, `Tren`, `Gemi`, `Uçak`) and dual workflow (`Müşteri` vs `Taşıyıcı`).
- **FR-2.2:** Anonymized/teaser view of open load counts & route corridors (full pickup/delivery addresses remain gated behind login, matching current `yukdeposu.com` privacy rules).
- **FR-2.3:** Lead/Contact inquiry submission (`leads` table) + one-tap Admin Phone call (`+90 532 230 00 31`).

### 6.3 Module 3: Shipper (`Müşteri`) Mobile Flows
- **FR-3.1 (Dashboard `/panel`):** Active load counts (`open`, `assigned`, `in_transit`), pending offers count, active tracking shortcut, and quick-action buttons.
- **FR-3.2 (Create Load `/yeni-ilan`):** Form with Zod-equivalent client validation: `title`, `description`, `weight_kg` (`> 0`, max `100,000`), optional `width_cm`, `height_cm`, `length_cm` (max `10,000`), `vehicle_type`, `pickup_address` (with map pin/autocomplete), `delivery_address` (with map pin/autocomplete). Inserts into `load_requests` with `status: 'open'`.
- **FR-3.3 (My Loads & Incoming Offers `/ilanlarim`, `/gelen-teklifler`):** Real-time stream of incoming carrier bids (`incoming-offers-${userId}`), sort by price/date, view carrier profile, accept/reject/negotiate (`negotiation-${requestId}`), and cancel open loads.
- **FR-3.4 (Contracts `/sozlesmeler`):** Upon accepting an offer, review generated contract terms, tap **Approve (`Onayla`)** (`customer_approved_at`), view dual-signature status (`fully_signed_at`), and download/share PDF.
- **FR-3.5 (Live Map Tracking):** Subscribe to `loc-${assigned_carrier_id}` / `panel-loc-${id}` and render live carrier marker, speed (`km/h`), heading, and last-updated timestamp on native map.
- **FR-3.6 (AI Load Assistant):** Chat interface backed by server-side LLM proxy with Shipper quick prompts (*"Repeat my last load?"*, *"List carriers nearest to pickup"*, *"Recommend vehicle for my cargo dimensions"*) + clickable deep links into Create Load / Load Board.

### 6.4 Module 4: Carrier (`Taşıyıcı`) Mobile Flows
- **FR-4.1 (Open Load Board `/talepler`):** Browse `open` loads with filters (vehicle type, pickup/delivery city/route, weight range, backhaul/return-trip matching) and real-time updates (`loads-list`).
- **FR-4.2 (Submit & Manage Bids `/tekliflerim`):** Place bid price + optional note (`offers`), track `pending` / `accepted` / `rejected` / `withdrawn`, withdraw or revise bid during negotiation (`negotiation-${requestId}`).
- **FR-4.3 (Carrier Card, Fleet & Drivers `/tasiyici`):**
  - CRUD `vehicles` (`plate`, `brand_model`, `load_length_cm`, `load_width_cm`, `load_height_cm`, `load_capacity_kg`).
  - CRUD `drivers` (`full_name`, `phone`, `license_no`, `license_image_url` uploaded via native camera/gallery to Supabase `driver-licenses` bucket).
  - Manage `assignments` linking won `load_requests` to specific `vehicle_id` and `driver_id`.
- **FR-4.4 (Background Live Location Sharing `/konum`):** Persistent foreground service notification (*"Yük Deposu: Canlı konum paylaşılıyor"*) writing `latitude`, `longitude`, `speed_kmh`, `heading`, `updated_at` to `live_locations` at configurable battery-safe intervals (e.g., every 10–15 seconds or 50 meters moved) while job is `assigned` / `in_transit`.
- **FR-4.5 (Contracts & Delivery Completion):** Dual-approve contract (`carrier_approved_at`), start transit (`in_transit`), and record delivery handover (`recipient_name`, `recipient_phone`, `recipient_role`, `delivered_at`, plus optional POD photo in mobile extension) marking load `completed`.
- **FR-4.6 (AI Carrier Assistant):** Chat interface with Carrier quick prompts (*"List open loads near my location"*, *"Calculate route for my current job"*, *"Any new loads matching my truck capacity?"*).

### 6.5 Module 5: Native Notifications & Deep Linking
- **FR-5.1:** Register FCM (Android) and APNs (iOS) device tokens on login; trigger push notifications on new offer, offer accepted, contract ready for signature, load assigned, and status updates.
- **FR-5.2:** Tapping a notification deep-links directly to the exact load, negotiation screen, or contract.

### 6.6 Module 6: Admin Web Panel (Existing / Retained on Web)
- **FR-6.1:** Department-scoped access (`mudur`, `yazilim`, `muhasebe`, `pazarlama`, `satis`, `custom_departments`) enforced via Supabase RLS and `has_role`.
- **FR-6.2:** Modules: Overview (`/admin`), Live Fleet Map (`/admin/canli-harita`), Carriers (`/admin/tasiyicilar`), Customers (`/admin/musteriler`), Invoices (`/admin/faturalar`), Cashbox/Ledger (`/admin/kasa`), Audit Log (`/admin/denetim`), Domain Config (`/admin/alan-adi`), Contact Leads (`/admin/lead-talepleri`).

---

## 7. Entity Relationship Diagram (ERD)

*(Grounded directly in the 15 observed Supabase tables, plus 2 recommended mobile-readiness extensions marked `[MOBILE EXT]`.)*

```mermaid
erDiagram
    PROFILES ||--o{ USER_ROLES : has
    PROFILES ||--o{ VEHICLES : owns_as_carrier
    PROFILES ||--o{ DRIVERS : employs_as_carrier
    PROFILES ||--o{ LOAD_REQUESTS : creates_as_customer
    PROFILES ||--o{ OFFERS : submits_as_carrier
    PROFILES ||--o{ LIVE_LOCATIONS : broadcasts
    PROFILES ||--o{ PUSH_SUBSCRIPTIONS : registers_web
    PROFILES ||--o{ DEVICE_TOKENS : registers_mobile
    LOAD_REQUESTS ||--o{ OFFERS : receives
    LOAD_REQUESTS ||--o| ASSIGNMENTS : has_dispatch
    VEHICLES ||--o{ ASSIGNMENTS : assigned_to
    DRIVERS ||--o{ ASSIGNMENTS : assigned_to
    LOAD_REQUESTS ||--o| CONTRACTS : generates
    LOAD_REQUESTS ||--o{ INVOICES : billed_by
    PROFILES ||--o{ ADMIN_LEDGER : settles_with
    LOAD_REQUESTS ||--o{ POD_RECORDS : verified_by
    CUSTOM_DEPARTMENTS ||--o{ PROFILES : scopes_admin
    PROFILES ||--o{ ROLE_AUDIT_LOG : audited_in

    PROFILES {
        uuid id PK
        text full_name
        text phone
        text department
        timestamptz created_at
    }
    USER_ROLES {
        uuid id PK
        uuid user_id FK
        text role "musteri | tasiyici | admin"
    }
    LOAD_REQUESTS {
        uuid id PK
        uuid customer_id FK
        uuid assigned_carrier_id FK
        text title
        text description
        numeric weight_kg
        numeric width_cm
        numeric height_cm
        numeric length_cm
        text vehicle_type
        text pickup_address
        text delivery_address
        text status "open | assigned | in_transit | completed | cancelled"
        text recipient_name
        text recipient_phone
        text recipient_role
        timestamptz delivered_at
        timestamptz created_at
    }
    OFFERS {
        uuid id PK
        uuid request_id FK
        uuid carrier_id FK
        numeric price
        text status "pending | accepted | rejected | withdrawn"
        timestamptz created_at
    }
    VEHICLES {
        uuid id PK
        uuid carrier_id FK
        text plate
        text brand_model
        numeric load_length_cm
        numeric load_width_cm
        numeric load_height_cm
        numeric load_capacity_kg
    }
    DRIVERS {
        uuid id PK
        uuid carrier_id FK
        uuid auth_user_id "MOBILE EXT optional"
        text full_name
        text phone
        text license_no
        text license_image_url
    }
    ASSIGNMENTS {
        uuid id PK
        uuid request_id FK
        uuid carrier_id FK
        uuid vehicle_id FK
        uuid driver_id FK
    }
    CONTRACTS {
        uuid id PK
        uuid request_id FK
        uuid customer_id FK
        uuid carrier_id FK
        numeric price
        timestamptz customer_approved_at
        timestamptz carrier_approved_at
        timestamptz fully_signed_at
        timestamptz created_at
    }
    LIVE_LOCATIONS {
        uuid carrier_id PK
        double precision latitude
        double precision longitude
        double precision speed_kmh
        double precision heading
        timestamptz updated_at
    }
    INVOICES {
        uuid id PK
        uuid request_id FK
        uuid customer_id FK
        uuid carrier_id FK
        numeric amount
        text source
        text notes
        timestamptz issued_at
    }
    ADMIN_LEDGER {
        uuid id PK
        uuid carrier_id FK
        numeric amount
        timestamptz created_at
    }
    LEADS {
        uuid id PK
        text full_name
        text phone
        text email
        text message
        text status
        timestamptz created_at
    }
    PUSH_SUBSCRIPTIONS {
        uuid id PK
        uuid user_id FK
        text endpoint
        text p256dh
        text auth
        timestamptz last_seen_at
    }
    DEVICE_TOKENS {
        uuid id PK "MOBILE EXT"
        uuid user_id FK
        text platform "android | ios"
        text fcm_token
        timestamptz updated_at
    }
    POD_RECORDS {
        uuid id PK "MOBILE EXT"
        uuid request_id FK
        text photo_url
        text signature_url
        timestamptz captured_at
    }
```

---

## 8. ASCII Wireframes (Core Mobile & Web Admin Screens)

### 8.1 Mobile Auth & Role Selection (Flutter)
```text
+-----------------------------------+
|           YUK DEPOSU              |
|   Turkiye'nin Lojistik Agi        |
|                                   |
|  [ Giris Yap ]   [ Kayit Ol ]     |
|-----------------------------------|
|  Ad Soyad:  [                   ] |
|  E-posta:   [                   ] |
|  Telefon:   [ +90 5XX XXX XX XX ] |
|  Sifre:     [                   ] |
|                                   |
|  Hesap Turu Secin:                |
|  (o) Musteri (Yuk Gonderen)       |
|  ( ) Tasiyici (Nakliyeci / Filo)  |
|                                   |
|  [x] KVKK & Kullanim Kosullari    |
|                                   |
|  [        KAYIT OL             ]  |
|                                   |
|  --- veya ---                     |
|  [ G  Google ile Devam Et      ]  |
|  [ A  Apple ile Giris Yap      ]  |
+-----------------------------------+
```

### 8.2 Shipper (`Müşteri`) — Dashboard, Create Load & Live Tracking
```text
+-----------------------------------+    +-----------------------------------+
| YUK DEPOSU        [AI] [Bell (2)] |    | Canli Takip: #YD-1042             |
| Merhaba, Ahmet Bey                |    | [<- Geri]       Durum: YOLDA      |
|-----------------------------------|    |-----------------------------------|
| +---------------+ +-------------+ |    |  +-----------------------------+  |
| | Acik Ilan: 3  | | Yolda: 1    | |    |  |    [MAP: Istanbul -> Ankara] |  |
| +---------------+ +-------------+ |    |  |      (Truck Icon) 84 km/h   |  |
|                                   |    |  |      Son guncelleme: 4 sn   |  |
| [ + Yeni Yuk Ilani Olustur ]      |    |  +-----------------------------+  |
|                                   |    |                                   |
| Gelen Son Teklifler:              |    |  Tasiyici: Anadolu Nakliyat       |
| --------------------------------- |    |  Arac: 34 ABC 123 (Tir)           |
| #YD-1042 | Istanbul -> Ankara     |    |  Surucu: Mehmet Yilmaz            |
| Anadolu Nakliyat  | 28.500 TL     |    |  [ Ara: +90 532... ]              |
| [ Incele ]  [ Kabul Et ]          |    |                                   |
|                                   |    |  Sozlesme: Iki Tarafli Onayli     |
| [Panel] [Ilanlar] [Teklif] [AI]   |    |  [ PDF Sozlesmeyi Indir / Paylas ]|
+-----------------------------------+    +-----------------------------------+
```

### 8.3 Carrier (`Taşıyıcı`) — Load Board, Fleet/Drivers & Background GPS
```text
+-----------------------------------+    +-----------------------------------+
| Acik Yuk Talepleri   [Filtre] [AI]|    | Aktif Is & Canli Konum          |
| [Arac: Tumu v] [Sehir: Istanbul v]|    | #YD-1042 | 12.000 kg | Tir        |
|-----------------------------------|    |-----------------------------------|
| #YD-1045 | Bursa -> Izmir         |    |  Canli Konum Paylasimi: [ ON ]    |
| 4.500 kg | Kamyon | 2 Teklif      |    |  (Arka planda aktif - 82 km/h)    |
| [ Detay & Teklif Ver ]            |    |                                   |
|                                   |    |  Atanan Arac: [ 34 ABC 123 v ]    |
| #YD-1048 | Gebze -> Konya         |    |  Atanan Surucu: [ Mehmet Y. v ]   |
| 1.200 kg | Kamyonet | 0 Teklif    |    |                                   |
| [ Detay & Teklif Ver ]            |    |  Teslimat Tamamlama (POD):        |
|                                   |    |  Alici Ad Soyad: [              ] |
|                                   |    |  Alici Tel:      [              ] |
|                                   |    |  [ Kamera: Teslim Fişi Cek ]      |
| [Talepler][Teklif][Filo][Konum]   |    |  [ Teslimati Tamamla ]            |
+-----------------------------------+    +-----------------------------------+
```

### 8.4 Admin Operations Web Panel (Department-Scoped)
```text
+------------------------------------------------------------------------+
| YUK DEPOSU ADMIN    Departman: [Mudur - Tam Yetki]    [Cikis]          |
|------------------------------------------------------------------------|
| [Genel Bakis] [Canli Harita] [Tasiyicilar] [Musteriler] [Faturalar]    |
| [Kasa/Ledger] [Denetim Logu] [Alan Adi]    [Iletisim Talepleri]        |
|------------------------------------------------------------------------|
| KPIs:  Aktif Arac: 48  | Acik Yuk: 112 | Aylik Kasa: 485.000 TL        |
|------------------------------------------------------------------------|
| Canli Filo Haritasi (All active trucks on Turkey map)                  |
| [ Istanbul: 18 ]  [ Ankara: 11 ]  [ Izmir: 9 ]  [ Mersin: 10 ]         |
|------------------------------------------------------------------------|
| Son Faturalar / Kasa Hareketleri:                                      |
| #INV-881 | Anadolu Nakliyat | 4.200 TL | Kesildi | [PDF]               |
+------------------------------------------------------------------------+
```

---

## 9. Detailed User Flows, Arrow Flowcharts, Assumptions & Final Dependencies

*(Strictly text-and-arrow flowcharts with ZERO icons, written clearly so junior/mid-level frontend and backend engineers can implement directly.)*

---

### 9.1 User Type 1: Guest / Public Visitor (`Ziyaretçi`)
- **Primary Interface:** Existing Website (`yukdeposu.com`) + Mobile App Pre-Login Onboarding

#### 1. First-Person Case Scenario
> "I am Kerem, a logistics coordinator at a small factory in Bursa checking out Yük Deposu for the first time after seeing it online. I download the Yük Deposu app from the Google Play Store or App Store and open it.
>
> First, I see a short onboarding screen showing the 9 supported transport modes (from Motorcycle and Van up to Truck, Train, Ship, and Plane) and explaining how Shippers and Carriers work. I tap 'Browse Open Loads' before creating an account. The app shows me high-level summary cards and corridor counts, and clearly tells me that exact pickup/delivery street addresses are hidden until I sign in to protect customer privacy.
>
> Before signing up, I tap 'Contact Us' from the footer or menu, enter my name, phone number, and message asking about fleet onboarding, and submit the form. A confirmation message appears, and my inquiry lands in the Admin Lead Queue (`leads` table). Finally, I tap 'Register Free', pick my role ('Müşteri' or 'Taşıyıcı'), accept the KVKK privacy notice, and create my account."

#### 2. Simple Arrow-Based Flowchart / User Story
```text
Open App or Website -> View Landing & 9 Transport Modes -> Tap Browse Open Loads -> View Anonymized Load Teaser -> Hit Privacy Gate (Full Addresses Hidden) -> Option A: Tap Contact Us -> Enter Name + Phone/Email + Message -> Submit to Leads Table -> Confirmation Shown | Option B: Tap Register -> Select Role (Musteri or Tasiyici) -> Accept KVKK -> Complete Sign Up
```

#### 3. Assumptions & Success Criteria
- **Registration & Privacy:** Exact pickup/delivery addresses and contact details are never returned to unauthenticated clients (enforced by Supabase RLS).
- **Contact Form Validation:** Full name (`min 2 chars`) plus at least one of `phone` or `email` is required before inserting into `leads`.
- **Success Criteria:** App launches to onboarding in under 2 seconds; guest lead submissions appear in `/admin/lead-talepleri` immediately.

#### 4. Final Dependencies
| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Existing brand logo, Turkish copy, KVKK privacy policy & Terms URLs | Client (`Yük Deposu / Benda Endüstriyel Ltd. Şti.`) |
| Supabase `leads` table insert RLS policy for anonymous users | Client / Backend Developer |
| Mobile onboarding UI screens & guest teaser API binding | Development Team (Flutter App Developer) |

---

### 9.2 User Type 2: Shipper / Load Owner (`Müşteri`)
- **Primary Interface:** Mobile App (Flutter — Android & iOS) + Optional Web Portal (`yukdeposu.com`)

#### 1. First-Person Case Scenario
> "I am Ayşe, an export manager in Istanbul who needs a TIR (`Tır`) to move 18,000 kg of packaged textiles to Ankara tomorrow. I open the Yük Deposu mobile app and sign in with my email/password (or Google / Apple Sign-In).
>
> My Dashboard shows my open listings, active shipments in transit, and pending offer count. I tap '+ Create New Load', type the title '18 Ton Tekstil Yuklemesi', enter weight `18000` kg, optional pallet dimensions (length, width, height in cm), select vehicle type `Tır`, and enter pickup and delivery addresses using the map picker. I tap 'Publish Load', and the listing goes live in `load_requests` with status `open`.
>
> If I am unsure what truck size fits 24 Euro pallets, I open the in-app AI Assistant tab and tap the prompt 'Show vehicles matching my load dimensions'. The AI Assistant queries the server proxy and recommends `Tır` with a direct link to pre-fill my form.
>
> Within minutes, my phone receives a push notification: 'New Offer Received: 28,500 TL from Anadolu Nakliyat'. I tap the notification, land directly on my Negotiation screen (`negotiation-<id>`), compare 4 carrier bids sorted from lowest price up, and tap 'Accept Offer' on Anadolu Nakliyat. The load status changes to `assigned`, a digital contract record is created in `contracts`, and I review the terms and tap 'Approve Contract'. Once the carrier also approves, `fully_signed_at` is stamped and I tap 'Download / Share PDF' to save the signed agreement.
>
> Next morning, I open 'Live Tracking' on my Dashboard. The map streams the carrier's live coordinates, speed in km/h, and heading from `live_locations` in real time until the carrier completes delivery."

#### 2. Simple Arrow-Based Flowchart / User Story
```text
Login (Email / Google / Apple) -> Shipper Dashboard -> Tap Create New Load -> Enter Title + Weight + Dimensions + Vehicle Type + Pickup/Delivery Addresses -> Publish Load (Status: Open) -> Receive Push Alert on New Offer -> Open Negotiation Screen -> Compare Sorted Bids -> Accept Best Offer (Status: Assigned) -> Review Generated Contract -> Tap Approve Contract -> Wait for Carrier Approval -> Download Signed PDF -> Open Live Map -> Track Real-Time Carrier GPS Until Status Completed
```

**AI Assistant Sub-Flow:**
```text
Tap AI Assistant -> Select Quick Prompt or Type Question -> Mobile App Calls Server AI Proxy -> LLM Evaluates Load Specs & Catalog -> Returns Text + Deep Link -> Tap Deep Link to Pre-Fill New Load Form
```

#### 3. Assumptions & Success Criteria
- **Role Enforcement:** Only users with `user_roles.role = 'musteri'` can insert `load_requests` or accept incoming offers.
- **No Online Card Checkout in Track A:** Agreed freight price is recorded on `contracts` and settled off-app/by invoice unless Track B adds iyzico/PayTR.
- **Success Criteria:** Push notification arrives within 5 seconds of a new offer; live map updates carrier position smoothly every 10–15 seconds without manual refresh; signed PDF generates cleanly with Turkish characters (`ğ, ü, ş, ı, ö, ç`).

#### 4. Final Dependencies
| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Supabase project access (`SUPABASE_URL`, `ANON_KEY`, `SERVICE_ROLE_KEY`) & RLS rules | Client |
| Google Cloud OAuth Client IDs (Android/iOS) & Apple Developer Sign-In Key | Client (with Dev Team configuration) |
| Server-side LLM API key (OpenAI / Gemini) to fix broken AI handler | Client (API billing account) & Backend Developer (Edge proxy) |
| Google Maps / Mapbox API key for native address autocomplete & tracking map | Client (billing) & Development Team |
| Firebase (`google-services.json`) & Apple Push (`APNs .p8` key) | Client / Development Team |
| Flutter Shipper UI, PDF viewer/share, Realtime bid & map integration | Development Team (Flutter App Developer) |

---

### 9.3 User Type 3: Carrier / Fleet Owner (`Taşıyıcı`)
- **Primary Interface:** Mobile App (Flutter — Android & iOS) + Optional Web Portal

#### 1. First-Person Case Scenario
> "I am Hasan, owner of a 6-truck transport company in Kocaeli. I sign in to the Yük Deposu mobile app using my Carrier account.
>
> First, I open 'My Carrier Card' (`/tasiyici`) to keep my fleet ready. Under Vehicles, I add a new truck with plate `41 HSN 09`, brand/model `Mercedes Actros`, interior dimensions, and `24000` kg capacity. Under Drivers, I add my driver Ali Demir, enter his phone and license number, snap a clear photo of his driver's license using my phone camera, and upload it directly to the `driver-licenses` bucket.
>
> Next, I tap 'Open Load Requests' (`/talepler`). I filter loads by vehicle type `Tır` and city `Gebze -> Ankara` to find a return trip so my truck does not run empty. I open a matching load, check its weight and addresses, optionally ask the AI Assistant 'Any new loads matching my truck capacity?', and submit a bid of `26,000 TL`.
>
> When the shipper accepts my bid, I get a push alert. I open 'My Bids' / 'Contracts', review the contract, and tap 'Approve Contract' so `fully_signed_at` is completed. Under Assignments, I assign plate `41 HSN 09` and driver Ali Demir to this job. When pickup begins, I toggle 'Share Live Location' ON. Even when I switch to Google Maps for turn-by-turn directions or lock my phone screen, the Flutter background service continues updating `live_locations` reliably. Upon reaching Ankara, I enter the recipient's name, phone, and role (e.g., Warehouse Receiver), snap a Proof of Delivery photo, and tap 'Mark Delivered' (`completed`)."

#### 2. Simple Arrow-Based Flowchart / User Story
```text
Login as Carrier -> Open Carrier Card -> Add/Update Vehicles & Capacity -> Add Driver + Capture License Photo -> Upload to Driver-Licenses Bucket -> Browse Open Load Board -> Filter by Vehicle Type & Route -> Tap Load Detail -> Submit Bid Price -> Receive Offer-Accepted Push Alert -> Approve Digital Contract -> Assign Vehicle & Driver -> Toggle Background Live GPS ON -> Transit with Screen Locked / Navigation Open -> Enter Recipient Name + Phone + Role + POD Photo -> Tap Mark Delivered (Status: Completed)
```

#### 3. Assumptions & Success Criteria
- **Fleet Verification:** Carriers can register freely in Track A, OR if Client requires Admin vetting before bidding, an `is_verified` gate must be added in `profiles`. (Assumed self-serve registration in Track A matching live web behavior, with Admin able to review via `/admin/tasiyicilar`).
- **Background GPS Disclosure:** Google Play and Apple App Store require prominent in-app disclosure explaining why background location is collected before prompting OS permission.
- **Success Criteria:** Background GPS continues running for 8+ hours of driving with <8% hourly battery drain; camera upload compresses license/POD photos under 1 MB before uploading to Supabase Storage.

#### 4. Final Dependencies
| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Supabase `vehicles`, `drivers`, `assignments`, `offers`, `live_locations` RLS & Storage policies | Client / Backend Developer |
| Native background location service & battery-safe geofence/interval tuning | Development Team (Flutter App Developer) |
| POD photo storage bucket (`pod-records`) & `delivered_at` schema extension | Backend Developer (Client Supabase approval) |
| Turkish carrier verification policy (self-serve vs. K1/SRC document approval) | Client |

---

### 9.4 User Type 4: Driver / Field Operator (`Sürücü` — Proposed Mobile Sub-Role, Track B)
- **Primary Interface:** Mobile App (Flutter — Simplified Driver Mode)

> **BA Note:** In the current live database, `drivers` exist only as records owned by a `Taşıyıcı`, with **no separate driver login**. Below is the exact user flow if the client confirms drivers need their own mobile access instead of sharing the fleet owner's login.

#### 1. First-Person Case Scenario
> "I am Ali, a truck driver employed by Hasan's fleet. I do not negotiate prices or see company invoices. Hasan adds my phone number under his Drivers tab and generates an invite code for me.
>
> I install the Yük Deposu app, tap 'Driver Login', enter my phone number + OTP or PIN, and see only the trips assigned to me (`assignments.driver_id = my_driver_id`). I tap my active Ankara job, see the pickup address, shipper contact button, and delivery address. I tap 'Start Trip' (turning on background GPS and switching load status to `in_transit`), drive using my navigation app, and at destination I enter the receiver's name, phone, role, and snap a delivery photo to close the trip."

#### 2. Simple Arrow-Based Flowchart / User Story
```text
Fleet Owner Creates Driver & Sends Invite Code -> Driver Opens App -> Tap Driver Login (Phone + PIN/OTP) -> View Only Assigned Trips -> Tap Start Trip -> Background GPS Activated (Status: In Transit) -> Navigate & Deliver -> Capture Recipient Name + Phone + Role + POD Photo -> Tap Complete Delivery (Status: Completed) -> Fleet Owner & Shipper Notified
```

#### 3. Assumptions & Success Criteria
- **Security Isolation:** Drivers cannot view bid prices, contracts, other fleet jobs, or company revenue.
- **Offline Queue:** If the driver delivers in a low-signal industrial zone, the POD timestamp, GPS coordinates, and photo queue locally in SQLite/Hive and auto-sync when 4G returns.

#### 4. Final Dependencies
| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Confirmation of whether Drivers get separate logins (`driver` role) vs. Fleet Owner sharing login | Client |
| SMS OTP provider (e.g., Netgsm / Twilio / Supabase Phone Auth) for driver phone login | Third-Party Service (Client account) |
| `drivers.auth_user_id` column + driver-scoped RLS policies | Backend Developer |
| Simplified Driver Mode UI & offline POD sync queue | Development Team (Flutter App Developer) |

---

### 9.5 User Type 5: Admin / Internal Department Staff (`Yönetici — Müdür, Yazılım, Muhasebe, Pazarlama, Satış`)
- **Primary Interface:** Web Admin Panel (`yukdeposu.com/admin/*`) — **Keep on Web (Do Not Force Into Mobile App)**

#### 1. First-Person Case Scenario
> "I am Zeynep, Finance Lead (`muhasebe` department) at Benda Endüstriyel Ltd. Şti., and Murat is our General Manager (`mudur`).
>
> When a new staff member registers via `/auth/admin`, the system sends an approval code to Murat (`müdür`), who verifies and activates their role, logging the change in `role_audit_log`. When I log in on my desktop browser, my sidebar automatically restricts me to `Faturalar` (`/admin/faturalar`) and `Kasa` (`/admin/kasa`)—I cannot touch system settings or software logs (`yazilim`).
>
> Murat (`mudur`), however, sees all sections: he monitors every active carrier across Turkey on `/admin/canli-harita`, inspects new contact inquiries on `/admin/lead-talepleri`, reviews customer/carrier lifetime stats, creates custom departments via `custom_departments`, and audits role changes on `/admin/denetim`. Meanwhile, I issue invoices in `invoices` linked to `request_id` and reconcile carrier settlements in `admin_ledger`."

#### 2. Simple Arrow-Based Flowchart / User Story
```text
Staff Registers on /auth/admin -> Manager Receives Approval Code -> Staff Enters Code & Logs In -> System Checks user_roles + Department (mudur / muhasebe / yazilim / pazarlama / satis / custom) -> Load Scoped Admin Sidebar -> Manager Monitors Live Fleet Map + Leads + Customers + Carriers + Audit Log -> Finance Staff Issues Invoices + Updates Admin Ledger -> All Role Changes Recorded in role_audit_log
```

#### 3. Assumptions & Success Criteria
- **Web-First Ergonomics:** Multi-column financial tables, Turkey-wide live fleet maps, audit logs, and custom department builders belong on a desktop Web Admin Panel—not crammed onto a 6-inch mobile phone screen.
- **Auditability:** Every role assignment or department change writes an immutable row to `role_audit_log`.

#### 4. Final Dependencies
| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Existing Web Admin source repo (Atoms.dev export) & department rules | Client |
| Admin notification / approval-code SMTP or email delivery config | Client / Backend Developer |
| Any new mobile-related admin controls (e.g., carrier KYC approval, POD photo viewer, push broadcast) | Development Team (Frontend/Backend Developer) |

---

## 10. Platform & Technology Stack Evaluation (With Candid Contradictions)

### 10.1 Recommended Platform per User Type
| User Type | Recommended Platform | Rationale |
|---|---|---|
| **Guest / Public Visitor** | **Existing Website** (`yukdeposu.com`) + Light Mobile Onboarding | SEO, Google search discovery, and zero-install lead capture stay on Web; app stores get a clean pre-login preview. |
| **Müşteri (Shipper)** | **Mobile App (Android + iOS)** + Existing Web Sync | Instant push notifications for bids, quick load creation, on-the-go contract approval, and live map tracking. |
| **Taşıyıcı (Carrier)** | **Mobile App (Android + iOS)** + Existing Web Sync | Must have native background GPS, instant load-board bid alerts, and native camera for license/POD capture. |
| **Sürücü (Driver — Track B)** | **Mobile App (Android + iOS — Driver Mode)** | Drivers live in cab phones all day; web browsers cannot reliably stream GPS in the background. |
| **Admin / Department Staff** | **Web Panel (Desktop)** | Managing Turkey-wide live maps, invoices, ledgers (`kasa`), audit logs, and custom departments is far faster and safer on desktop web. |

### 10.2 Recommended Technology Stack
1. **Mobile Apps (Android & iOS): Flutter (Dart) — Strongly Recommended First Choice**
   - Single codebase compiles natively to ARM64 for both **Android (APK/AAB)** and **iOS (IPA)**.
   - Official `supabase_flutter` SDK directly connects to the client's existing Supabase Auth, PostgreSQL, Realtime WebSockets, and Storage—zero duplicated API layer needed for standard CRUD.
   - Mature plugins for native background GPS (`flutter_background_geolocation` / `geolocator` + `flutter_foreground_task`), FCM + APNs push (`firebase_messaging`), Sign in with Apple (`sign_in_with_apple`), native camera (`image_picker` + compression), and Turkish-safe PDF rendering/sharing (`printing` / `pdf` / `open_filex`).
2. **Backend & Web Panel: Keep Existing Supabase + Fix/Extend Server Layer (vs. Laravel 13 + Livewire / Next.js + Node)**
   - **Track A (Recommended):** Keep **Supabase** (`PostgreSQL + Realtime + Auth + Storage`) as the single source of truth, and deploy **Supabase Edge Functions (Deno/TypeScript)** or a thin **Node.js** API service for:
     1. Secure server-side **AI Assistant** proxy (fixing the broken `VITE_AI_API_KEY` error).
     2. Automated **FCM/APNs Push Dispatcher** triggered by DB webhooks/inserts on `offers`, `contracts`, and `load_requests`.
     3. Existing **TanStack/React Web App** (fix the nginx SPA 404 fallback!).
   - **When to Choose Laravel 13 + Livewire OR Next.js + Node:**
     - **Choose Laravel 13 + Livewire** ONLY if the client wants to **migrate off Atoms.dev/Supabase** into a self-hosted full-ownership Admin Panel + REST API (Laravel Sanctum/Reverb + Livewire handles `faturalar`, `kasa`, `denetim`, and carrier KYC approvals super cleanly, though it adds ~25–30 days to rebuild existing Supabase tables/UI).
     - **Choose React / Next.js + Node.js** ONLY if the client wants to replace the Atoms.dev React/TanStack frontend with a self-hosted SEO-first Next.js web app + Node API while keeping or migrating PostgreSQL.

### 10.3 Candid Contradictions (Where We Advise Against Common Mistakes)
1. **Contradiction #1 — "Just wrap `yukdeposu.com` in a WebView app to save money":** *Do not do this.* Apple routinely rejects WebView wrappers under Guideline 4.2, and a WebView does NOT solve background GPS tracking or reliable iOS push notifications—the two primary operational reasons a logistics platform needs a mobile app.
2. **Contradiction #2 — "Our app is already AI-powered":** Live bundle inspection proves the AI Assistant currently throws `"AI API anahtarı bulunamadı — .env dosyasına VITE_AI_API_KEY ekleyin."` Furthermore, storing an LLM key under a `VITE_` client variable would expose the client's paid API key to anyone inspecting the browser bundle. We must move it to a secure server/Edge function and wire real tool/context queries (nearest loads, vehicle capacity matching).
3. **Contradiction #3 — "Rebuilding the backend in Laravel/Node first":** Unless Atoms.dev locks the client out of exporting/accessing their Supabase project, rebuilding 15 working tables + 12 Realtime channels in Laravel or Node wastes budget and creates data-sync headaches between web and mobile. Keep Supabase as the shared core for Track A.
4. **Contradiction #4 — "Team Bottleneck Warning":** With **1 Frontend/Backend developer + 1 Flutter app developer + 1 part-time QA + 1 part-time PM**, Track A fits cleanly in parallel because the backend work is focused on Supabase Edge Functions, Push triggers, AI proxy, and web fixes while the Flutter dev builds the mobile screens. However, if the client asks for **Track B** (full Laravel/Next rebuild + iyzico + U-ETDS + Driver App + Mobile App), **1 Frontend/Backend developer becomes a hard serial bottleneck**, pushing delivery past 60 working days.

---

## 11. Assumptions & Guesses Made (Explicit Transparency)
1. **Source & Supabase Access:** Assumed the client owns the Supabase project (`gbbrxujmclzicpatzxnv.supabase.co`) and can grant Admin/API access plus export the Atoms.dev web repo.
2. **Language:** Assumed Phase 1 mobile apps are **Turkish-only** (`tr_TR`), matching the live site (English localization can be added via `.arb` files if requested).
3. **Payment Model:** Assumed freight settlements remain **invoice / bank-transfer based** (matching current `invoices` & `admin_ledger` tables) with no in-app iyzico/PayTR escrow in Track A.
4. **U-ETDS:** Assumed `"U-ETDS entegrasyonu"` on the homepage is currently informational/planned and actual Turkish Ministry of Transport API filing is **Phase 2 (Track B)**.
5. **Driver vs. Carrier Accounts:** Assumed Carriers (`Taşıyıcı`) use their own account on mobile in Track A, while a separate PIN-based Driver (`Sürücü`) mode is scoped cleanly as an add-on / Track B option.
6. **App Store Accounts:** Assumed the client will register their own **Google Play Console** (\$25 one-time) and **Apple Developer Program** (\$99/year D-U-N-S verified company account for Benda Endüstriyel Ltd. Şti.).

---

## 12. Approximate Parallel Timeline in Working Days

**Team Composition (Mid-Level):**
- `1` Full-Stack (Frontend & Backend) Developer (Supabase Edge Functions, Push Webhook Pipeline, AI Proxy, Web/Admin Fixes, Deep Links)
- `1` Mobile App Developer (Flutter — Android & iOS)
- `1` Part-Time QA Tester (Manual, Device Matrix, Background GPS Field Testing, Regression)
- `1` Part-Time Project Manager (Sprint Planning, Client UAT, Store Submission Coordination)

### 12.1 Track A: Native Flutter Android & iOS Apps Over Existing Supabase + Backend/AI/Push Fixes
| Sprint / Phase | Duration (Working Days) | Backend / Web Dev (Parallel) | Flutter App Dev (Parallel) | QA & PM (Parallel) |
|---|---:|---|---|---|
| **Phase 1: Discovery, Supabase Audit & Setup** | **Days 1–5** (5d) | Audit 15 Supabase tables, RLS policies, export Atoms.dev config, fix nginx 404 fallback, configure Apple/Google OAuth & deep links | Scaffold Flutter project, clean architecture, Turkish localization, `supabase_flutter` auth, theme matching `#1E3A8A` brand | Test plan, Figma/wireframe sign-off, store account verification |
| **Phase 2: Core Auth, Onboarding, Guest & Shipper (`Müşteri`) Flows** | **Days 6–15** (10d) | Build `device_tokens` schema, server-side AI Assistant Edge Function (secure key + load/vehicle DB context), push trigger webhooks | Onboarding, KVKK & Account Deletion, Auth (Email/Google/Apple), Shipper Dashboard, Create Load, My Loads, Incoming Offers & Realtime Negotiation | Functional QA on Auth, Create Load validation, AI prompt responses |
| **Phase 3: Carrier (`Taşıyıcı`), Fleet, Contracts & Background GPS** | **Days 16–26** (11d) | Add `pod-records` bucket/schema, FCM + APNs push dispatcher service, contract PDF/Turkish font parity check | Carrier Load Board & filters, Place/Revise Bids, Fleet Vehicles & Drivers CRUD + Camera License Upload, Dual Contract Approval & PDF Share, Background GPS (`live_locations`) + Shipper Live Map + POD Capture | Real-device GPS lock-screen tests (Android + iOS), camera upload tests, dual-device realtime sync QA |
| **Phase 4: Hardening, Store Compliance & Release** | **Days 27–36** (10d) | Load-test Realtime & Edge Functions, verify RLS security, production env hardening | Performance polish, battery-drain optimization, offline error states, TestFlight & Play Internal Testing builds, store metadata/screenshots | Full E2E regression, Apple Guideline 4.8 / 4.2 / Background Location review prep, Store Submission |
| **Total Track A** | **35–40 Working Days** *(~7–8 Weeks)* | | | |

### 12.2 Track B: Track A + Separate Driver Mode + Payment Gateway (iyzico/PayTR) + Full Web/Admin Migration (e.g., Laravel 13 + Livewire)
- **Additional Backend / Web Effort:** `+20–28 Working Days` (serial bottleneck on 1 Frontend/Backend dev if migrating all Atoms.dev Admin/Web + integrating iyzico/PayTR + Driver OTP + U-ETDS).
- **Total Track B:** **55–68 Working Days** *(~11–14 Weeks)*. *(If client wants U-ETDS government integration too, add `+8–12 Working Days` depending on Turkish Ministry sandbox approval).*

---

## 13. Clarifications, Gaps & Questions Before Proceeding

1. **Source Code & Supabase Access:** Do you have full export access to your Atoms.dev codebase and Owner/Admin credentials to the Supabase project (`gbbrxujmclzicpatzxnv.supabase.co`), or do you want us to build/migrate an independent backend as well?
2. **AI Features Expectation:** In the live app, the AI Assistant currently returns a missing API key error (`VITE_AI_API_KEY`). Which exact AI capabilities do you want live in the mobile apps—just the existing Shipper/Carrier Q&A assistant, or also AI price estimation, OCR document scanning (waybill/license), and automated load-to-truck matching?
3. **Driver (`Sürücü`) Accounts vs. Fleet Owner:** Today, `drivers` are only records inside a Carrier's account. Should truck drivers receive their own mobile login (phone + OTP/PIN) to share live GPS and confirm deliveries without accessing the fleet owner's bids and financials?
4. **Online Payments & Commissions:** Do `contracts`, `invoices`, and `admin_ledger` remain offline/B2B bank-transfer based for now, or do you want in-app payment / escrow via **iyzico** or **PayTR**?
5. **U-ETDS Integration:** Is `"U-ETDS entegrasyonu"` on the homepage planned for a later phase, or do you already have U-ETDS API credentials from Benda Endüstriyel Ltd. Şti. and require live e-waybill reporting in V1?
6. **Carrier Onboarding Verification:** Should new Carriers (`Taşıyıcı`) be able to bid immediately after signup, or must an Admin manually verify their K1/K2/SRC/license documents in `/admin/tasiyicilar` first?
7. **Admin Panel on Mobile vs. Web:** Do you agree to keep the full Department Admin Panel (`Müdür`, `Muhasebe`, `Yazılım`, `Pazarlama`, `Satış`) on desktop web while keeping the Android & iOS apps focused on **Müşteri**, **Taşıyıcı** (and optionally **Sürücü**)?
8. **Languages & Stores:** Will V1 mobile apps be **Turkish-only** (like `yukdeposu.com`), and do you already have company **Google Play Console** and **Apple Developer** (D-U-N-S verified) accounts?

---

## 14. Recommended Client Email Reply (Ready to Send)

> *(No meeting pitched — concise, candid, demonstrates deep inspection of their live platform, and offers exact timeline & cost / formal proposal once scope questions are confirmed.)*

**Subject:** Re: Android & iOS Mobile App Proposal for Yük Deposu (`yukdeposu.com`)

Hello,

Thank you for reaching out about turning **Yük Deposu** (`yukdeposu.com`) into native Android and iOS mobile apps.

Before putting together numbers, we reviewed your live platform in detail—including the Shipper (`Müşteri`) and Carrier (`Taşıyıcı`) workflows, real-time bidding/negotiation, digital contracts (`contracts`), fleet/driver management (`vehicles`, `drivers`, `driver-licenses`), live location tracking (`live_locations`), the AI Assistant module, and the Department-based Admin panel (`Müdür`, `Muhasebe`, `Yazılım`, `Pazarlama`, `Satış`) running on Supabase.

**Can this be turned into Android & iOS apps? Yes—definitely.** Because your platform already runs on a structured Supabase backend with Realtime channels, the cleanest and most cost-effective approach is **native cross-platform Flutter apps for Android and iOS** connected directly to your existing database and auth layer so web and mobile stay 100% synchronized in real time.

During our technical audit, we also spotted a few important details that directly shape the mobile architecture and store approval:
1. **Background GPS & Push Notifications:** Moving tracking from mobile browser geolocation to native Flutter background location services and FCM/APNs push notifications will make live tracking and bid alerts reliable even when a driver's screen is locked or another navigation app is open.
2. **AI Assistant Configuration:** The in-app AI Assistant currently throws a missing-key configuration error (`VITE_AI_API_KEY`). For mobile and web security, we should move this key into a secure server-side proxy/Edge Function so it works safely without exposing credentials.
3. **App Store Compliance (Apple Sign-In & Account Deletion):** Since your login includes Google OAuth, Apple requires **Sign in with Apple** and an in-app **Delete Account** option to pass iOS App Store review.
4. **Routing & Hosting Access:** Direct URL hits such as `/auth?mode=register` currently return a 404 on the web gateway, so we will also want to verify how your source code and Supabase credentials are hosted/exported.

Before we finalize the **exact timeline, fixed cost, and formal SOW proposal**, could you please clarify a few quick points?

1. **Backend & Repo Access:** Do you have full Owner/Admin access to your Supabase project and downloadable source code from your web builder, or would you also like us to migrate/rebuild the backend independently?
2. **Driver (`Sürücü`) Login:** Currently, drivers are stored as records under a Carrier's fleet. Should individual truck drivers have their own restricted mobile login (to share GPS and mark deliveries without seeing bids/pricing), or will Carriers use one account per company in V1?
3. **AI Scope:** Should we simply activate the existing Shipper/Carrier Q&A assistant safely on the server, or expand it (e.g., AI price estimation, document OCR, smart backhaul matching)?
4. **Payments & U-ETDS:** Should `invoices` and `admin_ledger` remain offline/B2B bank transfer in V1, or do you need **iyzico / PayTR** card payments and live **U-ETDS** Ministry API integration included now?
5. **Carrier Verification:** Can newly registered Carriers bid immediately, or should Admin approval of their documents be required first?
6. **Language & Developer Accounts:** Will V1 apps be Turkish-only, and do you already have Google Play Console and Apple Developer company accounts set up?

Once you confirm your preferences on these points, we will send over a complete feature-by-feature breakdown with an exact timeline and cost proposal tailored to your launch scope.

Best regards,  
*[Your Name / Team]*

# FISH INTEL — Subscription Fishing Log, Intelligence & Marine Companion Platform
## Complete Relevance, Feasibility, SOW, BRD, FRD, ERD, Wireframes, User Flows, Dependencies, Tech & Timeline Analysis

**Client / Brand:** FishSwirl, LLC — Capt. Kevin Godsey (Upper Laguna Madre / Corpus Christi, Texas, USA)  
**Target Web Domain:** `app.fishswirlguideservice.com` (Parent brand: [`fishswirlguideservice.com`](https://www.fishswirlguideservice.com/))  
**Sales Rep / Forwarding Chain:** Aatish Roy (`sales@trueweb.agency`) ← `ankit.singh@trueapp.si` ← `juhi.arora@techmeants.com`  
**Conversation ID:** `fc3b7146-0340-420c-8565-5133fb83e7bd`  
**Date:** 2026-12-01  
**Document Status:** Pre-Proposal Discovery Audit, Technical Architecture & Scoping Baseline *(Pending `fishintel-web-test.zip`, `fishintel-app-v0.1.zip`, and `claude.ai` Prototype Export)*

---

## 1. Relevance Discovery, Client Intent & Feasibility Reality Check

### 1.1 Relevance to Existing `KRUTKARSHPERSONAL` Knowledge Base
- **Direct Query Match:** **None** — `FishSwirl / FISH INTEL` is a **new BD lead (`#60` in `BD-QUERIES`)**. No prior folder existed in `BD-QUERIES/` or `CONVERSATIONS/`.
- **Forwarding & Agency Context:** Forwarded by **Aatish Roy (`sales@trueweb.agency`)** from Capt. Kevin Godsey's (`kevin@fishswirl.com`) reply to an outreach thread (`juhi.arora@techmeants.com` / `ankit.singh@trueapp.si` pitching `$12/hr` India-based app development).
- **Live Technical Verification (`2026-12-01`):**
  - [`https://www.fishswirlguideservice.com/`](https://www.fishswirlguideservice.com/) — Live **Next.js** charter site served via **AWS CloudFront** (`18.164.217.*`, Route53 `awsdns`), powered by a charter-booking CMS (`guide_websites/2668`, `dlsmyzcs6vrg4.cloudfront.net`, GiftUp gift cards). Features Corpus Christi / Baffin Bay / Laguna Madre trips (`$495–$1,595`), photo gallery, fishing reports, target species (Redfish, Speckled Trout, Black Drum, Flounder), and Capt. Kevin Godsey's bio.
  - `app.fishswirlguideservice.com` — Verified via `dig` & `curl` (`2026-12-01`): **no DNS A or CNAME record exists yet**. Must be provisioned in Route53 (`awsdns`) during Stage 1 launch.
  - `fishswirl.com` — Verified via `dig MX/A` (`2026-12-01`): uses **Google Workspace** (`aspmx.l.google.com`) for `kevin@fishswirl.com`; no active web application on `fishswirl.com`.
  - [`https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ`](https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ) — Verified via `obscura` browser (`2026-12-01`): gated behind Claude sign-in (`"Sign in to view this page"`).
  - `fishintel-web-test.zip` & `fishintel-app-v0.1.zip` — Marked `"shared on request"` in the email brief; **not yet received locally**.
- **Cross-Repository Architectural Siblings:**
  - [`BD-QUERIES/Hurricane/`](../Hurricane/readme.md) (`M11`) — US NOAA/NWS weather telemetry, offline emergency workflows, and coastal safety triggers.
  - [`BD-QUERIES/Moto-Vlogging-Subscription-App/`](../Moto-Vlogging-Subscription-App/readme.md) (`M16`) — Paid-only subscription gating (Stripe + Apple/Google IAP), GPS trip/route recording, and media privacy.
  - [`BD-QUERIES/Soil-Infiltration-App-Development-Plan/`](../Soil-Infiltration-App-Development-Plan/readme.md) (`M3`) — Field GPS + offline-first SQLite sync + scientific environmental data logging.
  - [`BD-QUERIES/Daily-Memo-App/`](../Daily-Memo-App/readme.md) (`M5`) — Offline-first mobile UX, scheduled local notifications, and verified live App Store/Google Play portfolio links (`mykoreme.com`, `chalo-reisen.de`, `locafri.ch`).
  - [`BD-QUERIES/Bird-Quiz-App-Development/`](../Bird-Quiz-App-Development/readme.md) (`M6`) — Wildlife/species identification UX patterns.
  - [`BD-QUERIES/WestwoodWay-Food-Delivery-App/`](../WestwoodWay-Food-Delivery-App/readme.md) (`M19`) — Background GPS tracking, Stripe billing, Flutter vs. React/Next vs. Laravel 13+Livewire tradeoffs, and mid-level parallel team sizing.
  - [`BD-QUERIES/thedroneguynetwork.com/`](../thedroneguynetwork.com/readme.md) (`W13`) & [`BD-QUERIES/paulhamilton.com/`](../paulhamilton.com/readme.md) (`W12`) — Subdomain cutover without breaking existing DNS/Google Workspace email, and transparent scope-vs-budget scoping.

### 1.2 What the Client Wants (Extracted from Developer Brief)
1. **Business Model:** **FISH INTEL** — a **paid-only (zero free tier)** subscription fishing companion app for recreational US anglers (Texas saltwater launch -> US-wide expansion). Every feature sits behind an active subscription (`$49.99/yr` or `$7.99/mo` placeholders, owner-configurable, plus configurable `0` or `N`-day free trial without code changes).
2. **Two-Stage Delivery Model (Expanded into 4 Phased Contracts):**
   - **Stage 1 (Web App First):** Finish, harden, and launch the installable PWA on `app.fishswirlguideservice.com` with email accounts, automatic cloud backup/sync (including photos), Stripe subscriptions, and lapsed-payment lockout (keeping user data intact).
   - **Stage 2+ (iOS & Android Store Apps + Advanced Modules):** Ship native/cross-platform iOS & Android apps sharing the exact same account, subscription entitlement, and synced data, adding what mobile web cannot do: background trip GPS while locked, 5:30 a.m. push alerts, Apple/Google IAP, plus unbuilt intelligence, AI vision, regulations, crew sharing, importers, and boat hardware integrations.
3. **Existing AI-Assisted Assets (Starting Point Only):**
   - `fishintel-web-test.zip`: Plain JS PWA (no build step, IndexedDB, Service Worker, Leaflet, SunCalc) — clicked through in headless browser only; NWS/NOAA & moon library **not verified on a real phone**.
   - `fishintel-app-v0.1.zip`: Expo SDK 52 / React Native / TypeScript (`expo-sqlite`, `expo-location` + `TaskManager`, `react-native-maps`) — **never installed or compiled**.
   - Clickable Claude Prototype: Full UI/flow reference (needs export/access).
4. **Strict Ownership & Security Rules:**
   - All accounts (Apple Developer Org with D-U-N-S, Google Play Console, Stripe, Backend/DB, EAS, Hosting) opened in **FishSwirl, LLC's** name; dev team added as team members only.
   - 100% IP & source code stored in FishSwirl's Git repository; zero secret keys in client apps; handover guide for build, deploy, and price config changes.
5. **What Kevin Asked Us to Send Back:**
   1. Fixed price and timeline per phase (Phases 1 to 4), plus anything we would split differently.
   2. Recommended architecture, including whether web and store apps should share one codebase.
   3. Links to 2–3 apps published on both App Store and Google Play (at least one with background location, one with subscriptions).
   4. What we would keep, fix, or replace in the existing code after reading both READMEs.
   5. Who does the work, where they are located, and update cadence.
   6. 1–2 past client references.

### 1.3 Is This Doable? (Feasibility & 6 Critical Contradictions / Risks)
**Yes — 100% doable**, provided we resolve **6 critical technical, legal, and scoping realities** upfront rather than discovering them mid-build:

1. **Contradiction 1 — "Finish existing code in 2 stages" vs. Massive Unbuilt Scope in Phases 3–4:**
   - Many features in the table are `"Not built"` and are **not** simple CRUD screens:
     - **AI Photo ID + Length Estimation**, **50-state Regulations Engine**, **Private Crews**, **Fishbrain + EXIF Photo GPS Importers**, **Guide Marketplace + Affiliates**, **Voice Catch Logging**, **iOS Lock-Screen Live Activity / Android Home Widgets**, **Apple Watch Companion App**, **NMEA 2000 Wi-Fi Gateway (`YDWG-02` / `W2K-1`)**, and **Garmin ActiveCaptain**.
   - **Right Split:** Separate **Phase 1 (Web App + Auth + Cloud Sync + Stripe Launch)** and **Phase 2 (iOS/Android Store Apps + Background GPS + IAP + Tide Score + 5:30 AM Push + Offline Trip Packs)** from **Phase 3 (AI Vision, State Regs, Private Crews, Importers, Guide/Affiliate Hub)** and **Phase 4 (Boat Hardware & Wearables: NMEA 2000, Voice, Widgets, Apple Watch, Garmin)**.
2. **Contradiction 2 — Esri World Imagery in a Paid Offline App:**
   - Kevin's current map uses **Esri World Imagery**. Verified licensing reality (`2026-12-01`): Esri requires commercial ArcGIS Developer/OEM agreements for paid consumer SaaS apps and explicitly restricts offline tile caching unless `"Allow Clients to Export Cache Tiles"` is permitted on the hosted layer.
   - **Right Approach:** Migrate both Web and Mobile maps to **MapTiler (Satellite + Topo/Nautical) rendered via MapLibre GL**, or **Mapbox Mobile SDK (Tile Packs v2)**, paired with free **NOAA ENC / Coastal Marine Charts** overlays. MapTiler supports open `.mbtiles` / `.pmtiles` offline region downloads with predictable commercial licensing.
3. **Contradiction 3 — NWS `api.weather.gov` 7-Day Observation Retention Limit:**
   - Verified `2026-12-01`: `api.weather.gov` retains station observations for **only 7 days**.
   - If an angler records a catch offline and syncs 10 days later—or imports historical catches from Fishbrain / phone photo EXIF GPS—direct NWS calls **fail silently or return null**.
   - **Right Approach:** Cache hourly coastal NWS station observations in our backend database AND implement an automatic fallback to **NOAA NCEI** (formerly NCDC) / historical weather archive when `(sync_time - catch_time) > 6 days`.
4. **Contradiction 4 — Safety Check-In Auto-Alert Cannot Live Only on the Phone:**
   - If an angler sets a 5:00 p.m. return deadline and their phone battery dies, falls overboard, or loses signal offshore, a local device timer **never fires**.
   - **Right Approach:** The Safety Check-in ("alert emergency contact if not back by set time") **must** register a scheduled job on the backend server (`safety_checkins.due_at`) when the trip starts (while still offline-capable for basic SMS pre-launch via native Messages). If the angler does not tap **"I'm Back Safe"** before `due_at + grace_window`, the server automatically dispatches SMS (Twilio) + Email alerts with last known GPS coordinates and trip plan!
5. **Contradiction 5 — Store Payment Rules & US App Store External Checkout (2025–2026):**
   - Verified `2026-12-01`: Under the April 2025 *Epic v. Apple* contempt injunction (upheld by the 9th Circuit), **US App Store** apps may link directly to an external Stripe web checkout **with 0% Apple commission** and without scare screens or special entitlements—provided the app targets the US storefront (which matches FISH INTEL's Texas/US launch!).
   - **However:** Offering **Apple IAP (`StoreKit`) + Google Play Billing** via **RevenueCat** *alongside* or as the primary in-app flow gives 1-tap Apple Pay / Google Pay conversion (higher mobile conversion) and keeps international expansion compliant, while a neutral `"Manage or Subscribe via Web"` link for US users lets Kevin avoid the 15%–30% store cut on web-acquired or price-incentivized renewals. Google Play still restricts non-User-Choice-Billing external links inside Play-distributed binaries unless using Play Billing or enrolled programs.
6. **Contradiction 6 — State Size & Bag Limits Have No Free Unified US API:**
   - Verified `2026-12-01`: No single federal REST API provides all 50 US states' size, slot, and bag limits.
   - **Right Approach:** Build a **versioned Regulations Rules Engine** in the admin panel seeded at launch with **Texas Parks & Wildlife Department (TPWD)** saltwater rules (species, min/max slot length, daily bag limit, effective dates, exceptions like Upper/Lower Laguna Madre), structured by `state_code` + `water_type` (`saltwater`/`freshwater`) + `zone` so Kevin or staff can update rules without code deploys (and integrate commercial feeds like Fish Rules later if expanding to 50 states).

### 1.4 Existing Code Strategy (Before vs. After Inspecting Both Zips)
Since `fishintel-web-test.zip` and `fishintel-app-v0.1.zip` have not yet been shared in this thread, our review plan upon receiving them is:
- **Likely Keep (Conceptual & Domain Logic):**
  - `SunCalc` offline sun/moon/solunar calculation logic.
  - NOAA CO-OPS & NWS station-matching formulas (~50-mile radius) and GPX waypoint/track XML formatting.
  - Privacy guarantees (private spots by default, EXIF GPS stripping on shared catch cards).
  - Core intel aggregation math (wind, pressure trend, tide stage, moon phase breakdowns).
- **Definitely Fix / Harden:**
  - Replace hardcoded tester-code bypass with real JWT/session auth + server-verified subscription entitlements (`active`/`trialing`/`past_due`/`canceled`).
  - Add cloud photo upload pipeline (pre-signed S3/R2 URLs, client compression, EXIF GPS extraction before stripping for share cards) because Web Backup currently omits photos and iOS Safari evicts unused PWA IndexedDB storage.
  - Add NWS >7-day NCEI/archive fallback, Esri -> MapTiler/MapLibre replacement, server-side Safety Check-in dead-man's switch, and timezone-aware 5:30 a.m. push scheduler.
- **Evaluate & Decide on Mobile Codebase (`Expo v0.1` vs. `Flutter`):**
  - If we inspect `fishintel-app-v0.1.zip` and find sound TypeScript services, we must weigh **Expo Development Builds** (required anyway for `YDWG-02`/`W2K-1` NMEA 2000 TCP sockets, iOS Live Activities, and WatchKit) against **Flutter** (our team's strongest native-performance cross-platform mobile stack). See Section 8 for the full architectural comparison and contradiction.

---

## 2. Graphify-Style Domain & System Architecture Map

```mermaid
flowchart TB
    subgraph SURFACES["Client Surfaces (FishSwirl Branded)"]
        WEB_PWA["Web PWA (Stage 1)\napp.fishswirlguideservice.com\nOffline IndexedDB + Service Worker"]
        MOB_IOS["iOS App (Stage 2+)\nBackground GPS + Push + StoreKit\n+ Phase 4 Watch / Live Activity"]
        MOB_AND["Android App (Stage 2+)\nBackground GPS + Push + Play Billing\n+ Phase 4 Home Widget"]
        ADMIN["Super Admin & Guide Web Panel\nadmin.fishswirlguideservice.com\nConfigs, Regs CMS, Guides, Safety Ops"]
    end

    subgraph CORE["Unified Backend & Sync Control Plane (FishSwirl Owned)"]
        API["REST / SSE API Gateway\nAuth, Sync Delta, Entitlements"]
        DB[("PostgreSQL + PostGIS\nUsers, Trips, Catches, Spots, Crews,\nRegs, Guides, Subscriptions")]
        OBJ[("S3 / Cloudflare R2\nCatch Photos, Share Cards,\nGPX Files, Offline Packs")]
        QUEUE["Redis + Background Workers\n5:30 AM Score Push, Safety Check-In\nDead-Man Timer, NWS Hourly Cache"]
    end

    subgraph EXTERNAL["External APIs, Billing & Boat Hardware"]
        NWS["NWS api.weather.gov\n+ NOAA NCEI (>7d Fallback)"]
        NOAA["NOAA CO-OPS Tides\nPredictions + Water Temp"]
        MAP["MapTiler / MapLibre\n+ NOAA Marine Charts (.mbtiles)"]
        PAY["Stripe (Web)\n+ RevenueCat (Apple/Google IAP)"]
        COMMS["Twilio SMS + Postmark/SES\n+ FCM / APNs Push"]
        AI_MOD["Vision AI (GPT-4o-mini / Claude)\nSpecies ID & Length Est. (Ph 3)"]
        BOAT["NMEA 2000 Wi-Fi (YDWG-02 / W2K-1)\n+ Garmin ActiveCaptain (Ph 4)"]
    end

    WEB_PWA --> API
    MOB_IOS --> API
    MOB_AND --> API
    ADMIN --> API

    API --> DB
    API --> OBJ
    API --> QUEUE

    QUEUE --> NWS
    QUEUE --> NOAA
    QUEUE --> COMMS
    API --> PAY
    API --> AI_MOD
    WEB_PWA --> MAP
    MOB_IOS --> MAP
    MOB_AND --> MAP
    MOB_IOS -.->|"Boat Wi-Fi LAN TCP/UDP"| BOAT
    MOB_AND -.->|"Boat Wi-Fi LAN TCP/UDP"| BOAT
```

---

## 3. Statement of Work (SOW) & Business Requirements Document (BRD)

### 3.1 Business Goals
1. **Monetize FishSwirl's Gulf Coast Authority:** Convert recreational saltwater anglers (starting in Upper Laguna Madre / Corpus Christi / Texas) into recurring `$7.99/mo` or `$49.99/yr` subscribers with **zero free tier** and zero public leakage of private fishing spots.
2. **Eliminate Data Loss Before Paid Launch:** Fix the iOS PWA IndexedDB eviction risk and lack of photo backup via encrypted cloud sync before charging users on `app.fishswirlguideservice.com`.
3. **Unlock True Pocket Trip Tracking in Store Apps:** Overcome iOS/Android browser background limits with reliable locked-screen GPS recording, 5:30 a.m. tide-aware fishing score push alerts, and seamless cross-platform entitlement sync.
4. **Drive High-Margin Ecosystem Revenue:** Feature **FishSwirl, LLC (Capt. Kevin Godsey)** prominently on welcome/subscribe footers and as #1 featured charter in *Book a Guide*, alongside future guide applications and affiliate gear links.

### 3.2 Phased SOW Scope Matrix

| Phase | Target Deliverable | Included In-Scope Modules | Explicitly Out-of-Scope (Deferred) |
|---|---|---|---|
| **Phase 1: Web App Launch & Cloud Core** | Live paid PWA at `app.fishswirlguideservice.com` + Admin Panel | Email/Magic-Link & Password Auth; Config-driven Trial (`0` or `N` days) & Pricing; Stripe Web Subscriptions + Webhooks + Lapsed Lockout; `"How do you fish?"` 4-mode onboarding; Cloud Sync (trips, catches, spots, **photos via R2/S3**); NWS/NOAA live + >7-day NCEI fallback; SunCalc calendar & Season Wrapped; EXIF-stripped Share Cards; GPX Import/Export; MapTiler/MapLibre migration; Manual Safety Check-in (SMS/email) + **Server Auto-Alert Dead-Man Timer**; FishSwirl Featured Guide Card; Super Admin Panel (price/trial config, user/sub lookup, tester code removal); Route53 DNS + Netlify/Cloud deployment + Handover docs. | Native iOS/Android binaries; Background GPS while locked; Apple/Google IAP; Push notifications; Offline map tile pre-download packs; AI Photo ID; State Regs Engine; Private Crews; Fishbrain/EXIF importers; NMEA 2000 / Watch / Widgets. |
| **Phase 2: Store Apps (iOS + Android) & Core Mobile** | App Store & Google Play production releases | Shared-account Auth & Sync (SQLite local-first <-> Cloud); **Background GPS Trip Recording** (screen locked, battery-optimized, Apple location review package); **Apple IAP + Google Play Billing via RevenueCat** + US web checkout link compliance; **Tide-Forecast-Powered Daily Fishing Score** (today + tomorrow); **5:30 a.m. Scheduled Push Alerts** (timezone-aware); **Offline Trip Pack Pre-Download** (tides + NWS wind + MapTiler `.mbtiles` region tiles); Mobile Share Card (EXIF stripped); Mobile GPX Export/Import; Android 12-tester closed beta coordination + App Store review support. | AI Photo Species/Length ID; State Size/Bag Limits DB; Private Crews; Fishbrain/Photo-GPS importers; Multi-guide onboarding & Gear affiliates; NMEA 2000, Voice, Widgets, Apple Watch, Garmin ActiveCaptain. |
| **Phase 3: Intelligence, Crews, Regs & Growth** | Web + Mobile feature expansion | **AI Photo Species ID & Estimated Length** (vision model + reference-object calibration + usage throttling); **State Size & Bag Limit Rules Engine** (Admin CMS + TPWD Texas launch dataset, expandable per state); **Private Crews** (create crew, invite via link/email, share/unshare specific spots, leave/revoke); **Data Importers** (Fishbrain export parser + bulk Phone Photo EXIF GPS import with >7-day weather/tide backfill); **Book a Guide Marketplace & Guide Sign-Up** (FishSwirl pinned #1 + approval workflow); **Gear Affiliate Links** (admin-managed catalog + click tracking). | NMEA 2000 Wi-Fi hardware; Voice logging; Lock-screen widgets / Live Activities; Apple Watch app; Garmin ActiveCaptain wireless sync. |
| **Phase 4: Pro Boat Electronics & Wearables** | Native hardware & wearable extensions | **Live Boat Data via NMEA 2000 Wi-Fi Gateway** (`YDWG-02` & `Actisense W2K-1` TCP/UDP stream parser for depth, water temp, speed, heading, sonar temp attached to catches); **Voice Catch Logging** (hands-free speech-to-structured catch); **Lock-Screen Widgets** (iOS Live Activity / WidgetKit + Android Foreground Widget); **Apple Watch Companion App** (native `WatchKit` start/stop trip, mark spot, quick catch count); **Garmin ActiveCaptain Wireless Sync** *(contingent on Garmin Developer Program approval granted to FishSwirl, LLC)*. | International non-US weather/tide providers (future Phase 5 unless scoped separately). |

---

## 4. Functional Requirements Specification (FRD)

### FR-01: Access, Authentication & Paywall Rules
- **FR-01.1:** Strict paid-only gate (`subscription_status IN ('active', 'trialing')`). Unsubscribed or lapsed users can only access: Landing/Welcome (`"Brought to you by FishSwirl, LLC and Capt. Kevin Godsey"`), Sign In, Subscribe/Restore Purchase, Legal/Privacy, and Account Deletion.
- **FR-01.2:** Email + Password and Magic-Link OTP sign-in; single account unlocks Web PWA, iOS, and Android simultaneously.
- **FR-01.3:** Config-driven pricing (`monthly_price`, `annual_price`) and trial toggle (`trial_days = 0` or `N`) managed from Admin Panel without app binary resubmission (Stripe Price IDs / RevenueCat Offerings mapped dynamically).
- **FR-01.4:** Lapsed or failed payment locks interactive app routes immediately after webhook/grace sync while **preserving 100% of trips, catches, spots, and photos** until resubscription.
- **FR-01.5:** Tester bypass code (`tester_codes`) allowed during internal staging only and disabled via environment flag + removed from UI before public launch.

### FR-02: Angler Onboarding ("How do you fish?")
- **FR-02.1:** Post-subscription first-run selector with 4 profiles:
  1. `Chartplotter Boat` (highlights GPX export/import + future NMEA 2000 options)
  2. `Boat Without Electronics` (highlights satellite map, mark spot, tide/wind score)
  3. `Kayak` (highlights one-hand quick log, safety check-in defaults, battery-saver GPS)
  4. `Wade / Shore` (highlights shoreline spots, tide height sensitivity, safety timer)
- **FR-02.2:** Stores `angler_mode` on user profile (editable later in Settings) and sets default Home Water coordinates / nearest NOAA CO-OPS station.

### FR-03: Trips, Background GPS & Two-Tier Safety Check-In
- **FR-03.1:** Start/Pause/End Trip records polyline route (`lat, lng, accuracy, speed, timestamp`), elapsed duration, total nautical/statute miles, and linked catch count.
- **FR-03.2:** Stage 1 Web PWA keeps screen awake via Wake Lock API (with clear warning that locking iPhone pauses web GPS). Stage 2 Store Apps record continuously in background via OS foreground service (Android) / Background Location Updates (iOS) with blue status indicator and explicit trip-only justification.
- **FR-03.3:** **Mark This Spot:** Single-tap drops private waypoint at current GPS with timestamp, auto-filled water depth/temp if available, and custom name/category.
- **FR-03.4:** **Manual Safety Check-In:** Pre-formats SMS / share sheet with launch ramp/GPS, vessel/mode, crew count, and planned return time to chosen emergency contact.
- **FR-03.5:** **Automated Safety Dead-Man's Switch:** User sets `expected_return_at` + emergency contact phone/email. When online (at start or update), app registers `safety_checkins` row on backend. If `status = 'active'` passes `expected_return_at + 15 min` grace without check-in (`"I'm Back Safe"` or `"Extend +1 hr"`), server sends automated SMS (Twilio) + Email with last synced GPS coordinate, launch point, and trip summary.

### FR-04: Catch Logging, Environmental Snapshot, Backfill & Share Cards
- **FR-04.1:** Log species, length (inches), weight (optional), lure/bait, notes, linked spot/trip, and up to `N` photos.
- **FR-04.2:** Automatic Conditions Snapshot per catch: Wind speed & direction, gusts, barometric pressure + 3-hour trend (rising/steady/falling), air temp, sky condition, tide stage (incoming/high/outgoing/low) & height (ft), water temp (when NOAA station supports it), sunrise/sunset, moon phase & illumination, major/minor solunar periods (`SunCalc`).
- **FR-04.3:** **Offline Queue & Backfill:** Catches saved offline store exact UTC timestamp + GPS in IndexedDB/SQLite with `conditions_status = 'pending'`. On reconnect, client/server fills weather from `api.weather.gov` (<= 7 days) or **NOAA NCEI / historical archive (> 7 days)** and NOAA CO-OPS historical tide predictions/observations, plus local `SunCalc`.
- **FR-04.4:** **Privacy-Safe Share Card:** Generates clean PNG/JPEG summary card (fish photo, species, length, tide/wind/moon badge, `"FISH INTEL"` watermark) with **all EXIF GPS metadata stripped** and exact spot name/coordinates omitted.
- **FR-04.5 (Phase 3):** **AI Photo Species & Length ID:** Uploads photo to Vision API; returns top-3 species candidates with confidence + estimated length if a reference object (ruler/hand/rod) is visible, requiring user confirmation before saving.
- **FR-04.6 (Phase 3):** **State Size & Bag Limit Check:** Matches `species + state + water_type` against `state_regulations` table to display slot limit (e.g., Texas Redfish 20"–28", Spotted Seatrout 15"–20"), daily bag limit, and legal-to-keep badge + disclaimer.

### FR-05: Private Spots, Chartplotter GPX & Private Crews
- **FR-05.1:** Satellite map (MapTiler/MapLibre + NOAA marine overlay) displaying only the user's private spots (and Crew-shared spots in Phase 3); rename, categorize, delete, and launch turn-by-turn or compass/bearing navigation.
- **FR-05.2:** **GPX Export/Import:** Generates standard GPX 1.1 XML (`<wpt>`, `<trk>`) tested for Garmin, Lowrance, Simrad, B&G, Raymarine, and Humminbird chartplotters; imports `.gpx` waypoints/tracks with duplicate coordinate detection.
- **FR-05.3 (Phase 3):** **Private Crews:** Users can create a Crew, invite trusted buddies via expiring invite code, toggle individual spots as `"Shared with Crew X"`, and revoke access (or leave crew) anytime.

### FR-06: Intel Analytics, Tide-Aware Daily Score, Calendar & Season Wrapped
- **FR-06.1:** Personal Intel Breakdowns across logged catches: by Tide Stage, Wind Direction/Speed, Time of Day, Moon Phase, Barometric Trend; plus Best Bite Window, Top Lure, and Top Species.
- **FR-06.2:** **Daily Fishing Score (0–100, Today & Tomorrow):** Unlocks after 5 logged catches. Phase 1 uses personal catch patterns + NWS wind/pressure + SunCalc sun/moon. **Phase 2 upgrades formula to ingest NOAA CO-OPS hourly tide predictions** (tidal flow rate & stage correlation with angler's personal catch history).
- **FR-06.3 (Phase 2):** **5:30 a.m. Push Alert:** Cron worker computes user's Daily Score at 5:15 a.m. local timezone and dispatches push notification at **5:30 a.m.** with Today's Score + best window summary (user can mute or adjust preferred home station).
- **FR-06.4:** **Fishing Calendar & Season Wrapped:** Monthly calendar showing moon phase, 0–4 rating, best days, major/minor solunar windows, sun/moon rise-set, and personal moon-phase catch stats; full shareable Season Wrapped annual summary.

### FR-07: Offline Trip Packs, Cloud Sync & Importers
- **FR-07.1:** **Cloud Sync:** Delta sync (`updated_at`, `client_uuid`, tombstones) between IndexedDB/SQLite and PostgreSQL, plus direct-to-R2/S3 compressed photo sync.
- **FR-07.2 (Phase 2):** **Offline Trip Pack:** User draws/selects a coastal region (e.g., Upper Laguna Madre 25×25 mi) and taps `"Download Trip Pack"` -> caches 48h NOAA tides, 48h NWS hourly wind/weather, and MapTiler `.mbtiles` satellite/marine tiles locally for offline use.
- **FR-07.3 (Phase 3):** **Importers:** (a) Fishbrain CSV/JSON export parser mapping species/dates/coords; (b) Bulk Phone Photo EXIF GPS reader extracting lat/lng/timestamp from angler's camera roll to auto-create draft catches + >7-day historical weather/tide backfill.

### FR-08: Business Features & Phase 4 Hardware
- **FR-08.1:** **Book a Guide & Affiliate Gear:** FishSwirl, LLC (`Capt. Kevin Godsey`) permanently pinned as Featured Guide with direct booking link to `fishswirlguideservice.com`; Phase 3 adds Guide Sign-Up application + admin approval + affiliate gear links with UTM/click tracking.
- **FR-08.2 (Phase 4):** NMEA 2000 Wi-Fi Gateway (`YDWG-02` / `Actisense W2K-1`) local LAN socket stream; Voice catch logging; iOS Live Activity / Android Widget; Apple Watch Companion; Garmin ActiveCaptain wireless sync (pending Garmin approval).

---

## 5. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS ||--o{ SUBSCRIPTIONS : "holds"
    USERS ||--o{ TRIPS : "records"
    USERS ||--o{ CATCHES : "logs"
    USERS ||--o{ SPOTS : "owns"
    USERS ||--o{ SAFETY_CHECKINS : "configures"
    USERS ||--o{ OFFLINE_PACKS : "downloads"
    USERS ||--o{ CREW_MEMBERS : "joins"
    CREWS ||--o{ CREW_MEMBERS : "contains"
    CREWS ||--o{ CREW_SHARED_SPOTS : "accesses"
    SPOTS ||--o{ CREW_SHARED_SPOTS : "shared_via"
    TRIPS ||--o{ TRIP_POINTS : "contains"
    TRIPS ||--o{ CATCHES : "links"
    SPOTS ||--o{ CATCHES : "tagged_at"
    CATCHES ||--|| CONDITIONS_SNAPSHOTS : "captures"
    CATCHES ||--o{ CATCH_PHOTOS : "attaches"

    USERS {
        uuid id PK
        string email UK
        string password_hash
        string full_name
        enum angler_mode "chartplotter|boat_basic|kayak|wade"
        float home_lat
        float home_lng
        string timezone
        string noaa_station_id
        boolean push_530am_enabled
        timestamp created_at
    }
    SUBSCRIPTIONS {
        uuid id PK
        uuid user_id FK
        enum provider "stripe|apple_iap|google_play|tester"
        string external_customer_id
        string external_sub_id
        string plan_code "monthly|annual"
        enum status "trialing|active|past_due|canceled|expired"
        timestamp trial_ends_at
        timestamp current_period_end
    }
    TRIPS {
        uuid id PK
        uuid user_id FK
        string client_uuid UK
        timestamp started_at
        timestamp ended_at
        float distance_nm
        int catch_count
        string gpx_file_key
        timestamp synced_at
    }
    TRIP_POINTS {
        bigserial id PK
        uuid trip_id FK
        float lat
        float lng
        float speed_kts
        timestamp recorded_at
    }
    SPOTS {
        uuid id PK
        uuid user_id FK
        string client_uuid UK
        string name
        string category
        float lat
        float lng
        text notes
        boolean is_private
        timestamp updated_at
    }
    CATCHES {
        uuid id PK
        uuid user_id FK
        uuid trip_id FK
        uuid spot_id FK
        string client_uuid UK
        string species
        float length_in
        float weight_lb
        string lure_bait
        float lat
        float lng
        timestamp caught_at
        enum backfill_status "complete|pending|failed"
        boolean ai_assisted
    }
    CONDITIONS_SNAPSHOTS {
        uuid id PK
        uuid catch_id FK
        float wind_mph
        string wind_dir
        float gust_mph
        float pressure_mb
        string pressure_trend
        float air_temp_f
        string sky_condition
        string tide_stage
        float tide_height_ft
        float water_temp_f
        string moon_phase
        string solunar_period
        string data_source "nws|ncei|noaa_coops"
    }
    CATCH_PHOTOS {
        uuid id PK
        uuid catch_id FK
        string storage_key
        string share_card_key
        boolean exif_stripped
    }
    SAFETY_CHECKINS {
        uuid id PK
        uuid user_id FK
        uuid trip_id FK
        string contact_name
        string contact_phone
        string contact_email
        text trip_plan_note
        timestamp due_at
        enum status "active|checked_in|alert_sent|cancelled"
        timestamp alerted_at
    }
    CREWS {
        uuid id PK
        uuid owner_user_id FK
        string name
        string invite_code UK
        timestamp created_at
    }
    CREW_MEMBERS {
        uuid id PK
        uuid crew_id FK
        uuid user_id FK
        enum role "owner|member"
        timestamp joined_at
    }
    CREW_SHARED_SPOTS {
        uuid id PK
        uuid crew_id FK
        uuid spot_id FK
        timestamp shared_at
    }
    STATE_REGULATIONS {
        uuid id PK
        string state_code
        string water_type "saltwater|freshwater"
        string zone_name
        string species
        float min_length_in
        float max_length_in
        int daily_bag_limit
        date effective_from
        text official_source_url
    }
    GUIDES {
        uuid id PK
        string business_name
        string captain_name
        string state_code
        string home_port
        string booking_url
        boolean is_featured
        enum approval_status "pending|approved|rejected"
    }
    OFFLINE_PACKS {
        uuid id PK
        uuid user_id FK
        string region_name
        jsonb bbox_coords
        timestamp expires_at
    }
```

---

## 6. ASCII Wireframes (Core Screens)

### 6.1 Paywall / Welcome Screen & "How Do You Fish?" Onboarding
```text
+--------------------------------------------------+    +--------------------------------------------------+
|  [FISH INTEL LOGO]                               |    |  Setup Step 1 of 2: How do you fish?             |
|  Know Your Water. Guard Your Spots.              |    |                                                  |
|                                                  |    |  Select your primary setup (change anytime):     |
|  * Private GPS Spots & Chartplotter GPX          |    |  +--------------------------------------------+  |
|  * Auto Tide, Wind & Pressure Per Catch          |    |  | (o) Boat with Chartplotter                 |  |
|  * Daily Score & Personal Bite Patterns          |    |  |     GPX export/import + NMEA 2000 ready    |  |
|                                                  |    |  +--------------------------------------------+  |
|  [ Annual Plan: $49.99 / yr  (Save 48%) ]        |    |  | ( ) Boat without Electronics               |  |
|  [ Monthly Plan: $7.99 / mo ]                    |    |  |     Satellite spots, bearings & tide score |  |
|  (Dynamic Trial Banner: "Start 7-Day Free Trial" |    |  +--------------------------------------------+  |
|   — hidden automatically when trial_days = 0)    |    |  | ( ) Kayak Angler                           |  |
|                                                  |    |  |     Quick-log, battery-saver & safety timer|  |
|  [ Subscribe Now ]   [ Already a Member? Sign In]|    |  +--------------------------------------------+  |
|  [ Restore Purchase (Mobile) ]                   |    |  | ( ) Wade / Shore                           |  |
|                                                  |    |  |     Tide-height focus & shore check-in     |  |
|  ----------------------------------------------  |    |  +--------------------------------------------+  |
|  Brought to you by FishSwirl, LLC                |    |                                                  |
|  & Capt. Kevin Godsey | Corpus Christi, TX       |    |  [ Continue -> Pick Home Water ]                 |
+--------------------------------------------------+    +--------------------------------------------------+
```

### 6.2 Live Trip + Safety Check-In + Catch Log & EXIF-Stripped Share Card
```text
+--------------------------------------------------+    +--------------------------------------------------+
| <- Active Trip: 02h 18m | 4.6 nm | 3 Catches     |    |  Log Catch (Offline Queued: Syncs Auto)          |
| [ Background GPS: ON (Locked OK) ]  [PAUSE][END] |    |  [ Photo Preview ]  [AI ID Species & Size (Ph3)] |
|                                                  |    |  Species: [ Speckled Trout v ]  Length: [ 19.5"] |
|  Safety Check-In: ACTIVE (Due 17:30 CST)         |    |  Lure:    [ Down South Lure - Chicken on Chain ] |
|  Contact: Sarah (+1 361-xxx-xxxx) [I'm Back Safe]|    |  Reg Check (TX): Legal (15"-20" slot, 3 bag)     |
|                                                  |    |  ----------------------------------------------  |
|  +--------------------------------------------+  |    |  AUTO SNAPSHOT (NOAA + NWS + SunCalc):           |
|  |  [Satellite Map + Private Pins + Track]    |  |    |  Wind: SE 12 mph (G 16) | Baro: 1014 mb (Rising) |
|  |         * Spot: Bird Island Flats          |  |    |  Tide: Incoming +1.4 ft | Water Temp: 74.2 F     |
|  |         ---- Active GPS Track              |  |    |  Moon: Waxing Gibbous   | Solunar: Major Window  |
|  +--------------------------------------------+  |    |  ----------------------------------------------  |
|  [ + Mark This Spot ]        [ + Log Catch ]     |    |  [ Save Catch ]    [ Generate Safe Share Card ]  |
+--------------------------------------------------+    |  (Share Card strips ALL GPS & EXIF coordinates)  |
                                                        +--------------------------------------------------+
```

### 6.3 Super Admin Panel (`admin.fishswirlguideservice.com`)
```text
+---------------------------------------------------------------------------------------------------+
| FISH INTEL ADMIN | Dashboard | Subscribers | Pricing & Trial | State Regs | Guides | Safety Logs  |
+---------------------------------------------------------------------------------------------------+
| Billing & Trial Config (Live — No Code Deploy Required):                                          |
|  Monthly Price: [$ 7.99 ]   Annual Price: [$ 49.99 ]   Free Trial Days: [ 0 ] (0 = Disabled)      |
|  Tester Bypass Code: [ OFF (Removed for Prod) ]        [ Save & Push Config ]                     |
+---------------------------------------------------------------------------------------------------+
| State Regulations Editor (TX - TPWD Active):                                                      |
|  State: [ TX ] | Species: [ Red Drum (Redfish) ] | Slot: [20.0" - 28.0"] | Bag: [3] | [ Update ]  |
+---------------------------------------------------------------------------------------------------+
| Safety Check-In Monitor: 14 Active Trips | 0 Overdue Alerts Triggered Today                       |
+---------------------------------------------------------------------------------------------------+
```

---

## 7. Detailed Breakdown of All User Flows (Every User Type)

### User Type 1: Prospective / Lapsed Angler (Unpaid Visitor)

#### 1.1 First-Person Case Scenarios
- **Scenario A — New Angler Discovery & Subscription (Web First):** I visit `app.fishswirlguideservice.com` after hearing Capt. Kevin Godsey mention FISH INTEL. I immediately see the welcome and paywall screen showing `"Brought to you by FishSwirl, LLC and Capt. Kevin Godsey"` in the header/footer, core product value, and the monthly (`$7.99/mo`) and annual (`$49.99/yr`) options. There is no free tier, so I cannot open the map, catch log, or intel tabs yet. I tap `Annual Plan`, enter my email to create my account, see whether a free trial is currently active (`0` days by default or `N` days if Capt. Kevin toggled one on), and complete Stripe Checkout. Within seconds, Stripe sends a webhook to the backend, my subscription switches to `active` (or `trialing`), and I am dropped directly into the `"How do you fish?"` setup flow.
- **Scenario B — Store App Sign-In (Cross-Platform Access):** Two weeks later, I download FISH INTEL from the iOS App Store. On the subscribe screen, I tap `Already a Member? Sign In`, enter my same email and password/magic link, and the app verifies my Stripe-backed `active` status on the server. All my web-logged catches, spots, and photos sync down into local SQLite automatically without paying twice.
- **Scenario C — Lapsed Payment Lockout & Recovery:** My credit card expires and renewal fails past Stripe's/Apple's grace period. The next time I open the web or mobile app, my session locks cleanly onto the Subscribe/Billing screen with a message that my spots, trips, and catch history are safely preserved. I update my card in Stripe Portal (or resubscribe via Apple/Google IAP), and every catch, photo, and spot unlocks immediately.

#### 1.2 Text-and-Arrow User Story / Flowchart (User Type 1)
```text
Open app.fishswirlguideservice.com or Mobile App
-> View Paywall and FishSwirl Branding Footer
-> Decision: Existing Subscriber?
   -> Yes -> Tap Sign In -> Authenticate Email -> Server Checks Subscription Status
      -> Status Active or Trialing -> Unlock App and Sync Cloud Data
      -> Status Past Due or Expired -> Lock on Subscribe Screen (Preserve All Data) -> Renew via Stripe or Store IAP -> Unlock App
   -> No -> Select Monthly or Annual Plan -> Create Account -> Complete Stripe Checkout or Store IAP -> Webhook Marks Active -> Enter Onboarding Setup
```

#### 1.3 Assumptions & Success Criteria (User Type 1)
- **Assumptions:** (1) Strictly zero free tier—unpaid users cannot preview spots or logs; (2) Stripe Customer Portal handles web card updates/cancellations; (3) In Phase 2, US App Store binary may include a compliant external link to web checkout alongside StoreKit IAP, while Google Play uses Play Billing; (4) Tester promo code mechanism exists only in pre-launch staging and is disabled in production.
- **Success Criteria:** (1) Unauthenticated/unpaid API calls to `/trips`, `/catches`, `/spots`, `/intel` return `403 Subscription Required` 100% of the time; (2) Cross-platform login unlocks identical data within 5 seconds of subscription confirmation; (3) Zero data loss occurs during lapsed -> resubscribed state transitions.

#### 1.4 Final Dependencies (User Type 1)
| Dependency | Provided By | Details & Blocking Impact |
|---|---|---|
| `app.fishswirlguideservice.com` DNS CNAME/A Record (Route53) | Client (FishSwirl, LLC) | Required to host and serve the live Stage 1 PWA under FishSwirl's domain. |
| Stripe Account, API Keys & Webhook Secret | Client (FishSwirl, LLC) | Required for web subscription checkout, trial toggles, and lapsed-status webhooks. |
| Apple Developer Org Account ($99/yr + D-U-N-S) & Google Play Console ($25) | Client (FishSwirl, LLC) | Required to register StoreKit IAP, Play Billing products, and publish store binaries. |
| RevenueCat Account & Store Shared Secrets | Client (with Dev Setup) | Syncs Apple IAP & Google Play receipts cleanly into the unified backend entitlement table. |
| Legal Pages (Terms of Service, Privacy Policy, Refund Policy) | Client (with Dev Templates) | Mandatory for Stripe activation and App Store / Google Play approval. |
| Auth, Paywall UI, Webhook Handlers & Lockout Middleware | Development Team | Core Stage 1 & Stage 2 engineering deliverables. |

---

### User Type 2: Paid Recreational Angler (4 Setup Profiles)

#### 2.1 First-Person Case Scenarios
- **Scenario A — Onboarding & Offline Trip Pack Prep:** Right after subscribing, I choose `"Kayak"` (or `"Chartplotter Boat"`, `"Boat Without Electronics"`, `"Wade / Shore"`), set my home water to Upper Laguna Madre, and in Stage 2 download an **Offline Trip Pack** before leaving the ramp—saving 48 hours of NOAA CO-OPS tides, NWS hourly winds, and MapTiler satellite/marine tiles to my phone.
- **Scenario B — Live Background Trip & Two-Tier Safety Check-In:** At 6:00 a.m. at the boat ramp, I set a **Safety Check-In** for 4:00 p.m. with my spouse's phone number and launch notes. On Web PWA, I can tap to pre-fill my SMS app; on the Store App, the server also starts a dead-man's timer. I tap `Start Trip`, lock my iPhone, and drop it in my dry box. Background GPS records my drift track every few seconds. At 3:45 p.m. back at the ramp, I tap `End Trip` and `I'm Back Safe`—cancelling the overdue alert. (If I hadn't checked in by 4:15 p.m., the server would automatically text/email my spouse with my last GPS position and trip plan.)
- **Scenario C — Offline Catch Logging, Backfill & Safe Share Card:** In a dead cell zone in Baffin Bay, I land a 24-inch Redfish. I tap `Log Catch`, snap a photo, enter `Redfish`, `24 in`, and lure `Gold Spoon` (or in Phase 3 use AI Photo ID + check Texas slot limits `20"–28"`). SunCalc immediately logs sunrise/sunset/moon/solunar offline, and the catch queues locally. When I regain signal back near Corpus Christi, the app uploads the photo (stripping GPS from any generated Share Card while saving private coords in my vault) and automatically backfills the exact timestamp's wind, gusts, barometric pressure trend, tide stage/height, and water temp from NWS/NCEI and NOAA CO-OPS. I tap `Generate Share Card` and post the clean image to Instagram—confident my secret flat is completely hidden.
- **Scenario D — Private Spots, GPX Export & Personal Intel:** I mark a productive pothole (`Mark This Spot`), view it on my private satellite map, and export a `.gpx` file to load onto my Simrad/Garmin chartplotter via SD card (or sync via NMEA 2000 Wi-Fi / ActiveCaptain in Phase 4). After logging 5+ catches, my **Daily Fishing Score** unlocks for Today and Tomorrow (powered by NOAA tide forecasts in Stage 2) and sends me a **5:30 a.m. push alert** showing my best bite window, plus detailed breakdowns by tide, wind, pressure, and moon phase in the Calendar & Season Wrapped.

#### 2.2 Text-and-Arrow User Story / Flowchart (User Type 2)
```text
Subscribe and Complete Onboarding (Pick Mode: Chartplotter or Basic Boat or Kayak or Wade -> Set Home Water)
-> Pre-Launch: Download Offline Trip Pack (Tides + Wind + Map Tiles) -> Set Safety Check-In Return Time -> Tap Start Trip
-> On Water (Online or Offline): Lock Phone -> Background GPS Records Track -> Tap Mark Spot or Log Catch (Species, Length, Lure, Photo)
   -> Offline? -> Save Locally with SunCalc Data and Pending Weather Flag -> Regain Signal -> Sync Photos + Backfill NWS/NCEI and NOAA Tide Snapshot
   -> Phase 3 Optional: Run AI Photo Species/Length ID -> Verify State Size/Bag Limit
-> Share Catch? -> Generate Share Card -> Strip All EXIF GPS and Spot Coordinates -> Export Image
-> Post-Trip: Tap End Trip -> Tap I Am Back Safe (Cancel Server Alert) -> Export or Import GPX -> Review Intel Breakdowns, Calendar, and 5:30 AM Daily Score
```

#### 2.3 Assumptions & Success Criteria (User Type 2)
- **Assumptions:** (1) Web PWA trips pause when iOS Safari locks due to Apple OS limits—disclosed clearly until Store App launch; (2) US waters only in Phase 1–3 (`api.weather.gov` + NOAA CO-OPS); (3) NOAA water temperature is null-safe because not every CO-OPS station has a water-temp sensor; (4) AI Photo Length estimation requires a visible reference object or manual confirmation and carries an explicit disclaimer.
- **Success Criteria:** (1) Zero crashes or lost catches during 8+ hours offline; (2) 100% of Share Card exports have zero GPS/EXIF metadata (`exiftool` verified); (3) Background GPS survives screen lock on iOS & Android without premature OS termination; (4) 5:30 a.m. push notifications arrive within +/- 5 minutes of user's local 5:30 a.m.

#### 2.4 Final Dependencies (User Type 2)
| Dependency | Provided By | Details & Blocking Impact |
|---|---|---|
| Map Tile Provider Account (MapTiler or Mapbox Commercial Key) | Client (with Dev Setup) | Replaces Esri World Imagery for legal paid-app use and offline `.mbtiles` caching. |
| NWS User-Agent Contact Email & NOAA CO-OPS Integration | Client Email + Dev Team | NWS requires app name + contact email in `User-Agent`; dev team builds NCEI >7d fallback. |
| Twilio SMS + Transactional Email (Postmark/AWS SES) Keys | Client (FishSwirl, LLC) | Required for server-side Safety Check-in overdue alerts and magic-link auth emails. |
| Firebase (FCM) + Apple APNs Keys | Client / Dev Team | Required for 5:30 a.m. Daily Score push alerts on iOS and Android. |
| Vision AI API Key (OpenAI / Anthropic / Gemini) [Phase 3] | Client (FishSwirl, LLC) | Powers photo species ID and length estimation with per-user rate caps. |
| Physical Chartplotter `.gpx` Test Files / SD Verification | Client (Capt. Kevin Godsey) | Verifies GPX 1.1 compatibility across Garmin, Lowrance, Simrad, B&G, Raymarine, Humminbird. |
| NMEA 2000 Gateway Test Hardware (`YDWG-02` / `W2K-1`) & Garmin Dev Approval [Phase 4] | Client (Capt. Kevin Godsey) | Required to test live boat Wi-Fi telemetry and wireless ActiveCaptain sync. |

---

### User Type 3: Private Crew Member / Crew Leader (Phase 3)

#### 3.1 First-Person Case Scenarios
- **Scenario A — Creating a Private Crew & Sharing Selective Spots:** I fish regularly with two trusted tournament partners. I open `Crews`, create `"Laguna Dawgs"`, and generate a single-use expiring invite link to text them. From my private Spots list, I select 3 specific reefs and toggle `"Share with Laguna Dawgs"`. My other 40 personal spots remain strictly invisible to them.
- **Scenario B — Viewing & Revoking Shared Access:** My buddy accepts the invite (requires their own active FISH INTEL paid subscription), sees those 3 reefs in a separate `"Crew Spots"` map layer, and shares 2 of his spots back. Later, if someone leaves the crew or I remove them, those shared pins disappear from their map on the next sync (excluding any catches they independently logged).

#### 3.2 Text-and-Arrow User Story / Flowchart (User Type 3)
```text
Paid Subscriber Opens Crews Tab -> Create Crew or Enter Invite Code
-> Join Crew (Validates Active Paid Subscription)
-> Crew Leader Selects Spot -> Toggle Share With Crew -> Spot Appears on Crew Members Map Layer
-> Crew Member Views Shared Spot -> Navigate or Log Personal Catch
-> Revoke Member or Leave Crew -> Server Removes Crew Spot Access on Next Sync
```

#### 3.3 Assumptions & Success Criteria (User Type 3)
- **Assumptions:** (1) Every crew member must hold an active paid FISH INTEL subscription; (2) Spot sharing is opt-in per spot, never whole-account; (3) Offline cached crew spots purge when membership is revoked and device syncs.
- **Success Criteria:** (1) Unshared private spots are never returned in any crew API payload; (2) Removing a member revokes map visibility immediately upon online refresh.

#### 3.4 Final Dependencies (User Type 3)
| Dependency | Provided By | Details & Blocking Impact |
|---|---|---|
| Crew RBAC Schema, Invite Tokens & Spot ACLs | Development Team | Enforces strict server-side row-level isolation for shared vs. private spots. |
| Deep-Link / Universal Link Domain Config (`app.fishswirlguideservice.com`) | Client + Dev Team | Ensures crew invite links open directly inside the PWA or Store App. |

---

### User Type 4: Charter Guide Partner (Featured FishSwirl + External Guides)

#### 4.1 First-Person Case Scenarios
- **Scenario A — FishSwirl Featured Card (Phase 1):** As Capt. Kevin Godsey (`FishSwirl, LLC`), my guide card is permanently pinned at the top of `Book a Guide` with my Corpus Christi / Upper Laguna Madre bio, boat details, and a direct booking button pointing to `fishswirlguideservice.com`.
- **Scenario B — External Guide Application & Listing (Phase 3):** As a licensed Texas or Florida fishing guide, I click `"Apply as a Guide"` inside FISH INTEL, submit my captain's license number, home port, target species, website/booking link, and bio. Once FishSwirl Admin reviews and approves my listing, subscribers fishing near my region see my verified guide card below FishSwirl's featured banner.

#### 4.2 Text-and-Arrow User Story / Flowchart (User Type 4)
```text
Open Book a Guide Tab -> View Featured FishSwirl Card (Tap Book -> Opens fishswirlguideservice.com)
-> External Captain Taps Apply as Guide -> Submit License, Port, Species, Bio, Booking URL
-> Application Enters Pending Queue -> Super Admin Reviews and Approves
-> Approved Guide Appears in Regional Directory for Anglers
```

#### 4.3 Assumptions & Success Criteria (User Type 4)
- **Assumptions:** (1) Booking transactions happen on the guide's external booking URL (`fishswirlguideservice.com` etc.) in Phases 1–3, avoiding escrow/commission accounting overhead; (2) Guides cannot see any subscriber's private spots or catch locations.
- **Success Criteria:** (1) FishSwirl remains featured #1 across all views; (2) Only admin-approved guides appear publicly in the directory.

#### 4.4 Final Dependencies (User Type 4)
| Dependency | Provided By | Details & Blocking Impact |
|---|---|---|
| FishSwirl Featured Bio, Photos & Direct Booking URL | Client (Capt. Kevin Godsey) | Required for Stage 1 Book a Guide screen. |
| Guide Vetting Criteria (USCG OUPV / State License Checks) | Client (FishSwirl, LLC) | Defines required fields and manual verification policy before approving third-party guides. |

---

### User Type 5: FishSwirl Super Admin (Capt. Kevin Godsey & Staff)

#### 5.1 First-Person Case Scenarios
- **Scenario A — Dynamic Pricing & Free Trial Control:** Before launching a Texas boat show promo, I log into `admin.fishswirlguideservice.com`, switch `Free Trial Days` from `0` to `7`, and confirm the new annual price (`$49.99`). Both the web paywall and mobile apps update dynamically without needing a developer or App Store release.
- **Scenario B — State Regulations & Affiliate Gear Management (Phase 3):** When Texas Parks & Wildlife updates Spotted Seatrout slot limits on Sept 1, I open `State Regulations`, edit the `TX -> Spotted Seatrout` rule with the new min/max inches, bag limit, and effective date, and publish. I also update seasonal affiliate gear links (rods, lures, wading gear) and inspect click metrics.
- **Scenario C — Subscriber Support & Safety Escalation:** A subscriber emails saying they changed phones or got locked out after renewing. I look up their email, verify Stripe/RevenueCat webhook sync status, inspect any active overdue Safety Check-in logs, and trigger a manual entitlement resync if needed.

#### 5.2 Text-and-Arrow User Story / Flowchart (User Type 5)
```text
Log into admin.fishswirlguideservice.com (2FA Protected)
-> Manage Billing Config (Set Prices and Toggle 0 or N Trial Days -> Sync to Clients)
-> Manage Subscribers (View Status, Inspect Stripe or IAP Webhook Logs, Resync Entitlement)
-> Manage State Regulations (Create or Update Species Size and Bag Limits by State and Zone)
-> Manage Guides and Affiliates (Approve Guide Applications, Update Affiliate Links, View Clicks)
-> Monitor Safety Check-In Queue (Audit Overdue Alert Dispatches and Delivery Receipts)
```

#### 5.3 Assumptions & Success Criteria (User Type 5)
- **Assumptions:** (1) Admin never has a UI button to browse or export private user spot coordinates (strict privacy-by-design trust commitment to anglers); (2) Changing prices on Stripe/Apple/Google requires matching pre-created Price/Product IDs selected via admin config.
- **Success Criteria:** (1) Trial toggle (`0` <-> `N` days) reflects on live web and mobile paywalls within 60 seconds; (2) Regulations updates propagate to mobile apps on next sync; (3) Zero exposure of private angler coordinates in admin analytics.

#### 5.4 Final Dependencies (User Type 5)
| Dependency | Provided By | Details & Blocking Impact |
|---|---|---|
| Admin 2FA Policy & Authorized Staff Emails | Client (Capt. Kevin Godsey) | Secures super-admin panel and billing controls. |
| Initial Texas (TPWD) Saltwater Regulations Seed Table [Phase 3] | Client + Dev Team | Ensures accurate launch data for Redfish, Trout, Flounder, Black Drum, Snapper. |
| Affiliate Program Links & Tag IDs (Amazon, Bass Pro, Tackle Direct) [Phase 3] | Client (FishSwirl, LLC) | Populates Gear Links module with revenue-attributable tracking links. |

---

## 8. Platform & Technology Stack Evaluation (Honest Contradictions Included)

### 8.1 Recommended Platform per User Type
| User Type | Recommended Primary Platform(s) | Why |
|---|---|---|
| **Unpaid Visitor / Subscriber** | **Installable Web PWA** (`app.fishswirlguideservice.com`) + **iOS & Android Store Apps** | Matches client's Stage 1 Web-first -> Stage 2 Store-apps strategy with 1 unified account/entitlement. |
| **Paid Recreational Angler** | **Offline-First Web PWA** (Stage 1) -> **Native-Grade Mobile App** (Stage 2+ primary on water) | Web cannot run background GPS when iPhone locks; native mobile is essential for pocket tracking, push, offline tiles & boat hardware. |
| **Private Crew Member** | **Web PWA + iOS/Android Mobile App** | Seamless spot sharing across devices. |
| **Charter Guide Partner** | **Web Portal Form** (`app.fishswirlguideservice.com/guides/apply`) + **In-App Directory** | Guides don't need a separate app just to submit a charter listing. |
| **FishSwirl Super Admin** | **Secure Web Admin Panel** (`admin.fishswirlguideservice.com`) | Fast data tables for pricing/trial toggles, TPWD regulations CMS, guide approvals, and safety audit logs. |

### 8.2 Tech Stack Comparison & Honest Contradictions

Evaluating **Client's Draft Stack** vs. **Flutter + Laravel 13/Livewire** vs. **React/Next.js + Node.js/Supabase**:

| Layer | Option A: Client's Draft Stack (JS PWA + Expo SDK 52 + Supabase) | Option B: Recommended Agency Stack (**Next.js/React PWA + Flutter Mobile + Laravel 13 & Livewire 3 Backend/Admin**) | Option C: Pure JS Unified (**Next.js PWA + Expo Dev Builds + Node.js/NestJS + Supabase/Postgres**) |
|---|---|---|---|
| **Stage 1 Web App (Angler PWA)** | Refactor existing plain JS PWA (no build step, IndexedDB, Leaflet). Fast to patch if clean, fragile to scale. | **Option B1:** Harden existing JS PWA for fast Stage 1 launch (or **Next.js/React PWA** with Workbox + Dexie IndexedDB) + MapLibre GL. | **Next.js / React PWA** (or Expo Web, though Expo Web has poorer PWA offline/MapLibre ergonomics). |
| **Stage 2 Store Apps (iOS/Android)** | Expo SDK 52 / React Native (`expo-sqlite`, `expo-location`, `react-native-maps`). Untested AI code; **Phase 4 NMEA TCP sockets & Live Activities force Expo Dev Builds + native Swift/Kotlin anyway**. | **Flutter** (`geolocator`/background service, `drift` SQLite, `maplibre_gl` offline `.mbtiles`, `purchases_flutter` RevenueCat, `dart:io` native TCP/UDP sockets for NMEA 2000). **Note:** Apple Watch & iOS Live Activities still require a small native Swift extension. | **Expo SDK 52+ (Dev Builds)** — only if `fishintel-app-v0.1.zip` proves clean and team has strong RN native expertise. |
| **Backend API & Scheduled Workers** | Supabase Postgres + Edge Functions. Harder to manage complex cron jobs (5:30 AM timezone push, Safety Dead-Man SMS escalation, NWS hourly caching). | **Laravel 13 + PostgreSQL (PostGIS) + Redis + Horizon Queues**. Battle-tested for Stripe/RevenueCat webhooks, scheduled safety alerts, 5:30 a.m. timezone push queues, R2 signed photo URLs, and clean REST APIs. | **Node.js (NestJS) + PostgreSQL + BullMQ/Redis** (or Supabase + separate worker). |
| **Admin Panel** | None included in client brief (would have to build custom React admin or use Supabase Studio). | **Laravel 13 + Livewire 3 (or Filament)** — builds the entire Super Admin (Trial toggle, TPWD Regs CMS, Guide approvals, Safety logs) in ~40% less time! | Custom Next.js / React Admin dashboard. |

#### Direct Contradictions (Where We Challenge Both Ideas Honestly)
1. **Contradiction on Laravel + Livewire for the Angler App:**
   - We **strongly recommend AGAINST** using Laravel + Livewire for the angler-facing web app (`app.fishswirlguideservice.com`). Livewire relies on live server round-trips (`wire:click`); 15 miles out in Baffin Bay with zero bars, Livewire freezes completely. **Use Laravel 13 + Livewire 3 strictly for the Super Admin Panel + API/Queue Backend**, and keep the angler web app a **true client-side offline-first PWA** (either hardening Kevin's existing JS PWA for Stage 1 speed or upgrading to React/Next.js PWA).
2. **Contradiction on "One Shared Codebase (Expo Web) for Web + Store Apps":**
   - Kevin asked whether Web and Store Apps should share one codebase (e.g., Expo Web). **Honest recommendation: Keep Web PWA and Store Mobile App as two tailored frontends sharing ONE backend API**, OR only share TypeScript domain logic (SunCalc, score math, validation) in a small shared package. Why? Expo Web + Leaflet/MapLibre + IndexedDB + Safari PWA quirks create compounding bugs, while keeping a dedicated lightweight Web PWA + dedicated **Flutter** (or native-hardened) Store App delivers faster coastal load times on Web AND rock-solid background GPS + offline `.mbtiles` + NMEA 2000 sockets on Mobile.
3. **Contradiction on `fishintel-app-v0.1.zip` Reuse:**
   - Because `fishintel-app-v0.1.zip` was AI-generated without package access and **never compiled or run**, rescuing untested Expo background-location + SQLite code often costs **more hours than writing clean Flutter modules**—especially if our team's mid-level app developer is a **Flutter developer**. We will inspect both zips first, extract/keep all sound business logic, and give Kevin a transparent keep-vs-rebuild comparison.

---

## 9. Parallel Mid-Level Team Timeline (In Working Days)

**Assumed Team:**
- **1 Mid-Level Full-Stack Dev** (Frontend PWA + Laravel 13 / Livewire 3 Backend & Admin)
- **1 Mid-Level App Dev** (Flutter iOS/Android — plus Swift WatchKit/Widget helper in Phase 4)
- **1 Part-Time QA Tester (0.5 FTE)**
- **1 Part-Time PM (0.5 FTE)**

### Honest Bottleneck Contradiction on Parallelism
- Because **Stage 1 is Web-First**, the **1 Frontend+Backend dev** owns almost all Stage 1 deliverables (Auth, Sync API, Cloud Photo Storage, Stripe Webhooks, Safety Timer Worker, PWA hardening, Admin Panel).
- **If the App Dev waits until Stage 1 finishes**, they sit idle—and Stage 1 drags. **Solution:** Freeze the REST API & PostgreSQL schema in **Days 1–4**, so from **Day 5 onward**, the **Full-Stack Dev builds Stage 1 Web + Backend** while the **App Dev builds Stage 2 Flutter Core (Drift SQLite, MapLibre offline, Background GPS, SunCalc)** in parallel! That overlaps Phase 1 & Phase 2 and cuts total calendar time to market by ~35%.

### Phase-by-Phase Working-Day Breakdown

| Phase | Scope | Full-Stack Dev (Days) | App Dev (Days) | Parallel Calendar Duration (Working Days) | Weeks (Approx.) |
|---|---|---|---|---|---|
| **Phase 1: Web App Launch & Cloud Core** | Route53 DNS + Netlify/Cloud setup, Auth/Accounts, Config Trial/Pricing, Stripe Webhooks & Lockout, Photo/Data Cloud Sync (R2), Existing JS/React PWA hardening, MapTiler/MapLibre migration, NWS >7d NCEI fallback, Server Safety Check-in Dead-Man Timer, FishSwirl Featured Card, Laravel 13 + Livewire Admin Panel, Real-device iPhone/Android PWA QA | **26–30 days** | *(Starts Phase 2 core in parallel from Day 5)* | **26–30 Working Days** | **~5.5–6 Weeks** |
| **Phase 2: iOS & Android Store Apps** | Flutter app (Onboarding, Auth, SQLite delta sync, Background GPS Trip Recording + Apple location review kit, Catch Log + Offline Backfill, MapTiler Offline Trip Packs, Tide-Forecast Daily Score, 5:30 a.m. Push Alerts, RevenueCat Apple/Google IAP + US Web Checkout compliance, Share Card EXIF strip, GPX Export/Import, Play Console 12-tester 14-day soak + App Store submission) | 6–8 days (Tide score, Push queue, IAP webhooks) | **30–35 days** *(if overlapped with Ph 1: +14–18 net days after Ph 1!)* | **32–38 Working Days standalone** *(or **~44–48 Working Days total** for Phase 1 + Phase 2 combined in parallel)* | **~6.5–7.5 Weeks standalone** *(~9–10 Weeks P1+P2 combined)* |
| **Phase 3: AI Vision, Regs, Crews & Growth** | AI Photo Species ID & Length Estimation, State Size/Bag Limit Engine + TPWD Seed + Admin CMS, Private Crews & Spot Sharing, Fishbrain Export + Photo EXIF GPS Bulk Importers, Guide Marketplace Sign-Up/Approval + Gear Affiliates | 14–16 days | 12–15 days | **18–22 Working Days** | **~3.5–4.5 Weeks** |
| **Phase 4: Boat Electronics & Wearables** | NMEA 2000 Wi-Fi Gateway (`YDWG-02`, `W2K-1`), Voice Catch Logging, iOS Live Activity & Android Lock-Screen Widget, Apple Watch Companion (`WatchKit`), Garmin ActiveCaptain Sync *(subject to Garmin approval)* | 3–5 days (Garmin OAuth/Sync) | 22–28 days *(+ native Swift Watch/Widget effort)* | **25–30 Working Days** | **~5–6 Weeks** |

> **Critical Delivery Note on Google Play 14-Day Rule:** As Kevin noted, new organization Play Console accounts may require **12 opted-in testers for 14 continuous days** before production approval. That 14-day soak runs in parallel during late QA/UAT if test builds are pushed early, avoiding extra delay.

---

## 10. Clarifications, Gaps & Pre-Proposal Questions (Ask Before Locking Fixed Quote)

Before locking exact fixed prices per phase, we need clarity on **10 specific items**:

1. **Access to Existing Code & Prototype (Critical):** Can you share `fishintel-web-test.zip`, `fishintel-app-v0.1.zip` (or READMEs), and a public/exported copy of the `claude.ai` prototype (`https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ`)? We cannot honestly verify how much of the existing code to keep vs. refactor without reading both zips.
2. **Backend Preference (`Supabase` vs. `Laravel 13 + PostgreSQL`):** Your brief notes *"Supabase (proposed) — Developer may propose an equivalent."* Are you open to **Laravel 13 + PostgreSQL/PostGIS + Redis + Livewire Admin** (faster admin panel, cleaner 5:30 AM push & Safety Dead-Man queues, zero Supabase vendor quirks, still 100% FishSwirl-owned), or do you strictly want Supabase + Edge Functions?
3. **Mobile Codebase Preference (`Flutter` vs. `Expo React Native`):** If `fishintel-app-v0.1.zip` has never been installed or compiled, are you open to **Flutter** for Phase 2–4 mobile apps (stronger offline `.mbtiles` maps, native background GPS, direct NMEA 2000 TCP/UDP sockets) if it delivers faster/more reliably, or do you require keeping Expo/React Native?
4. **Esri Map Replacement Approval:** Are you comfortable migrating map tiles from Esri World Imagery to **MapTiler (or Mapbox) + NOAA Marine Charts** so offline trip packs and paid subscriptions are 100% license-compliant?
5. **Safety Check-In Escalation Rules:** For the automatic overdue alert (`"alert if not back by set time"`), do you confirm **SMS (Twilio) + Email** via our server timer is the right behavior (incurring small per-SMS Twilio cost), and what default grace window (e.g., 15 or 30 minutes) should apply?
6. **US-Only External Checkout vs. Apple/Google IAP:** Do you want **both** native Apple/Google IAP (1-tap inside the apps) **and** a US-compliant link to Stripe web checkout (0% Apple fee under current US rules), or IAP-only inside the store apps?
7. **AI Photo Species & Length Cost Model (Phase 3):** Vision API calls cost ~$0.002–$0.01 per photo scan. Should we enforce a fair-use monthly scan cap per subscriber (e.g., 50–100 scans/month) to protect your $7.99/mo margin?
8. **State Regulations Scope (Phase 3):** At Phase 3 launch, should we seed **Texas (TPWD saltwater)** first and let you add neighboring Gulf states (LA, FL, AL, MS) via the Admin CMS, or do you have a specific list of launch states?
9. **Hardware Access for Phase 4:** Will FishSwirl provide sample data logs or remote/on-boat testing with a **Yacht Devices YDWG-02 / Actisense W2K-1** gateway and confirm whether you have applied to the **Garmin Developer Program** yet?
10. **DNS & Existing Website Independence:** We confirmed `fishswirlguideservice.com` runs on AWS Route53/CloudFront and `fishswirl.com` runs Google Workspace email. Confirm who holds Route53 access to point `app.fishswirlguideservice.com` cleanly without touching the main charter site or email MX records.

---

## 11. Internal Commercial Notes (For Ashu / Aatish Before Sending)

- **Pricing Strategy:** Do **not** quote exact locked dollars blindly before opening `fishintel-web-test.zip` and `fishintel-app-v0.1.zip`, OR provide **indicative phase ranges** clearly labeled *"Subject to 24-hour audit of your two zips + prototype"* so Kevin sees immediate competence and transparency (especially since he also received a `$12/hr` cold email from `techmeants.com`!).
- **Recommended Indicative Fixed-Price Ranges (Mobrilz / TrueWeb):**
  - **Phase 1 (Web App Launch + Cloud Sync + Stripe + Admin Panel):** `$3,800 – $4,800 USD` (`26–30 Working Days`)
  - **Phase 2 (iOS & Android Store Apps + Background GPS + IAP + Tide Score + 5:30 AM Push + Offline Trip Packs):** `$5,200 – $6,500 USD` (`32–38 Working Days standalone`, or ~20 net days if overlapped with Phase 1)
  - **Phase 3 (AI Photo ID, State Regs Engine, Private Crews, Importers, Guide Portal & Affiliates):** `$3,200 – $4,200 USD` (`18–22 Working Days`)
  - **Phase 4 (NMEA 2000 Wi-Fi Gateway, Voice Logging, Widgets, Apple Watch, Garmin Sync):** `$4,500 – $6,000 USD` (`25–30 Working Days`, Garmin conditional on Garmin approval)
- **Portfolio Links Check (Action Required Before Sending):**
  - Verified Mobrilz App Store & Google Play links from repository records:
    - **Taxiscout24** (`https://www.taxiscout24.com/`) — Flutter Mobile + Web real-time GPS tracking & dispatch. *(Insert exact Play/App Store links if public listing desired.)*
    - **LocaFri** ([Google Play](https://play.google.com/store/apps/details?id=com.locafri.app) | [App Store](https://apps.apple.com/us/app/locafri/id6749140247)) — Cross-platform booking & automated payment checkout.
    - **KoreMe** ([Google Play](https://play.google.com/store/apps/details?id=com.koreme.app) | [App Store](https://apps.apple.com/us/app/mykoreme/id6784136161)) — Scheduled workflows, digital records, multi-role mobile + web.
  - **CRITICAL:** Kevin specifically asked for *"Links to 2-3 apps you've published on both the App Store and Google Play; at least one with background location, and one with subscriptions"* and *"One or two past clients we can speak with."* **Aatish must plug in the exact Play/App Store link of a live subscription-billing app + 1–2 client contact references before sending!**

---

## 12. Recommended Client Email Reply (Ready to Send — No Meeting Pitch)

**Subject:** Re: FISH INTEL: Developer Brief — Architecture Review, Phased Plan & Next Steps

Hi Capt. Kevin,

Thanks for sharing the **FISH INTEL** brief. We reviewed your full feature list, checked your current setup on `fishswirlguideservice.com` (and confirmed `app.fishswirlguideservice.com` is ready to be pointed cleanly without affecting your charter website or `fishswirl.com` email), and mapped out all technical and store-policy requirements.

Everything in your brief is completely doable. Below is our direct response to each of the six items you requested so we can either refine this into a locked fixed-price proposal once you share the two zips and prototype access, or move straight into Phase 1.

---

### 1. Recommended 4-Phase Split, Indicative Pricing & Timeline
To protect your Phase 1 launch timeline and keep each awardable milestone clean, we recommend splitting the remaining build and unbuilt features into **4 distinct phases** (with Phase 1 and Phase 2 overlapped slightly on backend contracts if awarded together):

- **Phase 1 — Live Web App (`app.fishswirlguideservice.com`), Cloud Sync, Stripe & Admin Panel:**
  - *Scope:* Account auth (email/magic link), "How do you fish?" 4-mode onboarding, Stripe subscriptions (config-driven `$49.99/yr` & `$7.99/mo` + `0` or `N`-day trial toggle + lapsed lockout keeping data safe), automatic cloud backup/sync **including photos** (fixing iOS Safari storage eviction), NWS >7-day historical fallback (NOAA NCEI), MapTiler/MapLibre satellite/marine map migration, **server-side Safety Check-In auto-alert timer**, EXIF-stripped Share Cards, GPX import/export, FishSwirl Featured Guide card, and a Super Admin Panel (plus tester code removal and handover docs).
  - *Indicative Timeline & Price:* **26–30 Working Days (~5.5–6 Weeks)** | **USD $3,800 – $4,800** *(fixed quote locked upon reviewing `fishintel-web-test.zip`)*.
- **Phase 2 — iOS & Android Store Apps (Core Mobile + Background GPS + IAP + Tide Score + Push):**
  - *Scope:* Shared-account sync, **background GPS trip tracking with phone locked** (including full Apple Location Review justification package), **Apple IAP + Google Play Billing via RevenueCat** (plus US-compliant web checkout link option), **Tide-Forecast-powered Daily Fishing Score**, **5:30 a.m. timezone-aware push alerts**, **Offline Trip Pack pre-download** (48h tides + wind + `.mbtiles` offline map region), mobile GPX & EXIF-stripped Share Cards, plus Google Play 14-day closed tester rollout and App Store submission.
  - *Indicative Timeline & Price:* **32–38 Working Days (~6.5–7.5 Weeks)** standalone *(or ~20 net days if overlapped with Phase 1)* | **USD $5,200 – $6,500**.
- **Phase 3 — Intelligence, State Regulations, Private Crews, Importers & Guide/Affiliate Hub:**
  - *Scope:* AI Photo Species ID & length estimation (with fair-use scan caps), **Admin-managed State Size & Bag Limits engine** (seeded with Texas TPWD saltwater rules at launch), **Private Crews** (selective spot sharing & revocation), Fishbrain export + bulk Phone Photo EXIF GPS importers, Guide Sign-Up approval workflow, and tracked Gear Affiliate links.
  - *Indicative Timeline & Price:* **18–22 Working Days (~3.5–4.5 Weeks)** | **USD $3,200 – $4,200**.
- **Phase 4 — Boat Electronics & Wearables:**
  - *Scope:* Live boat telemetry via NMEA 2000 Wi-Fi Gateways (`YDWG-02`, `Actisense W2K-1`), Voice catch logging, iOS Live Activity & Android lock-screen widgets, native Apple Watch companion app, and Garmin ActiveCaptain wireless sync *(contingent on Garmin Developer Program approval)*.
  - *Indicative Timeline & Price:* **25–30 Working Days (~5–6 Weeks)** | **USD $4,500 – $6,000**.

---

### 2. Recommended Architecture & Codebase Strategy
- **Should Web and Store Apps share one codebase?**
  - **Recommended:** Keep **one unified backend/database** serving **two purpose-built frontends** (an offline-first **Web PWA** + a dedicated **iOS/Android Mobile App**), rather than forcing Expo Web to run your PWA. Expo Web adds bundle weight and friction with Safari offline IndexedDB and marine tile rendering, whereas keeping a dedicated lightweight Web PWA ensures fast loading on weak coastal signal while the store app delivers rock-solid background GPS and offline map packs.
- **Recommended Backend & Mobile Stack:**
  - **Backend & Super Admin:** **PostgreSQL (PostGIS) + Redis + Laravel 13 / Livewire 3** (or Node.js/Supabase if you strictly prefer Supabase). A dedicated API + worker queue handles Stripe/RevenueCat webhooks, **server-side Safety Check-in dead-man alerts** (crucial if a phone dies offshore), **5:30 a.m. local-time push dispatches**, and your **TPWD/State Regulations CMS** much more reliably than client-only timers.
  - **Mobile Apps:** **Flutter** (or **Expo Development Builds** if `fishintel-app-v0.1.zip` proves clean upon review). Note that Phase 4 features like raw TCP/UDP NMEA 2000 Wi-Fi sockets, iOS Live Activities, and Apple Watch (`WatchKit`) require native capabilities that Flutter + a small Swift extension handle very cleanly.
- **Important Technical & Compliance Findings Upfront:**
  1. **Store Payment Rules (US App Store):** Under the 2025–2026 *Epic v. Apple* court ruling, US App Store apps may legally link to external Stripe web checkouts at **0% Apple fee** without scare screens. We recommend keeping **Apple/Google IAP (RevenueCat)** for frictionless 1-tap mobile conversions while optionally offering a compliant US web-checkout link.
  2. **Esri World Imagery Licensing:** Esri restricts commercial paid-app redistribution and offline tile caching. We recommend migrating to **MapTiler + MapLibre GL** (open `.mbtiles` offline packs with clear commercial licensing) paired with **NOAA Marine Charts**.
  3. **NWS 7-Day Observation Limit:** `api.weather.gov` only keeps **7 days** of station observations. For anglers syncing >7 days offline or importing older photos, our backend adds **NOAA NCEI** historical fallback so backfill never fails silently.
  4. **State Size & Bag Limits:** There is no single free federal API for all 50 states, so we build a clean admin-editable rules engine starting with **Texas TPWD** saltwater rules.

---

### 3. What We Would Keep, Fix, or Replace in Existing Code
Because `fishintel-web-test.zip`, `fishintel-app-v0.1.zip`, and the Claude prototype (`Sign in` gated) were not attached to this forward, we have not yet audited the source files. Once you share both zips and prototype export/screenshots, we will preserve sound domain logic (`SunCalc` math, NOAA/NWS station lookups, GPX structure, EXIF-stripping privacy rules) and inspect what to keep vs. refactor—specifically replacing tester-code auth, adding photo cloud sync, fixing >7-day weather backfill, replacing Esri tiles, and verifying the untested Expo v0.1 build vs. Flutter.

---

### 4. Published App Examples & Client References
Here are live multi-platform apps delivered by our team (published across App Store / Google Play):
- **Taxiscout24** (`https://www.taxiscout24.com/`) — Real-time GPS tracking & field dispatch across mobile & web *(Aatish: please attach exact store link if needed)*.
- **LocaFri** — [Google Play](https://play.google.com/store/apps/details?id=com.locafri.app) | [Apple App Store](https://apps.apple.com/us/app/locafri/id6749140247)
- **KoreMe** — [Google Play](https://play.google.com/store/apps/details?id=com.koreme.app) | [Apple App Store](https://apps.apple.com/us/app/mykoreme/id6784136161)
- **[Aatish: Insert 1 live App Store + Google Play link specifically showcasing recurring Subscriptions / IAP + 1–2 Past Client Contact References before sending]**

---

### 5. Team, Location & Ownership Guarantees
- **Who does the work:** Dedicated India-based engineering pod (1 mid-level Full-Stack/Backend developer, 1 mid-level Mobile App developer, 1 part-time QA tester, and 1 part-time Project Manager) managed directly with daily/twice-weekly progress updates, staging links, and Git commits.
- **100% FishSwirl Ownership:** All accounts (Apple Developer, Google Play, Stripe, Hosting, Database, GitHub repo) stay in **FishSwirl, LLC's** name with zero secret keys shipped in app binaries and full deployment/price-config handover docs included.

---

### 6. Quick Clarifications to Lock Your Fixed Quote
If you'd like us to lock exact fixed pricing and milestones for Phase 1–4, please send over:
1. `fishintel-web-test.zip`, `fishintel-app-v0.1.zip`, and public/PDF access to the Claude prototype.
2. Whether you prefer keeping **Supabase** or using **Laravel 13 + PostgreSQL/PostGIS** (with a Livewire Super Admin panel), and whether you are open to **Flutter** for the mobile apps.
3. Confirmation on migrating from **Esri** to **MapTiler + NOAA Marine Charts** for compliant offline trip packs.
4. Whether **Texas (TPWD saltwater)** should be the seeded Phase 3 launch state for size/bag limits.

Once you share the two zips and confirm those points, we will reply promptly with a finalized fixed-price breakdown and milestone schedule.

Best regards,  
**Aatish Roy**  
True Web India / Mobrilz  
`sales@trueweb.agency`

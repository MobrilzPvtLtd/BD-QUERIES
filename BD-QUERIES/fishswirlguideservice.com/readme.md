# fishswirlguideservice.com — FISH INTEL (FishSwirl, LLC)

## Query Metadata
- **Query Name:** FISH INTEL Subscription Fishing App (`fishswirlguideservice.com`)
- **Folder:** `BD-QUERIES/fishswirlguideservice.com/`
- **Antigravity Conversation ID:** `fc3b7146-0340-420c-8565-5133fb83e7bd`
- **Client / Owner:** Capt. Kevin Godsey — FishSwirl, LLC (`kevin@fishswirl.com`, `+1 361-774-2114`, Upper Laguna Madre / Corpus Christi, Texas, USA)
- **Sales Rep / Forwarding Chain:** Aatish Roy (`sales@trueweb.agency`) ← `ankit.singh@trueapp.si` ← `juhi.arora@techmeants.com` (`$12/hr` outreach reply)
- **Target Markets:** Phase 1–2 Launch in Texas Saltwater (Upper Laguna Madre / Baffin Bay / Corpus Christi), then US-wide
- **Target Web App Domain:** `app.fishswirlguideservice.com`
- **Status:** New BD Query `#60` — Discovery Audit, Architecture Contradictions, Full BA Spec & Reply Ready (`2026-12-01`)
- **Last Updated:** 2026-12-01

## Live Reverse-Engineering & External Verification (`2026-12-01`)
- **Existing Website (`https://www.fishswirlguideservice.com/`):** Live **Next.js** fishing charter website behind **AWS CloudFront** (`18.164.217.*`, Route53 `awsdns`), hosted on a charter-booking platform (`guide_websites/2668`, `dlsmyzcs6vrg4.cloudfront.net`, GiftUp integration). Features trips & rates (`$495–$1,595`), photo gallery, fishing reports, target species (Redfish, Speckled Trout, Black Drum, Flounder), and Captain Kevin Godsey bio.
- **Target App Subdomain (`app.fishswirlguideservice.com`):** Verified via `dig` & `curl` (`2026-12-01`) — **no DNS A/CNAME record exists yet**; must be configured in Route53 (`awsdns`) during Stage 1 Web Launch.
- **Email Domain (`fishswirl.com`):** Verified via `dig MX/A` (`2026-12-01`) — uses **Google Workspace** (`aspmx.l.google.com` MX records, `A: 160.153.0.161`, no active web server on `fishswirl.com`).
- **Clickable Prototype (`https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ`):** Checked via `obscura` browser (`2026-12-01`) — gated behind `"Sign in to view this page"` on `claude.ai`; requires client export/screenshots or public share access.
- **Attached Codebases (`fishintel-web-test.zip`, `fishintel-app-v0.1.zip`):** Referenced as `"shared on request"` in the forwarded brief and **not yet present locally** on disk. Code-level review items in the spec flag exact areas to inspect once both zips and READMEs are shared.
- **Verified Technical & Regulatory Findings (`2026-12-01`):**
  1. **US App Store External Checkout Rules:** Under the 2025–2026 *Epic v. Apple* contempt injunction, US-storefront iOS apps may link to external Stripe web checkout without Apple's 27% fee or scare screens, though native StoreKit/Google Play IAP (via RevenueCat) remains valuable for 1-tap conversion and non-US expansion.
  2. **Esri World Imagery Licensing:** Esri restricts offline tile caching (`Allow Clients to Export Cache Tiles`) and commercial consumer redistribution; **MapTiler + MapLibre GL** (`.mbtiles`/`.pmtiles`) or **Mapbox Tile Packs v2** is recommended for paid offline trip packs.
  3. **NWS Observation 7-Day Limit:** `api.weather.gov` retains station observations for **only 7 days**, requiring backend caching or **NOAA NCEI** fallback for older offline-queued catches, Fishbrain imports, or photo-GPS imports.
  4. **State Size & Bag Limits:** No single federal REST API exists for all 50 US states; launch requires an admin-managed **Texas Parks & Wildlife (TPWD)** regulations database expandable per state.

## Artifacts
- [fish_intel_platform_brd_sow.md](fish_intel_platform_brd_sow.md) — Complete Relevance & Feasibility Audit, Contradictions, Graphify Architecture Map, 4-Phase SOW, BRD, FRD, ERD, ASCII Wireframes, 5 User-Type Flows (first-person + icon-free arrow flowcharts), Assumptions & Success Criteria, `Final Dependencies` Tables, Tech Stack Analysis (Flutter + Laravel 13/Livewire vs. Next/Node vs. Expo + Supabase), Parallel Mid-Level Team Timeline in Working Days, Clarifications/Gaps, and Ready-to-Send Client Email Reply.

## Cross-Repository Relevance (Graphify Links)
- [BD-QUERIES/Hurricane/readme.md](../Hurricane/readme.md) (`M11`) — US NOAA/NWS weather telemetry, offline emergency readiness, and coastal safety workflows.
- [BD-QUERIES/Moto-Vlogging-Subscription-App/readme.md](../Moto-Vlogging-Subscription-App/readme.md) (`M16`) — Subscription monetization (Stripe + Apple/Google IAP), GPS route/trip recording, and media privacy.
- [BD-QUERIES/Soil-Infiltration-App-Development-Plan/readme.md](../Soil-Infiltration-App-Development-Plan/readme.md) (`M3`) — Field GPS + offline-first SQLite sync + scientific environmental data logging.
- [BD-QUERIES/Daily-Memo-App/readme.md](../Daily-Memo-App/readme.md) (`M5`) — Offline-first mobile architecture, local notifications, and verified live App Store/Google Play portfolio links (`mykoreme.com`, `chalo-reisen.de`, `locafri.ch`).
- [BD-QUERIES/Bird-Quiz-App-Development/readme.md](../Bird-Quiz-App-Development/readme.md) (`M6`) — Wildlife/species identification UX patterns.
- [BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md](../WestwoodWay-Food-Delivery-App/readme.md) (`M19`) — Background GPS tracking, Stripe billing, Flutter + Laravel 13/Livewire evaluation, and mid-level parallel team sizing.
- [BD-QUERIES/thedroneguynetwork.com/readme.md](../thedroneguynetwork.com/readme.md) (`W13`) & [BD-QUERIES/paulhamilton.com/readme.md](../paulhamilton.com/readme.md) (`W12`) — Subdomain cutover, DNS/Google Workspace protection, and TrueWeb/Mobrilz agency scoping discipline.

---

## Version History

### Version 1.0 (2026-12-01) — Initial Inquiry Audit, Live Verification & Complete BA/SOW Specification
- **I (Input):** Forwarded Developer Brief for **FISH INTEL** by Capt. Kevin Godsey (`FishSwirl, LLC`) via Aatish Roy (`sales@trueweb.agency`) / `ankit.singh@trueapp.si`, plus live reverse-engineering of `https://www.fishswirlguideservice.com/`, DNS checks on `fishswirl.com` and `app.fishswirlguideservice.com`, access check on `https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ`, and live research on Apple/Google billing rules, Esri licensing, NWS 7-day limits, and US state fishing regulations.
- **M (Mission):** Register new BD Query `#60` (`BD-QUERIES/fishswirlguideservice.com/`), validate feasibility and expose architectural/scope contradictions, deliver complete SOW/BRD/FRD/ERD/Wireframes/5-User-Type Flows/Dependencies/Tech/Timeline/Clarifications/Ready-to-Send Reply, and synchronize `BD-QUERIES/INDEX.md`, root `readme.md`, and OmniRoute memory.
- **E (Execute):**
  - Task 1: Created `BD-QUERIES/fishswirlguideservice.com/readme.md` (`Version 1.0`).
  - Task 2: Author `BD-QUERIES/fishswirlguideservice.com/fish_intel_platform_brd_sow.md`.
  - Task 3: Register query `#60` (`M20`) in `BD-QUERIES/INDEX.md` with Graphify cross-links.
  - Task 4: Update root `readme.md` (Section 1 Master Map + `Version 2.12`), persist OmniRoute memory, and run final verification.
- **T (Testing):** Verify all files exist, confirm zero icons in arrow flowcharts, verify balanced Mermaid blocks, confirm `Final Dependencies` table structure, verify all relative links resolve, and confirm prior versions in root `readme.md` remain untouched.

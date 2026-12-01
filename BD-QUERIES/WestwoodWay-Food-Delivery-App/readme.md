# WestwoodWay — UK Multi-Restaurant Food Delivery Platform

## Query Metadata
- **Query Name:** WestwoodWay Food Delivery App Proposal
- **Folder:** `BD-QUERIES/WestwoodWay-Food-Delivery-App/`
- **Antigravity Conversation ID:** `a8e6199c-0079-452c-8c02-90207a6b2501`
- **Original Title:** WestwoodWay Food Delivery App Proposal
- **Client / Company:** WestwoodWay (Up-and-coming UK multi-restaurant food delivery startup)
- **Target Market:** United Kingdom (Launching all over the UK)
- **Requested Initial Storefront:** Google Play Store (Android Customer App first; multi-restaurant marketplace; full standard delivery app features)
- **Last Modified:** 2026-12-01
- **Transcript Exported:** No (Active session `a8e6199c-0079-452c-8c02-90207a6b2501`)

## Summary / Preview
Pre-sales Business Analysis, SOW, BRD, FRD, ERD, Wireframes, User Flows, Dependency Ledger, Tech Stack & Parallel Mid-Level Timeline assessment for **WestwoodWay** — a UK-wide multi-restaurant food delivery marketplace starting with an Android Customer App on Google Play Store, paired with the mandatory supporting portals (Restaurant Order/Menu Portal, Super Admin Dashboard, and Delivery Partner / Driver workflow depending on whether WestwoodWay operates its own courier fleet or restaurant self-delivery).

## External Research & Verification (`2026-12-01`)
- **Brand & Domain Check:** Web search for `"WestwoodWay"`, `westwoodway.co.uk`, `westwoodway.com`, and UK Companies House shows no live consumer food-delivery website or registered food-delivery app under `WestwoodWay` yet (note: "Westwood Way" is also a known Coventry business park road, CV4 — client is an early-stage / pre-launch startup). No live site exists to screenshot/reverse-engineer with REA.
- **UK Regulatory & Technical Findings Applied:**
  - **UK FSA FHRS (Food Hygiene Rating Scheme):** Public API available to verify/display vendor hygiene scores (0–5) during restaurant onboarding and storefront display.
  - **UK Allergen & Distance Selling / Natasha's Law (PPDS):** Online menus must expose the 14 UK allergens per item *before* checkout and pass allergen notes cleanly onto kitchen slips/receipts with timestamped audit logs.
  - **UK Split Marketplace Payments:** **Stripe Connect (Express, GBP)** handles customer card / Google Pay checkout (with 3D Secure 2 / SCA), platform commission split, and automated Faster Payments payouts to UK restaurants/drivers without WestwoodWay requiring an FCA payment-institution license.

## Cross-Repository Relevance
- [Super-App](../Super-App/readme.md) (`e5b80354`) — Closest multi-sided delivery/marketplace sibling (Customer + Vendor + Driver + Admin architecture, Uber Eats-style dispatch & Flutter + Laravel/Node comparison).
- [aurea-plan.com](../aurea-plan.com/readme.md) (`4948e2dd`) — Smart restaurant platform (digital menus, ordering workflows, POS integration considerations, European market).
- [MEP-Maintenance-App-Analysis](../MEP-Maintenance-App-Analysis/readme.md) (`09e8c190`) — Real-time field dispatch, live tracking, Stripe Connect/payment splits, Flutter + Laravel 13/Livewire architecture, and parallel mid-level team bottleneck calibration.
- [varnikaindia.com](../varnikaindia.com/readme.md) (`857e26c4`) — Flutter + Laravel 13/Livewire modular phasing, real-time slot/order sync, and clear feature-by-feature scoping for client clarity.
- [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`) — Multi-tenant merchant marketplace catalog, order lifecycle, and commercial milestone structuring.

## Deliverables
- [westwoodway_food_delivery_brd_sow.md](westwoodway_food_delivery_brd_sow.md) — Complete Feasibility, Graphify Map, BRD/SOW/FRD, ERD, Wireframes, First-Person User Flows, Text-and-Arrow User Stories, Assumptions & Success Criteria, `Final Dependencies` Table, Platform & Tech Evaluation, Parallel Mid-Level Team Timeline, Clarifications, and Ready-to-Send Client Email Reply.

## Version History

### Version 1.0 (2026-12-01) — Initial Inquiry Analysis, Relevance Mapping & Full BA/SOW Specification
- **I (Input):** Client email thread for **WestwoodWay** requesting best price for a Google Play Store (Android) food delivery app launching UK-wide with multi-restaurant marketplace support and standard full delivery app features; repository cross-check against `BD-QUERIES/` and `CONVERSATIONS/`; live web verification for WestwoodWay and UK food-delivery marketplace compliance.
- **M (Mission):** Determine relevance to existing `KRUTKARSHPERSONAL` knowledge base, establish a dedicated query folder, author the complete BA/SOW/BRD/FRD/ERD/Wireframe/Flowchart/Dependency/Tech/Timeline/Clarification/Email-Reply package, and sync `BD-QUERIES/INDEX.md` and root `readme.md`.
- **E (Execute):**
  - Task 1: Created `BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md` (`Version 1.0`) with metadata, external UK research, cross-repo links, and I-M-E-T plan.
  - Task 2: Authored `BD-QUERIES/WestwoodWay-Food-Delivery-App/westwoodway_food_delivery_brd_sow.md`.
  - Task 3: Registered query `#57` (`M19`) in `BD-QUERIES/INDEX.md` with Graphify topology cross-links.
  - Task 4: Updated root `readme.md` Section 1 Master Map and appended `Version 2.8 (2026-12-01)`.
- **T (Testing):** Verify all files exist and are non-empty, confirm zero icons in arrow flowcharts, verify balanced Mermaid syntax, validate `Final Dependencies` table structure, confirm relative links resolve across all touched files, and verify all prior versions in root `readme.md` remain intact.

### Version 1.1 (2026-12-01) — Client Clarification Email Queued / Sent Confirmation
- **I (Input):** User confirmation: *"Okay update all readme and grpahify files accoridngly, I am going to send this email to tyhe client"*.
- **M (Mission):** Persist the sent-email state (5 scope-lock questions covering Track A vs. Track B delivery model, Restaurant Web Portal vs. Play Store app, Stripe Connect UK GBP split payouts, UK postcode coverage + landing website, and commission/subscription revenue model; Flutter Android-first with iOS Phase 2 readiness) across the query spec, folder `readme.md`, `BD-QUERIES/INDEX.md` Graphify map, and root `readme.md`.
- **E (Execute):** Appended Section 11 dispatch status to `westwoodway_food_delivery_brd_sow.md`, appended `Version 1.1` to `readme.md`, updated Graphify node `M19` in `BD-QUERIES/INDEX.md` to `[Email Sent 2026-12-01]`, and appended `Version 2.9` to root `readme.md`.
- **T (Testing):** Verified `Version 1.0` remained intact, Mermaid fences are balanced, and all cross-file statuses and links match.

# Varnika India — Android & iOS Mobile App + POS/Website Sync

## Query Metadata
- **Query Name:** Varnika India Mobile App (`varnikaindia.com`)
- **Folder:** `BD-QUERIES/varnikaindia.com/`
- **Conversation IDs:** `857e26c4` (Initial BRD/SOW), `5cd2541e` (Relevance Discovery & Live Verification, `2026-12-01`)
- **Client:** Varnika India (`https://varnikaindia.com/`, `hello@varnikaindia.com`, `+91 86570 38022`)
- **Locations Observed:** Corporate Office — 1st Floor, Gama House, Gaondevi Road, Bhandup West, Mumbai – 400078; Branch — R City Mall, Ghatkopar, Mumbai
- **Date Received:** 2026-11-30
- **Deliverable:** `varnika_india_app_brd_sow.md`

## Summary / Preview
Varnika India (ear piercing, baby ear piercing, men ear piercing, nose piercing, aftercare products, hypoallergenic jewellery, nail treatment, and nail art) wants to explore an **all-round service & feature-ready mobile app** (Android & iOS), with **primary priority** on **Appointment Bookings and live available-slot checking synchronized with POS/Website data**, plus understanding **feature-by-feature costing** for add-ons (online product purchases, offers, loyalty points, and appointment management).

**Key Reverse-Engineering Finding (`varnikaindia.com`):**
- `https://varnikaindia.com/` is currently a **static HTML export** (originating from WordPress 6.8.2 + Elementor 3.32.2 + Astra theme at `aimsources.com/varnika/`).
- Its "Book Appointment" CTA scrolls to a plain HTML form (`<form action="contactus.php" method="post">`) collecting Name, Mobile Number, DOB (Day/Month/Year), Email, Service dropdown (7 services), Appointment Date (`input[type="date"]`), and Message.
- There is **no live slot engine, no e-commerce cart, and no POS/database integration** on the current website. Synchronization requires either integrating with an existing in-store POS API (if they use one) or establishing a central Laravel 13 + Livewire 3 backend/POS hub that powers the Mobile App, Store Desk, and an embedded Website booking widget.

## External References
- Existing Website Inspected: `https://varnikaindia.com/` (Apache, static HTML export from `https://aimsources.com/varnika/`, `contactus.php` form, 7 services listed, WhatsApp `https://wa.me/918657038022`, Instagram `https://www.instagram.com/varnika_india/`, Facebook `https://www.facebook.com/varnikaindia`).
- Privacy Policy Inspected (`2026-12-01`): `https://varnikaindia.com/privacy-policy.html` (confirms **Varnika India** entity & collection of name, phone, email, DOB, address, and service preferences).

## Cross-Repository Relevance
- [Elissian-Wellness-Booking-Platform-Proposal](../Elissian-Wellness-Booking-Platform-Proposal/readme.md) (`dcab6cd2`) — Closest functional sibling (Fresha-style multi-branch wellness/salon booking, Super Admin & Branch Admin, iOS/Android app, notifications).
- [Kiran-Raja-Website-Automation](../Kiran-Raja-Website-Automation/readme.md) (`9e38557c`) — India (`INR`) commercial sibling & static-website-to-live-booking + WhatsApp/SMS/email automation pattern.
- [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`32acf5d6`) — Catalog sync & online store pattern relevant to Phase 2 (`M2: Online Product Store`).
- [Daily-Memo-App](../Daily-Memo-App/readme.md) (`db5bcf30`) & [MOBILE-DENTAL-APP-DISCUSSION](../MOBILE-DENTAL-APP-DISCUSSION/readme.md) (`9afabdcd`) — Phased mobile MVP vs. add-on milestone structuring & hygiene-sensitive appointment workflows.
- [Clinic-Workflow-Analysis-Prototype](../../CONVERSATIONS/Client-Projects-Delivery/Clinic-Workflow-Analysis-Prototype/readme.md) (`9b56584e`) & [polavida](../../CONVERSATIONS/Client-Projects-Delivery/polavida/readme.md) (`738d93b8`) — Slot & event calendar delivery analogs in `CONVERSATIONS/Client-Projects-Delivery/`.

## Version History

### Version 1.0 (2026-11-30)
- **I (Input):** Client Q&A response + live HTML/form reverse-engineering of `https://varnikaindia.com/`.
- **M (Mission):** Create a complete BA & Technical Analysis package (`varnika_india_app_brd_sow.md`) covering Feasibility, Approach, Graphify Domain/System Map, SOW, BRD, FRD, ERD, Wireframes, First-Person User Flows, Text-and-Arrow User Stories, Assumptions & Success Criteria, Final Dependencies, Platform & Tech Stack Recommendations (Flutter + Laravel 13/Livewire 3), Parallel Mid-Level Team Timeline in Days, Clarifications/Gaps, and Ready-to-Send Client Email Reply.
- **E (Execute):**
  - Task 1: Update root `readme.md` (Version 1.4) and create `readme.md` (Version 1.0).
  - Task 2: Author `varnika_india_app_brd_sow.md`.
  - Task 3: Register query in `queries/INDEX.md`.
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Verify all artifacts exist, all markdown links resolve, no earlier versions in `readme.md` were altered, and every prompt requirement is satisfied.

### Version 1.1 (2026-11-30)
- **I (Input):** User request to merge `varnikaindia.com` and `Varnika-India-Mobile-App` folders into `queries/varnikaindia.com/`.
- **M (Mission):** Consolidate all Varnika India query artifacts under `queries/varnikaindia.com/`, restore/update `readme.md`, update `queries/INDEX.md`, and append `Version 1.5` to root `readme.md`.
- **E (Execute):** Moved `queries/Varnika-India-Mobile-App/` to `queries/varnikaindia.com/`, updated `readme.md` (restoring Version 1.0 and appending Version 1.1), updated `queries/INDEX.md`, and appended `Version 1.5` to root `readme.md`.
- **T (Testing):** Verified `queries/Varnika-India-Mobile-App/` no longer exists, `queries/varnikaindia.com/` contains `readme.md` and `varnika_india_app_brd_sow.md`, and `queries/INDEX.md` points to `varnikaindia.com/readme.md`.

### Version 1.2 (2026-12-01)
- **I (Input):** Context search & relevance audit for `varnikaindia.com` (conversation `5cd2541e`) following the `Version 2.0`–`2.2` repository restructure (`queries/` → `BD-QUERIES/` + Graphify cross-domain mapping + Command 8 main `readme.md` sync).
- **M (Mission):** Reconcile `BD-QUERIES/varnikaindia.com/` metadata with the post-`Version 2.0` repo structure, re-verify live `https://varnikaindia.com/` (and `privacy-policy.html`), map cross-repository relevance across `BD-QUERIES/` and `CONVERSATIONS/`, and sync `BD-QUERIES/INDEX.md` + root `readme.md`.
- **E (Execute):**
  - Appended Section 12 (Live Verification, Cross-Repo Relevance & Graphify Ecosystem Map) to `varnika_india_app_brd_sow.md`.
  - Updated `Folder:` metadata, External References, Cross-Repository Relevance links, and appended `Version 1.2` in `BD-QUERIES/varnikaindia.com/readme.md` (preserving `Version 1.0` & `Version 1.1`).
  - Synced `BD-QUERIES/INDEX.md` (Graphify map highlight + row `#37` date) and root `readme.md` (`Version 2.3`).
- **T (Testing):** Verified `Version 1.0` and `Version 1.1` remain intact, all relative cross-repository links resolve on disk, and live `https://varnikaindia.com/` + `privacy-policy.html` findings match observed HTML/headers.

### Version 1.3 (2026-12-01)
- **I (Input):** Client reply confirming: (1) POS is `"It's owned development"`, (2) online payment `"Yes, for prepaid customers"`, (3) shipping `"Currently No."`, and (4) request to `"evaluate everything, separately & together how much difference and what features are included."`
- **M (Mission):** Update scope & effort matrix (moving Razorpay/UPI into Phase 1, removing pan-India shipping from M2, quantifying Separate `48–56 working days` vs. Combined `38–45 working days` with `~10–15%` savings) and draft the next ready-to-send client email reply.
- **E (Execute):** Appended Sections 13–14 to `varnika_india_app_brd_sow.md`, appended `Version 1.3` to `BD-QUERIES/varnikaindia.com/readme.md`, and appended `Version 2.4` to root `readme.md`.
- **T (Testing):** Verified `Version 1.0`–`Version 1.2` remain intact, Sections 13–14 address all 4 client answers, and all relative links resolve cleanly.

### Version 1.4 (2026-12-01)
- **I (Input):** User specification locking Option A (`30–35 working days`), Option B (`55–60 working days`), Option C (`40–45 working days`) at `INR 4,000/day`, and replacing `"Rupee"` with `"INR"` in the client email response.
- **M (Mission):** Calculate exact INR pricing across all three options (`INR 1,20,000–1,40,000` / `INR 2,20,000–2,40,000` / `INR 1,60,000–1,80,000`, `INR 60,000` & `15 working days` savings in Option C), draft the updated client email reply, and sync both readmes.
- **E (Execute):** Appended Section 15 to `varnika_india_app_brd_sow.md`, appended `Version 1.4` to `BD-QUERIES/varnikaindia.com/readme.md`, and appended `Version 2.5` to root `readme.md`.
- **T (Testing):** Verified `Version 1.0`–`Version 1.3` remain intact, Section 15 INR math matches `INR 4,000/day` across all options, and zero `"Rupee"` occurrences appear in Section 15.

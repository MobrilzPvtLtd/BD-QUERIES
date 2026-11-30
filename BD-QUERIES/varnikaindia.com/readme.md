# Varnika India — Android & iOS Mobile App + POS/Website Sync

## Query Metadata
- **Query Name:** Varnika India Mobile App (`varnikaindia.com`)
- **Folder:** `queries/varnikaindia.com/`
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
- Existing Website Inspected: `https://varnikaindia.com/` (Apache, static HTML export, `contactus.php` form, 7 services listed, WhatsApp `https://wa.me/918657038022`).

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

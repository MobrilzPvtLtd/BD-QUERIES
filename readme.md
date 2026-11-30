# BD-QUERIES

A structured repository and persistent memory bank for all Business Development (BD) queries, organized strictly by query name.

---

## Repository Structure

```text
BD-QUERIES/
├── readme.md                     # Root plan, operating rules, and repo-level version history
└── queries/
    └── <query-name>/             # Dedicated folder for each BD query (named as specified)
        ├── readme.md             # Dedicated, versioned plan & history for this specific query
        └── ...                   # Query-specific artifacts, analysis, scripts, screenshots, etc.
```

---

## Mandatory Operating Protocol

1. **Pre-Change Execution Summary**
   - Always provide a brief **`Execution Summary: Version X.Y`** in chat **before** executing any change in the codebase.

2. **Per-Query Folder & Per-Query `readme.md`**
   - Always create a **separate folder** for each BD query (`queries/<query-name>/`), differentiated by the exact query name specified.
   - Always create a **separate `readme.md`** inside each query folder (`queries/<query-name>/readme.md`) before prototyping, writing code, or executing work for that query.
   - If a `readme.md` (root or query-specific) already exists, review all prior versions deeply before making any change and **append the next version**—never alter or overwrite earlier versions.

3. **Task Breakdown & Dependency Order**
   - Analyze every comment/request thoroughly and break it down into single, atomic tasks without missing any previously analyzed point.
   - Order tasks logically by project structure and dependencies so foundational components are built before dependent features and completing one task never breaks completed parts.

4. **Strict I-M-E-T Cycle (One Task at a Time)**
   - Before executing any task, create a detailed **I-M-E-T** plan:
     - **I — Input:** Starting state, inputs, and constraints.
     - **M — Mission:** Exact objective of this single task.
     - **E — Execute:** Concrete implementation steps.
     - **T — Testing:** Verification checks to prove correctness.
   - Execute **1 task at a time** → **Test** → if an error is found, **fix and test again** → only then move to the next task.

5. **Reverse Engineering, Research, Token Optimization & Mapping**
   - Use **REA** or full-page website screenshots wherever necessary to reverse-engineer exact requirements.
   - Apply **Research** and **Token Optimization** skills for efficient, evidence-backed execution.
   - Use **Graphify** (`/gsd-graphify`) to map relationships and structure.

---

## Version History

### Version 1.0 (2026-11-27)
- **I (Input):** Empty `BD-QUERIES` repository and user-defined operating protocol, including the requirement for separate folders and separate `readme.md` files per query.
- **M (Mission):** Establish the foundational root `readme.md` documenting the repo layout, per-query isolation, I-M-E-T task workflow, and append-only versioning rules.
- **E (Execute):** Created `/Users/ashu/Documents/GitHub/BD-QUERIES/readme.md` (Version 1.0).
- **T (Testing):** Verified `readme.md` creation, completeness against all user rules, and clean `git status`.

### Version 1.1 (2026-11-27)
- **I (Input):** Deduplicated list of 35 existing BD queries from Antigravity (`conversation_summaries.db` + `brain/<cid>/`) plus 1 Google Doc link (`1nPsoFB_fR-S0x0MUGCCNO4jiLRItu33Q` associated with `AI E-Commerce Assistant Proposal Planning`).
- **M (Mission):** Migrate all 35 BD queries into dedicated `queries/<query-name>/` folders (each with its own versioned `readme.md`, artifacts, and conversation transcript), map them in `queries/INDEX.md`, and then delete the 35 migrated entries from `/Users/ashu/.gemini/antigravity/`.
- **E (Execute):**
  - Task 1: Append Version 1.1 to root `readme.md`.
  - Task 2: Export and organize all 35 queries into `queries/<query-name>/` with per-query `readme.md` (preserving any existing query `readme.md` by appending the next version).
  - Task 3: Create `queries/INDEX.md` mapping all 35 queries, conversation IDs, timestamps, and artifact counts.
  - Task 4: Remove only the 35 verified migrated conversations from `/Users/ashu/.gemini/antigravity/` (`brain/`, `conversations/`, `annotations/`, `presence/`, `conversation_summaries.db`).
- **T (Testing):** Verify root `readme.md` preserves Version 1.0, all 35 query folders and `readme.md` files exist and are non-empty, `queries/INDEX.md` links resolve, and all 35 IDs are absent from `/Users/ashu/.gemini/antigravity/` while unrelated conversations remain intact.

### Version 1.2 (2026-11-27)
- **I (Input):** Forwarded email thread from Kiran Raja (`contact@kiranraja.com`) via Amrita Singh (`amrita@mobrilz.com`) requesting a 5–8 page website with Zapier/n8n-powered lead capture, appointment booking with calendar sync, and automated email/WhatsApp/SMS follow-ups for pipeline projects; plus live inspection of `https://kiranraja.com/` (Hostinger Website Builder / Zyro, Founder at Digistem Solutions, NoCode/Low Code evangelist).
- **M (Mission):** Add `Kiran-Raja-Website-Automation` to `BD-QUERIES` with a complete BA/SOW/BRD/FRD/ERD/Wireframe analysis, first-person user flows, arrow-based user stories, dependencies, platform/tech recommendations, timeline, clarifications, and a ready-to-send client email reply, and register it in `queries/INDEX.md`.
- **E (Execute):**
  - Task 1: Append Version 1.2 to root `readme.md` and create `queries/Kiran-Raja-Website-Automation/readme.md` (Version 1.0).
  - Task 2: Author `queries/Kiran-Raja-Website-Automation/kiran_raja_website_automation_brd_sow.md` covering all BA deliverables and the client reply.
  - Task 3: Update `queries/INDEX.md` (36 total queries, Mermaid domain map, directory table).
  - Task 4: Verify all files, links, and requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0 and 1.1, new query folder and documents are complete and valid, `queries/INDEX.md` links resolve, and `git status` shows only intended changes.

### Version 1.3 (2026-11-27)
- **I (Input):** User-specified commercial updates for `Kiran-Raja-Website-Automation`: package rate `INR 35,000 – INR 80,000`, timeline `3.5 to 4 weeks`, and payment terms `50% advance on project kickoff, and 50% upon final automation testing and before going for live launch.`
- **M (Mission):** Update `queries/Kiran-Raja-Website-Automation/kiran_raja_website_automation_brd_sow.md` (internal pricing note and ready-to-send client email reply) and append `Version 1.1` to the query `readme.md` while preserving all prior versions.
- **E (Execute):** Updated `readme.md` (Version 1.3), `queries/Kiran-Raja-Website-Automation/readme.md` (Version 1.1), and `kiran_raja_website_automation_brd_sow.md` (Sections 11 & 13).
- **T (Testing):** Verify exact updated figures and payment terms appear in both Section 11 and Section 13 and earlier readme versions remain intact.

### Version 1.4 (2026-11-30)
- **I (Input):** Client (Kiran Raja) confirmed 3 key choices: (1) self-hosted `n8n` already available (we set up workflows), (2) `Google Sheets` as central lead/booking tracker, and (3) `Automated email sequence` in Phase 1 with WhatsApp/SMS deferred to a later stage.
- **M (Mission):** Lock Phase 1 scope, architecture, and pricing (`INR 40,000` within the `INR 35,000 – INR 80,000` range, `3.5 to 4 weeks`, `50% / 50%` payment terms) and draft the next ready-to-send client email reply in `kiran_raja_website_automation_brd_sow.md`.
- **E (Execute):** Appended Version 1.4 to root `readme.md`, Version 1.2 to `queries/Kiran-Raja-Website-Automation/readme.md`, and Sections 14–15 to `kiran_raja_website_automation_brd_sow.md`.
- **T (Testing):** Verify all versions remain append-only and Sections 14–15 accurately reflect the client's 3 confirmed answers.

### Version 1.4 (2026-11-30)
- **I (Input):** Client reply for **Varnika India** (`https://varnikaindia.com/`) requesting an Android & iOS mobile app primarily for appointment bookings and real-time slot checking synchronized with POS/website data, while also exploring an all-round service & feature-ready app (online product purchases, offers, loyalty points, appointment management) with feature-by-feature costing clarity.
- **M (Mission):** Add `Varnika-India-Mobile-App` to `BD-QUERIES` with full website reverse-engineering, feasibility & approach analysis, Graphify domain/system map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows, text-and-arrow user stories, assumptions, success criteria, dependencies, Flutter + Laravel 13/Livewire tech stack recommendation, parallel mid-level team timeline in days, clarifications/gaps, and a ready-to-send client email reply.
- **E (Execute):**
  - Task 1: Append Version 1.4 to root `readme.md` and create `queries/Varnika-India-Mobile-App/readme.md` (Version 1.0).
  - Task 2: Create `queries/Varnika-India-Mobile-App/varnika_india_app_brd_sow.md` with complete BA & technical analysis and ready-to-send client reply.
  - Task 3: Register query in `queries/INDEX.md` (37 total queries).
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0–1.3, new query folder and documents are complete and accurate, `queries/INDEX.md` links resolve, and every prompt requirement is fulfilled.

### Version 1.5 (2026-11-30)
- **I (Input):** User request to merge `varnikaindia.com` and `Varnika-India-Mobile-App` folders into `queries/varnikaindia.com/`.
- **M (Mission):** Consolidate the Varnika India query folder under `queries/varnikaindia.com/`, preserve all artifacts, and update `queries/INDEX.md` and `readme.md`.
- **E (Execute):** Moved `queries/Varnika-India-Mobile-App/` to `queries/varnikaindia.com/`, restored/appended `Version 1.1` in `queries/varnikaindia.com/readme.md`, updated `queries/INDEX.md` link to `varnikaindia.com/readme.md`, and appended `Version 1.5` to root `readme.md`.
- **T (Testing):** Verify `queries/Varnika-India-Mobile-App/` is gone, `queries/varnikaindia.com/` has both `readme.md` and `varnika_india_app_brd_sow.md`, and `queries/INDEX.md` resolves cleanly.

### Version 1.6 (2026-11-30)
- **I (Input):** Client reply from André Carretoni on `Daily-Memo-App` confirming V1 standalone Android senior app (no caregiver portal in V1), 10-min re-chimes up to 3x + `"Missed"` state + `"Remind me later"`, dimmed completed tasks with green checkmark, Android-first launch with iOS & Caregiver Portal as separate optional phases, fixed-price milestones, Swiss FADP/GDPR privacy + No-AI typing-only mode, multilingual support, real senior usability testing, full IP/design/account handover, and 2–3 live app store examples.
- **M (Mission):** Update `queries/Daily-Memo-App/` with a complete fixed-price V1 proposal, optional Phase 2 (iOS) and Phase 3 (Caregiver Portal) quotes, Swiss privacy/compliance architecture, and a ready-to-send client email reply.
- **E (Execute):** Appended `Version 1.6` to root `readme.md`, appended `Version 1.1` to `queries/Daily-Memo-App/readme.md`, and created `queries/Daily-Memo-App/daily_memo_app_v2_proposal_and_reply.md`.
- **T (Testing):** Verify all prior versions in root and query `readme.md` remain intact and all client questions and constraints are addressed in the new proposal and email reply.

### Version 1.7 (2026-11-30)
- **I (Input):** Final email sent to André Carretoni for `Daily-Memo-App`, adjusting timelines (V1: 6 weeks, Phase 2 iOS: 3 weeks, Phase 3 Caregiver Portal: 4–5 weeks) and adding 3 verified live app store examples (`mykoreme.com`, `chalo-reisen.de`, `locafri.ch`).
- **M (Mission):** Sync `queries/Daily-Memo-App/` with the exact timelines and live portfolio links sent to the client.
- **E (Execute):** Appended `Version 1.7` to root `readme.md`, appended `Version 1.2` to `queries/Daily-Memo-App/readme.md`, and updated `queries/Daily-Memo-App/daily_memo_app_v2_proposal_and_reply.md` with the final sent email timelines and app store links.
- **T (Testing):** Confirm all prior versions remain intact and the stored proposal matches the exact email sent to André Carretoni.

### Version 1.8 (2026-11-30)
- **I (Input):** User specification locking the Phase 1 website platform to `WordPress for easy editing` (removing Next.js from Phase 1 scope/email) for `Kiran-Raja-Website-Automation`.
- **M (Mission):** Update Sections 14.2 and 15 of `kiran_raja_website_automation_brd_sow.md` to specify WordPress only, and append `Version 1.3` to `queries/Kiran-Raja-Website-Automation/readme.md`.
- **E (Execute):** Updated `kiran_raja_website_automation_brd_sow.md` (Sections 14.2 & 15), `queries/Kiran-Raja-Website-Automation/readme.md` (Version 1.3), and root `readme.md` (Version 1.8).
- **T (Testing):** Verify WordPress-only wording in Sections 14.2 and 15 and confirm all prior versions remain intact.

### Version 1.9 (2026-11-30)
- **I (Input):** Client email thread for `www.paulhamilton.com` (currently 301-redirecting to `https://www.roomvu.com/agent/paulhamilton`) requesting recreation/migration to WordPress on Hostinger with full admin access, additional links, and a direct client application submission/transfer flow (replacing the current download-and-email Fannie Mae Form 1003 PDF workflow).
- **M (Mission):** Add `paulhamilton.com` to `BD-QUERIES` with live page reverse-engineering, feasibility & approach analysis, Graphify Mermaid system/domain map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows, arrow-based user stories, assumptions, success criteria, dependencies, platform/tech recommendation, parallel mid-level timeline in days, clarifications/gaps, and a ready-to-send client email reply.
- **E (Execute):**
  - Task 1: Append Version 1.9 to root `readme.md`, create `queries/paulhamilton.com/readme.md` (Version 1.0), and save the captured Roomvu page screenshot.
  - Task 2: Author `queries/paulhamilton.com/paulhamilton_wordpress_migration_brd_sow.md` with complete BA/technical deliverables and client reply.
  - Task 3: Register `paulhamilton.com` in `queries/INDEX.md` (38 total queries).
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0–1.8, `queries/paulhamilton.com/` files are complete and accurate, `queries/INDEX.md` resolves cleanly, and all prompt requirements are satisfied.

### Version 1.10 (2026-11-30)
- **I (Input):** Client email thread for `www.vacancyinsider.com` requesting a website redesign plus job posting, candidate registration, CV submission, recruiter functionality, CV search for jobs, and a paid client CV-search feature (website first, mobile app as future collaboration), backed by live reverse-engineering of `https://vacancyinsider.com/`.
- **M (Mission):** Add `vacancyinsider.com` to `BD-QUERIES` with full reverse-engineering findings, Graphify Mermaid system/domain map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows for all user types, text-and-arrow user stories (no icons), assumptions, success criteria, structured `Final Dependencies` table, platform & tech stack recommendation, parallel mid-level team timeline in days, clarifications/gaps, and a ready-to-send client email reply (without pitching a meeting).
- **E (Execute):**
  - Task 1: Append Version 1.10 to root `readme.md`, create `queries/vacancyinsider.com/readme.md` (Version 1.0), and save `vacancyinsider_home_screenshot.png`.
  - Task 2: Author `queries/vacancyinsider.com/vacancyinsider_recruitment_platform_brd_sow.md` covering all BA/technical deliverables and the client reply.
  - Task 3: Register `vacancyinsider.com` in `queries/INDEX.md` (39 total queries).
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0–1.9, `queries/vacancyinsider.com/` files are complete and valid, `queries/INDEX.md` resolves cleanly, and every prompt requirement is fulfilled.

### Version 1.11 (2026-11-30)
- **I (Input):** Team outreach message for `https://fairyland-fashion.com/` ("Custom Apparel Solution") identifying 4 core issues (missing final order pricing after selecting measurements/length/fabrics, missing live price variations per option, outdated website design, complex ordering/checkout) and asking whether the client prefers improving the existing site or rebuilding from scratch in Laravel, backed by live reverse-engineering of `https://fairyland-fashion.com/`.
- **M (Mission):** Add `fairyland-fashion.com` to `BD-QUERIES` with full reverse-engineering findings, feasibility & approach comparison (patch vs. Laravel 13 + Livewire rebuild), Graphify-style Mermaid system/domain map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows for all user types, text-and-arrow user stories (no icons), assumptions, success criteria, structured `Final Dependencies` table, platform & tech stack recommendation, parallel mid-level team timeline in days, clarifications/gaps, and a ready-to-send client email reply (without pitching a meeting).
- **E (Execute):**
  - Task 1: Append Version 1.11 to root `readme.md`, create `queries/fairyland-fashion.com/readme.md` (Version 1.0), and save `fairyland_home_screenshot.png` and `fairyland_product_detail_screenshot.png`.
  - Task 2: Author `queries/fairyland-fashion.com/fairyland_fashion_custom_apparel_brd_sow.md` covering all BA/technical deliverables and the client reply.
  - Task 3: Register `fairyland-fashion.com` in `queries/INDEX.md` (40 total queries).
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0–1.10, `queries/fairyland-fashion.com/` files are complete and valid, `queries/INDEX.md` resolves cleanly, and every prompt requirement is fulfilled.

### Version 1.12 (2026-11-30)
- **I (Input):** Full `fairyland-fashion.com` thread including BD team's Lightshot screenshot (`https://prnt.sc/5PRzPhqxp9pj`) showing `My Orders` (`Total Amount: $0.00`, `Pending Payment`, `view_order_detail`, `Pay Now`) and client's reply requesting: (A) Time & quotation to improve existing site, (B) Time & quotation for a new Laravel website, and (C) A virtual preview of Plan A or Plan B.
- **M (Mission):** Capture the `prnt.sc` evidence, build a working interactive HTML virtual preview (`fairyland_option_b_virtual_preview.html`), add Option A vs. Option B time & quotation estimates, and draft an updated ready-to-send client email reply.
- **E (Execute):**
  - Task 1: Append Version 1.12 to root `readme.md`, append Version 1.1 to `queries/fairyland-fashion.com/readme.md`, and save `fairyland_my_orders_issue_screenshot.png`.
  - Task 2: Create `queries/fairyland-fashion.com/fairyland_option_b_virtual_preview.html` demonstrating the live-pricing custom apparel configurator.
  - Task 3: Append Section 12 to `fairyland_fashion_custom_apparel_brd_sow.md` with the Option A vs. B time/quotation matrix and updated client reply.
  - Task 4: Update `queries/INDEX.md` file count (`6`) and test the virtual preview in headless browser.
- **T (Testing):** Confirm all prior versions remain intact, virtual preview dynamically updates prices with zero console errors, and all files resolve cleanly.

### Version 1.13 (2026-11-30)
- **I (Input):** User-specified commercial terms for `fairyland-fashion.com`: Option A starts with a `$100` Code Audit before proposing final timeline/cost for minor UI/UX updates and code fixes (approx. `USD $2,500 – $3,500`), Option B (new Laravel website) updated to `USD $4,000 – $5,000`, and remove `fairyland_option_b_virtual_preview.html` to handle the virtual preview separately.
- **M (Mission):** Update `fairyland_fashion_custom_apparel_brd_sow.md` (Section 12), remove `fairyland_option_b_virtual_preview.html`, update `queries/INDEX.md` (`5` files), and log `Version 1.13` / `Version 1.2`.
- **E (Execute):** Appended `Version 1.13` to `readme.md`, `Version 1.2` to `queries/fairyland-fashion.com/readme.md`, deleted `fairyland_option_b_virtual_preview.html`, updated Section 12 of `fairyland_fashion_custom_apparel_brd_sow.md`, and updated `queries/INDEX.md`.
- **T (Testing):** Verified `fairyland_option_b_virtual_preview.html` is deleted, all prior versions remain intact, and Section 12 reflects the exact updated pricing and email reply.

### Version 1.14 (2026-11-30)
- **I (Input):** Live Vercel preview URL `https://fairyland-fashioncom.vercel.app` for `fairyland-fashion.com` (Homepage Option B prototype built in `/Users/ashu/Documents/GitHub/fairyland-fashion.com`) and user request to update the client email with the live link and note that it is a quick free sample prototype that can be updated/changed once onboarded.
- **M (Mission):** Log the completed Homepage prototype in `queries/fairyland-fashion.com/readme.md` (`Version 1.3`) and update Section 12.3–12.4 of `fairyland_fashion_custom_apparel_brd_sow.md` without modifying the prototype repo.
- **E (Execute):** Appended `Version 1.14` to `readme.md`, appended `Version 1.3` to `queries/fairyland-fashion.com/readme.md`, and updated Section 12.3–12.4 in `fairyland_fashion_custom_apparel_brd_sow.md`.
- **T (Testing):** Confirmed all prior versions remain intact and the updated client email includes `https://fairyland-fashioncom.vercel.app` and the free sample prototype framing.

### Version 1.15 (2026-11-30)
- **I (Input):** Client inquiry for `https://wordsoflovegifts.com/` requesting Shopify theme backup, audit and migration of custom code (specifically `MyEasyMonogram` customization preview and legacy checkout/cart customizations) into the latest theme version, full pre-publish QA testing, adding missing SEO tags, and ASAP quote & availability; backed by live reverse-engineering of `https://wordsoflovegifts.com/` (Dawn v8.0.1, Theme ID `184683921708`).
- **M (Mission):** Add `wordsoflovegifts.com` to `BD-QUERIES` with full reverse-engineering findings, feasibility & approach analysis, Graphify-style Mermaid system map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows for all user types, text-and-arrow user stories (no icons), assumptions, success criteria, structured `Final Dependencies` table, platform & tech stack recommendation, parallel mid-level team timeline in days, clarifications/gaps, and a ready-to-send client email reply (without pitching a meeting).
- **E (Execute):**
  - Task 1: Append Version 1.15 to root `readme.md`, create `queries/wordsoflovegifts.com/readme.md` (Version 1.0), and save `wordsoflovegifts_home_screenshot.png` and `wordsoflovegifts_monogram_product_screenshot.png`.
  - Task 2: Author `queries/wordsoflovegifts.com/wordsoflovegifts_shopify_theme_upgrade_brd_sow.md` covering all BA/technical deliverables and the ready-to-send client reply.
  - Task 3: Register `wordsoflovegifts.com` in `queries/INDEX.md` (41 total queries).
  - Task 4: Final verification of all files, links, and prompt requirements.
- **T (Testing):** Confirm root `readme.md` preserves Versions 1.0–1.14, `queries/wordsoflovegifts.com/` files and screenshots are complete and valid, `queries/INDEX.md` resolves cleanly, and every prompt requirement is fulfilled.

### Version 1.16 (2026-11-30)
- **I (Input):** User-specified commercial updates for `wordsoflovegifts.com`: timeline updated to `5–7 working days` and cost updated to `$350`.
- **M (Mission):** Update Sections 8 and 10 of `queries/wordsoflovegifts.com/wordsoflovegifts_shopify_theme_upgrade_brd_sow.md`, append `Version 1.1` to `queries/wordsoflovegifts.com/readme.md`, and append `Version 1.16` to root `readme.md`.
- **E (Execute):** Updated `wordsoflovegifts_shopify_theme_upgrade_brd_sow.md` (Sections 8 & 10), `queries/wordsoflovegifts.com/readme.md` (Version 1.1), and root `readme.md` (Version 1.16).
- **T (Testing):** Verified exact `5–7 working days` and `$350` figures in Sections 8 & 10 and confirmed all prior versions remain intact.

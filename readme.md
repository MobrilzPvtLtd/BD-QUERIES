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

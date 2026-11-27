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

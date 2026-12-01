# KRUTKARSHPERSONAL — Master AI Memory & Knowledge Map

> **AI PRE-FLIGHT & POST-TASK DIRECTIVE (READ FIRST & EXECUTE LAST — MAIN TASK ALWAYS):**  
> 1. **PRE-FLIGHT:** Before answering, planning, editing, or creating ANY file in this workspace, you **MUST** read this `readme.md` in full, consult the relevant index ([BD-QUERIES/INDEX.md](BD-QUERIES/INDEX.md) or [CONVERSATIONS/INDEX.md](CONVERSATIONS/INDEX.md)), and read the target folder's `readme.md` (all prior versions) before taking action.  
> 2. **MAIN TASK ALWAYS (POST-TASK):** After **EVERY** task (code, proposal, cleanup, research, config, or file change), you **MUST** update: (a) the relevant folder's `readme.md` (append-only `Version X.Y`), (b) the **Graphify / Mermaid maps** and index files ([BD-QUERIES/INDEX.md](BD-QUERIES/INDEX.md), [CONVERSATIONS/INDEX.md](CONVERSATIONS/INDEX.md), and `.planning/graphs/` if enabled), (c) all related/affected docs, and (d) **this main `readme.md`** (Master Map + append-only `Version X.Y (YYYY-MM-DD)` recording what was done that day). **Updating this main `readme.md` is the main task always.**

`KRUTKARSHPERSONAL` is the unified, persistent memory bank and execution workspace for **Kumar Utkarsh (Ashu)** — housing all Business Development (BD) queries/proposals in [`BD-QUERIES/`](BD-QUERIES/) and all other technical, project-delivery, design, research, AI-tooling, and personal conversations organized by category in [`CONVERSATIONS/`](CONVERSATIONS/).

---

## 1. Master Repository Map (Graphify Topology)

```mermaid
flowchart TD
    ROOT["KRUTKARSHPERSONAL/ (Synced 2026-12-01)"] --> README["readme.md (Master Map, AI Rules & Daily Version Log)"]
    ROOT --> BD["BD-QUERIES/ (64 Tracked Leads: 63 Active + 1 Rejected/Satirical)"]
    ROOT --> CONV["CONVERSATIONS/ (17 Categorized AI Threads)"]
    ROOT --> AGY["antigravity/ (Portable Runtime, MCP Schemas, Hooks & Logs)"]

    BD --> BD_IDX["BD-QUERIES/INDEX.md (Domain Graphify Map)"]
    BD --> BD_ITEM["<query-name>/ (yukdeposu.com [Reply Ready 2026-12-01]; Anisha-AI-Voice-Mobile-App [Reply Ready 2026-12-01]; Starfire-Industries-AI [Rejected/Satirical 2026-12-01]; propmela.in [Reply Ready 2026-12-01]; fishswirlguideservice.com [Reply Ready 2026-12-01]; ehouse.as [Reply Ready 2026-12-01]; thedroneguynetwork.com [Reply Ready 2026-12-01]; WestwoodWay [Email Sent 2026-12-01]; paulhamilton.com, varnikaindia.com & MEP updated 2026-12-01)"]

    CONV --> CONV_IDX["CONVERSATIONS/INDEX.md (Category Graphify Map)"]
    CONV --> C1["Client-Projects-Delivery/ (12 — SHUIDI-Prototype updated 2026-12-01)"]
    CONV --> C2["Design-And-UI/ (1)"]
    CONV --> C3["Research-And-Market-Intel/ (1)"]
    CONV --> C4["AI-Tooling-And-MCP/ (2)"]
    CONV --> C5["System-And-Personal/ (1 — Mac-SSD-Storage-Cleanup-Advice updated 2026-12-01)"]

    TASK["Every Completed Task"] --> SYNC1["1. Append folder readme.md"]
    SYNC1 --> SYNC2["2. Update Graphify / Mermaid Maps & INDEX.md"]
    SYNC2 --> SYNC3["3. Update All Related Files"]
    SYNC3 --> README
```

### Directory Structure

```text
KRUTKARSHPERSONAL/
├── readme.md                                 # Master Map, AI Operating Manual, Commands, & Version History
├── BD-QUERIES/                               # All Business Development queries, RFPs, BRDs, SOWs, proposals
│   ├── INDEX.md                              # Domain Graphify map & directory of all BD queries (64)
│   └── <query-name>/                         # Dedicated folder per BD query
│       ├── readme.md                         # Append-only versioned plan & I-M-E-T history
│       ├── conversation_transcript.md        # Exported conversation history (when archived)
│       └── ...                               # BRD/SOW, wireframes, screenshots, .docx/.md deliverables
├── CONVERSATIONS/                            # All non-BD conversations, grouped by category (17 total)
│   ├── INDEX.md                              # Category Graphify map & directory of all conversations
│   ├── Client-Projects-Delivery/             # Active builds, prototypes, client site implementations
│   │   └── <project-slug>/                   # readme.md + conversation_transcript.md + artifacts
│   ├── Design-And-UI/                        # Design systems, UI/UX audits, animation plans
│   │   └── <topic-slug>/
│   ├── Research-And-Market-Intel/            # Market sizing, industry research, strategic intel
│   │   └── <topic-slug>/
│   ├── AI-Tooling-And-MCP/                   # MCP installations, IDE sidebars, agent memory setup
│   │   └── <topic-slug>/
│   └── System-And-Personal/                  # Mac maintenance, storage cleanup, external drive ops
│       └── <topic-slug>/
└── antigravity/                              # Portable Antigravity runtime (symlinked from ~/.gemini/antigravity)
    ├── README.md                             # Inventory of Skills, Plugins, MCP Schemas, Hooks & Tools
    ├── mcp/                                  # 17 cached MCP server schema dirs (21st, gsd, obscura, omniroute, rea, 12 dak_*)
    ├── hooks/ & settings.json                # GSD lifecycle hooks & permission rules
    ├── bin/                                  # Local binaries (agentapi)
    └── log/ & conversation_summaries.db      # CLI session logs & active conversation store (gitignored)
```

---

## 2. Routing Rules: Where Does Everything Go?

When starting or archiving a conversation, use this decision tree:

1. **Is it a client lead, RFP, email inquiry, website/app quote, BRD, SOW, or sales proposal?**
   - **YES →** [`BD-QUERIES/<query-name>/`](BD-QUERIES/INDEX.md) (use domain name like `vacancyinsider.com` or descriptive slug like `Daily-Memo-App`).
2. **Is it an active client build, prototype, code repo analysis, or post-sale website delivery?**
   - **YES →** [`CONVERSATIONS/Client-Projects-Delivery/<slug>/`](CONVERSATIONS/INDEX.md#1-client-projects-delivery-conversationsclient-projects-delivery)
3. **Is it UI/UX design, animation, or visual branding exploration?**
   - **YES →** [`CONVERSATIONS/Design-And-UI/<slug>/`](CONVERSATIONS/INDEX.md#2-design-and-ui-conversationsdesign-and-ui)
4. **Is it market research, competitor/industry analysis, or strategic intel?**
   - **YES →** [`CONVERSATIONS/Research-And-Market-Intel/<slug>/`](CONVERSATIONS/INDEX.md#3-research-and-market-intel-conversationsresearch-and-market-intel)
5. **Is it MCP servers, AI agents, IDE tooling, prompts, or memory architecture?**
   - **YES →** [`CONVERSATIONS/AI-Tooling-And-MCP/<slug>/`](CONVERSATIONS/INDEX.md#4-ai-tooling-and-mcp-conversationsai-tooling-and-mcp)
6. **Is it Mac/OS setup, storage cleanup, or personal utility?**
   - **YES →** [`CONVERSATIONS/System-And-Personal/<slug>/`](CONVERSATIONS/INDEX.md#5-system-and-personal-conversationssystem-and-personal)
7. *(If a new category is clearly needed, create `CONVERSATIONS/<New-Category>/`, register it in `CONVERSATIONS/INDEX.md`, and update this `README.md`.)*

---

## 3. Mandatory AI Commands & Operating Protocol

Every AI session operating in `KRUTKARSHPERSONAL` **MUST** obey these commands in order:

### Command 1 — Pre-Flight Map & Context Load (`READ FIRST`)
- Always read `README.md` first.
- Check [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) or [`CONVERSATIONS/INDEX.md`](CONVERSATIONS/INDEX.md) to see if a folder already exists for the topic/client/domain.
- If a folder exists, read its `readme.md` (all versions) and key artifacts **before** proposing or editing anything. Never duplicate an existing folder under a second name.

### Command 2 — Pre-Change Execution Summary
- Always output a concise **`Execution Summary: Version X.Y`** in chat **before** creating or modifying any file.

### Command 3 — Dedicated Folder & Append-Only `readme.md`
- Every BD query gets its own folder `BD-QUERIES/<query-name>/` with a `readme.md`.
- Every categorized conversation gets its own folder `CONVERSATIONS/<Category>/<slug>/` with a `readme.md`.
- **Append-Only Rule:** When updating an existing `readme.md` (root or per-folder), **never overwrite or delete prior versions**. Always append the next `### Version X.Y (YYYY-MM-DD)` block at the bottom.

### Command 4 — Atomic Task Breakdown & Dependency Order
- Break every request into single, atomic tasks without dropping any prior requirement.
- Order tasks by dependency so foundational structure/data is built before dependent deliverables.

### Command 5 — Strict I-M-E-T Execution Cycle (1 Task at a Time)
- For each task, document and follow **I-M-E-T**:
  - **I — Input:** Starting state, inputs, files, and constraints.
  - **M — Mission:** Exact objective of this single task.
  - **E — Execute:** Concrete implementation steps.
  - **T — Testing:** Verification checks to prove correctness.
- Execute **1 task at a time** → **Test** → fix & re-test if any error → only then proceed to the next task.

### Command 6 — Graphify Map, Index & Related-File Synchronization (After Every Task)
- After **every** task (not only when folders are added, moved, merged, or renamed):
  1. Update the target folder's `readme.md` (append-only `Version X.Y` detailing what was done today).
  2. Update the **Graphify / Mermaid maps** and index tables in [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) and [`CONVERSATIONS/INDEX.md`](CONVERSATIONS/INDEX.md) (plus `.planning/graphs/` via `/gsd-graphify` if enabled, and [`antigravity/README.md`](antigravity/README.md) when runtime/tooling changes).
  3. Update **all** affected/related files accordingly so no documentation, map, count, or link drifts out of sync.

### Command 7 — Research, Reverse Engineering & Token Optimization
- Use **REA** or full-page website screenshots to reverse-engineer live client sites accurately.
- Apply **Research** and **Token Optimization** practices for evidence-backed, concise work.
- Use **Graphify** (`/gsd-graphify`) or Mermaid diagrams to map system/domain relationships and keep them updated after every task.

### Command 8 — Update This Main `readme.md` as the Main Task Always
- **MANDATORY AFTER EVERY TASK:** Updating this root `readme.md` is **always** treated as a primary deliverable — never optional or skipped.
- Specifically, after every completed task (and at the end of every work session):
  1. Update the **Master Repository Map (Graphify Topology)** in Section 1 if counts, active highlights, or architecture changed.
  2. Append a new `### Version X.Y (YYYY-MM-DD)` entry under **Version History** summarizing **what we did today** (exact files, actions, outcomes, and testing/verification), while strictly preserving all prior versions.

---

## 4. User Quick-Command Reference

| User Says | AI Action |
|---|---|
| `"New BD Query: <name/email/url>"` | Check `BD-QUERIES/INDEX.md` → create `BD-QUERIES/<name>/readme.md` → run full BA/SOW/BRD/FRD/ERD/Wireframe/Proposal workflow → update `BD-QUERIES/INDEX.md` & root `README.md`. |
| `"Save / Archive this conversation"` | Classify into `BD-QUERIES/` or `CONVERSATIONS/<Category>/` → create `<slug>/readme.md` + `conversation_transcript.md` + copy artifacts → update `INDEX.md` & root `README.md`. |
| `"Check memory for <topic/client>"` | Search `BD-QUERIES/INDEX.md`, `CONVERSATIONS/INDEX.md`, and matching folder `readme.md`s, then summarize findings with clickable `file://` links. |
| `"Show map / status"` | Summarize counts and recent updates from `README.md`, `BD-QUERIES/INDEX.md`, and `CONVERSATIONS/INDEX.md`. |

---

## 5. Portable Antigravity Runtime (`antigravity/`)

`~/.gemini/antigravity` is symlinked to [`antigravity/`](antigravity/README.md) so the entire setup is portable from `KRUTKARSHPERSONAL/`. See [`antigravity/README.md`](antigravity/README.md) for the full breakdown and portability steps:
- **Skills (`~/.gemini/config/skills/`):** 696 installed skills (GSD workflows, UI/Design/Animation, Engineering/Testing, Caveman/Ponytail, BMAD, Understand, Media/Voice).
- **Plugins & Hooks:** `coderabbit`, `dak` (Data Agent Kit), `swarm`, plus `hooks/` and `settings.json` SessionStart/BeforeTool/AfterTool hooks.
- **MCP Servers (`antigravity/mcp/`):** 17 cached MCP schema directories (`21st`, `gsd`, `obscura`, `omniroute`, `rea`, plus 12 `dak_dak-*` data servers).
- **Tools & Logs (`antigravity/bin/`, `log/`):** `agentapi`, CLI session logs (`cli-20261201_*.log`), and active `conversation_summaries.db`.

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

### Version 1.10 (2026-11-30)
- **I (Input):** Client email thread for `www.vacancyinsider.com` requesting a website redesign plus job posting, candidate registration, CV submission, recruiter functionality, CV search for jobs, and a paid client CV-search feature (website first, mobile app as future collaboration), backed by live reverse-engineering of `https://vacancyinsider.com/`.
- **M (Mission):** Add `vacancyinsider.com` to `BD-QUERIES` with full reverse-engineering findings, Graphify Mermaid system/domain map, SOW/BRD/FRD/ERD/Wireframes, first-person user flows for all user types, text-and-arrow user stories (no icons), assumptions, success criteria, structured `Final Dependencies` table, platform & tech stack recommendation, parallel mid-level team timeline in days, clarifications/gaps, and a ready-to-send client email reply (without pitching a meeting).
- **E (Execute):** Created `queries/vacancyinsider.com/readme.md` (Version 1.0), saved `vacancyinsider_home_screenshot.png`, authored `queries/vacancyinsider.com/vacancyinsider_recruitment_platform_brd_sow.md`, and registered `vacancyinsider.com` in `queries/INDEX.md`.
- **T (Testing):** Verified all files, links, and prompt requirements.

### Version 1.11 (2026-11-30)
- **I (Input):** Client confirmation for `vacancyinsider.com`: (1) Lebanon + bank-transfer payments, (2) both credit packs and subscriptions, (3) only internal team posts jobs, (4) English only, and (5) existing CVs to be imported at launch.
- **M (Mission):** Lock Phase 1 scope (replacing online card gateway with bank-transfer receipt & admin activation workflow, adding bulk legacy CV import/indexing, locking dual credit+subscription model, internal-only job posting, and English-only UI), update the parallel timeline (~45–50 working days), and draft the next ready-to-send client reply.
- **E (Execute):** Appended `Version 1.11` to root `readme.md`, appended `Version 1.1` to `queries/vacancyinsider.com/readme.md`, and appended Sections 12–14 to `queries/vacancyinsider.com/vacancyinsider_recruitment_platform_brd_sow.md`.
- **T (Testing):** Verify all prior versions remain intact and Sections 12–14 accurately reflect all 5 client confirmations.

### Version 1.12 (2026-11-30)
- **I (Input):** Request to produce a complete Edge Cases & Risks/Mitigations specification and generate a client-ready Word Proposal (`.docx`) in `~/Downloads/Vacancy_Insider_Proposal/` incorporating all BRD, SOW, FRS, user flows, arrow flowcharts, assumptions, dependencies, edge cases, Mobrilz branding (Logo, Process Flow Diagram, Director Signature), estimation (`USD 9,600` / `48 Working Days`), commercials, and Terms & Conditions.
- **M (Mission):** Update `readme.md` (`Version 1.12`) and `queries/vacancyinsider.com/readme.md` (`Version 1.2`), author `queries/vacancyinsider.com/vacancyinsider_edge_cases_and_risks.md`, and generate the `.docx` proposal in `~/Downloads/Vacancy_Insider_Proposal/`.
- **E (Execute):** Updated both `readme.md` files, created `vacancyinsider_edge_cases_and_risks.md`, cropped the 3 Mobrilz images, and generated `/Users/ashu/Downloads/Vacancy_Insider_Proposal/Vacancy_Insider_Recruitment_Platform_Proposal.docx`.
- **T (Testing):** Verified all prior readme versions remain intact, `.docx` builds cleanly in Downloads with all sections, tables, and embedded images, and `BD-QUERIES` contains only intended markdown updates.

### Version 1.13 (2026-11-30)
- **I (Input):** User update for `vacancyinsider.com` locking the commercial quote to **USD 7,200** (5 milestones × USD 1,440) and timeline to **55–60 Working Days**.
- **M (Mission):** Update `readme.md` (`Version 1.13`), `queries/vacancyinsider.com/readme.md` (`Version 1.3`), `vacancyinsider_recruitment_platform_brd_sow.md`, and regenerate `/Users/ashu/Downloads/Vacancy_Insider_Proposal/Vacancy_Insider_Recruitment_Platform_Proposal.docx`.
- **E (Execute):** Appended `Version 1.13` and `Version 1.3` to readmes, updated timeline & commercials (`USD 7,200` / `55–60 Working Days`), and regenerated the `.docx` proposal.
- **T (Testing):** Verified exact `USD 7,200` (`5 × USD 1,440`) and `55–60 Working Days` figures in both `BD-QUERIES` and the `.docx` proposal, with all prior readme versions preserved.

### Version 2.0 (2026-11-30)
- **I (Input):** User request to unify all AI conversations into a single persistent memory repository: rename root GitHub folder `BD-QUERIES` → `KRUTKARSHPERSONAL`, rename `queries/` → `BD-QUERIES/`, create `CONVERSATIONS/` organized by category for all other conversations, and upgrade the root `README.md` into a descriptive Master Map + AI Operating Manual with mandatory commands.
- **M (Mission):** Restructure the repository, export and categorize all unmigrated Antigravity conversations (BD queries into `BD-QUERIES/`, non-BD conversations into 5 categories under `CONVERSATIONS/`), update `BD-QUERIES/INDEX.md` (55 queries), create `CONVERSATIONS/INDEX.md` (17 conversations), and upgrade root `README.md` while preserving all prior version history.
- **E (Execute):**
  - Task 1: Renamed `queries/` → `BD-QUERIES/` and created `CONVERSATIONS/` with 5 category folders (`Client-Projects-Delivery`, `Design-And-UI`, `Research-And-Market-Intel`, `AI-Tooling-And-MCP`, `System-And-Personal`).
  - Task 2: Exported 15 unmigrated BD queries into `BD-QUERIES/` with per-query `readme.md`, `conversation_transcript.md`, and brain artifacts.
  - Task 3: Exported 17 non-BD conversations into `CONVERSATIONS/<Category>/<slug>/` with per-conversation `readme.md`, `conversation_transcript.md`, and brain artifacts.
  - Task 4: Updated `BD-QUERIES/INDEX.md` (55 total queries) and created `CONVERSATIONS/INDEX.md` (17 total conversations across 5 categories).
  - Task 5: Upgraded root `README.md` with Master Map, Mermaid diagram, routing decision tree, 7 mandatory AI commands, user quick-command reference, and `Version 2.0`.
  - Task 6: Verified all links/files and renamed local GitHub folder `/Users/ashu/Documents/GitHub/BD-QUERIES` → `/Users/ashu/Documents/GitHub/KRUTKARSHPERSONAL`.
- **T (Testing):** Verified folder counts, `INDEX.md` link resolution, preserved `Version 1.0`–`Version 1.13` history in `README.md`, and clean directory structure under `/Users/ashu/Documents/GitHub/KRUTKARSHPERSONAL`.

### Version 2.1 (2026-11-30)
- **I (Input):** Cleaned `~/.gemini/antigravity/` runtime (skills, MCP configs, GSD hooks, plugins, `bin/`, kept `scratch/{obscura,claude-mem,omniroute}`, and active session `ed56cdb3-8850-4125-bb4c-01ed9f1d49b7`) plus user request to delete remaining old logs/caches/backups, move everything into `KRUTKARSHPERSONAL`, and document installed Skills, Plugins, MCP Servers, and Tools in `README.md`.
- **M (Mission):** Make `KRUTKARSHPERSONAL/antigravity/` the portable home for Antigravity, symlink `~/.gemini/antigravity` to it, remove leftover logs/caches/backups, and update `README.md` with the full tooling map.
- **E (Execute):**
  - Task 1: Deleted 208 old CLI logs (kept active `cli-20261130_201609.log`), cleared `chapter_titles/a6f0215c-5705-407a-ae2f-f1f1c828711d.pb`, `cache/`, `crashes/`, and `~/.gemini/conversation_summaries.db.bak`.
  - Task 2: Moved `~/.gemini/antigravity` → `KRUTKARSHPERSONAL/antigravity/` (768 MB) and created symlink `~/.gemini/antigravity -> /Users/ashu/Documents/GitHub/KRUTKARSHPERSONAL/antigravity`.
  - Task 3: Updated root `README.md` (Master Repository Map, Section 5 Portable Antigravity Runtime, and `Version 2.1`) while preserving `Version 1.0`–`Version 2.0` and linking [`antigravity/README.md`](antigravity/README.md).
- **T (Testing):** Verified symlink resolution, `antigravity/` size (768 MB), active session preservation, and `README.md` version history integrity.

### Version 2.2 (2026-12-01)
- **I (Input):** User directive to update `readme.md` after every task (making main `readme.md` updates **the main task always**), specifically capturing everything done today (`2026-12-01`), updating Graphify/Mermaid maps accordingly, and syncing all affected files; backed by today's CLI logs (`antigravity/log/cli-20261201_120350.log`, `141934.log`, `143144.log`, `143717.log`, `152615.log`), uploaded screenshot `media_1796115817739_da606584.jpg`, and repository state checks.
- **M (Mission):** (1) Lock **"Update Main `readme.md` After Every Task (Main Task Always)"** + **Graphify Map & Related-File Sync** into the root operating protocol, (2) record all `2026-12-01` work in the corresponding folder `readme.md` files and root `readme.md`, and (3) synchronize all Graphify/Mermaid topology maps and index/runtime docs.
- **E (Execute):**
  - Task 1 (`SHUIDI-Prototype`): Appended `Version 1.1 (2026-12-01)` to [`CONVERSATIONS/Client-Projects-Delivery/SHUIDI-Prototype/readme.md`](CONVERSATIONS/Client-Projects-Delivery/SHUIDI-Prototype/readme.md) documenting today's `12:10–12:50` work (`src/lib/i18n.ts` `"BHC"` → `"BMC"` fix, `src/app/page.tsx` dynamic firm branding, `src/app/test/setup/page.tsx` validation/step ordering, WhatsApp/Email/CSV analytics sharing, unit + Playwright E2E test runs, UI screenshots, `.docx` walkthrough regeneration, and `SHUIDI-PROTOTYPE/README.md` update; noted local `SHUIDI-PROTOTYPE` directory is no longer under `~/Documents/GitHub/`).
  - Task 2 (`Mac-SSD-Storage-Cleanup-Advice`): Appended `Version 1.1 (2026-12-01)` to [`CONVERSATIONS/System-And-Personal/Mac-SSD-Storage-Cleanup-Advice/readme.md`](CONVERSATIONS/System-And-Personal/Mac-SSD-Storage-Cleanup-Advice/readme.md) documenting today's `14:19–14:33` `/Volumes/krutkarsh01` diagnostics (`diskutil verifyVolume`, `mdutil -s`, `.Trashes` / Finder Trash audit) and `/Volumes/krutkarsh01/.Trashes/501/MACDATA` purge.
  - Task 3 (Graphify Maps & Docs Sync): Updated Graphify/Mermaid maps and metadata in [`CONVERSATIONS/INDEX.md`](CONVERSATIONS/INDEX.md) (added `Last Updated` column & `2026-12-01` map highlights), [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (reconciled 55 active queries + 1 legacy media folder `paulhamilton.com`), and [`antigravity/README.md`](antigravity/README.md) (`Version 1.1` syncing actual `mcp/`, `bin/`, and `~/.gemini/config/skills/` counts).
  - Task 4 (Main `readme.md` Rule & Daily Update): Updated the AI Pre-Flight & Post-Task Directive, Section 1 Master Repository Map (Graphify Topology), Section 3 Commands 6–8 (**Command 8: Update This Main `readme.md` as the Main Task Always**), Section 5 runtime summary, and appended `Version 2.2 (2026-12-01)`.
  - *(Hygiene Note: 209 macOS/Finder `" 2"` duplicate conflict files created at `2026-12-01 11:54` are present as untracked files in `git status` and were intentionally left untouched pending user confirmation.)*
- **T (Testing):** Verified all prior versions (`Version 1.0`–`Version 2.1` in root `readme.md`, `Version 1.0` in updated folder `readme.md`s) remain intact, all relative links across `readme.md`, `BD-QUERIES/INDEX.md`, `CONVERSATIONS/INDEX.md`, and `antigravity/README.md` resolve on disk, and `git diff` confirms only intended documentation and Graphify map updates.

### Version 2.3 (2026-12-01)
- **I (Input):** Context search & relevance request for `varnikaindia.com` (conversation `5cd2541e`), checking how it maps to `KRUTKARSHPERSONAL` and syncing all affected files after the `Version 2.0`–`2.2` repository restructure.
- **M (Mission):** (1) Confirm conversation `5cd2541e` maps to existing [`BD-QUERIES/varnikaindia.com/`](BD-QUERIES/varnikaindia.com/readme.md) (no duplicate folder), (2) perform live verification of `https://varnikaindia.com/` and `https://varnikaindia.com/privacy-policy.html`, (3) map cross-repository relevance across `BD-QUERIES/` and `CONVERSATIONS/`, and (4) synchronize [`BD-QUERIES/varnikaindia.com/readme.md`](BD-QUERIES/varnikaindia.com/readme.md), [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md), and root [`readme.md`](readme.md).
- **E (Execute):**
  - Task 1: Appended Section 12 (Live Verification, Cross-Repository Relevance & Graphify Ecosystem Map) to [`BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`](BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md).
  - Task 2: Updated `Folder:` metadata (`BD-QUERIES/varnikaindia.com/`), External References (`privacy-policy.html`, social links), Cross-Repository Relevance links (`Elissian-Wellness-Booking-Platform-Proposal`, `Kiran-Raja-Website-Automation`, `AI-E-Commerce-Assistant-Proposal-Planning`, `Daily-Memo-App`, `MOBILE-DENTAL-APP-DISCUSSION`, `Clinic-Workflow-Analysis-Prototype`, `polavida`), and appended `Version 1.2` to [`BD-QUERIES/varnikaindia.com/readme.md`](BD-QUERIES/varnikaindia.com/readme.md).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) Graphify Domain Map (`M12` highlight + dotted cross-domain links to `M10`, `W9`, `E1`) and row `#37` (`Last Modified: 2026-12-01`).
  - Task 4: Updated Section 1 Master Repository Map and appended `Version 2.3` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.2` in root `readme.md` and `Version 1.0`–`Version 1.1` in `BD-QUERIES/varnikaindia.com/readme.md` remain untouched, all relative links across touched files resolve on disk, Mermaid blocks are balanced, and `git diff --stat` confirms only intended updates.

### Version 2.4 (2026-12-01)
- **I (Input):** Client reply for `varnikaindia.com` confirming: (1) POS is `"It's owned development"`, (2) online payment `"Yes, for prepaid customers"`, (3) shipping `"Currently No."`, and (4) request to evaluate everything separately vs. combined (cost/effort difference and included features).
- **M (Mission):** Update [`BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`](BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md) with the revised Separate vs. Combined scope/effort matrix and ready-to-send client reply, append `Version 1.3` to [`BD-QUERIES/varnikaindia.com/readme.md`](BD-QUERIES/varnikaindia.com/readme.md), and append `Version 2.4` to root [`readme.md`](readme.md).
- **E (Execute):**
  - Appended Sections 13–14 to `BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md` (moving Razorpay/UPI into Phase 1, removing pan-India shipping from M2, contrasting Separate `48–56 working days` vs. Combined `38–45 working days` with `~10–15%` savings, and drafting the follow-up client email).
  - Appended `Version 1.3` to `BD-QUERIES/varnikaindia.com/readme.md`.
  - Appended `Version 2.4` to root `readme.md` (Main Task Always).
- **T (Testing):** Verified all prior versions in root `readme.md` (`Version 1.0`–`Version 2.3`) and `BD-QUERIES/varnikaindia.com/readme.md` (`Version 1.0`–`Version 1.2`) remain intact, relative links resolve, and `git diff --stat` shows only intended files.

### Version 2.5 (2026-12-01)
- **I (Input):** Relevance mapping & full BA/BRD/SOW request for `paulhamilton.com` (conversation `5eb16fec-dc72-422a-bae1-814005b8193d`), existing legacy media-only folder [`BD-QUERIES/paulhamilton.com/`](BD-QUERIES/paulhamilton.com/roomvu_paulhamilton_screenshot.png), and live browser/HTTP reverse-engineering of `https://paulhamilton.com`, `https://rateadvise.com`, and `https://www.roomvu.com/agent/paulhamilton` (including `mortgage-calculator`, `homeafford`, and `home-purchase-loans`).
- **M (Mission):** Connect conversation `5eb16fec` to `BD-QUERIES/paulhamilton.com/` (promoting it from a legacy media-only folder to tracked BD Query `#56`), document all verified live audit findings and missing client-brief gaps, deliver the complete BA/SOW/BRD/FRD/ERD/Wireframe/User-Flow/Dependency/Tech/Timeline/Email package, and sync `BD-QUERIES/INDEX.md` and root `readme.md`.
- **E (Execute):**
  - Task 1: Created [`BD-QUERIES/paulhamilton.com/readme.md`](BD-QUERIES/paulhamilton.com/readme.md) (`Version 1.0`) with live audit metadata, Cross-Repository Relevance links, and I-M-E-T tracking.
  - Task 2: Authored [`BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md`](BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md) covering live reverse-engineering (`NMLS #2699030`, `CA DRE #00701939`, broken Form 1003 PDF email flow, Hostinger 301 redirect to Roomvu, duplicate service cards, broken black hero), Graphify system topology, ERD, wireframes, first-person user flows, text-and-arrow user stories (no icons), `Final Dependencies` table, `Next.js + Node` vs. `Laravel 13 + Livewire` vs. `Flutter` platform/tech evaluation, parallel mid-level timeline (`25–30 working days` Web Phase 1 / `35–40 working days` if Flutter included), 7 clarification questions, and ready-to-send client email reply.
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) to **56** tracked queries (`W12["paulhamilton.com [Updated 2026-12-01]"]` under `WEB (12)` + Graphify cross-links to `W9`, `C4`, `W4`).
  - Task 4: Updated Section 1 Master Repository Map and appended `Version 2.5` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.4` in root `readme.md` remain intact, confirmed all relative links across `readme.md`, `BD-QUERIES/INDEX.md`, and `BD-QUERIES/paulhamilton.com/readme.md` resolve on disk, verified zero icons in arrow flowcharts and balanced Mermaid diagrams, and confirmed clean `git diff --stat`.

### Version 2.6 (2026-12-01)
- **I (Input):** Prior sent email & Paul Hamilton's reply for [`BD-QUERIES/paulhamilton.com/`](BD-QUERIES/paulhamilton.com/readme.md) confirming: (1) quote both **Option A** (online multi-step Form 1003 -> auto-PDF) and **Option B** (Form 1003 link + secure completed PDF upload), (2) cancelling Roomvu -> needs WordPress **Mortgage Calculator** + YouTube embeds + upcoming **Arive** POS link, (3) small changes after Hostinger move, (4) keep `paulhamilton.com` pointing to Roomvu until cancelled and build **WordPress on Hostinger using `rateadvise.com`**, and (5) include all licensing IDs (`NMLS #2699030`, `CA DRE #00701939`, Equal Housing Lender).
- **M (Mission):** Update [`BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md`](BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md) (Sections 10–14), append `Version 1.1` to [`BD-QUERIES/paulhamilton.com/readme.md`](BD-QUERIES/paulhamilton.com/readme.md), sync [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md), and append `Version 2.6` to root [`readme.md`](readme.md).
- **E (Execute):** Locked WordPress-on-Hostinger (`rateadvise.com` staging -> `paulhamilton.com` final cutover) architecture, documented GLBA/PII security & auto-cleanup rules, flagged the Arive overlap vs. Option A custom Form 1003 generation, computed Option B (`13–15 working days`) vs. Option A (`19–22 working days`) timelines, drafted the ready-to-send dual-quote client email reply, and synced all indexes/maps.
- **T (Testing):** Verified `Version 1.0`–`Version 2.5` in root `readme.md` and `Version 1.0` in `BD-QUERIES/paulhamilton.com/readme.md` remain untouched, verified all relative links resolve, and confirmed clean `git diff --stat`.

### Version 2.7 (2026-12-01)
- **I (Input):** Ashu's final staging and commercial overrides for [`BD-QUERIES/paulhamilton.com/`](BD-QUERIES/paulhamilton.com/readme.md): build & polish on our development server first (no `rateadvise.com` Hostinger staging or separate post-migration polish phase), **Option B** locked at **18–20 Working Days / $800**, and **Option A** locked at **23–25 Working Days / $1,000**.
- **M (Mission):** Lock the final ready-to-send client email and commercial quotes in [`BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md`](BD-QUERIES/paulhamilton.com/paulhamilton_website_brd_sow.md) (Section 15), append `Version 1.2` to [`BD-QUERIES/paulhamilton.com/readme.md`](BD-QUERIES/paulhamilton.com/readme.md), sync [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md), and append `Version 2.7` to root [`readme.md`](readme.md).
- **E (Execute):** Appended Section 15 to `paulhamilton_website_brd_sow.md`, appended `Version 1.2` to `BD-QUERIES/paulhamilton.com/readme.md`, updated `W12` in `BD-QUERIES/INDEX.md`, and appended `Version 2.7` to root `readme.md`.
- **T (Testing):** Verified `Version 1.0`–`Version 2.6` in root `readme.md` and `Version 1.0`–`Version 1.1` in `BD-QUERIES/paulhamilton.com/readme.md` remain intact, verified exact pricing/timeline numbers, and confirmed all relative links resolve.

### Version 2.5 (2026-12-01)
- **I (Input):** User-locked timeline and day-rate parameters for `varnikaindia.com`: Option A `30–35 working days`, Option B `55–60 working days`, Option C `40–45 working days` at `INR 4,000/day`, replacing `"Rupee"` with `"INR"`.
- **M (Mission):** Compute exact INR quotes (`INR 1,20,000–1,40,000` / `INR 2,20,000–2,40,000` / `INR 1,60,000–1,80,000`, `INR 60,000` & `15 working days` savings for Option C), generate the updated client email response, and sync [`BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`](BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md), [`BD-QUERIES/varnikaindia.com/readme.md`](BD-QUERIES/varnikaindia.com/readme.md), and root [`readme.md`](readme.md).
- **E (Execute):**
  - Appended Section 15 (Commercial Summary Table & Final Ready-to-Send Client Email Reply) to `BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`.
  - Appended `Version 1.4` to `BD-QUERIES/varnikaindia.com/readme.md`.
  - Appended `Version 2.5` to root `readme.md` (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.4` in root `readme.md` and `Version 1.0`–`Version 1.3` in `BD-QUERIES/varnikaindia.com/readme.md` remain intact, INR calculations match `INR 4,000/day`, zero `"Rupee"` occurrences remain in Section 15, and all relative links resolve.


### Version 2.5 (2026-12-01)
- **I (Input):** Relevance discovery & full BA/Technical analysis request for `"MEP Maintenance App Analysis"` (`09e8c190`, **Creatives Electromechanical Contg LLC** — `http://www.creativescec.com/`), backed by historical transcript audit (`v1.0.0`–`v1.4.0`: `$7,999 USD` / `80 working days` / `20%-25%-20%-15%-20%` milestones, Stripe UAE, 150 AED VAT-inclusive offset ledger, Day-1 Arabic RTL, 60-day warranty, Git handover) and live website reverse-engineering (`2026-12-01`).
- **M (Mission):** (1) Locate and verify existing [`BD-QUERIES/MEP-Maintenance-App-Analysis/`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md) (no duplicate folder), (2) reverse-engineer live `http://www.creativescec.com/` with screenshot capture, (3) map cross-repository relevance and Graphify system/ecosystem topology, (4) expand `mep_contractor_platform_brd_and_plan.md` to `v1.5.0` with all missing BA/SOW/FRD/ERD/Wireframe/Arrow-Flowchart/Dependencies/Tech-Stack-Contradiction/Timeline/Website-Gaps/Email-Reply sections, and (5) synchronize [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) and root [`readme.md`](readme.md).
- **E (Execute):**
  - Task 1: Captured `creativescec_maintenance_screenshot.png`, updated metadata (`Folder: BD-QUERIES/MEP-Maintenance-App-Analysis/`), external references, cross-repo links, and appended `Version 1.1` to [`BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md).
  - Task 2: Appended `Version 1.5.0` (Sections 7–17) to [`BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md) covering Graphify map, SOW/BRD/FRD, ERD, ASCII wireframes, text-and-arrow user stories, explicit assumptions/success criteria, `Final Dependencies` table, Flutter + Laravel 13/Livewire vs. React/Next+Node analysis (with team bottleneck contradiction), 80-day parallel sprint timeline, live website/HSE gaps, and ready-to-send client email replies (no meeting pitch).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) Graphify Domain Map (`M4` highlight + cross-domain links to `M8`, `E1`, `M10`, `C8`) and row `#13` (`Last Modified: 2026-12-01`, `Total Files: 6`).
  - Task 4: Updated Section 1 Master Repository Map and appended `Version 2.5` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.4` in root `readme.md` and `Version 1.0` in `BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md` remain untouched, all relative links and screenshot resolve on disk, Mermaid blocks are balanced, and `git diff --stat` confirms only intended updates.

### Version 2.5 (2026-12-01)
- **I (Input):** User-locked timeline and day-rate parameters for `varnikaindia.com`: Option A `30–35 working days`, Option B `55–60 working days`, Option C `40–45 working days` at `INR 4,000/day`, replacing `"Rupee"` with `"INR"`.
- **M (Mission):** Compute exact INR quotes (`INR 1,20,000–1,40,000` / `INR 2,20,000–2,40,000` / `INR 1,60,000–1,80,000`, `INR 60,000` & `15 working days` savings for Option C), generate the updated client email response, and sync [`BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`](BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md), [`BD-QUERIES/varnikaindia.com/readme.md`](BD-QUERIES/varnikaindia.com/readme.md), and root [`readme.md`](readme.md).
- **E (Execute):**
  - Appended Section 15 (Commercial Summary Table & Final Ready-to-Send Client Email Reply) to `BD-QUERIES/varnikaindia.com/varnika_india_app_brd_sow.md`.
  - Appended `Version 1.4` to `BD-QUERIES/varnikaindia.com/readme.md`.
  - Appended `Version 2.5` to root `readme.md` (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.4` in root `readme.md` and `Version 1.0`–`Version 1.3` in `BD-QUERIES/varnikaindia.com/readme.md` remain intact, INR calculations match `INR 4,000/day`, zero `"Rupee"` occurrences remain in Section 15, and all relative links resolve.


### Version 2.6 (2026-12-01)
- **I (Input):** Client reply for [`BD-QUERIES/MEP-Maintenance-App-Analysis/`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md) requesting 6 scope additions before finalization: (1) Minor On-Demand vs. Bulk AMC Service Mode selection, (2) Civil Repair (plastering/painting) + Cleaning categories, (3) Outsourced Subcontractor onboarding & in-app dispatch/management, (4) Enterprise Client Advance Wallet (preloaded funds + auto-debit), (5) Ras Al Khaimah first launch with UAE-wide scalability, and (6) CAFM/field maintenance portfolio examples.
- **M (Mission):** Quantify scope, ERD, FRD, timeline, and commercial impacts (`Option 1: All-In $9,800 USD / 98–100 Working Days` vs. `Option 2: Phased $7,999 USD / 80 Working Days + $1,800 USD / 20 Working Days`), verify live Mobrilz portfolio links (`taxiscout24.com`, `locafri.ch`, `mykoreme.com`, `chalo-reisen.de`), update folder specs (`v1.6.0` / `Version 1.2`), and sync root `readme.md` (`Version 2.6`).
- **E (Execute):**
  - Appended `v1.6.0` (Sections 18–22) to [`BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md).
  - Appended `Version 1.2` to [`BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md).
  - Appended `Version 2.6` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified all prior versions (`Version 1.0`–`Version 2.5` in root `readme.md`, `Version 1.0`–`Version 1.1` in MEP `readme.md`) remain intact, Mermaid ERD fences are balanced, all relative links resolve, and commercial milestone totals reconcile cleanly.


### Version 2.7 (2026-12-01)
- **I (Input):** User confirmed sending the `v1.6.0` email reply for [`BD-QUERIES/MEP-Maintenance-App-Analysis/`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md) (`Creatives Electromechanical Contg LLC` / `md@creativescec.com`) and requested updating all memory accordingly.
- **M (Mission):** Persist the client-sent state (`Option 1: All-In $9,800 USD / 98–100 Working Days` vs. `Option 2: Phased $7,999 USD / 80 Working Days + $1,800 USD / 20 Working Days`, covering all 6 new scope items + verified portfolio links) across folder docs, `BD-QUERIES/INDEX.md`, root `readme.md`, and OmniRoute persistent memory.
- **E (Execute):**
  - Appended `v1.6.1` dispatch status to [`BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/mep_contractor_platform_brd_and_plan.md).
  - Appended `Version 1.3` to [`BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md`](BD-QUERIES/MEP-Maintenance-App-Analysis/readme.md).
  - Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) Graphify node `M4` to `[Email Sent 2026-12-01]`.
  - Recorded persistent summary in OmniRoute memory (`mep-creativescec-2026-12-01-email-sent`) and appended `Version 2.7` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified all prior versions (`Version 1.0`–`Version 2.6` in root `readme.md`, `Version 1.0`–`Version 1.2` in MEP `readme.md`) remain intact, Mermaid fences are balanced, all relative links resolve, and OmniRoute memory persisted cleanly.

### Version 2.8 (2026-12-01)
- **I (Input):** Client email thread for **WestwoodWay** (`a8e6199c-0079-452c-8c02-90207a6b2501`) requesting best pricing for a Google Play Store (Android) food delivery app launching UK-wide as a multi-restaurant marketplace with full standard delivery features; repository cross-check (`BD-QUERIES/` & `CONVERSATIONS/`); live web verification (`WestwoodWay`, `westwoodway.co.uk`, `westwoodway.com`, UK FSA FHRS, Natasha's Law / 14 allergens, Stripe Connect UK).
- **M (Mission):** Confirm relevance (new BD lead `#57`, no existing live consumer site, cross-linked to `Super-App`, `aurea-plan.com`, `MEP-Maintenance-App-Analysis`, `varnikaindia.com`, `AI-E-Commerce-Assistant-Proposal-Planning`), create `BD-QUERIES/WestwoodWay-Food-Delivery-App/`, deliver the complete BA/SOW/BRD/FRD/ERD/Wireframe/5-User-Flow/Dependency/Tech/Timeline/Clarification/Client-Reply specification, and synchronize `BD-QUERIES/INDEX.md` and root `readme.md`.
- **E (Execute):**
  - Task 1: Created [`BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md`](BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md) (`Version 1.0`).
  - Task 2: Authored [`BD-QUERIES/WestwoodWay-Food-Delivery-App/westwoodway_food_delivery_brd_sow.md`](BD-QUERIES/WestwoodWay-Food-Delivery-App/westwoodway_food_delivery_brd_sow.md) covering feasibility & UK contradictions, Graphify topology, BRD/SOW/FRD, ERD, ASCII wireframes, all 5 user types (first-person flows, icon-free arrow flowcharts, assumptions/success criteria, `Final Dependencies` tables), Flutter + Laravel 13/Livewire vs. Next/Node comparison, parallel mid-level timeline (`58–65` working days Track A self-delivery vs. `78–90` working days Track B own rider fleet), clarifications, and ready-to-send client reply (no meeting pitch).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`57` queries, `MOBILE (19)`, `M19` Graphify node + cross-links, row `#57`).
  - Task 4: Updated Section 1 Master Map and appended `Version 2.8` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified all prior versions in root `readme.md` (`Version 1.0`–`Version 2.7`) remain intact, all relative links resolve on disk, Mermaid code blocks are balanced, arrow flowcharts contain zero icons, and `git status` confirms only intended updates.

### Version 2.9 (2026-12-01)
- **I (Input):** User confirmation to lock and mark the WestwoodWay discovery/clarification email as being sent (`"Okay update all readme and grpahify files accoridngly, I am going to send this email to tyhe client"`).
- **M (Mission):** Persist the client-sent state for [`BD-QUERIES/WestwoodWay-Food-Delivery-App/`](BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md) across the BRD/SOW spec, folder `readme.md`, `BD-QUERIES/INDEX.md` Graphify map, and root `readme.md`.
- **E (Execute):**
  - Appended Section 11 (Client Dispatch Status) to [`BD-QUERIES/WestwoodWay-Food-Delivery-App/westwoodway_food_delivery_brd_sow.md`](BD-QUERIES/WestwoodWay-Food-Delivery-App/westwoodway_food_delivery_brd_sow.md).
  - Appended `Version 1.1` to [`BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md`](BD-QUERIES/WestwoodWay-Food-Delivery-App/readme.md).
  - Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) Graphify node `M19` to `[Email Sent 2026-12-01]`.
  - Updated Section 1 Master Map and appended `Version 2.9` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified all prior versions (`Version 1.0`–`Version 2.8` in root `readme.md`, `Version 1.0` in WestwoodWay `readme.md`) remain intact, Mermaid fences are balanced, all relative links resolve on disk, and `git diff --stat` confirms only intended updates.

### Version 2.10 (2026-12-01)
- **I (Input):** Forwarded Mobrilz email thread for `www.thedroneguynetwork.com` (`09f531e4-539c-4ce1-bbb5-83cceb7d78b7` — Geoff Aquino, *The Drone Guy Network | Geoff Aquino Photography*, Noosa, QLD, Australia) detailing 19 expanded requirements against Mobrilz's AUD $600 fixed-price offer, plus live `obscura` browser/DNS/WHOIS reverse-engineering of `thedroneguynetwork.com` (Wix + Google Workspace MX/SPF/DKIM), `thedroneguynetwork.pixieset.com`, `rexby.com/geoffaquino/australia/things-to-do`, and `tangalooma.com`.
- **M (Mission):** Register new BD Query `#58` (`BD-QUERIES/thedroneguynetwork.com/`), expose the AUD $600 vs. 19-point scope contradiction transparently, architect a zero-subscription WordPress + Cal.com + Tally.so (free Real Estate calculator -> booking handoff) + Pixieset + Rexby integration plan with zero-downtime Google Workspace migration, deliver full BRD/SOW/FRD/ERD/Wireframe/6-User-Flow/Dependency/Tech/Timeline/Clarification/Email-Reply specs, and synchronize `BD-QUERIES/INDEX.md` and root `readme.md`.
- **E (Execute):**
  - Task 1: Created [`BD-QUERIES/thedroneguynetwork.com/readme.md`](BD-QUERIES/thedroneguynetwork.com/readme.md) (`Version 1.0`) and saved live screenshots (`thedroneguynetwork_wix_home.png`, `thedroneguynetwork_pixieset.png`).
  - Task 2: Authored [`BD-QUERIES/thedroneguynetwork.com/thedroneguynetwork_platform_brd_sow.md`](BD-QUERIES/thedroneguynetwork.com/thedroneguynetwork_platform_brd_sow.md) covering all BA/SOW/FRD/ERD/Wireframes, 6 user types (first-person + icon-free arrow flowcharts), `Final Dependencies` tables, WordPress vs. Laravel 13+Livewire vs. Next.js+Node vs. Flutter evaluation, parallel mid-level timeline (`14–16` working days Core Launch vs. `20–24` full WP vs. `28–34` custom Laravel/Next), clarifications/gaps, and ready-to-send client email reply (no meeting pitch).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`58` total queries, `WEB (13)`, `W13` Graphify node + cross-links to `W12`, `W9`, `W4`, `W8`, row `#58`).
  - Task 4: Updated Section 1 Master Map and appended `Version 2.10` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.9` in root `readme.md` remain intact, all relative links across `readme.md`, `BD-QUERIES/INDEX.md`, and `BD-QUERIES/thedroneguynetwork.com/readme.md` resolve on disk, Mermaid fences are balanced, arrow flowcharts contain zero icons, and `git status` confirms only intended changes.

### Version 2.11 (2026-12-01)
- **I (Input):** Client inquiry asking to replace `www.ehouse.as` and be pointed toward the existing shop/homepage to discuss scope, timeline, and investment (`31f6c045-248c-4c91-b84d-3cd6748e8518`); repo-wide relevance check; DNS/WHOIS/CVR verification (`185.31.79.5`, `powerhosting.dk`, `DK26724589` — `MerchHouse v/Jens Minor Hansen`); and connected Chrome reverse-engineering confirming `www.ehouse.as` redirects to `https://merchhouse.eu/` (Magento storefront + TronLogo/PromoTron widget + zero-friction proof-first B2B ordering, gated to bots by Anubis `noindex`).
- **M (Mission):** Register new BD Query `#59` (`BD-QUERIES/ehouse.as/`), deliver complete BA/SOW/BRD/FRD/ERD/Wireframes/5-User-Flows/Arrow-Flowcharts/Dependencies/Tech-Stack/Timeline/Clarifications/Client-Reply specs, synchronize `BD-QUERIES/INDEX.md`, update root `readme.md`, and store persistent factual memory in OmniRoute.
- **E (Execute):**
  - Task 1: Created [`BD-QUERIES/ehouse.as/readme.md`](BD-QUERIES/ehouse.as/readme.md) (`Version 1.0`) and saved [`BD-QUERIES/ehouse.as/merchhouse_ehouse_home_screenshot.png`](BD-QUERIES/ehouse.as/merchhouse_ehouse_home_screenshot.png).
  - Task 2: Authored [`BD-QUERIES/ehouse.as/ehouse_merchhouse_platform_brd_sow.md`](BD-QUERIES/ehouse.as/ehouse_merchhouse_platform_brd_sow.md) covering live reverse-engineering, Graphify topology, BRD/SOW/FRD, ERD, ASCII wireframes, 5 user types (first-person + icon-free arrow flowcharts), `Final Dependencies` tables, Laravel 13+Livewire vs. Next.js+Node vs. Magento/Shopify + Flutter evaluation (contradicting Phase 1 mobile app & single-fullstack-dev team bottleneck), parallel mid-level timeline (`28–34` working days 2-dev Track A / `42–50` 1-dev Track A / `34–40` with Flutter companion), 7 clarification groups, and ready-to-send client reply (no meeting pitch).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`59` queries, `E-Commerce & Retail (10)`, `E10` Graphify node + cross-links to `E9`, `E8`, `E3`, `E1`, `E4`, `W13`, row `#59`).
  - Task 4: Updated Section 1 Master Map, appended `Version 2.11` to root [`readme.md`](readme.md) (Main Task Always), and persisted summary in OmniRoute memory (`ehouse-as-merchhouse-2026-12-01-analysis-and-reply-ready`).
- **T (Testing):** Verified `Version 1.0`–`Version 2.10` in root `readme.md` remain intact, confirmed all relative markdown links and screenshot paths resolve on disk, verified balanced Mermaid fences and zero icons in text-and-arrow user stories, confirmed OmniRoute memory persistence, and checked `git status`.

### Version 2.11 (2026-12-01)
- **I (Input):** User follow-up directive (`"Okay update all the paths accordingly and readme and memory and graphify etc"`) for [`BD-QUERIES/thedroneguynetwork.com/`](BD-QUERIES/thedroneguynetwork.com/readme.md).
- **M (Mission):** Synchronize clickable relative paths inside `thedroneguynetwork_platform_brd_sow.md`, persist the lead summary into OmniRoute memory, update Graphify node `W13` in [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md), append `Version 1.1` to [`BD-QUERIES/thedroneguynetwork.com/readme.md`](BD-QUERIES/thedroneguynetwork.com/readme.md), and append `Version 2.11` to root [`readme.md`](readme.md).
- **E (Execute):**
  - Updated [`BD-QUERIES/thedroneguynetwork.com/thedroneguynetwork_platform_brd_sow.md`](BD-QUERIES/thedroneguynetwork.com/thedroneguynetwork_platform_brd_sow.md) Sections 1.1 & 2 with clickable cross-repository and screenshot links (`8` relative links).
  - Persisted factual memory `thedroneguynetwork-2026-12-01-analysis-and-reply-ready` (`e557127d-5c00-44cb-a0fb-c08377757301`) in OmniRoute MCP memory.
  - Updated [`BD-QUERIES/thedroneguynetwork.com/readme.md`](BD-QUERIES/thedroneguynetwork.com/readme.md) (`Version 1.1`), [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`W13` `[Reply Ready 2026-12-01]`), and root [`readme.md`](readme.md) (`Section 1` + `Version 2.11`).
- **T (Testing):** Verified `Version 1.0`–`Version 2.10` in root `readme.md` remain intact, all relative links in `thedroneguynetwork_platform_brd_sow.md`, `BD-QUERIES/thedroneguynetwork.com/readme.md`, and `BD-QUERIES/INDEX.md` resolve on disk, OmniRoute memory search confirms persistence, Mermaid fences are balanced, and `git status` shows only intended changes.

### Version 2.12 (2026-12-01)
- **I (Input):** Forwarded Developer Brief for **FISH INTEL** (`fc3b7146-0340-420c-8565-5133fb83e7bd` — Capt. Kevin Godsey, `FishSwirl, LLC`, `kevin@fishswirl.com`, `+1 361-774-2114`, Corpus Christi / Upper Laguna Madre, TX) via Aatish Roy (`sales@trueweb.agency`) / `ankit.singh@trueapp.si` (`juhi.arora@techmeants.com` thread); repo-wide relevance audit; live verification of `https://www.fishswirlguideservice.com/` (Next.js behind AWS CloudFront/Route53), `app.fishswirlguideservice.com` (no DNS record yet), `fishswirl.com` (Google Workspace MX), and `https://claude.ai/artifact/4p3FQSnmvNxERSungmahdJ` (login-gated); plus verified research on 2025–2026 US App Store external checkout rules, Esri World Imagery offline/commercial limits, NWS `api.weather.gov` 7-day observation retention, and US state fishing regulations APIs.
- **M (Mission):** Register new BD Query `#60` (`BD-QUERIES/fishswirlguideservice.com/`), deliver the full BA/SOW/BRD/FRD/ERD/Wireframes/5-User-Type Flows/Icon-Free Arrow Flowcharts/`Final Dependencies` Tables/Tech Stack & Contradictions/Parallel Mid-Level Team Timeline/Clarifications/Ready-to-Send Client Email Reply package, update `BD-QUERIES/INDEX.md`, synchronize root `readme.md`, and persist factual memory in OmniRoute.
- **E (Execute):**
  - Task 1: Created [`BD-QUERIES/fishswirlguideservice.com/readme.md`](BD-QUERIES/fishswirlguideservice.com/readme.md) (`Version 1.0`).
  - Task 2: Authored [`BD-QUERIES/fishswirlguideservice.com/fish_intel_platform_brd_sow.md`](BD-QUERIES/fishswirlguideservice.com/fish_intel_platform_brd_sow.md) detailing 4-phase SOW (`Phase 1: Web App + Cloud Sync + Stripe + Admin Panel` `26–30` working days / `$3.8k–$4.8k`, `Phase 2: iOS/Android Store Apps + Background GPS + IAP + Tide Score + 5:30 AM Push + Offline Trip Packs` `32–38` working days / `$5.2k–$6.5k`, `Phase 3: AI Vision + TPWD/State Regs + Private Crews + Importers + Guides/Affiliates` `18–22` working days / `$3.2k–$4.2k`, `Phase 4: NMEA 2000 Wi-Fi + Voice + Widgets + Apple Watch + Garmin` `25–30` working days / `$4.5k–$6.0k`), honest contradictions (avoiding Livewire for offline angler PWA, avoiding Expo Web shared UI, MapTiler/MapLibre replacing Esri, NOAA NCEI >7d fallback, server-side Safety Check-in dead-man timer), and ready-to-send client reply (no meeting pitch).
  - Task 3: Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`60` queries, `Mobile & Consumer Apps (20)`, `M20` Graphify node + cross-links to `M11`, `M16`, `M3`, `M5`, `M6`, `M19`, `W13`, row `#60`).
  - Task 4: Updated Section 1 Master Map, appended `Version 2.12` to root [`readme.md`](readme.md) (Main Task Always), and persisted summary in OmniRoute memory (`fishswirl-fish-intel-2026-12-01-analysis-and-reply-ready`).
- **T (Testing):** Verified `Version 1.0`–`Version 2.11` in root `readme.md` remain intact, confirmed all 60 rows and links in `BD-QUERIES/INDEX.md` resolve, verified balanced Mermaid blocks and zero icons in arrow flowcharts, confirmed OmniRoute memory persistence, and checked `git status`.


### Version 2.13 (2026-12-01)
- **I (Input):** Competitor-prepared `PropMela_Software_Requirements_Specification_SRS.pdf` (`RT/RE/SRS/2026/1011`) and `PropMela_Statement_of_Work_SOW.pdf` (`RT/RE/SOW/2026/1011`, ₹2,50,000 + GST = ₹2,95,000, `15–20 weeks`) by Revergent Technologies, Noida; user request for a client-facing Real Estate SaaS Platform Analysis & Competitive Feature Comparison (vs. Magicbricks, 99acres, NoBroker/NoBrokerHood, Housing.com, Sell.Do, Square Yards — zero pricing) plus complete BA/BRD/FRD/ERD/Wireframes/7-User-Type Flows/Dependencies/Tech/Parallel-Timeline/Clarifications/Client-Reply analysis; live reverse-engineering of `https://propmela.in/` and `https://propmela.com/`; and repository cross-check.
- **M (Mission):** Register new BD Query `#61` (`BD-QUERIES/propmela.in/`), document live `propmela.in` Next.js production overlap and Revergent SOW vs. SaaS scope gaps (Rent/Tenant/Owner, Multi-tenant SaaS/Super Admin, Automated Notifications, iOS/Store Publishing, Payment Gateway), deliver both the zero-pricing client-facing competitive comparison doc and the comprehensive internal BA/Solution Architect specification, update `BD-QUERIES/INDEX.md`, append `Version 2.13` to root `readme.md`, and persist factual memory in OmniRoute.
- **E (Execute):**
  - **Task 1:** Saved [`BD-QUERIES/propmela.in/propmela_live_home_screenshot.png`](BD-QUERIES/propmela.in/propmela_live_home_screenshot.png) and initialized [`BD-QUERIES/propmela.in/readme.md`](BD-QUERIES/propmela.in/readme.md) (`Version 1.0`).
  - **Task 2:** Authored [`BD-QUERIES/propmela.in/propmela_competitive_feature_and_timeline_comparison.md`](BD-QUERIES/propmela.in/propmela_competitive_feature_and_timeline_comparison.md) (10 client-facing sections, factual competitor breakdown & 15-dimension matrix, phased 16–20 week roadmap, strictly zero pricing).
  - **Task 3:** Authored [`BD-QUERIES/propmela.in/propmela_ba_sow_frd_erd_and_reply.md`](BD-QUERIES/propmela.in/propmela_ba_sow_frd_erd_and_reply.md) (contradictions & gap audit, Graphify topology, FRD, ERD, ASCII wireframes, 7 user types with 1st-person flows & icon-free arrow stories, `Final Dependencies` tables, Flutter + Laravel 13/Livewire vs. Next.js+Node tech stack evaluation, parallel mid-level team timelines [`60–70` working days Track A / `100–115` working days Track B], 6 clarification questions, and ready-to-send client email reply without meeting pitch).
  - **Task 4:** Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`61` queries, `CRM / LIMS / Internal OS (12)`, `C12` Graphify node + 7 cross-links, row `#61`), updated Section 1 & appended `Version 2.13` to root [`readme.md`](readme.md) (Main Task Always), and persisted OmniRoute memory.
- **T (Testing):** Verified `Version 1.0`–`Version 2.12` in root `readme.md` remain intact, confirmed zero pricing in `propmela_competitive_feature_and_timeline_comparison.md`, verified zero icons in arrow flowcharts, confirmed balanced Mermaid blocks and resolving relative links across all touched files, confirmed OmniRoute memory persistence, and checked `git status`.

### Version 2.14 (2026-12-01)
- **I (Input):** User request to export both PropMela deliverables ([propmela_competitive_feature_and_timeline_comparison.md](BD-QUERIES/propmela.in/propmela_competitive_feature_and_timeline_comparison.md) and [propmela_ba_sow_frd_erd_and_reply.md](BD-QUERIES/propmela.in/propmela_ba_sow_frd_erd_and_reply.md)) as Word (`.docx`) documents in `/Users/ashu/Downloads/`.
- **M (Mission):** Generate styled `.docx` files in `/Users/ashu/Downloads/`, verify zero pricing in the client-facing comparison `.docx` and embedded live screenshot in the internal BA/SOW `.docx`, and update [`BD-QUERIES/propmela.in/readme.md`](BD-QUERIES/propmela.in/readme.md) (`Version 1.1`), root [`readme.md`](readme.md) (`Version 2.14`), and OmniRoute memory.
- **E (Execute):**
  - Generated `/Users/ashu/Downloads/PropMela_Competitive_Feature_and_Timeline_Comparison.docx` (`59,567` bytes, `174` paragraphs, `9` tables, `Pricing_hits: []`).
  - Generated `/Users/ashu/Downloads/PropMela_BA_SOW_FRD_ERD_and_Client_Reply.docx` (`242,966` bytes, `214` paragraphs, `25` tables, `1` embedded image).
  - Appended `Version 1.1` to `BD-QUERIES/propmela.in/readme.md`, appended `Version 2.14` to root `readme.md` (Main Task Always), and stored OmniRoute memory (`propmela-in-2026-12-01-docx-deliverables`).
- **T (Testing):** Verified both `.docx` outputs in `/Users/ashu/Downloads/` via `python-docx`, confirmed all prior versions (`Version 1.0`–`Version 2.13` in root `readme.md`, `Version 1.0` in `BD-QUERIES/propmela.in/readme.md`) remain intact, and checked `git status`.

### Version 2.15 (2026-12-01)
- **I (Input):** Inbound email reply from **Starfire Industries AI** addressed to `Sophia` requesting a *"High-Throughput K-Drama Torrent Server"* across the 38th parallel and a *"Pyongyang Succession and Dissent Portal"* for external client **"Kim Ju Ae"**, plus *"uptime SLAs for hostile-airspace hosting"* and confirmation of iPhone developers *"bypassing DPRK intranet restrictions"*; repository cross-check (`BD-QUERIES/`, `CONVERSATIONS/`, OmniRoute memory); and web verification of `starfire-industries-ai.com` and `Kim Ju Ae`.
- **M (Mission):** Determine repository/outbound relevance, audit feasibility honestly (contradicting any SOW/tech/timeline quote), register [`BD-QUERIES/Starfire-Industries-AI/`](BD-QUERIES/Starfire-Industries-AI/readme.md) as a **Triaged / Hard-Rejected Satirical Lead (`#62`)**, synchronize `BD-QUERIES/INDEX.md` and root `readme.md`, and persist factual memory in OmniRoute.
- **E (Execute):**
  - **Task 1:** Created [`BD-QUERIES/Starfire-Industries-AI/readme.md`](BD-QUERIES/Starfire-Industries-AI/readme.md) (`Version 1.0`) recording zero prior repo history, outbound BD relevance (`iphoneappdevelopers` outreach pattern seen in `thedroneguynetwork.com`), and Graphify triage topology.
  - **Task 2:** Authored [`BD-QUERIES/Starfire-Industries-AI/starfire_industries_triage_and_feasibility_analysis.md`](BD-QUERIES/Starfire-Industries-AI/starfire_industries_triage_and_feasibility_analysis.md) documenting the 4 hard blockers (satire/anti-spam brush-off, DPRK sanctions/geopolitical liability, copyright piracy/store ToS violations, and physical impossibility of bypassing the air-gapped Kwangmyong intranet or guaranteeing hostile-airspace SLAs), explicit contradiction of quoting SOW/tech/timeline, outbound BD clarifications, and recommended action (`Do Not Reply` / optional polite close).
  - **Task 3:** Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`62` tracked leads: `61 active + 1 triaged/rejected`, added `TRIAGED` Graphify node `T1` + row `#62`).
  - **Task 4:** Updated Section 1 Master Map (`62` leads) and appended `Version 2.15` to root [`readme.md`](readme.md) (Main Task Always), plus stored factual memory in OmniRoute.
- **T (Testing):** Verified `Version 1.0`–`Version 2.14` in root `readme.md` remain intact, verified all relative links and balanced Mermaid fences across `readme.md`, `BD-QUERIES/INDEX.md`, and `BD-QUERIES/Starfire-Industries-AI/*.md`, confirmed OmniRoute memory persistence, and checked `git status`.

### Version 2.16 (2026-12-01)
- **I (Input):** Client inquiry email from **Anisha** to **Swati** (`1f0953b0-9664-4ab2-83d0-d92d5bb4e49f`) requesting an estimated quotation for an Android & iOS mobile app with registration/secure login, AI real-time voice interaction, subscription plans & payment gateway, user profiles & progress tracking, push notifications & reminders, admin dashboard, backend/database/cloud hosting, Play Store/App Store deployment + ongoing maintenance, plus package-wise pricing, timeline, tech stack, and recurring costs (explicitly preferring email review before scheduling a discussion); repo-wide relevance search (`KRUTKARSHPERSONAL` + OmniRoute memory); and live `2026-12-01` pricing/store verification (OpenAI Realtime `2.1`/`mini`, Gemini Live, ElevenLabs Agents, Apple/Google `15%` Small Business IAP, RevenueCat).
- **M (Mission):** Register new BD Query `#63` ([`BD-QUERIES/Anisha-AI-Voice-Mobile-App/`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md)), validate feasibility and surface voice unit-economics + store-IAP + PHP-audio-relay contradictions, deliver full BA/SOW/BRD/FRD/ERD/Wireframes/5-User-Type Flows/Icon-Free Arrow Flowcharts/`Final Dependencies` Tables/Tech Stack/Parallel Mid-Level Timeline/Recurring Costs/Clarifications/Ready-to-Send Email Reply (no meeting pitch), update `BD-QUERIES/INDEX.md`, sync root `readme.md`, and persist factual memory in OmniRoute.
- **E (Execute):**
  - **Task 1:** Created [`BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md) (`Version 1.0`) with metadata, `2026-12-01` verified benchmarks, cross-repo links (`E1`, `A4`, `A3`, `M5`, `M16`, `M20`, `M12`, `M4`), and I-M-E-T tracking.
  - **Task 2:** Authored [`BD-QUERIES/Anisha-AI-Voice-Mobile-App/anisha_ai_voice_app_brd_sow.md`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/anisha_ai_voice_app_brd_sow.md) covering 3-package strategy (`Core MVP` `$5,500–$7,000` / `30–35` WD, `Growth` `$8,500–$11,000` / `44–52` WD, `Scale` `$12,000–$15,500` / `60–70` WD), Graphify & ERD Mermaid diagrams, ASCII wireframes, 5 user types (first-person + icon-free arrow flowcharts + `Final Dependencies`), Flutter + Laravel 13/Livewire + Ephemeral WebRTC/Node Voice Relay contradiction vs. Next.js+Node, parallel mid-level team bottleneck warning, recurring OPEX breakdown, 10 clarification questions, and ready-to-send email reply from Swati with zero meeting pitch.
  - **Task 3:** Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`63` total tracked queries: `62 active + 1 triaged/rejected`, `Mobile & Consumer Apps (21)`, `M21` Graphify node + 7 cross-links, row `#63`).
  - **Task 4:** Updated Section 1 Master Map (`63` leads), Directory Structure, and appended `Version 2.16` to root [`readme.md`](readme.md) (Main Task Always), plus stored factual memory in OmniRoute.
- **T (Testing):** Verified `Version 1.0`–`Version 2.15` in root `readme.md` remain untouched, confirmed all relative links across `readme.md`, `BD-QUERIES/INDEX.md`, and `BD-QUERIES/Anisha-AI-Voice-Mobile-App/*.md` resolve on disk, verified balanced Mermaid fences, zero icons in arrow flowcharts, exact `Final Dependencies` tables, zero meeting pitch in client email, OmniRoute memory persistence, and clean `git status`.

### Version 2.17 (2026-12-01)
- **I (Input):** Client inquiry requesting a proposal to convert `https://yukdeposu.com/` ("AI-powered application I've developed") into Android & iOS mobile apps; live Obscura reverse-engineering of `https://yukdeposu.com/` (`Atoms.dev/MGX` prod-gateway, React/Vite/TanStack SPA, Supabase `gbbrxujmclzicpatzxnv.supabase.co` with 15 PostgreSQL tables, 12 Realtime channels, 1 `driver-licenses` bucket, department-scoped Admin RBAC `mudur`/`yazilim`/`muhasebe`/`pazarlama`/`satis`/`custom_departments`, broken `VITE_AI_API_KEY` handler, marketing-only U-ETDS badge, HTTP 404 direct `/auth?mode=register` bug, missing Apple Sign-In, missing payment gateway, no separate Driver login, background browser GPS/Web Push limitations); and repository cross-check (`BD-QUERIES/` & `CONVERSATIONS/`).
- **M (Mission):** Register BD Query `#64` ([`BD-QUERIES/yukdeposu.com/`](BD-QUERIES/yukdeposu.com/readme.md)), archive live screenshots, deliver complete BA/SOW/BRD/FRD/ERD/Wireframes/5-User-Type Flows/Icon-Free Arrow User Stories/`Final Dependencies` Tables/Tech Stack & Contradictions/Parallel Mid-Level Timeline/Clarifications/Ready-to-Send Client Email Reply (no meeting pitch), update `BD-QUERIES/INDEX.md` (`M22`), persist OmniRoute memory, and update root `readme.md` (Main Task Always).
- **E (Execute):**
  - **Task 1:** Created [`BD-QUERIES/yukdeposu.com/readme.md`](BD-QUERIES/yukdeposu.com/readme.md) (`Version 1.0`) and saved [`yukdeposu_home_screenshot.png`](BD-QUERIES/yukdeposu.com/yukdeposu_home_screenshot.png) & [`yukdeposu_auth_screenshot.png`](BD-QUERIES/yukdeposu.com/yukdeposu_auth_screenshot.png).
  - **Task 2:** Authored [`BD-QUERIES/yukdeposu.com/yukdeposu_mobile_app_brd_sow.md`](BD-QUERIES/yukdeposu.com/yukdeposu_mobile_app_brd_sow.md) covering Track A (Flutter Android & iOS over existing Supabase + Edge Function AI/Push proxy: `35–40` working days with 1 full-stack + 1 Flutter + PT QA + PT PM) vs. Track B (`+Driver Mode + iyzico/PayTR + Laravel/Next migration`: `55–68` working days), candid contradictions, 5 user types (`Guest`, `Müşteri`, `Taşıyıcı`, `Sürücü`, `Admin`), `Final Dependencies` tables, 8 clarifications, and ready-to-send client email reply.
  - **Task 3:** Updated [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) (`64` total queries: `63 active + 1 triaged/rejected`, `MOBILE (22)`, `M22` Graphify node + 6 cross-links, row `#64`) and persisted OmniRoute memory (`yukdeposu-com-2026-12-01-analysis-and-reply-ready`).
  - **Task 4:** Appended `Version 1.1` to `BD-QUERIES/yukdeposu.com/readme.md`, updated Section 1 Master Map & Directory Structure (`64`), and appended `Version 2.17` to root [`readme.md`](readme.md) (Main Task Always).
- **T (Testing):** Verified `Version 1.0`–`Version 2.16` in root `readme.md` and `Version 1.0` in `BD-QUERIES/yukdeposu.com/readme.md` remain intact, verified all relative links resolve on disk, confirmed balanced Mermaid fences, zero icons in arrow flowcharts, exact `Final Dependencies` tables, zero meeting pitch in client email, OmniRoute memory recall, and clean `git status`.

### Version 2.18 (2026-12-01)
- **I (Input):** Ashu's commercial update for [`BD-QUERIES/Anisha-AI-Voice-Mobile-App/`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md) (`#63`) locking the three package quotes and timelines for the client email reply: **Package 1 (`35–40 Working Days`, `$4,800`)**, **Package 2 (`50–55 Working Days`, `$6,600`)**, and **Package 3 (`75–80 Working Days`, `$9,600`)**.
- **M (Mission):** Update [`anisha_ai_voice_app_brd_sow.md`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/anisha_ai_voice_app_brd_sow.md) (Sections 9.3, 12, and 13), append `Version 1.1` to [`BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md`](BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md), append `Version 2.18` to root [`readme.md`](readme.md) (Main Task Always), and update OmniRoute persistent memory.
- **E (Execute):**
  - **Task 1:** Replaced indicative ranges in `anisha_ai_voice_app_brd_sow.md` Sections 9.3, 12, and 13 with **Package 1 (`35–40 Working Days`, `$4,800`)**, **Package 2 (`50–55 Working Days`, `$6,600`)**, and **Package 3 (`75–80 Working Days`, `$9,600`)**.
  - **Task 2:** Appended `Version 1.1` to `BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md`, appended `Version 2.18` to root `readme.md`, and persisted `anisha-ai-voice-mobile-app-2026-12-01-locked-packages` in OmniRoute memory.
- **T (Testing):** Verified `Version 1.0`–`Version 2.17` in root `readme.md` and `Version 1.0` in `BD-QUERIES/Anisha-AI-Voice-Mobile-App/readme.md` remain untouched, confirmed zero stale pricing/day values in `anisha_ai_voice_app_brd_sow.md`, verified all relative links resolve, and confirmed OmniRoute memory persistence.

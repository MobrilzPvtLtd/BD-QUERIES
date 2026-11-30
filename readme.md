# KRUTKARSHPERSONAL — Master AI Memory & Knowledge Map

> **AI PRE-FLIGHT DIRECTIVE (READ FIRST):**  
> Before answering, planning, editing, or creating ANY file in this workspace, you **MUST** read this `README.md` in full, consult the relevant index ([BD-QUERIES/INDEX.md](BD-QUERIES/INDEX.md) or [CONVERSATIONS/INDEX.md](CONVERSATIONS/INDEX.md)), and read the target folder's `readme.md` (all prior versions) before taking action.

`KRUTKARSHPERSONAL` is the unified, persistent memory bank and execution workspace for **Kumar Utkarsh (Ashu)** — housing all Business Development (BD) queries/proposals in [`BD-QUERIES/`](BD-QUERIES/) and all other technical, project-delivery, design, research, AI-tooling, and personal conversations organized by category in [`CONVERSATIONS/`](CONVERSATIONS/).

---

## 1. Master Repository Map

```mermaid
flowchart TD
    ROOT["KRUTKARSHPERSONAL/"] --> README["README.md (Master Map & AI Commands)"]
    ROOT --> BD["BD-QUERIES/ (55+ Client Leads & Proposals)"]
    ROOT --> CONV["CONVERSATIONS/ (Categorized AI Memory)"]
    ROOT --> AGY["antigravity/ (Portable Runtime, Skills, MCP & Tools)"]

    BD --> BD_IDX["BD-QUERIES/INDEX.md"]
    BD --> BD_ITEM["<query-name>/ (readme.md + BRD/SOW + transcript + assets)"]

    CONV --> CONV_IDX["CONVERSATIONS/INDEX.md"]
    CONV --> C1["Client-Projects-Delivery/"]
    CONV --> C2["Design-And-UI/"]
    CONV --> C3["Research-And-Market-Intel/"]
    CONV --> C4["AI-Tooling-And-MCP/"]
    CONV --> C5["System-And-Personal/"]
```

### Directory Structure

```text
KRUTKARSHPERSONAL/
├── README.md                                 # Master Map, AI Operating Manual, Commands, & Version History
├── BD-QUERIES/                               # All Business Development queries, RFPs, BRDs, SOWs, proposals
│   ├── INDEX.md                              # Domain map & directory of all BD queries
│   └── <query-name>/                         # Dedicated folder per BD query
│       ├── readme.md                         # Append-only versioned plan & I-M-E-T history
│       ├── conversation_transcript.md        # Exported conversation history (when archived)
│       └── ...                               # BRD/SOW, wireframes, screenshots, .docx/.md deliverables
└── CONVERSATIONS/                            # All non-BD conversations, grouped by category
    ├── INDEX.md                              # Category map & directory of all conversations
    ├── Client-Projects-Delivery/             # Active builds, prototypes, client site implementations
    │   └── <project-slug>/                   # readme.md + conversation_transcript.md + artifacts
    ├── Design-And-UI/                        # Design systems, UI/UX audits, animation plans
    │   └── <topic-slug>/
    ├── Research-And-Market-Intel/            # Market sizing, industry research, strategic intel
    │   └── <topic-slug>/
    ├── AI-Tooling-And-MCP/                   # MCP installations, IDE sidebars, agent memory setup
    │   └── <topic-slug>/
    └── System-And-Personal/                  # Mac maintenance, storage cleanup, personal ops
        └── <topic-slug>/
└── antigravity/                              # Portable Antigravity runtime (symlinked from ~/.gemini/antigravity)
    ├── README.md                             # Full inventory of Skills, Plugins, MCP Servers, Hooks & Tools
    ├── skills/                               # 623 installed skills
    ├── mcp/ & mcp_config.json                # 8 configured MCP servers + DAK/Chrome DevTools schemas
    ├── hooks/ & gsd-core/                    # GSD lifecycle hooks & core orchestration
    ├── settings.json                         # Hooks & permission rules
    ├── bin/                                  # Local binaries (agentapi, webm_encoder, node/npm/npx symlinks)
    └── scratch/                              # Kept tool repos (obscura, claude-mem, omniroute)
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

### Command 6 — Index & Map Synchronization
- Whenever a folder is added, moved, merged, or renamed:
  1. Update [`BD-QUERIES/INDEX.md`](BD-QUERIES/INDEX.md) or [`CONVERSATIONS/INDEX.md`](CONVERSATIONS/INDEX.md) (total count, Mermaid map, and table row).
  2. Append a new `Version X.Y` entry to this root `README.md`.

### Command 7 — Research, Reverse Engineering & Token Optimization
- Use **REA** or full-page website screenshots to reverse-engineer live client sites accurately.
- Apply **Research** and **Token Optimization** practices for evidence-backed, concise work.
- Use **Graphify** (`/gsd-graphify`) or Mermaid diagrams to map system/domain relationships.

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
- **Skills (`antigravity/skills/`):** 623 installed skills (GSD workflows, UI/Design/Animation, Engineering/Testing, Caveman/Ponytail, BMAD, Understand, Media/Voice).
- **Plugins & Hooks:** `coderabbit`, `dak` (Data Agent Kit), `swarm`, plus `gsd-core/` and `settings.json` SessionStart/BeforeTool/AfterTool hooks.
- **MCP Servers (`antigravity/mcp_config.json` & `mcp/`):** `21st`, `omniroute`, `rea`, `claude-mem`, `headroom`, `jiro`, `gsd`, `obscura`, plus `chrome_devtools`, `notebooks`, and `dak_*` schemas.
- **Tools (`antigravity/bin/` & `scratch/`):** `agentapi`, `webm_encoder`, Node v22 symlinks, and kept tool repos (`obscura/`, `claude-mem/`, `omniroute/`).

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

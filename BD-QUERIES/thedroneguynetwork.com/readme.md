# thedroneguynetwork.com — The Drone Guy Network | Geoff Aquino Photography

## Query Metadata
- **Query Name:** The Drone Guy Network & Geoff Aquino Photography (`thedroneguynetwork.com`)
- **Folder:** `BD-QUERIES/thedroneguynetwork.com/`
- **Antigravity Conversation ID:** `09f531e4-539c-4ce1-bbb5-83cceb7d78b7`
- **Client / Contact:** Geoff Aquino (`geoffaquino@thedroneguynetwork.com`, `+61 433 546 626`) — CEO & Chief Remote Pilot
- **Sales Rep:** Aatish Roy (`sales@mobrilz.com`) / Divya (`divya.yadav@iphoneappdevelopers.info`) — Mobrilz Private Limited
- **Target Market:** Noosa, Sunshine Coast, Brisbane, Gold Coast & Queensland, Australia (plus worldwide fine art print buyers)
- **Status:** New BD Query `#58` — Expanded Requirements Audited & Client Reply Ready (`2026-12-01`)
- **Last Updated:** 2026-12-01

## Live Reverse-Engineering Summary (`2026-12-01`)
- **Primary Site (`https://www.thedroneguynetwork.com/`):** Built on **Wix** (`static.wixstatic.com`). Currently shows a dark/electric-blue lightning header banner with white drone logo (`THE DRONE GUY NETWORK`), followed by a broken/misaligned layout (large black voids, misplaced vertical aerial resort photo).
  - **Broken Nav & Footer Items:** `Portfolio`, `Instagram`, `Video Gallery` loop back to `/`; default Wix pages `/file-share`, `/notifications`, `/members` remain exposed; `Privacy Policy` -> `/blank`; `Accessibility Statement` -> `/blank-1`; footer shows `© 2035 by The Drone Guy Network.`
  - **Existing Wix Sitemap URLs (`pages-sitemap.xml`):** `/`, `/file-share`, `/blank`, `/blank-1`, plus portfolio URLs `/portfolio-collections/my-portfolio/travel-guides` and `/portfolio-collections/my-portfolio/turquoise-coastline-aerials` (must have `301` redirects on WordPress cutover).
- **DNS, Domain & Email (`dig` + `whois` verified `2026-12-01`):**
  - **Registrar:** `Wix.com Ltd.` (created `2024-08-02`, expires `2027-08-02`; `clientTransferProhibited` lock active).
  - **Nameservers:** `ns10.wixdns.net.`, `ns11.wixdns.net.`
  - **Email Provider:** **Google Workspace** (`MX`: `aspmx.l.google.com.`, `alt1..alt4.aspmx.l.google.com.`), active `SPF` (`v=spf1 include:_spf.google.com ~all`), active Google `DKIM` (`google._domainkey`), `DMARC` (`v=DMARC1; p=none;`).
- **Pixieset Print Store (`https://thedroneguynetwork.pixieset.com/`):** Live store ("Bring Australia Home") with 6 active collections (`Wrecks and Relics 2025 - Finals`, `K'gari`, `Whale Watching`, `Noosa`, `Lady Musgrave Island`, `Tangalooma Wrecks & Moreton Island`). **Verified limitation:** No public API or official iframe embed snippet; best integrated via curated native WordPress collection previews linking out to Pixieset.
- **Rexby Travel Guide (`https://www.rexby.com/geoffaquino/australia/things-to-do`):** Live *"Queensland Coast: Local's Ultimate Guide"* (**78 Spots**, 7 itineraries). **Verified limitation:** No public API or iframe embed widget; best integrated via native WordPress "Explore Australia" hub + CPT destination/operator cards linking directly to Rexby.
- **Media Feature (`https://www.tangalooma.com/blog-articles/resort-news-blog/2025/geoff-aquino-capturing-queensland-s-beauty-from-ab`):** Live Tangalooma Island Resort 2025 feature article; Tourism Australia Instagram Reel (`https://www.instagram.com/reel/DK6tVxUS2YO/`).
- **Social Channels Found:** Instagram `@geoffaquino` (primary), `@thedroneguynetwork` (secondary), Facebook `https://www.facebook.com/geoffrey.aquino`, YouTube `https://www.youtube.com/@thedroneguynetwork`, Threads `@thedroneguynetwork`, LinkedIn `https://www.linkedin.com/in/geoff-aquino-b3407a189/`.

## Artifacts
- [thedroneguynetwork_wix_home.png](thedroneguynetwork_wix_home.png) — Live screenshot of current broken Wix site (`2026-12-01`), showing the white drone logo + electric blue lightning header banner.
- [thedroneguynetwork_pixieset.png](thedroneguynetwork_pixieset.png) — Live screenshot of `thedroneguynetwork.pixieset.com` (`2026-12-01`).
- [thedroneguynetwork_platform_brd_sow.md](thedroneguynetwork_platform_brd_sow.md) — Complete Feasibility & Budget Reality Check, Graphify Map, BRD/SOW/FRD, ERD, Wireframes, 6 User-Type Flows (first-person + icon-free arrow flowcharts), `Final Dependencies` Table, Tech Stack & Team Timeline Analysis, Clarifications/Gaps, and Ready-to-Send Client Email Reply.

## Cross-Repository Relevance (Graphify Links)
- [BD-QUERIES/paulhamilton.com/readme.md](../paulhamilton.com/readme.md) (`W12`) — Wix/Roomvu-to-WordPress migration, DNS/email zero-downtime protection, and scope-vs-price guardrails.
- [BD-QUERIES/Kiran-Raja-Website-Automation/readme.md](../Kiran-Raja-Website-Automation/readme.md) (`W9`) — WordPress + Cal.com/booking & form automation for personal-brand service businesses.
- [BD-QUERIES/leslierouder.com/readme.md](../leslierouder.com/readme.md) (`W4`) — Fixed-price WordPress personal brand website scoping.
- [BD-QUERIES/Aotearoa-Ethnic-Communities-Trust/readme.md](../Aotearoa-Ethnic-Communities-Trust/readme.md) (`W8`) — ANZ-region WordPress modernization & accessibility compliance.
- [CONVERSATIONS/Client-Projects-Delivery/polavida/readme.md](../../CONVERSATIONS/Client-Projects-Delivery/polavida/readme.md) — Tourism/experience showcase & event discovery web patterns.
- [CONVERSATIONS/Design-And-UI/Mobrilz-Website-Redesign-And-Animation/readme.md](../../CONVERSATIONS/Design-And-UI/Mobrilz-Website-Redesign-And-Animation/readme.md) — Dark cinematic background styling and lightweight CSS/SVG animation patterns.

---

## Version History

### Version 1.0 (2026-12-01) — Initial Inquiry Audit, Relevance Mapping & Complete BA/SOW Specification
- **I (Input):** Forwarded Mobrilz email thread (Nov 18 – Dec 1, 2026) between Divya, Aatish Roy (`sales@mobrilz.com`), and Geoff Aquino (`geoffaquino@thedroneguynetwork.com`), including Geoff's 19-point expanded specification vs. Mobrilz's AUD $600 fixed-price offer, plus live `obscura` browser/DNS/WHOIS reverse-engineering of `thedroneguynetwork.com`, `thedroneguynetwork.pixieset.com`, `rexby.com/geoffaquino/australia/things-to-do`, and `tangalooma.com`.
- **M (Mission):** Map repository relevance (new BD Query `#58`), expose the AUD $600 vs. 19-point scope contradiction transparently, define the optimal WordPress + zero-subscription integration architecture (Cal.com, Tally.so, Pixieset, Rexby, Google Workspace preservation), deliver complete BA/SOW/BRD/FRD/ERD/Wireframe/6-User-Flow/Dependency/Tech/Timeline/Clarification/Email-Reply documentation, and synchronize `BD-QUERIES/INDEX.md` and root `readme.md`.
- **E (Execute):**
  - Task 1: Created `BD-QUERIES/thedroneguynetwork.com/`, saved live Wix & Pixieset screenshots, and authored `readme.md` (`Version 1.0`).
  - Task 2: Author `thedroneguynetwork_platform_brd_sow.md`.
  - Task 3: Register query `#58` (`W13`) in `BD-QUERIES/INDEX.md` with Graphify topology cross-links.
  - Task 4: Update root `readme.md` (Section 1 Master Map + `Version 2.10`) and run final verification.
- **T (Testing):** Verify all files and screenshots exist, confirm zero icons in arrow flowcharts, verify balanced Mermaid blocks, confirm `Final Dependencies` table formatting, verify all relative links resolve, and confirm prior versions in root `readme.md` remain untouched.

### Version 1.1 (2026-12-01) — Clickable Path Sync, Graphify Status & OmniRoute Memory Persistence
- **I (Input):** User directive to synchronize all relative paths, `readme.md` files, persistent memory, and Graphify topology maps for `BD-QUERIES/thedroneguynetwork.com/`.
- **M (Mission):** Convert all cross-repository and screenshot references in `thedroneguynetwork_platform_brd_sow.md` into verified clickable relative markdown links, persist the lead & commercial status in OmniRoute memory (`thedroneguynetwork-2026-12-01-analysis-and-reply-ready`), update `BD-QUERIES/INDEX.md` (`W13`), and sync root `readme.md`.
- **E (Execute):**
  - Updated [`thedroneguynetwork_platform_brd_sow.md`](thedroneguynetwork_platform_brd_sow.md) Sections 1.1 & 2 with clickable cross-repo and screenshot links.
  - Stored persistent factual memory `thedroneguynetwork-2026-12-01-analysis-and-reply-ready` (`id: e557127d-5c00-44cb-a0fb-c08377757301`) via OmniRoute MCP.
  - Appended `Version 1.1` to [`readme.md`](readme.md) and updated `W13` status in [`BD-QUERIES/INDEX.md`](../INDEX.md).
- **T (Testing):** Verified all 8 relative links in `thedroneguynetwork_platform_brd_sow.md` and 9 relative links in `readme.md` resolve on disk, confirmed OmniRoute memory search retrieval, and verified `Version 1.0` remained intact.

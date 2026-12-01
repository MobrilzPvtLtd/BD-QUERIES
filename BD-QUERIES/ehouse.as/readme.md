# ehouse.as → MerchHouse (`merchhouse.eu`) — B2B Corporate Merchandise & Promotional Gifts Platform Replacement

## Query Metadata
- **Query Name:** `ehouse.as` Platform Replacement (`MerchHouse` / `merchhouse.eu`)
- **Folder:** `BD-QUERIES/ehouse.as/`
- **Antigravity Conversation ID:** `31f6c045-248c-4c91-b84d-3cd6748e8518`
- **Client Inquiry:** *"We would love to build a new platform to replace www.ehouse.as. Please point us towards the existing shop or homepage called www.ehouse.as for us to discuss what do, when, and how much to invest"*
- **Target Market:** European Union & Nordic B2B Corporate Merchandise (`merchhouse.eu` in EUR/English; `merchhouse.dk` in DKK/Danish)
- **Status:** New BD Query `#59` — Live Reverse-Engineered & Full BA/BRD/SOW Analysis Ready (`2026-12-01`)
- **Last Updated:** 2026-12-01

## Live Reverse-Engineering Summary (`2026-12-01`)
- **Redirect & Firewall Discovery:**
  - `https://www.ehouse.as` and `https://merchhouse.eu/` both resolve to `185.31.79.5` (`PH-CUST`, Denmark; DNS on `ns1.powerhosting.dk`–`ns5.powerhosting.dk`; Microsoft 365 Outlook MX protection).
  - Direct automated HTTP requests hit an **Anubis proof-of-work anti-bot gate** (`techaro.lol-anubis`), blocking search indexing (`site:ehouse.as` returns zero pages).
  - Connected Chrome inspection confirmed **`www.ehouse.as` redirects to `https://merchhouse.eu/`**.
- **Corporate Entity & Brand Heritage (Public Danish CVR & Site Records):**
  - **Legal Entity:** `MerchHouse v/Jens Minor Hansen` (`CVR / VAT: DK26724589`), Charlottenlund Stationsplads 2, DK-2920 Charlottenlund, Denmark (`+45 4453 1222`, `home@merchhouse.eu`).
  - **Rebrand Context:** Historically operated as **eHouse / Penhouse Nordic** (`eHouse ApS`, `Penhouse of Scandinavia A/S`, `penhouse.com`), rebranding to **MerchHouse** in October 2025 (`merchhouse.eu` / `merchhouse.dk`).
- **Observed Storefront & Architecture (`https://merchhouse.eu/`):**
  - **Platform:** **Magento** (`/media/catalog/product/` catalog paths, `"Search entire store here..."`, top currency/language switchers, category dropdown + search bar).
  - **Visual Identity:** Black utility bar (`+45 4453 1222`, currency `EUR`, language `English`), grey announcement strip (`DELIVERY INSIDE EU INCLUDED IN ALL ORDERS`), white header with `MERCHHOUSE — CORPORATE GIFTS & MERCHANDISE` logo, `Log In | Sign Up`, `Cart € 0,00`, cobalt-blue main nav (`MERCHANDISE`, `CORPORATE GIFTS`, `WRITING UTENSILS`, `APPAREL`, `CHRISTMAS ITEMS`, `CONTACT`), and 3-column hero banner (`Free EU door-to-door delivery • No payment until proof approval`, `We leave you in peace • 100% spam-free experience`, `READ MORE HERE`).
  - **Promotional Tech & Supplier Ecosystem:**
    - **TronLogo (by PromoTron)** floating left-edge widget for live 3D/print logo preview on merchandise.
    - Supplier brands include **Vinga**, **Swiss Peak**, **Urban Vitamin**, **Nordic drift**, and **Anker** (XD Connects / Xindao & Promidata promo distributor feed ecosystem).
    - **Zero-Friction Proof-First B2B Workflow:** No minimum order value, free EU door-to-door delivery, no credit card/2FA friction at checkout, obligation-free design proofing, binding invoice issued only after customer approves final proof, production begins upon invoice settlement.

## Artifacts
- [merchhouse_ehouse_home_screenshot.png](merchhouse_ehouse_home_screenshot.png) — Live homepage screenshot of `https://merchhouse.eu/` (target of `www.ehouse.as` redirect), captured `2026-12-01` via connected Chrome session.
- [ehouse_merchhouse_platform_brd_sow.md](ehouse_merchhouse_platform_brd_sow.md) — Complete Feasibility & Contradictions, Graphify System Map, BRD/SOW/FRD, ERD, Wireframes, 5 User-Type Flows (first-person + icon-free arrow flowcharts), Assumptions & Success Criteria, `Final Dependencies` Table, Platform & Tech Stack Comparison, Parallel Mid-Level Team Timeline, Clarifications/Gaps, and Ready-to-Send Client Email Reply.

## Cross-Repository Relevance (Graphify Links)
- [BD-QUERIES/Shopware-Relaunch-And-Data-Cleanup/readme.md](../Shopware-Relaunch-And-Data-Cleanup/readme.md) (`E9`) — Legacy European e-commerce platform replacement, catalog cleanup, and ERP/supplier data migration.
- [BD-QUERIES/ao.com-Clone/readme.md](../ao.com-Clone/readme.md) (`E8`) — Large-catalog European e-commerce platform architecture & fulfillment modeling.
- [BD-QUERIES/Prestashop-Mobile-App-Analysis/readme.md](../Prestashop-Mobile-App-Analysis/readme.md) (`E3`) — Legacy PHP e-commerce platform modernization & mobile-app-vs-web ROI trade-offs.
- [BD-QUERIES/AI-E-Commerce-Assistant-Proposal-Planning/readme.md](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`E1`) — Multi-currency/multi-language e-commerce SaaS & catalog search patterns.
- [BD-QUERIES/DASKO-JDM-Direct/readme.md](../DASKO-JDM-Direct/readme.md) (`E4`) — B2B/B2C multi-currency inquiry-to-invoice commerce workflow.
- [BD-QUERIES/thedroneguynetwork.com/readme.md](../thedroneguynetwork.com/readme.md) (`W13`) — Live site reverse-engineering, DNS/Microsoft 365 email preservation, and scope-before-quote discovery reply.

---

## Version History

### Version 1.0 (2026-12-01) — Relevance Check, Live Reverse-Engineering & Full BA/BRD/SOW Specification
- **I (Input):** Client inquiry requesting to replace `www.ehouse.as` and asking to be pointed toward the existing shop/homepage to discuss scope, timeline, and investment; repository cross-check (`BD-QUERIES/`, `CONVERSATIONS/`, `readme.md`); DNS/WHOIS/CVR verification (`185.31.79.5`, `powerhosting.dk`, `DK26724589`); live connected Chrome capture of `https://merchhouse.eu/` (`www.ehouse.as` redirect target) plus PromoTron/TronLogo & XD Connects/Promidata ecosystem verification.
- **M (Mission):** Register new BD Query `#59` (`BD-QUERIES/ehouse.as/`), deliver complete SOW/BRD/FRD/ERD/Wireframes/5-User-Flows/Arrow-Flowcharts/Dependencies/Tech-Stack/Timeline/Clarifications/Client-Reply documentation, and synchronize `BD-QUERIES/INDEX.md`, root `readme.md`, and OmniRoute persistent memory.
- **E (Execute):**
  - Task 1: Create `BD-QUERIES/ehouse.as/readme.md` (`Version 1.0`) with live audit metadata, screenshot link, cross-repo Graphify links, and I-M-E-T plan.
  - Task 2: Author `BD-QUERIES/ehouse.as/ehouse_merchhouse_platform_brd_sow.md` covering all BA, technical, dependency, timeline, contradiction, and client reply deliverables.
  - Task 3: Register query `#59` (`E10`) in `BD-QUERIES/INDEX.md` with Graphify domain map cross-links.
  - Task 4: Update root `readme.md` (Section 1 Master Map + `Version 2.11`) and persist summary in OmniRoute memory.
  - Task 5: Run final verification across all touched files, relative links, Mermaid diagrams, and formatting rules.
- **T (Testing):** Verify all files and screenshot exist, confirm zero icons in arrow flowcharts, verify balanced Mermaid blocks, confirm `Final Dependencies` table columns, verify all relative links resolve, and confirm all earlier `readme.md` versions remain intact.

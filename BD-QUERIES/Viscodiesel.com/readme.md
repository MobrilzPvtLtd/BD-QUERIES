# Viscodiesel.com Modern Redesign — Master Plan & Technical BRD

**Document Version:** 2.1.0  
**Last Updated:** November 16, 2026  
**Status:** Approved Commercial Terms: 70 Working Days & €8,400 EUR Total Fixed Cost  
**Target Entity:** Visco B.V. / Viscodiesel.com  
**Author:** Lead Business Analyst & Technical Solutions Architect  

---

## Change Log
- **v1.0.0 (2026-11-13):** Initial BRD, user flows, architecture assessment, and proposal draft created.
- **v2.0.0 (2026-11-16):** Incorporated client-confirmed parameters:
  - Logic4 API active and confirmed.
  - Catalog scope quantified at **195,578 active SKUs** (Price range €0.08 to €25,000.00 excl. VAT).
  - Data architecture defined: Dual-source formatting (native Logic4 entities + 20+ variable structured attribute strings per item).
  - Added String Parser ETL blueprint for 20+ variables.
- **v2.1.0 (2026-11-16):** Commercial adjustments:
  - Timeline calibrated to **70 working days (14 calendar weeks)**.
  - Total fixed turnkey investment adjusted to **€8,400 EUR**.
  - Four milestone payments structured at **25% each (€2,100 EUR per milestone)**.

---

## 1. Executive Summary & Client Intent Analysis

### 1.1 Confirmed Technical Parameters
Following direct communication with the client, the project scope is anchored on three critical facts:
1. **Logic4 API Access:** Confirmed active and ready for integration.
2. **Exact Catalog Scale:** **195,578 active SKUs**, spanning micro-components (seals, copper washers, shims at €0.08 excl. VAT) up to industrial test equipment, commercial pump assemblies, and high-pressure rail units (€25,000.00 excl. VAT).
3. **Data Formatting & Complexity:** Hybrid schema. Basic inventory and pricing reside in Logic4 fields, while deep technical fitments, cross-references, vehicle applications, and component specifications are packed into **a structured string containing over 20 variables per item**.
4. **Platform Preservation:** Logic4 ERP remains the core system of record; no platform migration away from Logic4 will take place.
5. **Dynamic Features:** 2-month promotional temporary price override via API and dynamic bulk volume countdown timers.

---

## 2. Ingestion & Architecture Blueprint: The 195,578 SKU Engine

### 2.1 The "20+ Variables" String Parser ETL Pipeline
With 195,578 SKUs and 20+ variables per item, running live string-splitting or SQL wildcard lookups directly on the ERP during a customer search would paralyze the database. 

We implement an asynchronous **Extract-Transform-Load (ETL) Data Pipeline**:

```
[Logic4 REST API v3.0] 
          │
          ▼ (Incremental Webhook / Daily Nightly Sync)
[Middleware Ingestion Worker (Laravel 11 / Node.js)]
          │
          ├─► Parse 20+ Variable String into Normalized Schema:
          │    [1] OEM Primary Ref      [11] Engine Code(s)
          │    [2] Brand / Manufacturer  [12] Displacement / kW / HP
          │    [3] Superseded OE Nos     [13] Year Range (From/To)
          │    [4] Aftermarket Cross-Ref [14] Sub-components / Overhaul Kit
          │    [5] Component Type        [15] Core Surcharge / Statiegeld
          │    [6] System (Common Rail)  [16] Unit of Measure
          │    [7] Condition (New/Reman) [17] Net Weight / Pack Dimensions
          │    [8] Vehicle Make(s)       [18] Hazard / Material Class
          │    [9] Vehicle Model(s)      [19] Technical Drawing Reference
          │   [10] Generation / Platform [20] Warranty Tier / Notes
          │
          ▼
[High-Speed Search Cluster (Meilisearch / Typesense)]
          │
          ▼ (<30ms Alphanumeric Lookup & Faceted Filtering)
[Modern Headless Storefront (Next.js 15 / React 19)]
```

### 2.2 Dynamic Bulk Pricing & 2-Month Countdown Engine
1. **Promotional Price Schedules:** The middleware stores promotional price windows (Start Timestamp, End Timestamp, Eligible SKUs, Tier Volume Breaks).
2. **Real-time Synchronized Clock:** The frontend reads the exact server timestamp to prevent client-side clock tampering, rendering active SVG countdown rings/clocks on qualifying parts (e.g., *"Bulk Rate: €142.50 for 6+ units — 28d 14h:32m remaining"*).
3. **Checkout Validation:** When the customer adds bulk items to cart, the pricing middleware checks the validity window and injects the discounted line-item into the Logic4 order submission payload.

---

## 3. User Flows & Detailed Case Scenarios (Per Persona)

### User Type 1: The B2B Trade Customer (Diesel Rebuild Workshop / Fleet Mechanic)
*Profile: Logged-in verified wholesale buyer requiring net pricing, fast OEM lookup, invoice terms, and repeat ordering.*

#### 1️⃣ First-Person Flow & Case Scenario:
> *"I run a diesel injection rebuild workshop in Rotterdam. I have a Mercedes Actros truck sitting in my service bay with a faulty Bosch common-rail injector. 
> 
> I open Viscodiesel on my workshop laptop. I immediately log in with my verified B2B trade account. As soon as I log in, all prices switch from retail/MSRP to my approved Tier-2 wholesale discounted net pricing (excluding VAT).
> 
> I go straight to the global search bar and type the Bosch OEM reference stamped on the injector body: `0 445 120 212`. Instant suggestions appear in under 30ms, showing:
> 1. The complete brand new Bosch injector.
> 2. The genuine overhaul repair kit (nozzle, valve, seal ring).
> 3. An aftermarket certified replacement option (Stardiesel / Nova Ditex) with cross-reference tags.
> 
> I click on the injector. On the product page, I see real-time stock availability directly from the Visco warehouse ('18 in stock, dispatch today'). Below the main price, I notice an active promotional badge: **'Bulk Rebuilder Special: Order 6+ units at €178/unit (Save 15%) — Offer expires in 28d 14h:32m'** with an active countdown timer.
> 
> I need 6 injectors for this six-cylinder engine. I adjust the quantity to 6; the subtotal automatically updates with the discounted tier price. I click 'Add to Workshop Order'.
> 
> I navigate to Checkout. My company's registered Chamber of Commerce (KVK), VAT number, and workshop delivery address are pre-filled. Because I have an approved 30-day credit limit, I select 'Payment on Invoice (30 Days)'. I enter my internal purchase order number `PO-2026-0889` and click 'Confirm Order'.
> 
> An instant order confirmation displays with a downloadable PDF order slip, and the order is directly registered into Visco's Logic4 ERP system for warehouse picking."*

#### 2️⃣ Arrow-Based User Journey:
`Visit Storefront` ➔ `B2B Login & Tax Verification` ➔ `Wholesale Tier Pricing Unlocked` ➔ `Type Exact OEM Number in Universal Search` ➔ `Instant Auto-Suggest (<30ms across 195k SKUs)` ➔ `View Product Page with Live Stock & Bulk Timer Banner` ➔ `Select Bulk Quantity (6+) with Tier Discount` ➔ `Review Cart & Enter Workshop PO Number` ➔ `Select B2B Invoice Credit Terms` ➔ `Place Order` ➔ `Order Synced Instantly to Logic4 ERP for Warehouse Picking`

#### 3️⃣ Assumptions & Success Criteria:
- **Assumptions:** B2B accounts are pre-authenticated and mapped to customer-specific price lists and payment terms configured within Logic4 ERP.
- **Success Criteria:** Search-to-cart latency under 3 seconds; zero pricing discrepancies between frontend checkout and Logic4 invoicing; instant bulk tier countdown timer accuracy.

---

### User Type 2: The Guest / Retail Buyer / Vehicle Owner (B2C / Speculative Lookup)
*Profile: Unauthenticated visitor searching for replacement parts by vehicle registration or car manufacturer part number.*

#### 1️⃣ First-Person Flow & Case Scenario:
> *"I am an independent vehicle owner looking for a replacement fuel pump for my 2018 Volkswagen Passat 2.0 TDI. 
> 
> I land on Viscodiesel.com from a Google search. The interface is clean, modern, and in English (with an easy toggle to Dutch, German, and French). 
> 
> I don't know the manufacturer part number, so I use the **Vehicle Filter Tool** (Make ➔ Model ➔ Year ➔ Engine Code: CRLB). The system filters the 195,578 SKU database and displays the exact high-pressure fuel pump assembly matching my engine.
> 
> I see the consumer retail price inclusive of 21% BTW (VAT). The page clearly indicates that professional workshops can register for trade discounts. 
> 
> I click 'Add to Cart', proceed to Guest Checkout, enter my delivery address, and pay via iDEAL / Credit Card. The checkout displays clear EU shipping rates and estimated delivery times."*

#### 2️⃣ Arrow-Based User Journey:
`Land on Homepage` ➔ `Select Language/Region` ➔ `Filter by Vehicle Make/Model/Engine Code OR Article Name` ➔ `Browse Compatible Components` ➔ `View Retail Price (incl. VAT)` ➔ `Add to Cart` ➔ `Guest Checkout` ➔ `Direct Online Payment (iDEAL / Card)` ➔ `Order Notification & Tracking Link Generated`

#### 3️⃣ Assumptions & Success Criteria:
- **Assumptions:** Vehicle fitment hierarchy or engine-to-part cross-reference is extracted from the 20+ variable string.
- **Success Criteria:** Seamless multi-language support, automated Dutch/EU VAT calculation for retail, high-conversion guest checkout with zero friction.

---

### User Type 3: Internal Sales Representative / Account Manager
*Profile: Visco internal staff assisting telephone/email clients with rapid order entry, custom quotes, and manual price overrides.*

#### 1️⃣ First-Person Flow & Case Scenario:
> *"I am an internal sales rep at Visco B.V. A garage owner calls me requesting 12 reconditioned common-rail pumps and custom seals, asking for a special 60-day promotional rate.
> 
> I log into the Sales Rep Web Panel. I search for the client's business name (`Autobedrijf Jansen`). I select 'Impersonate / Order on Behalf Of'. 
> 
> Using the **Quick Order Grid**, I paste a list of 10 OEM numbers and quantities simultaneously. The system resolves all part numbers within seconds, flags 1 out-of-stock item with an in-stock equivalent aftermarket alternative, and applies the custom negotiated bulk rate.
> 
> I set a 'Temporary Price Override Valid Until: 60 Days' with an automated reminder. I generate a digital quote link and email it directly to the client with a 1-click 'Approve & Order' button.
> 
> As soon as the customer clicks approve, the quote converts into a confirmed sales order inside Logic4."*

#### 2️⃣ Arrow-Based User Journey:
`Log into Rep Panel` ➔ `Search & Select Customer Account` ➔ `Enter Quick Order SKU Grid / Bulk OEM Upload` ➔ `Instant Cross-Reference & Inventory Validation` ➔ `Apply Temporary Promo Price / Custom Duration Timer` ➔ `Generate Digital Interactive Quote` ➔ `Client Receives Quote Link & Clicks 1-Click Approve` ➔ `Converted to Logic4 Confirmed Sales Order`

#### 3️⃣ Assumptions & Success Criteria:
- **Assumptions:** Sales reps have role-based authorization to negotiate prices within predefined margin boundaries.
- **Success Criteria:** Quote-to-order time reduced by 60%; seamless sync to Logic4 back-office without re-typing.

---

### User Type 4: E-Commerce Store & Catalog Manager
*Profile: Manages digital merchandising, imports external parts libraries, configures promotional timers, and supervises search indexing.*

#### 1️⃣ First-Person Flow & Case Scenario:
> *"I am the Catalog Manager for Viscodiesel. We just received an updated technical catalog feed from an Italian aftermarket supplier containing 8,500 new seal kits and cross-references.
> 
> I log into the E-Commerce Admin Dashboard. I navigate to **Catalog Library Importer**. I upload the supplier's feed. The ETL parser breaks down the 20+ variable strings, validating part numbers against existing indices to avoid duplicates.
> 
> Next, I need to configure a 2-month promotional campaign for common-rail nozzles. I go to **Promotion & Timer Engine**, select category 'Common Rail Nozzles', set a 12% bulk discount for orders ≥ 5 units, and set an expiration date 60 days out (`2026-12-31 23:59:59`). 
> 
> I hit 'Publish Campaign'. The system automatically pushes the pricing rules to the Logic4 API and updates the storefront cache, displaying active countdown timers across all eligible product badges and checkout screens."*

#### 2️⃣ Arrow-Based User Journey:
`Login to Admin Dashboard` ➔ `Select Catalog Importer` ➔ `Upload Supplier Parts Library (CSV/XML/API)` ➔ `Automated 20+ Variable String Parsing & Mapping` ➔ `Execute Ingestion & Sync with Logic4 Master DB` ➔ `Open Promotions & Timers Manager` ➔ `Define SKU/Category + Volume Tiers + Expiry Date (e.g. 60 Days)` ➔ `Publish to Storefront` ➔ `Countdown Timers & Tier Badges Live Instantly`

#### 3️⃣ Assumptions & Success Criteria:
- **Assumptions:** Logic4 provides API endpoints to accept pricing updates or our middleware manages the promotional overlay seamlessly.
- **Success Criteria:** Bulk catalog import of 10,000+ SKUs finishes without timeout or corrupted relationships; promotion timer updates storefront synchronously.

---

### User Type 5: Super Admin / ERP System Integrator
*Profile: IT lead responsible for API health, data integrity between Logic4, Magento (backup), search indexers, and webhook queues.*

#### 1️⃣ First-Person Flow & Case Scenario:
> *"I am the technical administrator overseeing system integration. 
> 
> I log into the System Operations Console. I view real-time health metrics of the **Logic4 REST API connector**, the **Meilisearch indexing engine (195,578 indexed records)**, and the **Magento fallback mirror**.
> 
> I see an alert that 45 product stock updates were queued during a peak warehouse scanning window. The queue worker processed them with zero drops, updating the Redis cache in 420ms.
> 
> I inspect the **Audit Log** to review API rate-limit headroom on the Logic4 gateway, verifying OAuth2 token refreshes and webhook delivery receipts. Everything is green."*

#### 2️⃣ Arrow-Based User Journey:
`Login to Operations Console` ➔ `Review Logic4 API Health & Latency Metrics` ➔ `Monitor Webhook Ingestion & Queue Workers` ➔ `Verify 195k SKU Search Index State` ➔ `Audit Error Logs & API Token Rotation` ➔ `Ensure High Availability & Backup Redundancy`

---

## 4. Final Dependencies Breakdown

| # | Dependency Description | Provided By | Purpose & Impact |
|---|------------------------|-------------|------------------|
| 1 | **Logic4 REST API v3.0 Documentation & Credentials** | **Client / Logic4 Partner** | OAuth2 client credentials, endpoints for articles, stock, debtors, custom price lists, and orders. |
| 2 | **Specification / Delimiter Schema for the 20+ Variable String** | **Client** | Exact definition of variable order, delimiters (e.g., pipe `\|` or semicolon `;`), and field codes. |
| 3 | **Logic4 Staging / Sandbox Environment** | **Client / Logic4 Partner** | Safe environment to test read/write operations and simulate orders without touching live warehouse data. |
| 4 | **Magento Backup System Access & Scope** | **Client** | Technical clarification: confirm Magento is purely a warm backup or clarify any active dependencies. |
| 5 | **Payment Gateway Merchant Credentials (e.g., Mollie / Adyen)** | **Client** | European payment methods (iDEAL, Bancontact, SEPA Credit, Credit Card). |
| 6 | **Brand Assets, Logos & Styling Guidelines** | **Client** | High-resolution brand assets and color guides. |
| 7 | **Domain, DNS & Cloudflare Access** | **Client / IT Team** | Configuration of CDN, SSL certificates, bot protection, and staging subdomains. |
| 8 | **Headless Frontend & API Middleware Architecture** | **Development Team** | Building the modern responsive UI, Next.js frontend, search indexer, and dynamic pricing timer service. |
| 9 | **Automated 195k SKU Search Indexing Service** | **Development Team** | Implementation of sub-50ms search engine (Meilisearch/Elasticsearch) syncing with Logic4 database. |
| 10 | **Dynamic Bulk Pricing & Countdown Timer Engine** | **Development Team** | Logic and UI widgets to render temporary promotional pricing with real-time countdown clocks. |

---

## 5. Architectural & Technology Evaluation

| Platform / Layer | Recommended Technology | Why This Is the Best Choice |
|---|---|---|
| **Public Storefront & B2B Portal (Website)** | **Next.js 15 (React 19 / TypeScript) + Tailwind CSS** | Server-Side Rendering (SSR) & Incremental Static Regeneration (ISR) ensures high Google ranking across 195,578 OEM part numbers; sub-second page loads; flexible modern B2B UX. |
| **Search & Cross-Reference Engine** | **Meilisearch / Typesense** | In-memory indexing of all 195,578 SKUs + cross-reference strings. Delivers sub-30ms typotolerant search on alphanumeric part numbers. |
| **API Middleware & String Parser ETL** | **Laravel 11 (PHP 8.3) / Node.js** | Orchestrates Logic4 REST API calls, unpacks the 20+ variable strings, handles Redis caching, queues webhook events, and manages promotional countdown timers safely. |
| **Internal Sales & Admin Panel** | **Laravel Livewire + FilamentPHP** | Fast, elegant dashboard for managing promotional timers, quick bulk OEM order grids, and sales rep quoting. |

---

## 6. Implementation Timeline & Commercial Terms

### 6.1 Team Composition (Working in Parallel)
- **1 Full-Stack Backend Developer (Senior/Mid):** Logic4 API connector, 20+ variable ETL string parser, search indexing, Redis cache, timer engine.
- **1 Frontend Developer (Senior/Mid):** Next.js 15 storefront, OEM search drawer, responsive layout, bulk countdown timer widgets, B2B portal.
- **0.5 QA Automation & Manual Tester (Part-Time):** Stress testing on 195,578 SKUs, API contract testing, checkout regression.
- **0.5 Project Manager / Technical BA (Part-Time):** Sprint management, client coordination, Logic4 partner liaison, UAT sign-off.

---

### 6.2 70 Working Days Sprint Schedule (14 Calendar Weeks)

```
[Sprint 1: Days 1–14]   Architecture, Logic4 API Discovery & 20-Variable String Parser ETL Setup
[Sprint 2: Days 15–28]  Full Ingestion of 195,578 SKUs & Sub-30ms Meilisearch Cross-Reference Engine
[Sprint 3: Days 29–42]  B2B Customer Portal, Wholesale Net Price Lists & 2-Month Promotional Timer Engine
[Sprint 4: Days 43–56]  Modern Responsive Storefront Redesign, Vehicle Selector & Logic4 Checkout Sync
[Sprint 5: Days 57–65]  High-Volume Stress Testing (195k SKUs), Multi-Language (NL/EN/DE) & B2B UAT
[Sprint 6: Days 66–70]  Cloudflare DNS Cutover, Production Logic4 Sync Verification & Go-Live Hypercare
```

**Total Delivery Timeline:** **70 Working Days (14 Calendar Weeks)**.

---

### 6.3 Commercial Investment & Milestone Schedule

* **Total Fixed Turnkey Cost:** **€8,400 EUR** (excl. VAT)

#### Milestone Breakdown (4 Stages @ 25% / €2,100 EUR each):
1. **Milestone 1 — Kickoff & Architecture (25% / €2,100 EUR):**  
   Logic4 API connectivity, 20-variable string parser prototype, UX wireframes and system design approval.
2. **Milestone 2 — 195k Catalog & Search Engine (25% / €2,100 EUR):**  
   Full ingestion and indexing of 195,578 SKUs into Meilisearch; sub-30ms OEM lookup playground demo.
3. **Milestone 3 — B2B Portal, Pricing & Timers (25% / €2,100 EUR):**  
   Wholesale debtor pricing, 2-month promotional timer engine, responsive storefront pages.
4. **Milestone 4 — Checkout Integration, UAT & Go-Live (25% / €2,100 EUR):**  
   Logic4 two-way order sync, payment gateway integration, end-to-end testing, DNS cutover, and 100% source code & IP handover.

---

# BD-QUERIES Migration Record (Appended)

## Query Metadata
- **Query Name:** Viscodiesel.com
- **Folder:** `queries/Viscodiesel.com/`
- **Antigravity Conversation ID:** `a068a385-fecf-4bbd-b7f5-f3070195207a`
- **Original Title:** Viscodiesel.com
- **Last Modified:** 2026-11-16 14:51:53.153302+00:00
- **Step Count:** 26
- **Workspace URIs:** `[]`
- **Transcript Exported:** Yes (`transcript.jsonl`, `transcript.md`)

## Summary / Preview
"""Client email

## External References
- None

## Migrated Artifacts
- None

## Version History

### Version 1.0 (2026-11-27) — Migrated from Antigravity
- **I (Input):** Antigravity conversation `a068a385-fecf-4bbd-b7f5-f3070195207a` (`Viscodiesel.com`).
- **M (Mission):** Preserve all query artifacts, transcript, metadata, and references in a dedicated repository folder.
- **E (Execute):** Migrated brain artifacts and transcript into `queries/Viscodiesel.com/` and recorded metadata in `readme.md`.
- **T (Testing):** Verified folder creation, artifact copy, transcript export, and `readme.md` integrity.

# ehouse.as -> MerchHouse (`merchhouse.eu`) — Complete BA, SOW, BRD, FRD, ERD, Wireframes & Technical Proposal Analysis

**Document Version:** `v1.0.0` (2026-12-01)  
**Primary Domain Referenced by Client:** `https://www.ehouse.as` (redirects to `https://merchhouse.eu/`)  
**Related Storefront:** `https://merchhouse.dk/` (Danish DKK portal)  
**Legal Entity Observed:** MerchHouse v/Jens Minor Hansen (`CVR / VAT: DK26724589`), Charlottenlund Stationsplads 2, DK-2920 Charlottenlund, Denmark  
**Contact Observed:** `+45 4453 1222` | `home@merchhouse.eu`  

---

## 1. Repository Relevance, Reverse-Engineering & Feasibility Verdict

### 1.1 Relevance in `KRUTKARSHPERSONAL`
- **Classification:** Brand-new BD Query **`#59`** ([`BD-QUERIES/ehouse.as/readme.md`](readme.md)). No prior folder, transcript, or email record existed for `ehouse.as` or `merchhouse.eu` anywhere in `BD-QUERIES/`, `CONVERSATIONS/`, or root [`readme.md`](../../readme.md).
- **Connected Patterns Across Repository:**
  - [`BD-QUERIES/Shopware-Relaunch-And-Data-Cleanup/`](../Shopware-Relaunch-And-Data-Cleanup/readme.md) (`E9`): Replacing a legacy European e-commerce shop with dirty/supplier-fed catalog data and preserving URLs/SEO.
  - [`BD-QUERIES/ao.com-Clone/`](../ao.com-Clone/readme.md) (`E8`): Large multi-category catalog, faceted search, and fulfillment pipeline design.
  - [`BD-QUERIES/Prestashop-Mobile-App-Analysis/`](../Prestashop-Mobile-App-Analysis/readme.md) (`E3`): Evaluating when a legacy PHP storefront needs web modernization first rather than a premature native mobile app.
  - [`BD-QUERIES/DASKO-JDM-Direct/`](../DASKO-JDM-Direct/readme.md) (`E4`): Multi-currency B2B/B2C inquiry-to-invoice commerce workflow.
  - [`BD-QUERIES/AI-E-Commerce-Assistant-Proposal-Planning/`](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) (`E1`): Modern multi-language/multi-currency catalog architecture.
  - [`BD-QUERIES/thedroneguynetwork.com/`](../thedroneguynetwork.com/readme.md) (`W13`): Live site reverse-engineering, protecting existing Microsoft 365 MX/SPF records during cutover, and scoping before pricing.

### 1.2 Live Reverse-Engineering Findings (`2026-12-01`)
1. **Why `www.ehouse.as` Was Hard to Spot Automatedly:**
   - Both `www.ehouse.as` and `merchhouse.eu` resolve to `185.31.79.5` (`PH-CUST`, Denmark; `ns1..ns5.powerhosting.dk`; MX `ehouse-as.mail.protection.outlook.com` / `merchhouse-eu.mail.protection.outlook.com`).
   - Unauthenticated bots/crawlers hitting `www.ehouse.as` or `merchhouse.eu` are intercepted by an **Anubis proof-of-work firewall** (`techaro.lol-anubis`, `<meta name="robots" content="noindex,nofollow">`). As a result, `site:ehouse.as` shows zero indexed pages in Google.
   - **Critical Operational Contradiction:** Leaving Anubis configured across public storefront pages prevents search engine bots from indexing product pages, killing organic B2B SEO traffic. A replacement platform should use standard edge WAF/rate-limiting (Cloudflare/Nginx) that lets verified search crawlers index catalog URLs cleanly.
2. **Corporate Rebrand & Redirect Chain:**
   - Public Danish CVR history (`DK26724589`) shows Jens Minor Hansen previously traded as **eHouse / Penhouse Nordic** (`eHouse ApS`, `Penhouse of Scandinavia A/S`, `penhouse.com`) and rebranded to **MerchHouse** (`merchhouse.eu` / `merchhouse.dk`) in October 2025.
   - Connected Chrome inspection confirmed **`https://www.ehouse.as` redirects directly to `https://merchhouse.eu/`** ([`merchhouse_ehouse_home_screenshot.png`](merchhouse_ehouse_home_screenshot.png)).
3. **Observed Storefront & B2B Workflow (`https://merchhouse.eu/`):**
   - **Current Stack:** **Magento** (`/media/catalog/product/` asset structure, `"Search entire store here..."`, top currency/language selectors, category dropdown + search bar, `Log In | Sign Up`, `Cart € 0,00`).
   - **Catalog & Suppliers:** Corporate merchandise & promotional gifts across categories (`Merchandise`, `Corporate Gifts`, `Writing Utensils`, `Apparel`, `Christmas Items`, plus `Electronics`, `Travel`, `Leisure`, `Drinkware`, `Toys`, `Stationery`, `Promotion`, `Wellness`), featuring supplier brands **Vinga**, **Swiss Peak**, **Urban Vitamin**, **Nordic drift**, and **Anker** (typical **XD Connects / Xindao** and **Promidata** distributor feed catalog).
   - **Logo Visualization:** Floating **TronLogo (PromoTron)** widget visible on the left edge of [`merchhouse_ehouse_home_screenshot.png`](merchhouse_ehouse_home_screenshot.png), allowing corporate buyers to upload a logo and preview imprints/engraving/embroidery across catalog items.
   - **Core Commercial Model ("Zero-Friction Proof-First Ordering"):**
     - **Free EU door-to-door delivery** on all orders with **no minimum order value**.
     - **No credit card / 2FA verification at checkout:** Buyers place a print/product order or quote request with zero upfront card charge.
     - **Digital Proof Gate:** MerchHouse prepares a visual design proof. The buyer can request revisions or cancel with zero obligation. Only after the buyer approves the final proof does MerchHouse issue an invoice, and production starts once settled.
     - **Spam-Free Positioning:** *"We leave you in peace • 100% spam-free experience"*.

### 1.3 What Does the Client Want?
The client sent a very brief initial inquiry:
> *"We would love to build a new platform to replace www.ehouse.as. Please point us towards the existing shop or homepage called www.ehouse.as for us to discuss what do, when, and how much to invest"*

This means the client wants us to:
1. Confirm we have located and inspected the actual live shop behind `www.ehouse.as` (which redirects to `https://merchhouse.eu/`).
2. Break down **what** needs to be built to replace it cleanly (modern B2B promotional merchandise storefront + logo/artwork proofing workflow + supplier catalog management + invoicing/admin panel).
3. Recommend the **right technical approach, timeline (when), and investment range** once key scope details are confirmed (especially whether they are the MerchHouse/eHouse owners migrating their own catalog/feeds or a new business building a competing replacement).

### 1.4 Is This Doable? & What Is the Right Approach?
**Yes — 100% doable**, provided we avoid two common traps in promotional merchandise projects:
- **Trap 1 — Rebuilding Promo Supplier Feeds & 3D Logo Previews From Scratch:** Promotional catalogs typically hold 5,000–30,000+ SKUs across suppliers (XD Connects, PF Concept, Midocean, Promidata) with complex print-area matrices (pad print, laser, embroidery, setup fees, quantity breaks). Rebuilding a custom 3D mockup engine from scratch would triple the budget. **Right approach:** Integrate existing supplier API/XML/CSV feeds (or Promidata/XD Connects connectors) + embed **TronLogo (PromoTron)** or a clean 2D canvas/artwork-upload + manual proof-approval workflow in Phase 1.
- **Trap 2 — Forcing Standard B2C Card Checkout or Unnecessary Mobile Apps:** The existing site's winning conversion hook is **no card/2FA friction before proof approval** and **B2B desktop procurement**. **Right approach:** Build a fast, SEO-friendly **custom web storefront + B2B Proof & Order Portal + Admin/Sales Workbench**, keep card/Stripe/Nets payment optional (triggered *after* proof approval alongside B2B invoice), and defer native mobile apps unless field sales reps specifically need an offline tablet app.

---

## 2. Graphify System & Ecosystem Topology

```mermaid
flowchart TB
    CLIENT["Legacy Domain: www.ehouse.as (301 Redirect)"] --> STORE["Primary Storefront: merchhouse.eu (EUR/EN) & merchhouse.dk (DKK/DA)"]

    subgraph PUBLIC_WEB["Customer-Facing Web Platform (SSR SEO + Fast Catalog)"]
        HOME["Homepage & Campaign Landing Pages"]
        CAT["Multi-Level Category & Attribute Filters (Brand, Eco, Print Method)"]
        PDP["Product Detail Page (Tiered MOQ Pricing + Imprint Options)"]
        TRON["Logo Preview Layer (TronLogo / PromoTron Embed or 2D Canvas)"]
        CART["Zero-Friction Cart / Quote-Order Checkout (No Upfront Card)"]
        PORTAL["Buyer Portal (Order History, Artwork Upload, Digital Proof Approval, Invoices)"]
    end

    subgraph CORE_BACKEND["Backend Core & B2B Workflow Engine"]
        CATALOG["Catalog, Variant & Tiered Pricing Engine"]
        FEED["Supplier Feed Importer (XD Connects / Promidata / CSV-XML Sync)"]
        PROOF["Proofing State Machine (Draft -> Proof Sent -> Revision -> Approved -> Locked)"]
        FIN["Invoicing & Payment Gate (Post-Approval Invoice + Optional Online Pay)"]
        ADMIN["Sales / Artwork / Admin Web Workbench"]
    end

    subgraph EXT["External Services & Infrastructure"]
        M365["Microsoft 365 Email (Preserve MX/SPF/DKIM)"]
        EDGE["Edge CDN & Crawler-Safe WAF (Replace Anubis noindex)"]
        ERP["Optional Danish/EU Accounting (e-conomic / Dinero / Visma)"]
    end

    STORE --> PUBLIC_WEB
    PDP --> TRON
    CART --> PROOF
    PORTAL --> PROOF
    FEED --> CATALOG
    CATALOG --> CAT
    CATALOG --> PDP
    PROOF --> FIN
    ADMIN --> PROOF
    ADMIN --> FEED
    ADMIN --> FIN
    FIN --> ERP
    STORE --> EDGE
    STORE --> M365
```

---

## 3. BRD, SOW & FRD Summary

### 3.1 Business Requirements Document (BRD)
- **Objective:** Replace the legacy Magento-based `ehouse.as` / `merchhouse.eu` webshop with a faster, modern, maintainable B2B corporate merchandise platform that preserves zero-friction proof-first ordering, supports multi-currency/multi-language EU + Nordic operations (`EUR`, `DKK`, plus optional `SEK`/`NOK`), fixes crawler-blocking SEO gaps, and streamlines internal artwork proofing and invoicing.
- **Core Business Goals:**
  1. Keep conversion friction near zero: guest or logged-in B2B buyers can configure items, upload logos, and submit an order without entering a credit card upfront.
  2. Eliminate back-and-forth email chaos via a tracked **Digital Proof Approval Portal** where every proof revision, comment, timestamp, and final sign-off is logged.
  3. Automate daily product/stock/price updates from promotional suppliers (or clean CSV/API imports) so internal staff do not manually maintain thousands of SKUs.
  4. Preserve search visibility and zero downtime on `www.ehouse.as`, `merchhouse.eu`, `merchhouse.dk`, and Microsoft 365 business email (`home@merchhouse.eu`).

### 3.2 Statement of Work (SOW) — Phased Scope
- **Phase 1 — Core B2B Storefront, Proof-First Checkout & Admin/Proofing Workbench:**
  - Responsive storefront (Homepage, Mega-menu categories, Live faceted search, Product Detail Page with quantity-break pricing & imprint selector, Free EU delivery banner & policy pages).
  - Logo upload & preview integration (**TronLogo** script/widget hook or Phase 1 2D imprint previewer + vector `.AI`/`.EPS`/`.PDF`/`.SVG`/`.PNG` upload).
  - Zero-friction checkout (Company/VAT/CVR validation, delivery address, PO reference, zero upfront card payment).
  - Buyer Proof Portal (magic-link or authenticated view to inspect proof PDF/PNG, request changes, or click **Approve Proof**).
  - Admin & Sales Workbench (SKU/category/price-tier CRUD, CSV/XML/supplier feed sync worker, proof upload & versioning, automatic invoice PDF generation after approval, order status tracking).
  - Multi-language (`EN`, `DA`) & multi-currency (`EUR`, `DKK`) with clean URL structure and `301` redirects from old Magento URLs.
- **Phase 2 (Optional Add-Ons After Launch):**
  - Direct API connectors to **XD Connects**, **PF Concept**, **Midocean**, or **Promidata** beyond standard CSV/XML feeds.
  - Direct accounting sync (**e-conomic**, **Visma**, **Dinero**) and optional online payment link (Stripe / Nets Easy / MobilePay) triggered *after* proof approval.
  - Dedicated **Company Merchandise Stores** (closed sub-portals for enterprise clients to reorder pre-approved swag) and optional **Flutter Sales Rep Tablet App**.

### 3.3 Functional Requirements Document (FRD) Key Modules
1. **FR-01 Storefront & Catalog Search:** Fast full-text + SKU search with category dropdown, filters (category, brand, eco/sustainable tag, color, budget range, print technique), and currency/language toggle.
2. **FR-02 Tiered B2B Pricing & Print Matrix:** Per-SKU quantity break tables (e.g., 25 / 50 / 100 / 250 / 500+ units), optional blank vs. branded toggle, setup/cliche fee calculation, and VAT-excluded vs. VAT-included display toggle (EU B2B reverse-charge VAT ID check via VIES).
3. **FR-03 Artwork Upload & Visualizer:** Secure upload (`SVG`, `PDF`, `AI`, `EPS`, `PNG`) with file size/MIME checks; optional `TronLogo` product-ID hook to render instant visual mockup; attach artwork notes per order line.
4. **FR-04 Zero-Friction Order / Proof Request:** Submit order without credit card; assign unique order reference; send confirmation email (strictly transactional, opt-in only for newsletters to honor the 100% spam-free promise).
5. **FR-05 Proofing & Approval State Machine:**
   - States: `New Request` -> `In Design` -> `Proof Sent` -> `Revision Requested` / `Cancelled (No Charge)` -> `Proof Approved (Binding)` -> `Invoice Issued` -> `Paid / In Production` -> `Dispatched (EU Tracking)` -> `Delivered`.
   - Every approval captures user name/email, timestamp, IP, and proof file version hash for commercial/legal certainty.
6. **FR-06 Invoicing & Fulfillment:** Generate branded PDF invoice (CVR/VAT compliant, EU reverse-charge logic when valid non-DK EU VAT ID is entered); allow admin to mark invoice paid or share online payment link; store courier tracking number.
7. **FR-07 Legacy Redirects & Crawler-Safe Security:** Preserve `www.ehouse.as -> merchhouse.eu` `301` redirect, map legacy Magento URLs, remove `noindex` Anubis HTML wall on public pages, and keep `MX`/`SPF`/`DKIM` untouched.

---

## 4. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    COMPANY ||--o{ USER : employs
    COMPANY ||--o{ ORDER : places
    CATEGORY ||--o{ CATEGORY : parent_of
    CATEGORY ||--o{ PRODUCT : classifies
    SUPPLIER_FEED ||--o{ PRODUCT : syncs
    PRODUCT ||--o{ PRODUCT_VARIANT : has
    PRODUCT ||--o{ PRICE_TIER : defines
    PRODUCT ||--o{ PRINT_POSITION : supports
    ORDER ||--|{ ORDER_ITEM : contains
    ORDER_ITEM }o--|| PRODUCT_VARIANT : selects
    ORDER_ITEM }o--o| PRINT_POSITION : imprints_on
    ORDER_ITEM ||--o{ ARTWORK_FILE : attaches
    ORDER ||--o{ PROOF_VERSION : generates
    PROOF_VERSION ||--o{ PROOF_FEEDBACK : logs
    ORDER ||--o| INVOICE : bills
    ORDER ||--o{ SHIPMENT : dispatches

    COMPANY {
        bigint id PK
        string name
        string vat_number
        boolean vat_verified
        string country_code
        string billing_address
    }
    USER {
        bigint id PK
        bigint company_id FK
        string role
        string name
        string email
        string password_hash
    }
    SUPPLIER_FEED {
        bigint id PK
        string supplier_name
        string feed_type
        datetime last_synced_at
        string sync_status
    }
    PRODUCT {
        bigint id PK
        bigint supplier_feed_id FK
        string sku UK
        string tronlogo_id
        jsonb title_i18n
        jsonb description_i18n
        string brand
        boolean is_eco
        boolean is_active
    }
    PRODUCT_VARIANT {
        bigint id PK
        bigint product_id FK
        string variant_sku UK
        string color_name
        string size_label
        int stock_qty
        string image_url
    }
    PRICE_TIER {
        bigint id PK
        bigint product_id FK
        int min_qty
        int max_qty
        decimal unit_price_eur
        decimal unit_price_dkk
        decimal setup_fee_eur
    }
    PRINT_POSITION {
        bigint id PK
        bigint product_id FK
        string position_name
        string print_method
        string max_dimensions_mm
        decimal print_unit_cost_eur
    }
    ORDER {
        bigint id PK
        bigint company_id FK
        bigint user_id FK
        string order_number UK
        string currency
        string status
        string po_reference
        boolean free_eu_shipping
        datetime proof_approved_at
    }
    ORDER_ITEM {
        bigint id PK
        bigint order_id FK
        bigint variant_id FK
        bigint print_position_id FK
        int quantity
        decimal unit_price
        decimal line_total
        text branding_notes
    }
    ARTWORK_FILE {
        bigint id PK
        bigint order_item_id FK
        string original_filename
        string storage_path
        string file_type
    }
    PROOF_VERSION {
        bigint id PK
        bigint order_id FK
        int version_no
        string proof_pdf_url
        string status
        bigint created_by_user_id
        datetime approved_at
        string approved_ip
    }
    PROOF_FEEDBACK {
        bigint id PK
        bigint proof_version_id FK
        bigint author_user_id
        text comment
        datetime created_at
    }
    INVOICE {
        bigint id PK
        bigint order_id FK
        string invoice_number UK
        decimal subtotal
        decimal vat_amount
        decimal total_amount
        string status
        datetime paid_at
    }
    SHIPMENT {
        bigint id PK
        bigint order_id FK
        string carrier
        string tracking_number
        datetime shipped_at
    }
```

---

## 5. Wireframes (Key Screens)

### 5.1 Storefront Homepage (Desktop)
```text
+----------------------------------------------------------------------------------+
| [Phone: +45 4453 1222]                    [Currency: EUR v]  [Language: EN v]    |
+----------------------------------------------------------------------------------+
|            <  (i) FREE DELIVERY INSIDE EU INCLUDED IN ALL ORDERS  >              |
+----------------------------------------------------------------------------------+
| [LOGO] MERCHHOUSE           [ All v | Search entire store here...       (Q) ]    |
|        CORPORATE GIFTS      [Log In | Sign Up]   [ Cart: EUR 0.00 (0) ]          |
+----------------------------------------------------------------------------------+
| MERCHANDISE | CORPORATE GIFTS | WRITING UTENSILS | APPAREL | CHRISTMAS | CONTACT |
+----------------------------------------------------------------------------------+
|  +--------------------+  +--------------------+  +--------------------+          |
|  | [Lamp w/ YourLogo] |  |  [BEST IN CLASS]   |  | [Thermal Carafe]   |          |
|  |                    |  |  [Portable Radio]  |  |                    |          |
|  +--------------------+  +--------------------+  +--------------------+          |
|   Free EU door-to-door delivery • No payment until proof approval                |
|   We leave you in peace • 100% spam-free experience   [ READ MORE HERE ]         |
+----------------------------------------------------------------------------------+
| Featured Categories: [Drinkware] [Apparel] [Tech & Audio] [Bags] [Writing]       |
| Trending B2B Picks:  [Product Card 1] [Product Card 2] [Product Card 3] [Card 4] |
+----------------------------------------------------------------------------------+
| Footer: MerchHouse (DK26724589) | Charlottenlund | How Proofing Works | Terms    |
+----------------------------------------------------------------------------------+
```

### 5.2 Product Detail & Logo Customizer Page
```text
+----------------------------------------------------------------------------------+
| Breadcrumb: Home > Corporate Gifts > Drinkware > Vinga Tono Vacuum Thermos       |
+------------------------------------+---------------------------------------------+
| [ Main Product Image ]             | Vinga Tono Vacuum Thermos (SKU: P432.101)   |
|  [Preview Your Logo (TronLogo)]    | Brand: Vinga | In Stock: 2,400 units        |
|                                    |                                             |
| [Thumb1] [Thumb2] [Thumb3]         | Color: [Black*] [Sand] [Olive]              |
|                                    |                                             |
| Quantity Break Pricing (ex. VAT):  | Print Option: [Laser Engraving - Front v]   |
|  25+  | 50+  | 100+ | 250+ | 500+  | Quantity: [ 100 ]  Setup Fee: EUR 45.00   |
|  €18  | €16  | €14  | €12  | €11   |                                             |
|                                    | Upload Logo (.AI/.EPS/.PDF/.SVG/.PNG):      |
|                                    | [ Choose File ]  Notes: [Centered 40mm...]  |
|                                    |                                             |
|                                    | Est. Total: EUR 1,445.00 (Free EU Delivery) |
|                                    | [ ADD TO ORDER / REQUEST FREE PROOF ]       |
|                                    | * No credit card required until proof OK    |
+------------------------------------+---------------------------------------------+
```

### 5.3 Zero-Friction Proof Checkout & Buyer Proof Portal
```text
--- Checkout (No Payment Step) ---         --- Buyer Proof Portal (Magic Link / Login) ---
1. Company & VAT Info                      Order #MH-2026-1042 | Status: PROOF SENT
   Company Name: [Acme ApS           ]     +------------------------------------------+
   EU VAT / CVR: [DK12345678] [Verify]     |  [ Interactive PDF / Mockup Preview ]    |
   Contact Name: [Mads Nielsen       ]     |   Item: Vinga Thermos x 100 (Black)      |
   Work Email:   [mads@acme.dk       ]     |   Imprint: Laser Engraving 40x25mm       |
2. EU Delivery Address (Free Shipping)     +------------------------------------------+
   PO / Ref #:   [PO-9921 (Optional) ]     Version History: [v2 (Latest)] [v1]
   Address:      [...]                     Comment Box: [Make logo 10% larger...     ]
3. Summary (Pay Only After Proof OK)       [ REQUEST REVISION ]   [ CANCEL (NO COST) ]
   [ SUBMIT FOR FREE DESIGN PROOF ]        [ APPROVE PROOF & ISSUE INVOICE ]
```

### 5.4 Admin & Sales Proofing Workbench
```text
+----------------------------------------------------------------------------------+
| MERCHHOUSE ADMIN | Orders (14) | Proof Queue (5) | Catalog & Feeds | Invoices    |
+----------------------------------------------------------------------------------+
| Order #MH-2026-1042 | Acme ApS (VAT Verified: 0% EU / 25% DK) | EUR 1,445.00     |
| Assigned Designer: Anna K. | Artwork Downloaded: acme_logo.svg                   |
| Upload New Proof (PDF/PNG): [ Browse... ]  Note: [Updated sizing per v1 comment] |
| [ SEND PROOF TO BUYER ]   [ GENERATE INVOICE (Locked) ]   [ ADD TRACKING # ]     |
+----------------------------------------------------------------------------------+
```

---

## 6. Detailed User Flows, Arrow Flowcharts, Assumptions & Dependencies

### User Type 1: Guest / New B2B Corporate Buyer

#### 1. First-Person User Flows
- **Catalog Discovery & Search:** *"I arrive on `ehouse.as`, which cleanly lands me on the modern storefront. I switch currency to EUR and language to English, then type 'thermos' into the header search bar or click 'Corporate Gifts'. I filter by brand (Vinga), eco-friendly materials, and color, and open a product page."*
- **Tiered Pricing, Logo Preview & Zero-Friction Submission:** *"On the product page, I see transparent quantity breaks (25, 50, 100, 250 units) and free EU delivery. I pick Black, choose 'Laser Engraving', enter 100 units, and click 'Preview Your Logo' to upload my company SVG and see how it looks. I click 'Add to Order / Request Free Proof', enter my company details, VAT/CVR number, and EU shipping address, and submit without entering any credit card or jumping through 2FA."*
- **Magic-Link Proof Approval & Invoice Settlement:** *"Next day, I receive one clean transactional email with a secure link to my digital proof (no marketing spam). I open the portal, spot a small sizing tweak, type a revision note, and click 'Request Revision'. Once v2 arrives and looks right, I click 'Approve Proof & Issue Invoice', pay the invoice via bank transfer or optional payment link, and track my EU parcel until delivery."*

#### 2. Text-and-Arrow Flowchart / User Story (No Icons)
`Visitor lands on www.ehouse.as -> Redirects cleanly to storefront -> Selects currency and language -> Searches or filters product catalog -> Opens product detail page -> Selects color, quantity tier, and print method -> Uploads logo and previews placement -> Adds item to order basket -> Enters company, VAT ID, and EU delivery address -> Submits order without upfront card payment -> Receives transactional proof-ready email -> Opens Buyer Proof Portal via secure link -> Reviews proof PDF -> Requests revision OR cancels free OR clicks Approve Proof -> Receives binding PDF invoice -> Settles invoice -> Tracks EU delivery to completion`

#### 3. Assumptions & Success Criteria
- **Assumptions:** Guest checkout is permitted without mandatory account creation (account creation is optional post-order); VAT validation uses EU VIES API for reverse-charge eligibility; non-verified EU buyers or Danish domestic buyers are charged applicable VAT (`25%` DK standard rate unless client specifies otherwise).
- **Success Criteria:** Visitor can go from landing page to submitted proof request in under 3 minutes; zero payment fields appear before proof approval; 100% of artwork uploads validate file type and stay intact for the designer.

#### 4. Final Dependencies
| Final Dependencies | Dependency | Provided By |
|---|---|---|
| Legacy Domain & Redirect DNS (`www.ehouse.as`, `merchhouse.eu`, `merchhouse.dk`) | Domain registrar / DNS panel access for `301` routing & SSL | Client |
| Brand Assets, Copy & Legal Policies (Terms, Privacy, GDPR, CVR footer) | Approved logos, hero imagery, EU delivery terms, and privacy text | Client |
| Logo Preview Widget License (TronLogo / PromoTron or custom 2D canvas) | Active PromoTron API key / widget credentials (if keeping TronLogo) | Client / Third-Party Service (PromoTron) |
| EU VAT Number Verification | EU VIES VAT validation endpoint integration | Third-Party Service (European Commission VIES) |
| Storefront UI, Cart, Proof Portal & Responsive Build | Development of catalog UI, artwork uploader, checkout, and proof approval portal | Development Team |

---

### User Type 2: Registered B2B Account / Repeat Corporate Buyer

#### 1. First-Person User Flows
- **Account Registration & Multi-Address Management:** *"As a procurement manager who orders onboarding kits and Christmas gifts every quarter, I sign up with my corporate email, save our company billing details, verified VAT number, PO approval workflow, and multiple office shipping addresses."*
- **Logo Library & 1-Click Reorder:** *"When I log in, I see my past orders, approved proof PDFs, and saved company vector logos. When we hire 50 new employees, I click 'Reorder with Approved Proof' on last quarter's backpack order, adjust the quantity and shipping branch, and skip re-uploading artwork."*

#### 2. Text-and-Arrow Flowchart / User Story (No Icons)
`Buyer opens Log In / Sign Up -> Registers or authenticates via email/password or magic link -> Saves company profile, VAT number, and office addresses -> Stores approved vector logo assets in Account Library -> Views past order history and archived proof PDFs -> Clicks Reorder on previous order -> Updates quantity or branch delivery address -> Submits reorder for quick confirmation or fresh proof -> Approves proof -> Downloads PDF invoices and tracking numbers`

#### 3. Assumptions & Success Criteria
- **Assumptions:** Saved logos and past proofs remain accessible across sessions; reorders allow either reusing an identical approved proof (fast-track to invoice) or requesting a minor proof update.
- **Success Criteria:** Repeat buyers complete a reorder in under 60 seconds; past invoices and approved proofs are downloadable 24/7 as PDFs.

#### 4. Final Dependencies
| Final Dependencies | Dependency | Provided By |
|---|---|---|
| Legacy Customer & Order History Data (if migrating existing accounts) | Magento database / CSV export of existing customers and past orders | Client |
| Transactional Email & Password/Magic-Link SMTP | Microsoft 365 SMTP / Postmark / SendGrid transactional sender credentials | Client / Third-Party Service |
| Customer Account Portal, Saved Logo Vault & Reorder Logic | Implementation of auth, company profiles, saved artwork, and reorder API | Development Team |

---

### User Type 3: Sales & Artwork / Proofing Coordinator (Internal Staff)

#### 1. First-Person User Flows
- **Intake & Artwork Pre-Flight:** *"I log into the Admin/Sales Workbench and open the 'New Requests' queue. I download the buyer's uploaded logo, check if it is vector-ready (`AI`/`EPS`/`SVG`) or needs clean-up, verify supplier stock availability, and assign the order to myself."*
- **Proof Generation & Revision Loop:** *"I prepare the digital proof showing exact print placement, dimensions, and Pantone/laser specs, upload it as `Proof v1`, and click 'Send Proof to Buyer'. If the buyer leaves a revision comment, I get an instant notification, upload `Proof v2`, and notify them again."*
- **Post-Approval Invoicing & Supplier Dispatch:** *"Once the buyer clicks 'Approve Proof', the order locks automatically. I click 'Generate Invoice' (or trigger accounting sync), mark it paid when funds arrive (or when online payment clears), send the production file to the supplier, and enter the courier tracking number so the buyer gets notified."*

#### 2. Text-and-Arrow Flowchart / User Story (No Icons)
`Staff logs into Admin Workbench -> Opens New Requests queue -> Reviews SKU, quantity, branding notes, and uploaded artwork -> Verifies live supplier stock -> Prepares digital mockup proof -> Uploads Proof v1 PDF/PNG and triggers buyer notification -> Monitors buyer feedback -> Uploads Proof v2 if revision requested -> Receives Proof Approved lock event -> Generates and sends PDF invoice -> Confirms invoice settlement -> Releases job to production -> Enters EU carrier tracking number -> Marks order Delivered`

#### 3. Assumptions & Success Criteria
- **Assumptions:** MerchHouse staff handle final production-grade proof creation offline (Adobe Illustrator / CorelDraw / supplier configurator) and upload the proof PDF/image into the platform rather than expecting AI to auto-generate print-ready factory plates.
- **Success Criteria:** Zero lost email attachments; 100% of proof revisions retain full audit trail (`v1`, `v2`, approval timestamp, IP); invoices cannot be issued accidentally before proof sign-off unless overridden by Admin.

#### 4. Final Dependencies
| Final Dependencies | Dependency | Provided By |
|---|---|---|
| Invoice Template, Tax Rules & Payment Terms | Branded PDF invoice layout, bank IBAN/Swift details, DK/EU VAT rules | Client |
| Optional Online Payment Gateway (Post-Proof Link) | Stripe / Nets Easy / MobilePay merchant credentials (if online payment desired) | Client / Third-Party Service |
| Proof Versioning Engine, Audit Log & PDF Invoice Generator | Development of Admin Proof Queue, notification triggers, and PDF billing | Development Team |

---

### User Type 4: Catalog & Supplier Feed Manager

#### 1. First-Person User Flows
- **Automated Supplier Sync:** *"Promotional product prices and stock levels change daily across suppliers like XD Connects (Vinga, Swiss Peak, Urban Vitamin), PF Concept, or Midocean. From the Catalog Manager panel, I configure scheduled feed imports, map supplier categories to our clean navigation ('Merchandise', 'Corporate Gifts', 'Apparel', etc.), and set our margin markup rules per tier."*
- **Seasonal Campaigns & Curated Merch:** *"Ahead of Q4, I activate the 'Christmas Items' category, adjust homepage hero banners and announcement bar text ('Delivery inside EU included in all orders'), tag sustainable products, and publish localized Danish/English titles without touching code."*

#### 2. Text-and-Arrow Flowchart / User Story (No Icons)
`Manager logs into Catalog Panel -> Configures supplier feed endpoint or uploads CSV/XML -> Maps supplier fields to local categories, attributes, and print positions -> Applies margin markup rules and currency conversion (EUR/DKK) -> Runs sync job and reviews error/stock report -> Edits seasonal banners, featured collections, and multi-language copy -> Publishes updated catalog live to storefront`

#### 3. Assumptions & Success Criteria
- **Assumptions:** Client has active reseller agreements and feed credentials with their promo suppliers (or exports consolidated data from Promidata/Magento).
- **Success Criteria:** Daily automated sync handles 10,000+ SKUs without storefront downtime; stock and price markups update predictably; seasonal categories toggle on/off in one click.

#### 4. Final Dependencies
| Final Dependencies | Dependency | Provided By |
|---|---|---|
| Existing Catalog Export & Supplier Feed Credentials | Magento product/image export + XD Connects / Promidata / PF Concept API or FTP/XML feed specs | Client / Third-Party Suppliers |
| Markup Rules & Multi-Language Content | Margin formula per category/tier + Danish/English translations | Client |
| Background Feed Worker, Image CDN & CMS Banner Manager | Scheduled sync queue, attribute mapper, and admin CMS controls | Development Team |

---

### User Type 5: Super Admin / Finance & Business Owner

#### 1. First-Person User Flows
- **Role Governance, Analytics & Financial Reconciliation:** *"I oversee the business end to end. I manage staff accounts (Sales, Proofing, Catalog roles), review conversion funnels (visits -> proof requests -> proof approvals -> paid invoices), export VAT-ready invoice ledgers for accounting, and monitor site health/SEO."*
- **Global Store & Domain Settings:** *"I manage active currencies (`EUR`, `DKK`), EU country shipping rules, transactional email settings, and legacy URL redirects (`ehouse.as` -> `merchhouse.eu`), ensuring zero spam and full GDPR compliance."*

#### 2. Text-and-Arrow Flowchart / User Story (No Icons)
`Owner logs into Super Admin -> Reviews KPI dashboard (requests, approval rate, revenue, top SKUs) -> Manages staff roles and permissions -> Configures currencies, VAT rates, and EU shipping rules -> Exports monthly invoice and VAT ledger (or syncs accounting) -> Audits GDPR deletion requests and 301 redirect rules`

#### 3. Assumptions & Success Criteria
- **Assumptions:** Owner requires full source-code, database, and server ownership with zero vendor lock-in; strict RBAC prevents junior staff from altering tax/VAT or bank IBAN settings.
- **Success Criteria:** Monthly VAT & invoice reconciliation exports cleanly in CSV/PDF; role changes take effect immediately; 100% legacy URLs redirect with HTTP `301`.

#### 4. Final Dependencies
| Final Dependencies | Dependency | Provided By |
|---|---|---|
| Cloud Hosting & Domain/SSL Accounts | Client-owned VPS/Cloud (Hetzner/AWS/DO in EU) + Cloudflare/DNS access | Client |
| Accounting / ERP Export Format (Optional API) | e-conomic / Dinero / Visma API key or accountant CSV template | Client / Third-Party Service |
| RBAC, Audit Trail, Analytics Dashboard & Deployment | Implementation of role permissions, reporting exports, CI/CD, and handover | Development Team |

---

## 7. Platform & Technology Stack Recommendation (With Honest Contradictions)

### 7.1 Recommended Platforms per User Type
| User Type | Recommended Platform | Contradiction / Reasoning |
|---|---|---|
| **Guest & Registered B2B Buyers** | **Responsive Web Storefront + Buyer Proof Portal** (Desktop-first & mobile-responsive) | **Do NOT build a Customer Mobile App (iOS/Android) in Phase 1.** Corporate procurement teams order branded merch from office laptops so they can upload vector `.AI`/`.EPS`/`.SVG` logos and inspect detailed print proofs. A native customer app adds ~40% cost with almost zero B2B ROI. |
| **Sales & Proofing Staff / Catalog Manager / Super Admin** | **Unified Web Admin & Proofing Workbench** | Designers and sales reps work on desktop monitors alongside Illustrator/PDF tools and supplier spreadsheets. A browser-based workbench is strictly optimal. |
| **Field Sales Reps (Optional Future Phase 2)** | **Flutter Tablet/Mobile Companion App** | Only build a mobile app if MerchHouse has traveling sales reps pitching products in person at client offices/trade shows and needing quick offline catalog lookbooks + instant sample/proof requests. |

### 7.2 Technology Stack Evaluation (`Laravel 13 + Livewire` vs. `React/Next.js + Node` vs. `Magento/Shopify` vs. `Flutter`)
1. **Option 1 (Recommended for Custom Replacement): `Laravel 13 + Livewire` (or Laravel 13 API + Next.js Storefront)**
   - **Why `Laravel 13 + Livewire` (with Alpine.js + Tailwind CSS + PostgreSQL/MySQL + Redis + Meilisearch/Typesense) shines here:**
     - Replaces legacy PHP Magento cleanly with modern, ultra-fast PHP 8.3/8.4 architecture (`Laravel 13`), eliminating Magento's heavy upgrade/maintenance tax.
     - Built-in **Horizon/Queue workers** handle heavy daily supplier XML/CSV/API catalog syncs (10,000+ SKUs) without blocking storefront page loads.
     - **Server-side rendering (SSR)** out of the box gives instant Google SEO indexing for `merchhouse.eu` / `merchhouse.dk` once the Anubis wall is replaced.
     - **Livewire** lets 1–2 mid-level developers build both the rich reactive storefront filters/cart *and* the Admin Proofing/Invoice Workbench inside a single cohesive codebase—dramatically faster and cheaper to maintain than splitting frontend/backend repos unless extreme headless scale is needed.
2. **Option 2 (Best Headless UX / High-Traffic Custom): `Next.js (React) + Node.js (NestJS/Express)` + PostgreSQL/Redis**
   - **Pros:** Sub-second client-side transitions, rich interactive 2D canvas logo customizer UI, great SSR/ISR SEO via Next.js App Router.
   - **Cons / Contradiction:** Requires maintaining separate frontend + backend + admin UI codebases (or separate React Admin), which **increases development time by ~20–30%** when staffed with only 1 combined frontend+backend developer.
3. **Option 3 (Off-the-Shelf SaaS Alternative — Worth Mentioning Honestly): `Shopify` / `Shopware 6`**
   - **Contradiction:** Standard Shopify fights against custom B2B *"zero upfront payment until proof approval"* + multi-tier imprint pricing + PromoTron feeds unless stacked with pricey third-party B2B apps (`$150–$400/mo`). Custom **Laravel 13 + Livewire** fits MerchHouse's exact proof-first workflow natively with zero monthly SaaS tax.
4. **Mobile App (`Flutter`):** Reserved **strictly for Phase 2** (if sales reps or VIP clients ever request a mobile app), reusing clean REST/JSON APIs exposed from the Laravel/Node backend.

---

## 8. Approximate Timeline in Working Days (Mid-Level Parallel Team Check)

**Requested Team Setup to Evaluate:**
> *1 frontend and backend developer, 1 app developer, 1 part-time tester, and 1 part-time PM working in parallel*

### Crucial Team Contradiction (Must Flag Before Committing!)
1. **"1 frontend and backend" Ambiguity & Bottleneck:**
   - If `"1 frontend and backend"` means **1 single full-stack developer** doing both frontend AND backend, there is **no real frontend/backend parallelism**—that single developer becomes the critical-path bottleneck for the entire web storefront, database, supplier feed sync, proof portal, and admin panel!
   - If `"1 frontend and backend"` means **1 dedicated Frontend + 1 dedicated Backend developer (2 web devs)**, parallel execution works cleanly and cuts calendar time by ~35%.
2. **"1 app developer" Idle Capacity in Phase 1:**
   - Because B2B corporate merchandise does **not** benefit from a native iOS/Android customer app in Phase 1, a dedicated **Flutter app developer** has nothing core to build unless:
     - **(A)** You drop the app developer from Phase 1 (saving significant budget), **OR**
     - **(B)** The client specifically wants a **Phase 1 Sales/Client Companion Mobile App (Flutter)** running in parallel alongside the web platform.

### Estimated Timeline Comparison (Working Days)

| Delivery Scope | 1 Full-Stack Web Dev + PT QA + PT PM (No App) | 1 FE + 1 BE Web Devs + PT QA + PT PM (No App) | Parallel Web + Flutter Companion App (Using the App Dev) |
|---|---|---|---|
| **Track A — Core Custom Platform (`Laravel 13 + Livewire`):** Storefront, Tiered Pricing, CSV/XML Catalog Sync, Artwork Upload (+ TronLogo hook), Proof-First Checkout, Proof Portal, PDF Invoicing, Admin Workbench, SEO/301s | **42 – 50 working days** *(~8.5–10 weeks)* | **28 – 34 working days** *(~6–7 weeks)* | **34 – 40 working days** *(+Flutter App running in parallel with API)* |
| **Track B — Full Headless (`Next.js + Node.js`) + Live Supplier API Connectors (XD Connects / Promidata) + Accounting Sync:** | **58 – 68 working days** *(~12–14 weeks)* | **40 – 48 working days** *(~8–9.5 weeks)* | **45 – 54 working days** *(+Flutter App in parallel)* |

*Note: Estimates assume 8 productive hours/day, client provides prompt feedback/credentials (Magento export, supplier feed docs, TronLogo key, invoice template), and QA runs continuously in parallel from Sprint 2 onward.*

---

## 9. Assumptions, Gaps & Clarification Questions (Ask Before Quoting)

Before locking architecture, timeline, or investment, we should get clarity on these gaps:
1. **Ownership & Relationship to `www.ehouse.as` / `merchhouse.eu`:**
   - Do you own/operate `www.ehouse.as` & `merchhouse.eu` (MerchHouse / Jens Minor Hansen), or are you building a brand-new competing promotional merchandise platform inspired by it?
   - *(Crucial: This decides whether we are migrating existing Magento data, TronLogo license, and EU/Danish domains, or starting from a blank catalog.)*
2. **Product Catalog Source & Supplier Feeds:**
   - How many SKUs are in scope (~1,000 curated items vs. 20,000+ distributor SKUs)?
   - Do you use automated supplier feeds (**XD Connects / Xindao**, **PF Concept**, **Midocean**, **Promidata**), or manual CSV/admin uploads?
3. **Logo Preview & Proofing Workflow:**
   - We noticed **TronLogo (PromoTron)** on `merchhouse.eu`. Do you want to keep TronLogo integrated, use a lighter built-in 2D logo upload + placement preview, or keep it purely upload-and-manual-proof?
   - Should the *"No payment until proof approval"* + **PDF Invoice after proof sign-off** flow stay identical, or do you also want instant online card/MobilePay/Nets checkout for blank/unbranded items?
4. **Markets, Languages & Currencies:**
   - Which languages (`English`, `Danish`, `Norwegian`, `Swedish`, `German`) and currencies (`EUR`, `DKK`, `NOK`, `SEK`) are required at launch?
   - Do you need EU VIES VAT reverse-charge verification and accounting integration (e.g., **e-conomic**, **Dinero**, **Visma**)?
5. **Platform Scope & Mobile App:**
   - Are you looking purely for a **Web Storefront + Admin/Proofing Panel**, or do you also have a use case for a mobile app (e.g., field sales reps)?
6. **Legacy Migration & Firewall/SEO Fix:**
   - If migrating `merchhouse.eu` / `merchhouse.dk` / `ehouse.as`, do customer accounts, historical orders, and `301` product URL redirects need to move over? (And confirm removing the `noindex` Anubis bot wall on public pages so Google can index products again.)
7. **Target Launch Window & Budget Bracket:**
   - Is there a target seasonal deadline (e.g., ahead of Q3/Q4 corporate gifting) and an approximate investment range you have in mind?

---

## 10. Recommended Client Email Reply (Ready to Send — No Meeting Pitch)

> **Subject:** Re: New platform to replace www.ehouse.as (MerchHouse / merchhouse.eu review & next steps)
>
> Hi [Client Name],
>
> Thank you for reaching out.
>
> We checked **`www.ehouse.as`** directly—it currently redirects to **`https://merchhouse.eu/`** (*MerchHouse — Corporate Gifts & Merchandise*, alongside the Danish portal `merchhouse.dk`). Please note that the site also sits behind an anti-bot challenge screen (`"Making sure you're not a bot!"`), which currently prevents search engines from indexing public pages cleanly.
>
> From reviewing the live storefront, here is what the current platform covers:
> - **Storefront & Catalog:** Built on an older Magento setup with multi-currency (`EUR`/`DKK`) and multi-language (`English`/`Danish`) switching, category/attribute search, and corporate gift lines (including brands like Vinga, Swiss Peak, and Urban Vitamin).
> - **Logo Previewing:** Uses the **TronLogo** visualizer widget for previewing company branding on products.
> - **B2B Ordering Differentiator:** Highlights free EU door-to-door delivery with no minimum order, **no upfront credit card/2FA friction at checkout**, and a **proof-first workflow** where orders only become binding and invoiced after the buyer approves the final design proof.
>
> To recommend the right approach, timeline, and investment figure—without inflating costs on features you may not need—could you clarify a few quick points?
>
> 1. **Ownership & Migration:** Are you looking to modernize and migrate your existing `ehouse.as` / `merchhouse.eu` (and `merchhouse.dk`) store, data, and URLs, or are you launching a new independent brand inspired by it?
> 2. **Catalog & Supplier Feeds:** Roughly how many SKUs do you plan to list, and do you sync products automatically from promo suppliers (such as XD Connects / Promidata / PF Concept / Midocean) or manage them via CSV/Admin?
> 3. **Logo Preview & Proofing:** Should the new platform keep the **TronLogo** widget (or a built-in 2D logo upload/preview), and do you want a dedicated **Customer Proof Approval Portal** that locks the order and generates the invoice automatically once approved?
> 4. **Payments & Accounting:** Will you stick strictly to **invoice-after-proof-approval**, or also offer optional online payment links (card / Nets / MobilePay / Klarna) and accounting sync (e.g., e-conomic, Visma, Dinero)?
> 5. **Languages, Currencies & Scope:** Which languages/currencies are needed for Phase 1, and is this strictly a **web platform + admin panel** (we generally do not recommend a native mobile app for B2B merch buyers unless field sales reps need one)?
> 6. **Timeline / Budget Target:** Do you have a preferred launch window or budget range in mind?
>
> Once you share your replies on the points above, I will put together a clear, itemized proposal covering the recommended architecture, milestone timeline, and investment breakdown.
>
> Best regards,  
> [Your Name / Signature]

# Words of Love Gifts (`wordsoflovegifts.com`) — Shopify Theme Upgrade, Custom Code Migration & SEO Audit (BRD / SOW / FRD / ERD / Wireframes)

**Document Version:** 1.0  
**Date:** 2026-11-30  
**Target Store:** `https://wordsoflovegifts.com/` (`wordsoflovegifts.myshopify.com`, Shopify Shop ID `73691693356`)  
**Current Live Theme:** `"Copy of Dawn"` — Shopify **Dawn v8.0.1** (Theme ID `184683921708`, Theme Store ID `887`)

---

## 1. Executive Summary: What the Client Wants, Feasibility & Right Approach

### 1.1 What Does the Client Want?
The merchant (`Words of Love Gifts`) runs a Shopify store selling personalized gifts (metal signs via **My Easy Monogram**, custom acrylic/jewelry bundles via **ShineOn Fulfillment**, custom blankets/towels via **Printify**, and apparel/customizer items via **Printful**). They want to:
1. **Back up the current live theme** (`"Copy of Dawn"`, Dawn v8.0.1) and all custom code before any upgrade.
2. **Identify all custom code added over the years** — specifically why upgrading automatically breaks:
   - **MyEasyMonogram** live customization preview (`#monogram-modal`, customizer fields, variant mapping).
   - **Legacy cart / checkout page custom code** added years ago.
   - Any other third-party or inline theme edits.
3. **Copy/migrate all needed customizations into the latest Dawn theme** cleanly (without breaking existing functionality or leaving dead/duplicate code).
4. **Test everything thoroughly on a staging/unpublished theme** before publishing to live.
5. **Add missing SEO tags** across the store (page titles, meta descriptions, Open Graph/social tags, structured data/alt attributes where missing).
6. **Receive pricing/quote and immediate availability** (the client is comparing multiple registered Shopify experts and wants this done ASAP).

### 1.2 Is This Doable?
**Yes — 100% doable, low-to-medium risk when executed via Shopify's standard staging/diff workflow, and impossible to do safely via Shopify's 1-click "Update theme" button alone.**

Why the client's previous attempts broke:
- Shopify's built-in theme updater only migrates `templates/*.json` and `config/settings_data.json`. It **drops or overwrites** custom edits made directly in `layout/theme.liquid`, `sections/*.liquid`, `snippets/*.liquid`, and `assets/*.js`/`*.css`.
- Live reverse-engineering confirms that `wordsoflovegifts.com` injects MyEasyMonogram's customizer directly into the theme using `@babel/standalone`, `<script type="text/babel" defer>`, `#monogram-modal`, `.mono_custom_loader`, `window.openMonoGramModal`, `window.monoGramVariants`, and `properties[Name]` line-item inputs. When Dawn is updated, those snippets and `theme.liquid` / `main-product.liquid` hooks vanish, breaking the customization preview immediately.

### 1.3 What Is the Right Approach?
1. **Full Backup & Git Diff Baseline:** Download the live Dawn v8.0.1 theme ZIP and pull it via **Shopify CLI** into a private Git repository. Compare it against a clean vanilla **Dawn v8.0.1** baseline using `git diff` — this mathematically isolates **100% of every custom line** ever added to the theme (zero guesswork).
2. **Install Clean Latest Dawn (Unpublished Staging Theme):** Add the latest Dawn theme (e.g., Dawn 15.x) as an **unpublished duplicate/staging theme**, never touching the live store during development.
3. **Audit & Classify Customizations:** Separate legacy hacks from still-needed features:
   - **MyEasyMonogram:** Port the customizer snippet, CSS/JS, and product template hooks cleanly (and fix existing markup issues such as the stray `</script>` tag and deprecated `@babel/standalone` runtime overhead if safe, or preserve exact working behavior).
   - **Cart & Checkout Customizations:** Verify what lives in `main-cart-items.liquid` / `cart-drawer.js` / `theme.liquid` vs. what is affected by **Shopify Checkout Extensibility** (note: Shopify deprecated `checkout.liquid`; standard Shopify plans cannot inject arbitrary JS into `/checkouts/` and must use Checkout Branding / App Embeds / Cart attributes, while Shopify Plus uses Checkout UI Extensions).
   - **Other Apps:** Verify **Printful**, **Printify**, **ShineOn**, **Klaviyo**, **Loox**, and **Meta/Facebook Pixel** continue firing cleanly via **App Embeds** (OS 2.0 standard) rather than hardcoded theme snippets.
4. **SEO Tag Audit & Remediation:** Programmatically crawl all collections, products, pages, and blogs; populate missing `<meta name="description">`, clean `<title>` templates, verify canonical URLs, JSON-LD `Product`/`BreadcrumbList` schema, and image `alt` tags.
5. **End-to-End Staging QA & Controlled Publish:** Test every product type (MyEasyMonogram, ShineOn, Printful, Printify, standard), cart drawer, line-item properties (`properties[Name]`), and checkout handoff on desktop & mobile via Shopify Preview Link before publishing.

---

## 2. Live Reverse-Engineering Evidence (`wordsoflovegifts.com`)

| Area | Observed Live Evidence | Impact on Upgrade |
|---|---|---|
| **Theme & Version** | `Shopify.theme = {"name":"Copy of Dawn","id":184683921708,"schema_name":"Dawn","schema_version":"8.0.1","theme_store_id":887,"role":"main"}` | Dawn 8.0.1 is several major versions behind current Dawn; requires diff-based migration. |
| **MyEasyMonogram Integration** | Uses `https://unpkg.com/@babel/standalone/babel.min.js`, `<script type="text/babel" defer>`, `#monogram-modal`, `.mono_custom_loader`, `window.openMonoGramModal`, `window.monoGramVariants`, and `<input name="properties[Name]" id="monofield_1" ...>` | Directly embedded in theme Liquid/snippets; disappears on auto-update, breaking live monogram preview. Also contains a stray `</script>` closing tag in current live HTML. |
| **Other Active Apps / Pixels** | `Klaviyo` (`company_id=VKEbwW`), `Loox` (`fczUf13-Nu`), `Printful` (`shopify-product-customizer.js`), `ShineOn Fulfillment`, `Printify`, `Facebook Pixel` (`948133950156233`), `Shop Pay / Google Pay` | Must be verified via OS 2.0 App Embeds and script tags in the upgraded theme so reviews, email flows, and POD customizers do not break. |
| **SEO Tag Gaps (Verified)** | Homepage has title, meta description, canonical, 9 OG tags, 2 JSON-LD blocks. Product page (`on-deck-monogram-metal-sign`) has title, meta description, canonical. **15 out of 15 sampled collections** (including `/collections/all-metal-signs`, `/collections/birthday`, `/collections/christmas`, `/collections/gifts-for-mom`, etc.) are **missing `<meta name="description">`**. | Significant organic SEO gap on high-intent category/collection pages; needs bulk audit & meta description population + Liquid fallback rules. |
| **Checkout & Cart** | Cart page/drawer handles `properties[...]` line-item personalization, cart notes, and accelerated checkouts (`Shop Pay`, `Google Pay`, `PayPal`). | Any legacy `checkout.liquid` or old Additional Scripts must be audited against Shopify's current Checkout Extensibility rules. |

---

## 3. Graphify System & Theme Migration Architecture Map

```mermaid
flowchart LR
    LIVE["Live Theme: Copy of Dawn v8.0.1 (ID 184683921708)"] --> BACKUP["1. Full ZIP + Git Backup"]
    VANILLA["Clean Dawn v8.0.1 Baseline"] --> DIFF["2. Git Diff Isolation"]
    BACKUP --> DIFF
    DIFF --> AUDIT["3. Customization Inventory"]
    AUDIT --> MEM["MyEasyMonogram (#monogram-modal + Babel/JS + properties[Name])"]
    AUDIT --> CART["Cart / Checkout Hooks (Line-item props, notes, scripts)"]
    AUDIT --> APPS["App Embeds (Klaviyo, Loox, Printful, ShineOn, FB Pixel)"]
    NEW_DAWN["Latest Clean Dawn (Staging / Unpublished)"] --> PORT["4. Clean OS 2.0 Code Migration"]
    MEM --> PORT
    CART --> PORT
    APPS --> PORT
    PORT --> SEO["5. SEO Audit & Missing Meta Tags (Collections, Products, Pages)"]
    SEO --> QA["6. Staging Preview QA (Desktop + Mobile + Test Order)"]
    QA --> PUBLISH["7. Client Sign-Off & Publish Live"]
```

---

## 4. SOW, BRD, FRD, ERD & Wireframes

### 4.1 Scope of Work (SOW)
- **In-Scope:**
  1. Full backup of live `"Copy of Dawn"` (v8.0.1) theme (ZIP download + Git commit).
  2. Line-by-line code diff against clean Dawn v8.0.1 to document every modified/added file.
  3. Installation of latest Dawn theme as an unpublished staging theme.
  4. Migration of `templates/*.json`, `config/settings_data.json`, navigation, branding, and all verified custom code (MyEasyMonogram preview/modal, cart/checkout customizations, custom CSS/JS).
  5. Verification of all active third-party integrations (MyEasyMonogram, ShineOn, Printful, Printify, Loox, Klaviyo, Meta Pixel).
  6. Storewide SEO tag audit and implementation of missing meta titles, meta descriptions (especially all collection pages), OG tags, and JSON-LD/alt checks.
  7. End-to-end staging QA (desktop & mobile) + client preview sign-off + go-live publish + 7-day post-launch warranty.
- **Out-of-Scope (unless quoted separately):**
  - Rebuilding Shopify Checkout via Shopify Plus Checkout UI Extensions (if on Basic/Grow/Advanced plan, Shopify restricts checkout code to Checkout Branding & App Embeds).
  - Full off-page SEO / link building / paid ads management.
  - Custom app development from scratch or re-shooting product photography.

### 4.2 Business Requirements Document (BRD)
- **BR-01 (Zero-Downtime Safety):** Live store (`wordsoflovegifts.com`) must remain 100% operational with zero downtime during backup, migration, and QA.
- **BR-02 (100% Customization Preservation):** Every active revenue-generating customization (especially MyEasyMonogram live preview and POD line-item properties) must function identically or better in the upgraded theme.
- **BR-03 (SEO Completeness):** All indexable pages (collections, products, CMS pages, blogs) must have unique, non-empty `<title>` and `<meta name="description">` tags.
- **BR-04 (Auditability & Rollback):** Client must receive a written inventory of transferred customizations and a 1-click rollback path to the backed-up Dawn v8.0.1 theme.

### 4.3 Functional Requirements Document (FRD)
- **FR-01:** Export and archive `"Copy of Dawn"` (`184683921708`) before any edit.
- **FR-02:** Generate a Customization Inventory Matrix listing every modified Liquid section, snippet, asset, and JS/CSS hook.
- **FR-03:** Render MyEasyMonogram `#monogram-modal` / live preview on all `My Easy Monogram` vendor products, validate input (`pattern`, `maxlength`), and pass `properties[Name]` (and any secondary monogram fields) into `/cart/add.js` and the cart drawer.
- **FR-04:** Preserve all cart/checkout customizations (gift notes, terms/checkboxes if any, custom scripts, accelerated checkout buttons).
- **FR-05:** Populate missing SEO `<meta name="description">` on all collections (15+ confirmed missing) and audit products/pages for missing titles, descriptions, OG tags, and image alt text.
- **FR-06:** Validate via Shopify Preview URL across Chrome/Safari/iOS/Android and execute a test checkout flow (Bogus Gateway / draft test) before publishing.

### 4.4 Entity-Relationship Diagram (ERD — Shopify Theme & Store Data Model)

```mermaid
erDiagram
    SHOP ||--o{ THEME : "hosts"
    THEME ||--o{ TEMPLATE_JSON : "contains"
    THEME ||--o{ LIQUID_SNIPPET : "includes"
    THEME ||--o{ APP_EMBED : "activates"
    SHOP ||--o{ COLLECTION : "organizes"
    SHOP ||--o{ PRODUCT : "sells"
    COLLECTION }o--o{ PRODUCT : "lists"
    PRODUCT ||--o{ VARIANT : "has"
    PRODUCT ||--o{ METAFIELD_SEO : "stores_seo"
    COLLECTION ||--o{ METAFIELD_SEO : "stores_seo"
    CART ||--o{ CART_LINE_ITEM : "contains"
    CART_LINE_ITEM }o--|| VARIANT : "references"
    CART_LINE_ITEM ||--o{ LINE_ITEM_PROPERTY : "carries_monogram_data"
    CART ||--|| CHECKOUT : "converts_to"
```

### 4.5 Wireframes (Key Screens & Migration Verification Views)

```text
+-----------------------------------------------------------------------+
| 1. STAGING THEME & DIFF WORKBENCH (Developer / Merchant Preview)       |
+-----------------------------------------------------------------------+
| Live: Copy of Dawn v8.0.1 [PROTECTED]                                 |
| Staging: Dawn v15.x (Unpublished) [PREVIEW LINK]                      |
|-----------------------------------------------------------------------|
| [Diff Audit]  theme.liquid | main-product.liquid | monogram.liquid    |
| Status:       [MIGRATED]   | [MIGRATED]          | [MIGRATED + TESTED]|
+-----------------------------------------------------------------------+

+-----------------------------------------------------------------------+
| 2. PRODUCT PAGE — MYEASYMONOGRAM LIVE PREVIEW (Desktop & Mobile)      |
+-----------------------------------------------------------------------+
| [ Product Image Gallery ]   | Title: On Deck Monogram - Metal Sign    |
|                             | Price: $XX.XX | Loox Rating: *****      |
|                             | Size / Color Variants: [12"][15"][18"]  |
|                             |-----------------------------------------|
|                             | Personalization (MyEasyMonogram):       |
|                             | Name: [_______________] (max 16 chars)  |
|                             | [ Preview Monogram ] -> #monogram-modal |
|                             | [ Add to Cart ] (sends properties[Name])|
+-----------------------------------------------------------------------+

+-----------------------------------------------------------------------+
| 3. CART DRAWER & CHECKOUT HANDOFF                                     |
+-----------------------------------------------------------------------+
| Item: On Deck Monogram - Metal Sign (15" / Black)                     |
|   -> Custom Name: "SMITH"  (preserved from properties[Name])          |
| [Order Note / Legacy Cart Hook]                                       |
| [ Checkout ]  [ Shop Pay ]  [ PayPal ]                                |
+-----------------------------------------------------------------------+

+-----------------------------------------------------------------------+
| 4. SEO AUDIT & META TAG COVERAGE                                      |
+-----------------------------------------------------------------------+
| Route Type   | Total | Missing Title | Missing Meta Desc | Action     |
| Collections  | 39+   | 0             | 15+ (Confirmed)   | Populate   |
| Products     | 350+  | Audit         | Audit             | Fallback   |
| Pages/Blogs  | Audit | Audit         | Audit             | Populate   |
+-----------------------------------------------------------------------+
```

---

## 5. User Flows, Arrow-Based User Stories, Assumptions & Success Criteria

### User Type 1: Storefront Shopper (Standard & Personalized / MyEasyMonogram)

1. **First-Person Flow (Case Scenarios):**
   - *Scenario A (MyEasyMonogram Product):* "I land on `wordsoflovegifts.com`, browse to `Signs - All Metal Signs`, and click `On Deck Monogram - Metal Sign`. I select my size and color variant, enter my family name (up to 16 characters) in the personalization field, and click preview to see `#monogram-modal` render my custom sign live. I click Add to Cart, open the cart drawer, and verify my custom text (`Name: SMITH`) appears under the product before clicking Checkout. On the checkout page, my custom personalization text and price match."
   - *Scenario B (Standard / POD Product — ShineOn / Printful / Printify):* "I open a ShineOn acrylic bundle or Printful/Printify custom blanket, upload or enter any required customization, see Loox reviews load properly, add it to cart, and proceed to checkout without JS errors."
2. **Arrow-Based User Story (Text & Arrows Only):**
   `Shopper lands on Storefront -> Browses Collection -> Opens MyEasyMonogram Product -> Selects Variant -> Enters Monogram Text -> Opens Live Preview Modal -> Confirms Preview -> Adds to Cart with Line-Item Properties -> Reviews Cart Drawer -> Proceeds to Checkout`
3. **Assumptions & Success Criteria:**
   - *Assumptions:* All MyEasyMonogram products are tagged/vendored consistently (`vendor: My Easy Monogram`) and rely on the theme's customizer snippet + Shopify line-item properties.
   - *Success Criteria:* 0 console errors on product/cart pages; `#monogram-modal` opens and renders live preview on desktop and mobile; `properties[Name]` persists from product page -> cart drawer -> checkout -> Shopify Admin order details.

---

### User Type 2: Store Owner / Merchant Admin

1. **First-Person Flow (Case Scenarios):**
   - *Scenario A (Backup & Safe Staging):* "Before any developer touches my store, I confirm my live `Copy of Dawn` theme is duplicated/backed up so my active sales cannot be interrupted. I receive a clear list of every customization found in my old theme."
   - *Scenario B (Review & Publish):* "I open the staging preview link on my phone and desktop, test a MyEasyMonogram product, a ShineOn product, and the cart/checkout flow, check the updated collection SEO tags in Shopify Admin, and approve publishing the upgraded Dawn theme live."
2. **Arrow-Based User Story (Text & Arrows Only):**
   `Merchant Grants Collaborator Access -> Reviews Backup Confirmation -> Reviews Customization Inventory -> Opens Staging Preview Link -> Tests Monogram Preview and Cart/Checkout -> Approves SEO Updates -> Authorizes Live Theme Publish`
3. **Assumptions & Success Criteria:**
   - *Assumptions:* Merchant has Shopify Admin owner permissions to approve Collaborator access and final theme publishing (or authorizes the team to publish).
   - *Success Criteria:* Live theme remains untouched until sign-off; merchant receives both the backup ZIP/theme copy and the written customization inventory.

---

### User Type 3: Shopify Theme Developer / QA Engineer

1. **First-Person Flow (Case Scenarios):**
   - *Scenario A (Diff & Migration):* "I pull the live Dawn v8.0.1 theme via Shopify CLI, diff it against clean Dawn v8.0.1, and catalog every custom edit in `theme.liquid`, `product` templates, `cart` templates, and `snippets/`. I install the latest clean Dawn theme as an unpublished staging theme, migrate `settings_data.json` and `templates/*.json`, port the MyEasyMonogram and cart customizations cleanly, and enable all App Embeds."
   - *Scenario B (Testing):* "I test every product template, variant switch, monogram modal preview, cart drawer update, Klaviyo/Loox/Pixel firing, and checkout handoff on desktop and mobile."
2. **Arrow-Based User Story (Text & Arrows Only):**
   `Pull Live Theme via Shopify CLI -> Diff Against Clean Dawn v8.0.1 -> Document All Custom Code -> Install Latest Dawn Staging Theme -> Migrate Configs and Custom Snippets -> Enable App Embeds -> Execute Cross-Device QA -> Fix Defects -> Retest -> Share Preview Link`
3. **Assumptions & Success Criteria:**
   - *Assumptions:* No unmaintained private external server is required for MyEasyMonogram beyond its existing CDN/app script and theme snippet.
   - *Success Criteria:* Clean `shopify theme check` pass (no critical Liquid errors), all interactive flows verified on Chrome, Safari, iOS, and Android.

---

### User Type 4: SEO & Content Manager

1. **First-Person Flow (Case Scenarios):**
   - *Scenario A (Audit & Remediation):* "I export/crawl all collections, products, pages, and blog posts on `wordsoflovegifts.com`. I identify all 15+ collections missing `<meta name="description">`, check for duplicate or truncated `<title>` tags, verify `theme.liquid` SEO Liquid tags, and bulk-update missing meta descriptions and alt tags in Shopify Admin / CSV."
2. **Arrow-Based User Story (Text & Arrows Only):**
   `Crawl Storefront URLs -> Identify Missing Meta Titles, Descriptions, OG, and Schema Tags -> Draft Unique Keyword-Aligned Meta Tags -> Update Shopify Collections, Products, and Liquid Fallbacks -> Re-Crawl Staging and Live URLs to Confirm 100% Coverage`
3. **Assumptions & Success Criteria:**
   - *Assumptions:* Store has ~39+ collections and ~350+ products; product/collection meta updates can be applied via Shopify Admin CSV / API without breaking existing URLs or redirects.
   - *Success Criteria:* 100% of indexable collections and core pages return valid `<title>`, `<meta name="description">`, canonical link, and OG tags.

---

## 6. Final Dependencies

| Final Dependencies | |
|---|---|
| **Dependency** | **Provided By** |
| Shopify Collaborator Access (Themes, Products, Collections, Apps, Settings, Navigation) | Client (`Words of Love Gifts`) |
| Confirmation of any custom checkout/cart rules expected (especially what was added years ago) | Client (`Words of Love Gifts`) |
| Approval of staging preview theme before going live | Client (`Words of Love Gifts`) |
| MyEasyMonogram app configuration / snippet compatibility & CDN script uptime | Third-Party Service (`My Easy Monogram`) |
| ShineOn, Printful, Printify, Loox, Klaviyo app embed availability on latest Dawn | Third-Party Services (Shopify App Partners) |
| Shopify Checkout Extensibility rules (based on client's Shopify plan tier) | Third-Party Platform (`Shopify`) |
| Full theme backup (ZIP + Git), Dawn v8.0.1 diff audit, migration to latest Dawn, QA & SEO tag updates | Development Team |

---

## 7. Platform & Tech Stack Recommendation

### 7.1 Platform Mapping by User Type
- **Storefront Shopper:** Responsive **Shopify Web Storefront** (Desktop + Mobile Web). *No native mobile app needed.*
- **Store Owner / Merchant Admin & SEO Manager:** **Shopify Admin Web Panel** + Shopify Theme Editor.
- **Developer / QA:** **Shopify CLI** + **GitHub** (version-controlled theme branch) + Browser DevTools / Cross-device QA.

### 7.2 Technology Recommendation (And Direct Contradiction of Non-Shopify Stacks)
- **Recommended Stack:** **Native Shopify OS 2.0 (Liquid, HTML5, CSS3, Vanilla JS / ES6+, JSON Templates, Shopify CLI, Git)** + **App Embeds** + **Shopify SEO Metafields / Admin CSV**.
- **Why NOT Flutter, Laravel 13 + Livewire, or React/Next.js + Node?**
  - **Flutter (Mobile App):** Out of scope — the client wants their existing Shopify website theme upgraded, not a mobile app.
  - **Laravel 13 + Livewire:** Would require migrating off Shopify entirely, breaking MyEasyMonogram, ShineOn, Printful, Printify, Loox, Klaviyo, and Shop Pay. Completely wrong fit.
  - **React / Next.js + Node (Headless Hydrogen/Custom):** Over-engineered and risky here — headless storefronts break standard Shopify app embeds (`Loox`, `Printful`, `MyEasyMonogram` Liquid snippets) and inflate cost/timeline 10x for zero benefit.
  - **Shopify Dawn (Native OS 2.0 Liquid + JS):** Keeps all existing apps, payments, fulfillment, and checkout intact, maximizes Core Web Vitals speed, and solves the exact problem cleanly.

---

## 8. Approximate Timeline in Days (Parallel Mid-Level Team)

*Note on Team Composition:* Even if 1 Frontend/Theme Dev, 1 Backend/Integration Dev, 1 Part-Time Tester, and 1 Part-Time PM are available, a Shopify theme upgrade is tightly coupled to a single theme codebase—so the Shopify Theme Dev + Integration/SEO Dev work in parallel on theme migration vs. SEO/app verification, followed by QA.

| Phase / Day | Tasks Executed in Parallel | Owners |
|---|---|---|
| **Day 1** | Collaborator access, full backup of Dawn v8.0.1, `git diff` against clean Dawn v8.0.1, Customization Inventory Matrix, full SEO crawl (collections/products/pages) | Theme Dev + Integration/SEO Dev + PM |
| **Days 2–3** | Install latest Dawn (staging), migrate `settings_data.json` & `templates/*.json`, port MyEasyMonogram (`#monogram-modal`, `properties[Name]`) & cart/checkout hooks, bulk-draft missing SEO meta tags | Theme Dev + Integration/SEO Dev |
| **Days 4–5** | Enable & verify App Embeds (Loox, Klaviyo, Printful, ShineOn, FB Pixel), apply SEO meta tags + Liquid schema/OG fixes, cross-browser & mobile QA + test order | Theme Dev + Integration/SEO Dev + Part-Time Tester |
| **Days 6–7** | Fix any QA defects, re-test, share Staging Preview Link with client for sign-off, publish live upon approval & post-publish smoke test | Full Team (Dev + Tester + PM) |

**Total Estimated Timeline:** **5 to 7 working days** (can start immediately upon Collaborator access).

---

## 9. Clarifications, Gaps & Questions Before Proceeding

1. **Legacy Checkout Custom Code:** Shopify deprecated `checkout.liquid` and restricts direct JS/HTML injection on standard checkout pages (unless on **Shopify Plus** with Checkout UI Extensions). Can you share *what* custom behavior was added to the checkout or cart page years ago (e.g., gift message box, delivery date, terms checkbox, tracking script, or custom styling) so we can confirm whether it lives in the Cart/Theme or Checkout Extensibility?
2. **Shopify Plan Tier:** Are you on Basic / Shopify / Advanced, or **Shopify Plus**?
3. **MyEasyMonogram Scope:** Are all personalized products using MyEasyMonogram, or do some use **ShineOn**, **Printful**, or **Printify** customizers as well? (We noticed all four vendors in your catalog.)
4. **SEO Scope:** Should we update missing meta titles/descriptions across **all collections (we already spotted 15+ collections missing meta descriptions)** and core pages, or also bulk-optimize all 350+ individual product descriptions/alt tags?
5. **Other Custom Snippets:** Besides MyEasyMonogram and cart/checkout, are there any other custom layout tweaks (e.g., announcement bar, mega menu, custom badges, or Klaviyo/Loox placement) you want preserved verbatim?

---

## 10. Recommended Client Email Reply (Ready to Send)

> **Subject:** Re: WordsOfLoveGifts.com — Shopify Theme Backup, Upgrade, MyEasyMonogram Migration & SEO Quote
>
> Hi there,
>
> Thanks for reaching out! We reviewed **wordsoflovegifts.com** and can help you complete this safely and quickly.
>
> **Why your previous upgrade attempts broke:**  
> Your store is currently running **Dawn v8.0.1** (`Copy of Dawn`), and your **MyEasyMonogram** live customization preview (`#monogram-modal` / line-item properties) plus legacy cart/theme edits are embedded directly inside the theme's Liquid/JS files. Shopify's automatic theme updater only carries over JSON templates and settings—so it drops custom Liquid/JS snippets and breaks the monogram preview every time.
>
> **Our Safe, Zero-Downtime Approach:**
> 1. **Full Backup & Code Diff:** Back up your live Dawn v8.0.1 theme first, then run a line-by-line diff against a clean Dawn v8.0.1 baseline to identify 100% of your custom code (MyEasyMonogram, cart/checkout hooks, and app integrations like Loox, Klaviyo, Printful, Printify, and ShineOn).
> 2. **Clean Staging Upgrade:** Install the latest Dawn version as an **unpublished staging theme** (your live store stays untouched) and cleanly migrate all required customizations.
> 3. **SEO Tag Audit & Fixes:** During a quick check, we already noticed missing meta descriptions on multiple collection pages (e.g., *All Metal Signs*, *Birthday*, *Christmas*, *Gifts for Mom*, etc.). We will audit and add missing SEO titles, meta descriptions, and schema/OG tags where needed.
> 4. **Full QA Before Publishing:** Test MyEasyMonogram live previews, cart line-item properties, app embeds, and checkout flow on desktop and mobile via a private preview link for your approval before going live.
>
> **Availability, Timeline & Cost:**  
> - **Availability:** We can start **immediately** (today/tomorrow) once Collaborator access is approved.  
> - **Timeline:** **5–7 working days** from access to full QA & live publish.  
> - **Cost:** **$350 USD** (fixed price covering theme backup, custom code audit & migration, SEO tag updates, and full staging QA before publishing).
>
> **A few quick questions before we kick off:**
> 1. What specific customization was added to your **checkout / cart** page years ago (e.g., gift note, checkbox, tracking script, or styling), and are you on a standard Shopify plan or **Shopify Plus**?
> 2. For SEO tags, should we focus on **all collections, main pages, and theme-level SEO templates**, or also bulk-update all 350+ individual products?
> 3. Could you share your **4-digit Shopify Collaborator Request Code** (or grant theme/product/collection access) so we can begin the backup and code diff right away?
>
> Best regards,  
> **[Your Name / Agency]**

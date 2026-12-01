# Industrial Cutting Tools USA — Definitive Master Architecture, UI Guidelines & Next.js Prototype Specification (v6.0)

**Project Location:** `/Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa`  
**Master In-Repo Blueprint:** [REDESIGN_MASTER_PLAN.md](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/REDESIGN_MASTER_PLAN.md)  
**Document Status:** Version 6.0 Visual Polish & UI Precision Specification  
**Technology Stack:** Next.js 14.x (App Router) + TypeScript + Tailwind CSS + shadcn/ui  
**Build & Deployment:** Local Build & Netlify Automated Deployment (`npm run build` ➔ `out/`)  
**Live Local Preview:** [http://localhost:3000/](http://localhost:3000/)

---

## 1. Direct Resolution of Client Feedback (Images 1 – 5)

```mermaid
flowchart TD
    subgraph Feedback_V6["Client Review Feedback Items (Images 1 - 5)"]
        F1["1. Logo Mismatch (Image 1): Hand-drawn SVG was distorted"]
        F2["2. Header & Top Bar (Image 2): Cramped bar & logo top-clipping"]
        F3["3. Footer Typography (Image 3): Text too small and low contrast"]
        F4["4. Product Tiles (Image 4): Chopped flyer text & bulky buttons"]
        F5["5. Page Viewport Clipping (Image 5): Form buttons cut off at bottom"]
    end

    subgraph Solutions_V6["Version 6.0 Architectural Solutions"]
        S1["Exact Official Image 1 Asset: High-res transparent PNG/SVG"]
        S2["Header Spacing Overhaul: h-24 navbar, clean 3-zone utility bar"]
        S3["Footer Typography Scaling: text-sm body, text-lg bold headers"]
        S4["Pure Tool Isolation (Remove all flyer text) + Sleek Card UI"]
        S5["Global Viewport Audit: pb-24 padding + clean inline form errors"]
    end

    F1 --> S1
    F2 --> S2
    F3 --> S3
    F4 --> S4
    F5 --> S5
```

---

### 1.1 Issue 1: Official Logo Replacement (Image 1)
* **Problem:** `brand-logo.tsx` used a synthetic SVG polygon approximation that had distorted letterforms and incorrect slant geometry.
* **V6.0 Plan:**
  * Discard the synthetic manual SVG coordinates.
  * Integrate the exact official raster logo asset from Image 1 (`media_1793267856016_d84dc509.png`) with clean alpha-transparency processing.
  * Render via `<Image />` with high-density retina sizing (`240x110` container) ensuring 100% pixel-perfect fidelity to the client's official mark.

---

### 1.2 Issue 2: Header Top Bar & Logo Overlap Fix (Image 2)
* **Problem:** In Image 2, the top black bar text was cramped and messy with pipe separators, and the main navbar below it had an overlap/clipping bug that cut off the top sliver of the logo.
* **V6.0 Plan:**
  * Clean up the top bar into a balanced 3-zone layout:
    * *Left:* `📍 Plymouth, CT USA` and `📞 1.866.428.8665`.
    * *Center:* `🚚 Free FedEx Ground on Orders $75+ • Use Code: TENOFF`.
    * *Right:* Padded `[ Request Free Sample Kit ➔ ]` button.
  * Increase navbar height from `h-20` to `h-24` with `py-4`, eliminating all negative margins or restrictive overflow clipping so the logo sits with generous breathing room.

---

### 1.3 Issue 3: Footer Typography & Readability Escalation (Image 3)
* **Problem:** Footer text was rendered at `text-xs` (11px/12px) in muted gray, making it tiny and difficult to read on dark backgrounds.
* **V6.0 Plan:**
  * **Column Headers:** Scale from `text-sm` (14px) to **`text-lg` (18px)** in `Barlow Condensed` bold uppercase tracking.
  * **Navigation & Resource Links:** Increase from `text-xs` (12px) to **`text-sm` (14px)** with enhanced line height (`leading-relaxed`) and crisp contrast (`text-gray-300` hovering to `text-safety-orange`).
  * **Contact Details (Phone, Email, Hours):** Scale to **`text-sm` / `text-base`** with bold white text and bright Safety Orange icons.
  * Increase overall footer vertical padding to `py-16`.

---

### 1.4 Issue 4: Product Tile Redesign & Pure Tool Isolation (Image 4)
* **Problem:** The tool packshot crop contained raw flyer headers and cut-off text (e.g. `"SC575 SAFETY CUTTER DUAL BLADED CUTTING PERFORMANCE"`), looking like a clipped PDF rather than a product photo. Additionally, the four packaging option buttons occupied excessive vertical height.
* **V6.0 Plan:**
  * **Pure Tool Cutout Isolation:** Re-crop all 16 cutter packshots to isolate **ONLY the physical cutter knife** on a clean `#FFFFFF` / `#F8FAFC` background. Completely remove all flyer titles, subheadings, and marketing text from the tool packshot image containers.
  * **Streamlined Card UI:**
    * Clean 1:1 image frame with subtle hover zoom.
    * Uppercase title in `Barlow Condensed` (e.g. `SC575 SUPASLIT™ SAFETY CUTTER`) with SKU badge.
    * Replace the bulky 4-box button grid with a sleek, compact segmented pill selector (`Single $6.45 | 5-Pk $29.95 | Case $1,780`).
    * Bold starting price (`From $6.45`) + prominent `[ Add to Cart ]` button + quick specs link.

---

### 1.5 Issue 5: Global Viewport Padding & Form Validation Audit (Image 5)
* **Problem:** In Image 5 (on `/request-sample/`), the submit button was clipped/cut off at the bottom of the viewport, with native HTML validation tooltips popping up awkwardly over the cut-off button.
* **V6.0 Plan:**
  * Remove restrictive `pb-16 lg:pb-0` layout constraints in `layout.tsx`.
  * Add generous bottom padding (`pb-24`) to all primary page containers (`/request-sample`, `/contact`, `/cart`, `/checkout`, `/account`, `/shop`, `/product/[sku]`, `/about`, `/resources`).
  * Ensure form submission buttons have dedicated top and bottom breathing room (`my-6`) and remain fully visible above the viewport edge.
  * Implement clear inline error validation to prevent clipped native browser tooltips.
  * Audit all 11 routes in the browser on desktop and mobile viewports.

---

### 1.6 Version 7.0: Authentic Staging Logo Integration & Automated Browser Testing Suite
* **Staging Server Assets:**
  * Header Logo: Exact `Logo_2026_Bold_White.png` (2172×724) downloaded from `https://staging3.industrialcuttingtools-usa.com/wp-content/uploads/2026/09/Logo_2026_Bold_White.png`.
  * Footer Logo: Exact `Logo_2026_Bold_Black.png` (2172×724) downloaded from `https://staging3.industrialcuttingtools-usa.com/wp-content/uploads/2026/09/Logo_2026_Bold_Black.png`.
  * Tightly cropped versions (`staging-logo-light.png` and `staging-logo-dark.png`) to eliminate unnecessary outer margins and ensure razor-sharp rendering at all screen sizes.
* **Automated Browser Visual Test Suite:**
  * Launch Chrome via Puppeteer to audit and capture high-resolution screenshots for all 11 prototype pages on both Desktop (1440×900) and Mobile (390×844).
  * Automated checks for console errors, HTTP 404 broken assets, viewport clipping, and button placement.
* **QA Testing & Security Vulnerability Assessment:**
  * Full testing sheets covering Unit, Integration, and TDD sequences.
  * Security break point assessment without code patches.

---

### 1.7 Version 8.0: Production-Grade UI/UX Overhaul & Pure Tool Packshot Extraction
* **Pure Isolated Tool Packshots (Zero Text):** Extract and deploy official transparent PNG packshots directly from the WordPress staging server for all safety cutters and replacement blades. Crop SC758 strictly to the physical silver cutter body with 0% flyer text. Place all tools on a uniform 600×600 white canvas with contact drop shadows.
* **Unified Industrial Button System:** Standardize `rounded-lg` geometry, matching heights (`h-12` / `h-11`), high-contrast `bg-safety-orange` primary CTAs, and elegant frosted-border secondary CTAs across Hero, Product Cards, Cart, and Contact.
* **Streamlined Shop Product Cards:** Replace the cramped 2×2 packaging grid with a horizontal segmented pill row (`Single`, `5-Pack`, `10-Pack`, `Case Pack`) with un-truncated labels and real-time pricing updates.
* **PDP Secondary Buttons & Tabs Modernization:** Redesign facility sample and spec download buttons with solid backgrounds and clean elevation. Eliminate overlapping tab borders with modern underline indicator tabs.
* **Contact Page Refinement:** Balanced 2-column layout with generous vertical clearance (`pb-28`) and high-density input fields.

---

## 2. Readiness & Action Plan

- [x] **Plan Updated in Master Doc:** Version 8.0 added to [`REDESIGN_MASTER_PLAN.md`](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/REDESIGN_MASTER_PLAN.md) without altering previous versions.
### 1.8 Version 9.0: Homepage Dark Button Fix, Header Hover Submenu & Hero 2-Banner Slider
* **Homepage Dark Section Button (Image 1):** Fix the blank white button in the unpacking safety section by replacing `variant="outline"` with a frosted dark secondary button (`bg-white/10 hover:bg-white/20 border border-white/25 text-white`) matching the primary orange catalog download CTA.
* **Shop Submenu Hover Activation & Badge Removal (Image 2):** Remove the `42 Tools` badge chip from `All Products (Full Catalog)`. Upgrade the "SHOP" navigation element to open its categorized dropdown submenu on **hover** (`onMouseEnter` / `onMouseLeave`) with smooth transition delays, while allowing direct clicks to `/shop`.
* **Hero Right Spotlight 2-Banner Slider (Image 3):** Replace the single static box on the right of the Hero with an interactive 2-slide carousel:
  - Slide 1: Flagship SC95 Smart Auto-Retract Cutter (laceration prevention, trigger activation, 90% reduction).
  - Slide 2: SC758 All-Metal Detectable Cutter (food/pharma sanitary compliance, zinc die-cast, zero plastic contamination).
  - Interactive controls: 5s auto-rotation, pause-on-hover, numeric progress indicators (`[01] [02]`), and prev/next controls.

---

## 2. Readiness & Action Plan

- [x] **Plan Updated in Master Doc:** Version 9.0 added to [`REDESIGN_MASTER_PLAN.md`](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/REDESIGN_MASTER_PLAN.md) without altering previous versions.
- [x] **Execution Completed:**
  - [x] 1. Fix blank white button in `app/page.tsx` (`bg-white/10 hover:bg-white/20 border border-white/25 text-white`).
  - [x] 2. Remove "42 Tools" badge chip in `components/layout/header.tsx`.
  - [x] 3. Implement hover-activated submenu on SHOP with 180ms mouse buffer and direct navigation on click in `components/layout/header.tsx`.
  - [x] 4. Build `components/home/hero-slider.tsx` (Slide 1: SC95 Smart Auto-Retract; Slide 2: SC85 Heavy-Duty Die-Cast Zinc) and integrate into `components/home/hero-section.tsx`.
  - [x] 5. Static build verification (`npm run build` generates all 31 static routes cleanly) + automated browser screenshot verification.

---

### 1.9 Version 10.0: Full-Width Whole-Image Hero Slider Overhaul
* **User Mandate:** Eliminate the 2-column split (HTML copy on the left and spotlight box on the right). Convert the entire hero into a responsive, full-width whole-image slider displaying authentic high-resolution promotional banners.
* **Banner Assets:**
  - Slide 1: `Main-Banner-3.png` (1999×786) — *"ENGINEERED FOR SAFER CUTS. BETTER RESULTS."* with warehouse operator in action.
  - Slide 2: `Main-Banner_2.png` (2172×724) — *"SHOP BY PRODUCT — Find the right safety cutting tool for every task."* with industrial staging platform and safety cutter.
* **Slider Mechanics:** Full-bleed responsive container, 5.5s auto-rotation, hover pause, floating chevron controls, and centered progress indicator pills. Entire banner clickable to `/shop`.

---

## 3. Version 10.0 Action Plan
- [x] **Plan Updated in Master Doc:** Version 10.0 added to [`REDESIGN_MASTER_PLAN.md`](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/REDESIGN_MASTER_PLAN.md).
- [x] **Execution:**
  - [x] 1. Store full-resolution banner assets in `prototype/public/assets/banners/`.
  - [x] 2. Update `prototype/components/home/hero-section.tsx` with full-width whole-image slider.
  - [x] 3. Verify static build (`npm run build` completed cleanly, 31/31 routes).
  - [x] 4. Automated Puppeteer test and visual screenshot capture (`hero_whole_banner_slide_01.png`, `hero_whole_banner_slide_02.png`, `hero_whole_banner_mobile.png`).

---

### 1.10 Version 11.0: Comprehensive Client Homepage & Site-Wide Modernization (22 Points)
1. **Promo Code TENOFF:** Qualified with "(10% Off Case Pack Only)" in header, shop, cart, and discount displays.
2. **Universal "REQUEST TRIAL":** Transitioned all "REQUEST FREE SAMPLE KIT" buttons across desktop header, mobile drawer, footer, and inquiry dropdowns to "REQUEST TRIAL ➔".
3. **Header Contact:** Replaced phone number with direct email link `cs@industrialcuttingtools-usa.com` with Mail icon.
4. **Hero Banner Arrows:** Repositioned chevron buttons into bottom HUD control capsule to completely eliminate collision with banner text.
5. **4-Banner Slider Ready:** Configured slider state and UI tabs for 4 slides.
6. **Hero Trust Bar:** Updated to "DESIGNED WITH SAFETY IN MIND".
7. **Trust Pillars (Nationwide):** Updated description to *"Dependable cutting solutions for warehouses, hubs, stores, plants and warehouses."*
8. **Trust Pillars (Industry):** Updated description to *"Engineered from professional quality materials and reinforced polymers to withstand daily operations."*
9. **Showcase Eyebrow:** Removed "OSHA COMPLIANT WORKHORSE CUTTERS".
10. **Cut Sheet Copy:** Updated to *"ICT tools cut sheet specifying Product Identification, use case, features, and applications."*
11. **Cut Sheet Links:** Removed the word "technical", changing links to "Access Cut Sheet Library ➔" and "1-Page Cut Sheets".
12. **Industry Grid Title:** Renamed "Retail Stockrooms" to "Retail Stores".
13. **Industry Grid 3PL:** Updated description to *"Fast shrink-wrap and plastic band cutting tools that increase safety & speed up operations."*
14. **Industry Grid Manufacturing:** Updated subtitle to *"Industrial unpackaging & cutting solutions"*.
15. **Industry Grid Retail Stores:** Complete overhaul: *"Retail Stores"*, *"Safe Merchandise Shelf Stocking"*, *"Ergonomic All in One Hybrid Safety Tools for box opening, tape, plastics and bands."*
16. **Industry Grid Construction:** Updated description to *"Heavy-duty 18mm snap knives and utility knives."*
17. **Footer Bio:** Updated to *"Industrial Cutting Tools USA is a premier American manufacturer, engineer, designer and distributor of hand tools, safety cutters, auto-retracting cutters, industrial blades and accessories."*
18. **Footer ISO 9001:** Removed ISO 9001 badge.
19. **Homepage Bottom Sample Button:** Confirmed label reads `REQUEST FACILITY SAMPLE BOX ➔`.
20. **Footer Standards Link:** Removed "OSHA Workplace Safety Standards".
21. **Footer Compliance Badge:** Removed "OSHA & FDA Compliant".
22. **Commercial Safety Director Program:** Updated headline to *"EQUIP YOUR FACILITY WITH A ICT SAMPLE TRIAL BOX"* and body to *"Trial ICT safety cutters directly on your floor. We provide safety directors and procurement teams with a sample box containing items for the applications provided by the customer."*

---

## 4. Version 11.0 Action Plan
- [x] **Plan Updated in Master Doc:** Version 11.0 added to [`REDESIGN_MASTER_PLAN.md`](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/REDESIGN_MASTER_PLAN.md) and [`plan.md`](file:///Users/kumarutkarsh/Documents/GitHub/industrialcuttingtools-usa/plan.md).
- [x] **Execution Completed:**
  - [x] 1. Updated `components/layout/header.tsx` (Items 1, 2, 3): TENOFF (10% Off Case Pack Only), cs@ email, REQUEST TRIAL ➔.
  - [x] 2. Updated `components/home/hero-slider.tsx` (Items 4, 5, 6): HUD arrow placement with zero text obstruction, 4-slide ready, DESIGNED WITH SAFETY IN MIND.
  - [x] 3. Updated `components/home/trust-pillars.tsx` (Items 7, 8): Trusted Nationwide and Built for Industry descriptions.
  - [x] 4. Updated `app/page.tsx` (Items 9, 10, 11): Removed eyebrow, updated cut sheet copy, removed "technical" from links.
  - [x] 5. Updated `components/home/industry-grid.tsx` (Items 12, 13, 14, 15, 16): Retail Stores, Warehouses 3PL, Manufacturing, and Construction copy.
  - [x] 6. Updated `components/home/sample-banner.tsx` (Items 19, 22): EQUIP YOUR FACILITY WITH A ICT SAMPLE TRIAL BOX, trial body copy, REQUEST FACILITY SAMPLE BOX ➔ button.
  - [x] 7. Updated `components/layout/footer.tsx` (Items 2, 11, 17, 18, 20, 21): Manufacturer/engineer/designer/distributor bio, removed ISO 9001, removed OSHA workplace link, removed OSHA & FDA badge, updated button to REQUEST TRIAL ➔.
  - [x] 8. Updated other relevant pages (`app/contact/page.tsx`, `app/shop/page.tsx`, `app/cart/page.tsx`, `components/shop/cart-sheet.tsx`, `app/resources/page.tsx`).
  - [x] 9. Verified production build (`npm run build` generated 31/31 routes cleanly).
  - [x] 10. Automated Puppeteer visual verification & full screenshots captured.

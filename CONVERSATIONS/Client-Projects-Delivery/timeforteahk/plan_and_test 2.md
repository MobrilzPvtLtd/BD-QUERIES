# Execution Checklist & Test Plan: Time for Tea HK

## 1. Overview of Client Requirements (Version 1.0)
* **Brand Colors (Image 1)**: Shift from dark charcoal/navy (`#0C2340`) to the existing website's **Royal Cobalt Blue (`#0048BA`)** and warm **Honey Gold (`#D1A345` / `#D0A444`)**.
* **Categories Hierarchy (Image 2)**: Reorganize categories into the client's nested structure:
  - Seasonal (*Pink Ribbon October* / upcoming *Christmas Table Decorations & Tableware*)
  - *Tableware* (*Plates and Tea Cups*, *Placemats*, *Napkin Rings*, *Candles and Holders*)
  - *Table Linen* (*Napkins*, *Tablecloths*)
  - *Mono Teapots and Accessories* (*Teapots*, *Accessories*)
  - *Loose Leaf Tea*
  - *Gifts & Hampers*
* **Image 3 Correction**: Remove inaccurate `"BAUHAUS DESIGN CLASSIC"` / `"Design Museum London"` card on the hero image; replace with verified `"German Engineering Classic"` and `"Mono Germany Partner"`.
* **Category Naming**: Remove all usage of `"Porcelain"` as a category name; use `"Tableware"` instead.

---

## 2. Line-by-Line Execution Checklist (Version 1.0 - Completed)

- [x] **Step 1: Documentation in `README.md`**
  - Document client design specifications, exact color codes, category hierarchy rules, and Mono Filio heritage guidelines.
- [x] **Step 2: Color Palette Realignment (`globals.css`)**
  - Update CSS variables: `--navy-deep` -> `#0048BA`, `--navy-royal` -> `#00358A`, `--navy-midnight` -> `#00225A`.
  - Update Gold variables: `--gold-champagne` -> `#D1A345`, `--gold-dark` -> `#B88A2D`.
  - Re-align button gradients and states for `.btn-luxury-gold`, `.btn-luxury-navy`, `.btn-luxury-outline-light`.
- [x] **Step 3: Header & Navigation Realignment (`Header.tsx` & `MobileNav.tsx`)**
  - Apply Royal Blue (`#0048BA`) header background.
  - Apply warm gold (`#D1A345`) currency selector borders, cart icons, and menu toggles.
- [x] **Step 4: Category Architecture & Taxonomy (`siteConfig.ts` & `shop/page.tsx` & `shop/[category]/page.tsx`)**
  - Update `siteConfig.ts` `shopCategories` list.
  - Update `src/app/shop/page.tsx` category pills (`All Collections`, `Tableware`, `Table Linen`, `Mono Teapots & Accessories`, `Loose Leaf Tea`, `Gift Boxes`, `Seasonal`).
  - Update material filter: replace `"Fine Bone China & Porcelain"` with `"Fine Bone China & Ceramics"`.
  - Update `src/app/shop/[category]/page.tsx` to handle `tableware`, `table-linen`, `teapots-and-accessories`, `tea`, `gift-boxes`, `pinkribbon`, and `christmas`.
- [x] **Step 5: Product Catalog Alignment (`products.ts`)**
  - Verify every product has a clean category name (`Tableware`, `Table Linen`, `Mono Teapots & Accessories`, etc.).
  - Ensure zero instances of category being named "Porcelain".
  - Add Christmas seasonal items.
- [x] **Step 6: Homepage Hero & Department Cards (`page.tsx`)**
  - Correct Image 3 floating badge: replace `"BAUHAUS DESIGN CLASSIC"` with `"German Engineering Classic"`.
  - Update department card 2: from `"Porcelain Tableware"` to `"Tableware: Plates & Decor"`.
- [x] **Step 7: Automated Verification & Testing**
  - Run lint check (`npm run lint`) -> Passed 0 errors.
  - Run production build (`npm run build`) -> Passed with 42/42 static routes exported.
  - Run verification test script inspecting all files for color codes, category names, and badge text -> 9/9 passed.

---

## 3. Automated Test Verification Results (Version 1.0)

```
============================================================
CLIENT DESIGN SPECIFICATIONS & BRAND TEST SUITE (v1.0)
============================================================
 [✓] PASS: Zero legacy colors (#0C2340, #C5A880, #A38458, #16325C) in src/
 [✓] PASS: Zero 'Bauhaus' references in src/ (Image 3 corrected)
 [✓] PASS: Hero floating card has 'German Engineering Classic'
 [✓] PASS: siteConfig.ts correctly specifies 'Tableware'
 [✓] PASS: siteConfig.ts contains NO 'Porcelain' category
 [✓] PASS: siteConfig.ts includes Pink Ribbon October & Christmas Collection (Image 2)
 [✓] PASS: products.ts has products with categorySlug: 'christmas'
 [✓] PASS: /shop/[category] includes 'christmas' in generateStaticParams
 [✓] PASS: globals.css has royal blue #0048BA and honey gold #D1A345

ALL 9 VERIFICATION TESTS PASSED SUCCESSFULLY!

Next.js Build Status:
▲ Next.js 16.4.3 (Turbopack)
✓ Compiled successfully in 1581ms
✓ Finished TypeScript in 1494ms
✓ Generating static pages using 9 workers (42/42) in 437ms
```

---

## 4. Version 2.0 Plan: Category & Subcategory Architecture & Menu Redesign

### User Feedback & Problem Analysis
1. **Menu Layout Issue**:
   - The desktop dropdown was rendered as a crowded box where category description text collided with the adjacent column, and subcategories were presented as awkward tag pills (`[PLATES & TEA CUPS]`) rather than a luxury navigation hierarchy.
2. **Real Subcategories Required**:
   - The original website (`timeforteahk.com` as seen in Image 2) features genuine nested subcategories, not merely descriptive words appended to main categories.
   - Example from Image 2:
     * **TABLEWARE**
       - Plates and Tea Cups
       - Placemats
       - Napkin Rings
       - Candles and Holders
     * **TABLE LINEN**
       - Napkins
       - Tablecloths
     * **MONO TEAPOTS AND ACCESSORIES**
       - Accessories
       - Teapots
     * **LOOSE LEAF TEA**
     * **GIFTS & HAMPERS**
     * **SEASONAL** (Pink Ribbon October, Christmas Collection)
3. **README Documentation Requirement**:
   - The user requested strict adherence to updating `README.md` first and preserving continuous plan versioning in `.md` files.

---

### Step-by-Step Execution Plan (Version 2.0 - Completed)

- [x] **v2.1: Update `README.md`**
  - Add comprehensive Category & Subcategory Architecture specification table.
  - Document query param and routing conventions (`/shop/[category]?sub=[subcategorySlug]`).
  - Add Version History & Changelog (v1.0 & v2.0).

- [x] **v2.2: Establish Centralized Taxonomy in `src/data/categories.ts` & `src/data/siteConfig.ts`**
  - Create `src/data/categories.ts` defining:
    * `Category` interface with `slug`, `name`, `href`, `subcategories: SubCategory[]`.
    * Exact matching for Tableware, Table Linen, Mono Teapots, Tea, Gifts, and Seasonal.
  - Update `siteConfig.ts` to export this canonical taxonomy.

- [x] **v2.3: Product Catalog Subcategory Mapping (`src/data/products.ts`)**
  - Add `subcategory` and `subcategorySlug` to the `Product` TypeScript interface.
  - Assign every product in `PRODUCTS` to its exact subcategory:
    * Tableware: `plates-and-teacups`, `placemats`, `napkin-rings`, `candles-and-holders`.
    * Table Linen: `napkins`, `tablecloths`.
    * Mono: `teapots`, `accessories`.
    * Tea: `single-origin`, `blends`.
    * Gifts: `curated-hampers`, `bespoke-builder`.
    * Seasonal: `charity-collection`, `holiday-decor`, `festive-tablescapes`.

- [x] **v2.4: Redesign Desktop Mega-Menu (`src/components/layout/Header.tsx`)**
  - Eliminate all button/pill tags and overlapping descriptions.
  - Design a spacious, luxurious 3-column navigation layout:
    * Column 1: **TABLEWARE** (Plates & Tea Cups, Placemats, Napkin Rings, Candles & Holders)
    * Column 2: **TABLE LINEN** (Napkins, Tablecloths) & **MONO TEAPOTS & ACCESSORIES** (Teapots, Accessories)
    * Column 3: **LOOSE LEAF TEA**, **GIFTS & HAMPERS**, and **SEASONAL** (Pink Ribbon, Christmas)
  - Every subcategory is a direct clickable link to `/shop/[category]?sub=[slug]`.
  - Elegant gold hover states, clear indentations, generous padding.

- [x] **v2.5: Redesign Mobile Navigation Menu (`src/components/layout/MobileNav.tsx`)**
  - Match Image 2 mobile hierarchy:
    * Tap "Shop" to reveal the list of Main Categories.
    * Under each Main Category, list its indented subcategory links.
    * Tapping a subcategory opens the shop filtered to that subcategory.

- [x] **v2.6: Subcategory Filtering on Shop Pages (`src/app/shop/page.tsx` & `src/app/shop/[category]/page.tsx`)**
  - Enable subcategory filtering via URL query param `?sub=...` with Next.js `useSearchParams()` wrapped in `<Suspense>`.
  - Add subcategory pill filter tabs on `/shop/[category]` and `/shop`:
    * Shows "All [Category]", plus all child subcategories.
    * Clicking any tab filters the visible products immediately.

- [x] **v2.7: Automated Tester & Verification Build**
  - Update Python verification script to test:
    * All products have valid `subcategory` and `subcategorySlug`.
    * Mega-menu links point to valid category and subcategory routes.
    * Zero text overlaps or invalid styles.
  - Run `npm run lint` and `npm run build` to confirm 100% static export success.

---

## 5. Automated Test Verification Results (Version 2.0)

```
============================================================
TIME FOR TEA HK - V2.0 SPECIFICATIONS & TEST SUITE
============================================================
 [✓] PASS: Zero legacy colors (#0C2340, #C5A880, #A38458, #16325C) in src/
 [✓] PASS: Zero 'Bauhaus' references in src/ (Image 3 corrected)
 [✓] PASS: Hero floating card has 'German Engineering Classic'
 [✓] PASS: siteConfig.ts correctly specifies 'Tableware'
 [✓] PASS: siteConfig.ts contains NO 'Porcelain' category
 [✓] PASS: categories.ts has all required subcategories from Image 2
 [✓] PASS: products.ts maps authentic subcategories to catalog items
 [✓] PASS: Header.tsx mega-menu contains clickable subcategory links (?sub=...)
 [✓] PASS: Header.tsx has NO awkward button pills or text collisions
 [✓] PASS: MobileNav.tsx renders hierarchical categories & subcategories (Image 2)
 [✓] PASS: README.md is updated with Version 2.0 Changelog and Subcategories table

ALL 11 VERIFICATION TESTS PASSED SUCCESSFULLY!

Next.js Production Build (Static Export):
▲ Next.js 16.4.3 (Turbopack)
✓ Compiled successfully in 661ms
✓ Finished TypeScript in 1185ms
✓ Generating static pages using 9 workers (44/44) in 257ms
```

---

## 6. Version 3.0 Plan: "White & Blue" Aesthetic Realignment (Replacing "Blue & Blue")

### Client Feedback & Problem Analysis
* **Client's Feedback**:
  > *"Hi! Maybe we should keep this style, white and blue. Instead of blue and blue"*
* **User's Note**:
  > *"I think she like the color tone like IMAGE 1 and not like IMAGE 2"*
* **Comparison Between Uploaded Images**:
  - **IMAGE 2 ("Blue & Blue" - Disliked)**:
    The previous hero section used a solid Royal Blue background (`bg-[#0048BA]` with radial gradient `to-[#00225A]`) positioned directly beneath the Royal Blue header (`#0048BA`). This created a heavy, monochrome solid blue block taking up the entire mobile/desktop screen.
  - **IMAGE 1 ("White & Blue" - Preferred Style)**:
    A crisp Royal Blue header bar at the top, transitioning gracefully into a clean, bright, luxurious **light/white canvas** (`#FAF8F5` / `#FFFFFF`). The content features:
    * Royal Blue serif headings (`text-[#0048BA]`)
    * Warm Honey Gold accents & badges (`#D1A345` / `#B88A2D`)
    * Clean readable charcoal/gray body typography (`#4A4D52` / `#5C5C5C`)
    * Royal Blue CTA button (`bg-[#0048BA] text-white`)
    * High-key teatime imagery with white dinnerware, fine linens, and vibrant gold/citrus tones on white.

---

### Step-by-Step Execution Plan (Version 3.0 - Completed)

- [x] **v3.1: Update `README.md`**
  - Document the "White & Blue" design principle: light backgrounds for content and hero sections, Royal Blue for headers, typography, and primary accents, Warm Gold for tags and buttons.
  - Add Version 3.0 to the Changelog.

- [x] **v3.2: Homepage Hero Section Realignment (`src/app/page.tsx`)**
  - Change the Hero section container from solid royal blue (`bg-[#0048BA] text-white`) to a soft luxury ivory/white canvas (`bg-[#FAF8F5]` with subtle radial lighting).
  - Update H1 headline: Royal Blue serif (`text-[#0048BA] font-serif leading-[1.12] tracking-tight`).
  - Update top badge: `bg-[#0048BA]/10 text-[#0048BA] border-[#0048BA]/20` with Warm Gold Sparkles icon.
  - Update lead paragraph: high-contrast luxury body text (`text-[#4A4D52]`).
  - Update CTA buttons:
    * Primary CTA: `.btn-luxury-navy` (Royal Blue `bg-[#0048BA] text-white hover:bg-[#00358A] shadow-md`).
    * Secondary CTA: `.btn-luxury-outline` (border `#0048BA` text-[#0048BA] hover:bg-[#0048BA] hover:text-white).
  - Update trust badges: `border-t border-[#E8E4DC]`, titles in `text-[#0048BA] font-serif font-semibold`, subtitles in `text-[#6B7280]`.
  - Update right-column Hero Visual & Floating Card:
    * Image container border: `border-[#E8E4DC]` and soft luxury shadow `shadow-2xl`.
    * Floating card: transformed into an elegant frosted white card (`bg-white/95 backdrop-blur-md p-4 rounded-xl border border-[#E8E4DC] shadow-2xl text-left`) with Royal Blue title `text-[#0048BA]`, Gold badge `text-[#B88A2D]`, and Royal Blue action circle.

- [x] **v3.3: Section Polish for Site-Wide "White & Blue" Balance**
  - Section 3 (Mono Filio Spotlight) updated to light canvas `bg-[#FAF8F5] border-y border-[#E8E4DC]` with Royal Blue headings and white feature boxes.
  - Section 7 (Concierge / Helpline Banner) updated to `bg-[#FAF8F5] border border-[#E8E4DC]` with Royal Blue contact typography.
  - All content areas maintain crisp contrast with `#0048BA` header bar.

- [x] **v3.4: Automated Tester & Verification Build**
  - Updated `verify_client_specs.py` with Version 3.0 test assertions:
    * Verify hero section has light background and royal blue H1 text.
    * Verify hero floating card has frosted white styling.
    * Verify 0 legacy colors.
  - Run `npm run lint` and `npm run build` to confirm 100% static export success.

---

## 7. Automated Test Verification Results (Version 3.0)

```
============================================================
TIME FOR TEA HK - V3.0 SPECIFICATIONS & TEST SUITE
============================================================
 [✓] PASS: Zero legacy colors (#0C2340, #C5A880, #A38458, #16325C) in src/
 [✓] PASS: Zero 'Bauhaus' references in src/ (Image 3 corrected)
 [✓] PASS: Hero floating card has 'German Engineering Classic'
 [✓] PASS: siteConfig.ts correctly specifies 'Tableware'
 [✓] PASS: siteConfig.ts contains NO 'Porcelain' category
 [✓] PASS: categories.ts has all required subcategories from Image 2
 [✓] PASS: products.ts maps authentic subcategories to catalog items
 [✓] PASS: Header.tsx mega-menu contains clickable subcategory links (?sub=...)
 [✓] PASS: Header.tsx has NO awkward button pills or text collisions
 [✓] PASS: MobileNav.tsx renders hierarchical categories & subcategories (Image 2)
 [✓] PASS: README.md is updated with Version 3.0 Changelog and Subcategories table
 [✓] PASS: Homepage hero uses light 'White & Blue' aesthetic (#FAF8F5 with #0048BA H1)
 [✓] PASS: Hero floating card uses frosted white luxury card (not solid dark blue)

ALL 13 VERIFICATION TESTS PASSED SUCCESSFULLY!

Next.js Production Build (Static Export):
▲ Next.js 16.4.3 (Turbopack)
✓ Running next.config.ts took 62ms
✓ Compiled successfully in 300ms
✓ Finished TypeScript in 716ms 
✓ Collecting page data using 9 workers in 400ms 
✓ Generating static pages using 9 workers (44/44) in 209ms
✓ Finalizing page optimization in 540ms
All 44 routes prerendered cleanly.
```


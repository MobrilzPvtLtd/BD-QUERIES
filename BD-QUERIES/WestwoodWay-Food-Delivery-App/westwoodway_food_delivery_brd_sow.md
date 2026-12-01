# WestwoodWay — UK Multi-Restaurant Food Delivery Marketplace
## Complete BA, Feasibility, SOW, BRD, FRD, ERD, Wireframes, Dependencies, Tech & Timeline Analysis

**Client / Brand:** WestwoodWay (United Kingdom — Pre-Launch Startup)  
**Conversation ID:** `a8e6199c-0079-452c-8c02-90207a6b2501`  
**Date:** 2026-12-01  
**Document Status:** Pre-Proposal Discovery, Technical Architecture & Scoping Baseline  

---

## 1. Relevance Discovery, Client Intent & Feasibility Reality Check

### 1.1 Relevance to Existing `KRUTKARSHPERSONAL` Knowledge Base
- **Direct Query Match:** **None** — `WestwoodWay` is a **new BD lead** (`#57` in `BD-QUERIES`). Live web and UK company registry searches on `2026-12-01` (`"WestwoodWay"`, `westwoodway.co.uk`, `westwoodway.com`) confirmed there is no existing consumer food delivery website or Play Store app live under this brand yet, so there is no existing storefront to screenshot or reverse-engineer with REA.
- **Cross-Repository Architectural Siblings:**
  - [`BD-QUERIES/Super-App/`](../Super-App/readme.md) — Closest multi-sided food delivery & marketplace blueprint (Customer + Vendor + Driver + Admin flows and Flutter + Laravel/Node stack tradeoffs).
  - [`BD-QUERIES/aurea-plan.com/`](../aurea-plan.com/readme.md) — Restaurant digital menu, ordering, and POS integration boundaries.
  - [`BD-QUERIES/MEP-Maintenance-App-Analysis/`](../MEP-Maintenance-App-Analysis/readme.md) — Live GPS dispatch, push/WebSocket alerts, Stripe Connect split payments, Flutter + Laravel 13/Livewire architecture, and mid-level parallel team bottleneck calibration.
  - [`BD-QUERIES/varnikaindia.com/`](../varnikaindia.com/readme.md) — Modular Phase 1 vs. Phase 2 feature-costing clarity and Flutter + Laravel 13/Livewire implementation.
  - [`BD-QUERIES/AI-E-Commerce-Assistant-Proposal-Planning/`](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) — Multi-tenant merchant catalog isolation and milestone commercial structuring.

### 1.2 What the Client Wants (Extracted from Email Thread)
1. **Business Model:** A **multi-restaurant marketplace** ("platform to facilitate multiple restaurants etc") — like Just Eat, Deliveroo, or Uber Eats — where independent UK restaurants register, publish menus, receive orders, and get paid.
2. **Initial App Scope:** **"Just Android at the moment"** (published to Google Play Store), including **"all the features a normal delivery app would"** (online payments, live order tracking, delivery management, restaurant menus, offers/promos, order notifications).
3. **Geography:** **"Launching all over the UK"** (nationwide postcode coverage, GBP currency, UK payment & food safety compliance).
4. **Immediate Ask:** Best price / quote for building this.

### 1.3 Is This Doable? (Feasibility & Critical Contradictions)
**Yes — 100% doable**, provided we resolve **three critical contradictions** in the client's brief before quoting a fixed price:

1. **Contradiction 1 — "Just Android at the moment" vs. Multi-Restaurant Marketplace:**
   - You **cannot** run a multi-restaurant delivery marketplace with *only* one Android Customer App.
   - At absolute minimum, Phase 1 requires **three connected surfaces**:
     1. **Customer Android App** (Google Play Store) — browsing, cart, checkout, tracking, ratings.
     2. **Restaurant / Vendor Portal** (Web + Tablet-friendly PWA with audio order alerts & optional thermal receipt print) — without this, restaurants cannot accept/reject orders, update prep times, mark items out of stock, or manage UK allergen tags.
     3. **Super Admin Web Dashboard** — without this, WestwoodWay cannot approve restaurants, verify UK hygiene/food business registration, set commission percentages, configure delivery zones, manage promo codes, or resolve refunds/disputes.
   - **And a 4th surface depending on delivery model:** If WestwoodWay recruits its own riders, you also need a **Driver / Delivery Partner Android App** (GPS tracking, order acceptance, navigation, proof of delivery, rider payouts). If restaurants use their **own in-house drivers** (Just Eat Marketplace model) or a **3rd-party courier API** (Stuart / Uber Direct UK), a dedicated Driver App can be deferred or replaced with a simpler status workflow.

2. **Contradiction 2 — "Launching all over the UK" on Day 1:**
   - **Technically doable:** Using UK postcode geocoding (`Postcodes.io` / `Ideal Postcodes` + Google Maps Distance Matrix) and geo-fenced delivery radii (`Haversine` / `PostGIS`), the software works in any UK postcode from Day 1 with zero code changes per city.
   - **Operationally risky:** A two-sided marketplace with zero onboarded restaurants in a customer's postcode shows an empty home screen and burns ad spend. The right approach is **UK-wide postcode support in software + graceful "Not in your area yet / Notify me when restaurants join" capture + phased city-by-city supply onboarding**.

3. **Contradiction 3 — Android-Only in the UK Market:**
   - In the UK, iOS accounts for roughly half of consumer smartphones. Launching Android-only is a valid budget decision for MVP, **provided we build the Android app in Flutter** so that ~90–95% of the codebase is immediately reusable for the iOS App Store release in Phase 2 (instead of paying twice for native Kotlin + Swift).

### 1.4 The Right Approach (Modular Two-Option Strategy)
Instead of guessing whether WestwoodWay runs its own rider fleet or relies on restaurant drivers, we define two clean, production-grade Phase 1 tracks:
- **Track A (Marketplace + Restaurant Self-Delivery — Leanest Launch):** Customer Android App (Flutter) + Restaurant Web/Tablet Portal (Laravel 13 + Livewire 3) + Super Admin Panel (Laravel 13 + Livewire 3 / Filament) + Stripe Connect Express UK split payments + live order status tracking.
- **Track B (Full 3-Sided Marketplace + Own Rider Fleet — Uber Eats / Deliveroo Model):** Everything in Track A **plus** a dedicated **Delivery Partner Android App (Flutter)**, automated nearest-rider dispatch engine, real-time WebSocket rider map tracking, and rider earnings/payout ledger.

---

## 2. Graphify-Style Domain & System Architecture Map

```mermaid
flowchart TB
    subgraph CHANNELS["Client & Partner Surfaces"]
        CUST["Customer Android App\n(Flutter - Play Store)"]
        REST["Restaurant Order & Menu Portal\n(Laravel 13 + Livewire 3 PWA/Web)"]
        DRIVER["Delivery Partner Android App\n(Flutter - Track B / Optional Track A)"]
        ADMIN["WestwoodWay Super Admin Panel\n(Laravel 13 + Livewire 3 / Filament)"]
    end

    subgraph CORE["Central Backend & Real-Time Engine (Laravel 13 API + Reverb + Redis)"]
        AUTH["Auth, OTP & RBAC\n(Sanctum)"]
        GEO["UK Postcode & Radius Matcher\n(Postcodes.io + Spatial Index)"]
        MENU["Menu, Modifiers & 14-Allergen Engine"]
        ORDER["Order State Machine & Commission Split"]
        DISPATCH["Rider Dispatch & Live GPS Stream\n(Laravel Reverb WebSockets)"]
        PROMO["Offers, Vouchers & Loyalty Engine"]
    end

    subgraph UK_EXT["UK Third-Party Services & Compliance"]
        STRIPE["Stripe Connect Express (UK GBP)\nCard / Google Pay / Split Payouts"]
        MAPS["Google Maps Platform\nPlaces, Geocoding, Routes"]
        FSA["UK FSA FHRS Public API\nHygiene Rating Lookup (0-5)"]
        NOTIF["FCM Push + UK SMS OTP (Twilio/Vonage)\n+ Transactional Email (Postmark/SES)"]
    end

    CUST <-->|"HTTPS REST + WebSockets"| AUTH
    CUST <-->|"HTTPS REST"| GEO
    CUST <-->|"HTTPS REST"| MENU
    CUST <-->|"HTTPS REST"| ORDER
    CUST <-->|"Live Map WS"| DISPATCH
    CUST <-->|"HTTPS REST"| PROMO

    REST <-->|"Livewire + Sound Alert WS"| ORDER
    REST <-->|"Livewire"| MENU
    DRIVER <-->|"HTTPS REST + GPS WS"| DISPATCH
    DRIVER <-->|"HTTPS REST"| ORDER
    ADMIN <-->|"Livewire / Filament"| CORE

    GEO <--> MAPS
    DISPATCH <--> MAPS
    ORDER <--> STRIPE
    ADMIN --> FSA
    ORDER --> NOTIF
    DISPATCH --> NOTIF
```

---

## 3. BRD, SOW & Functional / Non-Functional Requirements (FRD / NFR)

### 3.1 Business Requirements Document (BRD) & Statement of Work (SOW)
- **Primary Business Goal:** Enable UK consumers on Android to discover local restaurants by UK postcode, customize meals with full allergen visibility, pay securely in GBP, and track deliveries live, while WestwoodWay earns a configurable commission/service fee per completed order.
- **In-Scope (Phase 1 Core):**
  1. UK postcode discovery, multi-restaurant browsing, search, cuisine filters, ratings, and FSA hygiene badge display.
  2. Restaurant menus with categories, variants/sizes, add-ons/modifiers, prep times, stock toggles, and **UK 14-allergen flags**.
  3. Cart, single-restaurant checkout lock (or clear multi-restaurant restriction), promo/voucher codes, delivery fee calculation (flat, tiered, or distance-based), and service fee.
  4. Online payments via **Stripe Connect Express (GBP)** supporting UK debit/credit cards and Google Pay (3DS2/SCA compliant) with automatic platform commission + restaurant payout split.
  5. Live order lifecycle (`Placed -> Accepted -> Preparing -> Ready -> Out for Delivery -> Delivered / Cancelled`) with FCM push notifications and live map tracking.
  6. Restaurant Web/Tablet Order Desk with loud/repeating new-order chime, prep-time selector, 1-click item out-of-stock toggle, and thermal/PDF kitchen docket print (including allergy notes).
  7. Delivery management: Either **Track A** (restaurant assigns/marks own delivery + customer receives live status/ETA updates) or **Track B** (dedicated Driver Android App with live GPS pin, trip accept/reject, pickup/drop-off OTP or photo proof, and rider payout ledger).
  8. Super Admin Web Panel: Restaurant KYC/onboarding approval, commission & fee rules, UK zone/city rules, promo campaigns, dispute/refund triggers, audit logs, and finance/VAT summary exports.
- **Explicitly Out of Scope in Phase 1 (Available as Phase 2 Add-Ons):**
  - iOS Customer & Driver Apps (Apple App Store — fast follow via Flutter codebase).
  - Customer Web Ordering Storefront (browser checkout).
  - Direct EPOS hardware integrations (e.g., Deliverect, Square, Lightspeed, Clover POS sync).
  - AI dish recommendations, group ordering carts, or grocery/alcohol age-verification flows (Challenge 25 ID scan).

### 3.2 Functional Requirements Summary (FRD)

| Module ID | Module | Key Functional Requirements |
|---|---|---|
| `FR-AUTH` | Identity & UK Postcode Entry | Email/Mobile OTP + Google Sign-In; UK postcode lookup (`SW1A 1AA`) + GPS pin drop; saved addresses (Home/Work) with delivery instructions. |
| `FR-DISC` | UK Discovery & Search | Distance/radius matching (configurable km/miles per restaurant); cuisine filters, sort by ETA/rating/min order; "Open Now / Pre-order" status; empty-zone waitlist capture. |
| `FR-MENU` | Menu, Modifiers & UK Allergens | Item variants (e.g., Regular/Large), required/optional modifier groups, **14 mandatory UK allergen checkboxes**, dietary tags (Vegan, Halal, GF), customer allergy note field persisted to order snapshot. |
| `FR-CART` | Cart, Offers & Pricing | Single-restaurant cart validation; percentage/fixed/free-delivery promo codes; minimum order check; itemized GBP breakdown (Subtotal, Delivery Fee, Service Fee, Discount, Total). |
| `FR-PAY` | UK Payments & Split Ledger | Stripe Connect Express onboarding for restaurants (and drivers in Track B); PaymentIntent with Google Pay & Cards + 3DS2; Destination/Transfer split; full/partial refunds via Admin. |
| `FR-ORD` | Restaurant Order Desk | Real-time incoming order queue with repeating audio alert; configurable auto-reject timeout (e.g., 5 min); accept + prep time (`15/25/40 min`) or reject with reason; thermal/browser receipt print showing allergy warnings prominently. |
| `FR-DEL` | Delivery & Live Tracking | **Track A:** Restaurant marks `Out for Delivery` + optional driver phone/tracking link. **Track B:** Auto/manual dispatch to nearby online drivers -> accept/decline timer -> live GPS streaming via WebSockets -> 4-digit delivery PIN or photo proof. |
| `FR-ADM` | Super Admin & Governance | Restaurant approval queue + FSA FHRS score lookup; global/per-restaurant commission %; city/postcode suspension; review moderation; dispute/refund console; CSV finance exports for UK bookkeeping. |

### 3.3 Non-Functional & UK Regulatory Requirements (NFR)
1. **UK Distance Selling & Natasha's Law Compliance:** Allergen metadata selected by the restaurant and allergy notes entered by the customer must be **immutable-snapshotted** at order placement time (even if the restaurant later edits the menu) and printed on kitchen slips.
2. **UK GDPR & Data Residency:** Store production database in a **UK cloud region** (e.g., AWS `eu-west-2` London or DigitalOcean `LON1`), enforce TLS 1.3, bcrypt/Argon2 password hashing, and in-app **Account Deletion** (required by Google Play Store policy).
3. **Reliability:** Idempotency keys on all payment and order-creation endpoints to prevent double charges on flaky mobile 4G/5G connections; Redis-backed queues for notifications and webhooks.

---

## 4. Data Model & Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS ||--o{ ADDRESSES : saves
    USERS ||--o{ ORDERS : places
    USERS ||--o| RESTAURANTS : owns
    USERS ||--o| DRIVERS : operates_as

    RESTAURANTS ||--o{ MENU_CATEGORIES : organizes
    MENU_CATEGORIES ||--o{ MENU_ITEMS : contains
    MENU_ITEMS ||--o{ MODIFIER_GROUPS : has
    MODIFIER_GROUPS ||--o{ MODIFIER_OPTIONS : offers
    MENU_ITEMS ||--o{ ITEM_ALLERGENS : declares

    RESTAURANTS ||--o{ ORDERS : receives
    ORDERS ||--|{ ORDER_ITEMS : contains
    ORDERS ||--o| PAYMENT_TRANSACTIONS : settled_by
    ORDERS ||--o| DELIVERIES : fulfilled_by
    ORDERS ||--o| REVIEWS : rated_by

    DRIVERS ||--o{ DELIVERIES : executes
    DRIVERS ||--o{ DRIVER_LOCATIONS : streams

    COUPONS ||--o{ ORDERS : applied_to
    RESTAURANTS ||--o{ PAYOUTS : receives

    USERS {
        bigint id PK
        string name
        string email UK
        string phone_uk UK
        enum role "customer|restaurant|driver|admin"
        timestamp phone_verified_at
    }
    ADDRESSES {
        bigint id PK
        bigint user_id FK
        string label
        string address_line1
        string postcode
        decimal lat
        decimal lng
        string delivery_notes
    }
    RESTAURANTS {
        bigint id PK
        bigint owner_user_id FK
        string name
        string slug UK
        string postcode
        decimal lat
        decimal lng
        decimal delivery_radius_miles
        int fhrs_rating
        string stripe_account_id
        decimal commission_rate_pct
        enum delivery_mode "platform_fleet|self_delivery"
        enum status "pending|active|paused|rejected"
    }
    MENU_ITEMS {
        bigint id PK
        bigint category_id FK
        string name
        text description
        int price_pence
        boolean is_available
        boolean is_ppds_prepacked
    }
    ITEM_ALLERGENS {
        bigint id PK
        bigint menu_item_id FK
        enum allergen_code "celery|gluten|crustaceans|eggs|fish|lupin|milk|molluscs|mustard|nuts|peanuts|sesame|soya|sulphites"
    }
    ORDERS {
        bigint id PK
        string order_ref UK
        bigint customer_id FK
        bigint restaurant_id FK
        bigint coupon_id FK
        int subtotal_pence
        int delivery_fee_pence
        int service_fee_pence
        int discount_pence
        int total_pence
        int platform_commission_pence
        text customer_allergy_note
        json address_snapshot
        enum status "placed|accepted|preparing|ready|out_for_delivery|delivered|cancelled"
    }
    ORDER_ITEMS {
        bigint id PK
        bigint order_id FK
        bigint menu_item_id FK
        string item_name_snapshot
        json allergens_snapshot
        json modifiers_snapshot
        int quantity
        int line_total_pence
    }
    DELIVERIES {
        bigint id PK
        bigint order_id FK
        bigint driver_id FK
        enum status "unassigned|offered|assigned|picked_up|arrived|delivered"
        string delivery_pin
        string proof_photo_url
        timestamp delivered_at
    }
    PAYMENT_TRANSACTIONS {
        bigint id PK
        bigint order_id FK
        string stripe_payment_intent_id UK
        int amount_pence
        int application_fee_pence
        enum status "requires_payment|succeeded|refunded|partially_refunded"
    }
```

---

## 5. Low-Fidelity Wireframes (Core Screens)

### 5.1 Customer Android App (Flutter)
```text
+----------------------------------+    +----------------------------------+
| [Pin: SW1A 1AA v]      [Profile] |    | <-  Spice Garden London   (FHRS 5)|
| [ Search restaurants or dishes ] |    | 4.7* (320) | 25-35 min | £1.99 del|
+----------------------------------+    +----------------------------------+
| [All] [Indian] [Burgers] [Pizza] |    | [Mains]  [Sides]  [Drinks]       |
|                                  |    |                                  |
| +-- PROMO BANNER -------------+  |    | Chicken Tikka Masala       £11.50|
| | 20% OFF First UK Order: WW20|  |    | Allergens: Milk, Mustard    [+]  |
| +-----------------------------+  |    |----------------------------------|
|                                  |    | Garlic Naan                 £3.25|
| +-- RESTAURANT CARD ----------+  |    | Allergens: Gluten, Milk     [+]  |
| | [Photo]  25-35 min | £1.99  |  |    |                                  |
| | Spice Garden London  (4.7*) |  |    |                                  |
| | Indian • Halal • FHRS 5     |  |    +----------------------------------+
| +-----------------------------+  |    | [ 2 items | £14.75  View Basket ]|
+----------------------------------+    +----------------------------------+

+----------------------------------+    +----------------------------------+
| <-  Checkout                     |    | <-  Order #WW-4821 Live Tracking |
| Deliver to: 14 Downing Rd, SW1A  |    | [==== MAP: Restaurant -> You ===]|
| Allergy Note: [No peanuts pls  ] |    |   (Rider pin moving live)        |
| Promo Code:   [WW20     ] [Apply]|    +----------------------------------+
|----------------------------------|    | Status: Out for Delivery (12 min)|
| Subtotal                 £14.75  |    | [x] Order Accepted               |
| Delivery Fee              £1.99  |    | [x] Preparing Food               |
| Service Fee               £0.99  |    | [>] Rider on the way (PIN: 4812) |
| Discount (-20%)          -£2.95  |    |                                  |
| TOTAL                    £14.78  |    | [Call Restaurant]  [Help / Issue]|
+----------------------------------+    +----------------------------------+
| [ Pay £14.78 with Google Pay / Card ] |
+----------------------------------+
```

### 5.2 Restaurant Web / Tablet Portal (Livewire 3)
```text
+--------------------------------------------------------------------------+
| WESTWOODWAY PARTNER PORTAL | Spice Garden London | [ONLINE v] | [Sound:ON]|
+--------------------------------------------------------------------------+
| [Live Orders (3)]  [Menu & Allergens]  [Hours & Radius]  [Payouts]       |
+--------------------------------------------------------------------------+
| NEW ORDERS (ALERT!)        | PREPARING (1)        | READY / OUT (1)      |
|----------------------------|----------------------|----------------------|
| #WW-4825  (00:42 elapsed)  | #WW-4821             | #WW-4819             |
| 2x Tikka Masala, 1x Naan   | Prep left: 08 min    | Driver: Sam K.       |
| ALLERGY NOTE: NO PEANUTS   | [Mark Ready]         | Picked up 18:14      |
| Total: £14.78 (PAID)       | [Print Ticket]       |                      |
| Prep: [25 min v]           |                      |                      |
| [ACCEPT]        [REJECT v] |                      |                      |
+--------------------------------------------------------------------------+
```

### 5.3 Delivery Partner Android App (Track B — Flutter)
```text
+----------------------------------+    +----------------------------------+
| [ONLINE (Accepting Jobs)] [Wallet]|   | <-  Active Delivery #WW-4821     |
|----------------------------------|    | Step 2: Deliver to Customer      |
| NEW DELIVERY OFFER (28s left)    |    | 14 Downing Rd, SW1A 1AA          |
| Pickup:  Spice Garden (0.6 mi)   |    | [Open in Google Maps Navigation] |
| Dropoff: SW1A 1AA     (1.8 mi)   |    +----------------------------------+
| Guaranteed Fee:         £4.60    |    | Ask customer for 4-digit PIN:    |
|                                  |    | [ _ ] [ _ ] [ _ ] [ _ ]          |
| [DECLINE]          [ACCEPT JOB]  |    | [Take Doorstep Photo (Optional)] |
+----------------------------------+    | [   COMPLETE DELIVERY (£4.60)  ] |
+----------------------------------+    +----------------------------------+
```

### 5.4 Super Admin Web Panel (Laravel 13 + Filament / Livewire)
```text
+--------------------------------------------------------------------------+
| WESTWOODWAY HQ ADMIN | UK Operations | Orders Today: 412 | GMV: £9,840   |
+--------------------------------------------------------------------------+
| Sidebar: Dashboard | Restaurants (Pending: 6) | Orders | Riders | Promos |
|          Commissions & Zones | Refunds/Disputes | Payouts & VAT Reports  |
+--------------------------------------------------------------------------+
| Pending Restaurant Approvals:                                            |
| Name                 | Postcode | FSA FHRS | Stripe KYC | Action         |
| Bella Pasta Bristol  | BS1 4TR  | 5/5      | Verified   | [Approve][Deny]|
| Curry House Leeds    | LS1 2AB  | Pending  | Incomplete | [Hold / Email] |
+--------------------------------------------------------------------------+
```

---

## 6. Detailed User Breakdown (All 5 User Types)

Below is the practical, developer-ready breakdown for all **5 user types** across the WestwoodWay platform.

---

### 6.1 User Type 1: Guest / Unregistered Visitor (Android App)

#### 1) First-Person Case Scenarios
- **Scenario 1 — First Launch & UK Postcode Entry:** I download the WestwoodWay Android app from Google Play Store and open it without creating an account. The app asks me to grant GPS location permission or type my UK postcode (e.g., `M1 1AE`). I type my postcode, select my street address from the UK address autocomplete list, and tap Confirm.
- **Scenario 2 — Browsing Restaurants & Checking Allergens:** On the home screen, I see restaurants that deliver within my postcode radius, sorted by estimated delivery time, along with cuisine tags, ratings, delivery fee, and FSA food hygiene score. I tap into a restaurant, browse categories, view item prices, customize sizes/add-ons, and read the 14 UK allergen badges on each dish.
- **Scenario 3 — Area With No Restaurants Yet:** If I enter a rural UK postcode where WestwoodWay has not yet onboarded nearby restaurants, I do not hit an error screen. Instead, I see a clear notice ("We are expanding to your postcode soon") and can enter my email/postcode to be notified when local restaurants launch.
- **Scenario 4 — Adding to Basket & Forced Login Gate:** I add two dishes to my basket and tap "Go to Checkout". Because checkout requires a verified contact number, address, and payment method, the app prompts me to sign in or register using my UK mobile number (SMS OTP) or Google Sign-In while keeping my current basket intact.

#### 2) Arrow-Based User Story Flowchart
```text
Open Android App -> Allow GPS or Enter UK Postcode -> Select Exact UK Street Address -> View Nearby Restaurants or Empty-Zone Waitlist -> Open Restaurant Menu -> Inspect Item Details Modifiers and Allergens -> Add Items to Basket -> Tap Checkout -> Prompted for UK Mobile OTP or Google Sign-In -> Convert to Registered Customer With Basket Preserved
```

#### 3) Assumptions & Success Criteria
- **Assumptions:**
  - Guests can browse all restaurants, menus, prices, and delivery fees without logging in to minimize Play Store drop-off.
  - Guests cannot apply single-use personal promo codes, place orders, or save permanent addresses until authenticated.
- **Success Criteria:**
  - Postcode-to-restaurant-list load time is under 1.5 seconds on 4G.
  - Basket contents added as a guest survive OTP registration/login 100% of the time without resetting.

#### 4) Final Dependencies (User Type 1)
| Dependency | Provided By |
|---|---|
| Google Maps Platform API key (Places Autocomplete, Geocoding) | Client |
| UK Postcode lookup service (`Postcodes.io` free tier or `Ideal Postcodes` paid key) | Client / Development Team |
| Google Play Store developer account & app branding (logo, colors, splash screen) | Client |
| Android Guest browsing UI, local cart persistence, and API integration | Development Team |

---

### 6.2 User Type 2: Registered Customer (Android App)

#### 1) First-Person Case Scenarios
- **Scenario 1 — Registration & Saved Addresses:** I verify my `+44` UK mobile number via a 6-digit SMS OTP (or Google Sign-In), enter my full name and email, and save multiple delivery addresses ("Home", "Office") with flat/buzzer instructions.
- **Scenario 2 — Building Cart, Allergy Note & Promo Code:** I pick a restaurant, customize a meal (required spice level + optional extra dip), add it to my basket, type a specific allergy note ("Severe peanut allergy — please keep separate"), and apply a promo code (`WW20`). The app recalculates Subtotal, Delivery Fee, Service Fee, Discount, and Total in GBP.
- **Scenario 3 — Online Checkout (Google Pay / Card):** I tap "Pay Now", review the allergen confirmation prompt, and pay in GBP using Google Pay or a saved debit/credit card via Stripe (completing 3D Secure biometric bank approval if prompted). My order is created only after payment authorization succeeds.
- **Scenario 4 — Live Order Tracking & Notifications:** I receive push notifications as my order moves from `Placed` to `Accepted (25 mins)` to `Preparing` to `Out for Delivery`. When out for delivery, I open the live tracking screen to see the driver's pin moving toward my address (Track B) or updated ETA/status (Track A) plus my 4-digit handover PIN.
- **Scenario 5 — Rating, Reorder & Support Issue:** After delivery, I rate the food and delivery experience (1–5 stars + comment), can 1-tap "Reorder" from Order History, or tap "Report an Issue" (missing item / cold food / late delivery) with a photo upload to raise a refund/support ticket.

#### 2) Arrow-Based User Story Flowchart
```text
Login via UK SMS OTP or Google -> Select Saved UK Address -> Choose Restaurant and Customize Dishes -> Enter Allergy Note and Apply Promo Code -> Review GBP Breakdown -> Confirm Allergen Notice -> Pay via Stripe Card or Google Pay with 3DS2 -> Receive Order Confirmation and Push Updates -> Track Live Order Status and Map Pin -> Provide Handover PIN on Arrival -> Rate Order or Submit Support Ticket or Reorder
```

#### 3) Assumptions & Success Criteria
- **Assumptions:**
  - Single-restaurant-per-order rule applies (adding an item from Restaurant B prompts to clear Restaurant A's cart).
  - Cash on Delivery (COD) is disabled by default in Phase 1 to prevent fake orders and cash-reconciliation fraud across UK riders (configurable later if client wants).
  - Customers can delete their own account inside App Settings per Google Play Store data-deletion rules.
- **Success Criteria:**
  - Zero duplicate orders or double charges during payment retries (enforced via Stripe idempotency keys).
  - Push notification delivery within 3 seconds of every restaurant/driver status change.
  - 100% of customer allergy notes appear on both the Restaurant Portal screen and printed docket.

#### 4) Final Dependencies (User Type 2)
| Dependency | Provided By |
|---|---|
| UK Stripe Connect account & GBP merchant verification (for Cards + Google Pay) | Client |
| UK SMS OTP provider account & Sender ID / DLT-equivalent UK registration (`Twilio` or `Vonage`) | Client |
| Firebase project (`FCM`) for Android push notifications | Client / Development Team |
| Transactional email provider (`Postmark` / `AWS SES`) for GBP VAT/order receipts | Client |
| Flutter Android customer app, Stripe SDK integration, WebSocket listener, and backend APIs | Development Team |

---

### 6.3 User Type 3: Restaurant Owner / Kitchen Manager (Web / Tablet Portal)

#### 1) First-Person Case Scenarios
- **Scenario 1 — Onboarding & UK Compliance Setup:** I visit the WestwoodWay Partner Portal on my browser, submit my restaurant name, UK address/postcode, opening hours, delivery radius (or self-delivery fees), Local Authority food business registration details, and FSA Food Hygiene Rating, and complete my Stripe Connect Express bank payout onboarding (KYC) so I can receive weekly/daily payouts.
- **Scenario 2 — Menu & 14-Allergen Management:** Once approved by WestwoodWay Admin, I build my menu categories, upload dish photos, set prices in GBP, configure required options/add-ons, and check off every applicable allergen from the UK 14-allergen checklist for each dish. During a busy Friday rush, I can toggle a sold-out dish "Off for Today" with one tap.
- **Scenario 3 — Live Incoming Order Alert & Acceptance:** When a customer pays for an order, my kitchen tablet/browser plays a loud repeating chime and flashes a card in the "New Orders" column showing items, modifiers, and a highlighted red **Allergy Note** banner. I select a prep time (`20 mins`) and click **Accept** (or **Reject** with a reason like "Kitchen Closing / Out of Stock", which triggers an automatic refund to the customer).
- **Scenario 4 — Preparation, Thermal Docket & Handover:** I click **Print Kitchen Ticket** to print an itemized slip showing the customer's allergy note, mark the order **Ready for Pickup** (notifying the rider in Track B, or clicking **Out for Delivery** -> **Delivered** in Track A), and view my daily/weekly sales and payout ledger.

#### 2) Arrow-Based User Story Flowchart
```text
Register Restaurant on Partner Web Portal -> Submit UK Address FSA Details and Menu -> Complete Stripe Connect Express Bank KYC -> Wait for Super Admin Approval -> Go Online in Kitchen Portal -> Receive Repeating Sound Alert on Paid Order -> Review Items and Allergy Banner -> Accept With Prep Time or Reject With Auto-Refund -> Print Kitchen Ticket -> Mark Food Ready -> Hand Over to Rider or Self-Deliver -> Track Daily Sales and Stripe Payouts
```

#### 3) Assumptions & Success Criteria
- **Assumptions:**
  - Phase 1 uses a **responsive Web / Tablet PWA Portal** (works on any Android tablet, iPad, or kitchen PC Chrome browser without Play Store installation delays; thermal printing uses standard browser print / Star/Epson WebPRNT-compatible HTML docket layout).
  - If a restaurant does not accept or reject an incoming order within `5 minutes` (configurable), the system auto-cancels the order, releases/refunds the payment, and notifies the customer to avoid silent dead orders.
- **Success Criteria:**
  - Order appears on the Restaurant Portal within 2 seconds of payment confirmation with audible alert.
  - 100% of menu items require explicit allergen selection (or explicit "None of the 14 allergens") before publishing.

#### 4) Final Dependencies (User Type 3)
| Dependency | Provided By |
|---|---|
| Stripe Connect Express platform approval (so sub-merchants can onboard UK bank accounts) | Client |
| UK Food Standards Agency (`FSA FHRS`) public API access (no key required; rate/terms compliance) | Third-Party Service |
| Restaurant onboarding terms, commission agreement & privacy policy text | Client |
| Laravel 13 + Livewire 3 Partner Web Portal, WebSocket sound alerts, and thermal print view | Development Team |

---

### 6.4 User Type 4: Delivery Partner / Rider (Android Driver App — Track B, or Restaurant-Managed in Track A)

#### 1) First-Person Case Scenarios
- **Scenario 1 — Rider Signup & Document Verification (Track B):** I download the WestwoodWay Driver Android app, register with my UK mobile number, upload my Right-to-Work / UK ID, vehicle type (bicycle, e-bike, scooter, or car), Hire & Reward motor insurance (if motorized), and complete Stripe Connect Express payout setup. Once Admin approves me, my account becomes active.
- **Scenario 2 — Going Online & Accepting a Job:** I toggle my status to **Online**, allowing background GPS tracking. When a nearby restaurant has an order nearing pickup readiness, my app rings with a 30-second countdown offer showing pickup restaurant, drop-off postcode area, distance, and guaranteed delivery payout in GBP. I tap **Accept**.
- **Scenario 3 — Pickup, Navigation & Proof of Delivery:** I tap "Navigate to Restaurant" (launches Google Maps), arrive, confirm pickup code/order number, and tap **Picked Up**. My live GPS streams to the customer's tracking map while I navigate to the customer's postcode. At the door, I enter the customer's **4-digit Delivery PIN** (or take a doorstep photo for contactless drop-off) and tap **Complete Delivery**, crediting the delivery fee to my rider earnings ledger.

#### 2) Arrow-Based User Story Flowchart
```text
Register in Driver Android App -> Upload UK ID Vehicle and Insurance Docs -> Complete Payout Onboarding -> Wait for Admin Approval -> Toggle Status Online -> Stream Background GPS -> Receive 30-Second Delivery Offer -> Accept Job -> Navigate to Restaurant -> Confirm Order Pickup -> Navigate to Customer Address -> Verify 4-Digit Delivery PIN or Photo Proof -> Mark Delivered -> Credit Fee to Rider Earnings Ledger
```

#### 3) Assumptions & Success Criteria
- **Assumptions:**
  - **Track B only:** Required if WestwoodWay manages its own gig-economy rider fleet. If **Track A (Restaurant Self-Delivery)** is chosen, this app is excluded from Phase 1 and replaced by restaurant-controlled status updates (`Out for Delivery` -> `Delivered`).
  - Under UK law, drivers using mopeds/cars require **Hire & Reward** food-delivery insurance; WestwoodWay Admin manually verifies uploaded insurance PDFs/images before activating motorized riders.
- **Success Criteria:**
  - Live GPS location updates reach the customer's map every 5–10 seconds while on an active delivery without draining battery excessively.
  - Zero orders stuck in "Accepted" without a rider: unaccepted offers cascade automatically to the next nearest rider after 30 seconds, or alert Admin after 3 failed dispatch attempts.

#### 4) Final Dependencies (User Type 4 — Track B Only)
| Dependency | Provided By |
|---|---|
| Decision confirming Track B (Platform Fleet) vs. Track A (Restaurant Self-Delivery) | Client |
| Google Maps Directions / Navigation intent & distance matrix API | Client |
| Background location & foreground service Play Store policy declaration (Play Console form) | Client / Development Team |
| Flutter Driver Android App, dispatch matching queue, and GPS WebSocket pipeline | Development Team |

---

### 6.5 User Type 5: Super Admin (WestwoodWay Operations & Finance — Web Panel)

#### 1) First-Person Case Scenarios
- **Scenario 1 — Restaurant & Rider Vetting:** I log into the WestwoodWay Admin Panel with 2FA enabled. I open the "Pending Approvals" queue, check a newly registered restaurant's address, verify its FSA hygiene score via the built-in lookup, review its menu/allergen completeness, assign its commission percentage (e.g., `15%`), and click **Approve** so it goes live immediately.
- **Scenario 2 — UK Zone, Delivery Fee & Commission Configuration:** I configure platform-wide service fees (e.g., `£0.99`), base delivery fees or per-mile distance tiers, and enable/disable specific UK postcode prefixes or cities as operations expand across the UK.
- **Scenario 3 — Live Order Intervention & Refunds:** On the Live Operations Monitor, I filter orders that have been waiting >10 minutes without restaurant acceptance or rider assignment. If a customer raises a support ticket for missing items, I inspect the order snapshot and Stripe payment record, then trigger a full or partial GBP refund directly from the Admin Panel.
- **Scenario 4 — Campaigns & Financial Reporting:** I create a UK-wide or city-specific launch promo code (`WESTWOOD20`, max 1 redemption per user, min spend `£15`, budget cap `£2,000`), and at month-end I export CSV/Excel ledgers showing Gross Merchandise Value (GMV), platform commission revenue, restaurant payouts, and VAT breakdown for UK accounting.

#### 2) Arrow-Based User Story Flowchart
```text
Login to Super Admin Web Panel With 2FA -> Review Pending Restaurant and Rider Applications -> Verify FSA Hygiene Score and UK Docs -> Set Commission Rate and Approve Partner -> Configure Delivery Fees and UK Postcode Rules -> Monitor Live Orders and Stalled Alerts -> Resolve Customer Tickets and Trigger Stripe Refunds -> Create Promo Campaigns -> Export Monthly GMV Commission and Payout Reports
```

#### 3) Assumptions & Success Criteria
- **Assumptions:**
  - Super Admin supports role sub-permissions (Operations Support vs. Finance Admin vs. Owner) so support staff cannot alter platform commission rules or payout bank configs.
  - All admin refunds, commission edits, and restaurant suspensions are recorded in an immutable audit log.
- **Success Criteria:**
  - Admin can approve a restaurant, issue a partial refund, or pause a faulty restaurant in under 30 seconds.
  - Financial payout totals reconcile 1:1 with Stripe Connect Dashboard transfer logs.

#### 4) Final Dependencies (User Type 5)
| Dependency | Provided By |
|---|---|
| UK cloud hosting account (`AWS eu-west-2 London` or `DigitalOcean LON1`) & domain (`westwoodway.co.uk`) | Client |
| Platform commission %, service fee rules, and refund policy rules | Client |
| Legal pages (UK Terms of Service, Privacy Policy, Cookie Policy, Restaurant Partner Agreement) | Client |
| Laravel 13 + Livewire 3 / Filament Super Admin dashboard, audit logs, and CSV finance exports | Development Team |

---

### 6.6 Master Final Dependencies Ledger (Consolidated)

| Dependency | Provided By |
|---|---|
| Business model confirmation: Platform-managed riders (Track B) vs. Restaurant self-delivery (Track A) | Client |
| UK domain (`westwoodway.co.uk`) & UK-region cloud hosting (`AWS eu-west-2` / `DigitalOcean LON1`) | Client |
| Google Play Console developer account + brand assets (logo, color palette, store graphics) | Client |
| UK Stripe Connect platform account (GBP, Cards, Google Pay, Express sub-merchant onboarding) | Client |
| Google Maps Platform billing account & API keys (Places, Geocoding, Maps SDK, Distance Matrix) | Client |
| UK SMS OTP gateway account (`Twilio` or `Vonage`) + Transactional Email (`Postmark` / `AWS SES`) | Client |
| Legal terms, UK GDPR privacy policy, allergen disclaimer, and commission/refund rules | Client |
| UK Postcode lookup (`Postcodes.io` / `Ideal Postcodes`) & FSA FHRS hygiene rating API | Third-Party Service |
| Firebase Cloud Messaging (`FCM`) setup & Google Play data-safety / location declarations | Development Team & Client |
| UI/UX wireframes, Figma screens, Flutter Android App(s), Laravel 13 API, Livewire Portals, QA & Play Store submission | Development Team |

---

## 7. Platform & Technology Stack Recommendation (With Contradictions)

### 7.1 Recommended Platform Per User Type

| User Type | Recommended Platform (Phase 1) | Why This Platform (Practical Reasoning) |
|---|---|---|
| **Guest & Registered Customer** | **Android Mobile App (Google Play Store)** | Explicitly requested by client; best UX for GPS postcode detection, Google Pay checkout, and live map push notifications. |
| **Restaurant Owner / Kitchen** | **Responsive Web Portal / Tablet PWA** | **Contradiction check:** Building a separate native Android Restaurant App adds unnecessary Play Store review cycles and locks out restaurants that use an iPad, laptop, or Windows EPOS PC at the counter. A Web/Tablet PWA runs on *any* kitchen screen immediately and supports audio alerts + receipt printing. |
| **Delivery Partner / Rider** | **Android Mobile App (Track B)** *(or omitted/Web link in Track A)* | Riders need background GPS tracking while the screen is locked and 1-tap navigation on handlebars/dashboards — only a mobile app handles background GPS reliably. |
| **Super Admin (WestwoodWay HQ)** | **Desktop Web Admin Panel** | High-density tables, restaurant KYC verification, refund tools, and financial CSV exports belong on a desktop web panel, never a mobile app. |

### 7.2 Technology Stack Evaluation: Flutter vs. Laravel 13 + Livewire vs. React/Next + Node.js

1. **Mobile App(s) — Flutter (Strongly Recommended):**
   - **Why Flutter first:** Even though WestwoodWay asked for *"Just Android at the moment"*, launching an Android-only food delivery app in the UK (where iOS holds roughly half the consumer market) means iOS will inevitably be Phase 2. Using **Flutter** gives native-grade Android performance (Google Maps, background location, Google Pay, FCM) **and** preserves ~90–95% of the codebase for a rapid Phase 2 iOS launch. Building in pure Kotlin would force the client to pay twice later.

2. **Backend API + Portals — Laravel 13 + Livewire 3 / Filament (Recommended Over React/Next + Node for This Team):**
   - **Why Laravel 13 + Livewire 3 (+ Laravel Reverb + Redis + PostgreSQL/PostGIS or MySQL 8):**
     - Look at the team constraint: **only 1 Frontend/Backend developer** is building the entire backend API, database, Stripe Connect split-payment webhooks, UK postcode/radius search, Restaurant Order Portal, AND Super Admin Dashboard.
     - With **Laravel 13 + Livewire 3 + Filament**, that single full-stack developer gets built-in auth/RBAC (Sanctum), queue workers (Horizon/Redis), native WebSockets (**Laravel Reverb** for live kitchen order chimes and live rider map updates), and rapid reactive admin/restaurant UI without maintaining 3 separate JS repositories (Node API + React Admin + React Restaurant Portal).
   - **When React/Next + Node.js (NestJS/Express) would be better (and why we contradict it for Phase 1):**
     - **Next.js + Node.js** is the better choice *only* if WestwoodWay wants a **public SEO-indexed web food-ordering site** (`westwoodway.co.uk/london/spice-garden` competing on Google Search) alongside the Android app, **OR** if the team has separate dedicated React and Node engineers. With 1 mid-level Frontend/Backend engineer and an Android-first app scope, forcing Next.js + Node + two separate React portals will easily add **15–25 extra working days** of API wiring, state boilerplate, and auth duplication with zero user-facing benefit in Phase 1.
   - **Optional Lightweight Landing Site:** A clean 1-page marketing site (`westwoodway.co.uk` with "Download on Google Play" + "Register Your Restaurant" link to the Laravel Portal) can be served directly by Laravel/Blade or a static page in 2–3 days.

---

## 8. Approximate Timeline in Working Days (Parallel Mid-Level Team)

**Team Provided:**
- `1x` Mid-Level Frontend & Backend Developer (Laravel 13 + Livewire 3 + APIs + WebSockets)
- `1x` Mid-Level Mobile App Developer (Flutter — Android)
- `1x` Part-Time QA Tester
- `1x` Part-Time Project Manager

### 8.1 Team Bottleneck Reality Check (Contradiction)
- **Critical Bottleneck #1 — Single Full-Stack Developer:** Because 1 developer must build the entire Backend API *and* the Restaurant Web Portal *and* the Super Admin Panel, the Flutter developer will be blocked whenever APIs/webhooks lag unless Sprint 1 locks the OpenAPI contract and mock payloads upfront.
- **Critical Bottleneck #2 — Missing Dedicated UI/UX Designer:** The team list has **no UI/UX designer**! Mid-level developers designing food-delivery UI from scratch without approved Figma screens will waste 7–10 days on rework. We assume either Figma UI is designed in Week 1–2 (by a designer or structured component kit) before heavy Flutter coding, or an extra buffer is added.
- **Critical Bottleneck #3 — Track A vs. Track B:** A 1-app build (Customer Android only, restaurant self-delivery) is completely different in duration from a 2-app build (Customer Android + Driver Android + live GPS dispatch).

### 8.2 Phase-by-Phase Working-Day Breakdown

#### Option A — Lean Marketplace MVP (Track A: Restaurant Self-Delivery, No Driver App)
**Total Parallel Duration:** **58–65 Working Days (~12–13 Calendar Weeks)**

| Sprint / Phase | Working Days | Backend/Web Dev (Laravel 13 + Livewire) | Mobile Dev (Flutter Android) | PT QA & PT PM |
|---|---:|---|---|---|
| **1. Discovery, DB Schema, API Contract & UI Kit** | Days 1–8 (8d) | ERD, PostGIS/geo schema, Laravel 13 setup, Sanctum + OTP scaffolding, API spec | Flutter project setup, theme/UI kit, Postcode & Auth screens (mocked API) | Scope freeze, UK compliance checklist, test plan |
| **2. Core Discovery, Menus, Allergens & Partner Portal** | Days 9–24 (16d) | Restaurant onboarding, FSA lookup, Menu/Modifiers/14-Allergen CRUD, UK radius search APIs | Home discovery, search/filters, Restaurant menu, modifier bottom sheets, allergen badges, Cart | API tests, allergen & modifier edge-case test cases |
| **3. Stripe Connect UK, Checkout & Live Order Desk** | Days 25–42 (18d) | Stripe Connect Express split payments, Google Pay intent, Promo engine, Livewire Kitchen Order Desk + sound alerts + docket print | Checkout, promo apply, Stripe/Google Pay 3DS2 flow, Order history, Push notifications (`FCM`) | Payment failure/3DS2/refund matrix testing |
| **4. Super Admin Panel, Self-Delivery Status & Hardening** | Days 43–52 (10d) | Filament/Livewire Super Admin (approvals, commissions, zones, refunds, CSV finance reports), self-delivery status WS | Live order status timeline, ratings/reviews, support issue upload, Play Store account-deletion flow | Full E2E integration testing across App + Restaurant + Admin |
| **5. UAT, Bug Fixes & Play Store Closed/Prod Release** | Days 53–62 (10d) | Load/security checks, UK server deploy (`eu-west-2`), production Stripe/SMS keys | Play Store build (`AAB`), Data Safety declarations, closed testing track (Google's 14-day/12-tester rule for new accounts!) | Regression suite, UAT sign-off, release checklist |

> **Important Google Play Store Note:** If WestwoodWay registers a brand-new *personal* Google Play Developer account instead of a verified *Organization (UK Ltd)* account, Google enforces a mandatory 14-day closed test with 12+ testers before production release. Advising WestwoodWay to register a **D-U-N-S verified Organization Play Console account** avoids this delay!

#### Option B — Full 3-Sided Marketplace (Track B: Adds Dedicated Flutter Driver Android App & Live Dispatch)
**Total Parallel Duration:** **78–90 Working Days (~16–18 Calendar Weeks)**
- **Why +20–25 Working Days?** Adds:
  - Backend: Automated nearest-rider dispatch state machine, 30s cascade offer timers, Laravel Reverb WebSocket GPS ingestion, rider KYC document approvals, and rider payout ledger (`+10–12 days` for the single backend dev).
  - Flutter Dev: Entire **Driver Android App** (online/offline foreground location service, offer countdown ringtone, Google Maps turn-by-turn intent, pickup/4-digit PIN/photo proof, wallet history) + Customer live-moving-map pin (`+14–16 days` for the single Flutter dev).
  - QA: Physical multi-device GPS/battery/network-drop field testing (`+4–5 days`).

---

## 9. Clarifications, Gaps & Suggestions Before Proceeding

Before sending a locked fixed-price quote or starting SOW drafting, we need clarity on **8 critical gaps**:

### Questions for the Client (WestwoodWay)
1. **Delivery Fleet Model (Biggest Cost & Timeline Driver):** Will restaurants deliver orders using their own drivers initially (like Just Eat Marketplace), or is WestwoodWay recruiting and managing its own courier fleet across the UK (requiring a dedicated Driver Android App + live GPS dispatch)?
2. **Restaurant Order Acceptance:** Are you happy with a tablet/browser-based **Restaurant Web Portal** (works on any Android tablet, iPad, or counter laptop with sound alerts & receipt printing), or do you also require a dedicated Google Play Store app for restaurants?
3. **Revenue & Fee Model:** Will WestwoodWay charge restaurants a % commission per order, a flat monthly subscription, or both — plus a customer service/delivery fee?
4. **Online Payments & Payouts:** Are you comfortable using **Stripe Connect (UK)** so card/Google Pay payments split automatically between WestwoodWay and each restaurant (eliminating manual bank transfers and FCA money-handling risk)?
5. **Initial Launch Footprint vs. UK-Wide:** While we will build UK-wide postcode support from Day 1, which UK cities/regions are you onboarding restaurants in first, and do you want a "Notify me when WestwoodWay launches in your postcode" fallback?
6. **Public Website:** Do you also need a marketing/partner-onboarding website (`westwoodway.co.uk`) for Play Store links and restaurant sign-ups, or do you already have one?

### Internal Clarifications / Suggestions for Our Team (Ashu / BD)
1. **UI/UX Design Allocation:** Confirm whether a part-time UI/UX designer (10–12 days in Month 1) is included in the quote — relying on mid-level devs for consumer food-app UI design usually hurts conversion and slows Sprint 1–2.
2. **Play Store Account Type:** Confirm the client has (or will register) a **UK Limited Company (`D-U-N-S` verified) Google Play Organization account** early so Play Store launch isn't stalled by personal-account closed-testing rules.
3. **Portfolio / Pricing Framing:** Because the client explicitly asked *"So what would the best price for that be thx"* without confirming delivery fleet vs. restaurant self-delivery, **do not guess a single lowball number**. Present why a marketplace needs the Customer App + Restaurant Portal + Admin Panel (+ optional Driver workflow), ask the 5 tight scope questions below, and offer to send the exact **timeline & cost proposal** as soon as they confirm.

---

## 10. Recommended Client Email Reply (Ready to Send)

> **Note:** Follows instruction *not* to pitch a meeting; instead clarifies the required marketplace components and asks the key scope questions so we can provide the exact timeline, cost, and formal proposal immediately upon reply.

---

**Subject:** Re: WestwoodWay Food Delivery App — Scope Clarification for Accurate Pricing

Hi [Client Name],

Thank you for confirming those details — a UK-wide multi-restaurant marketplace is an exciting model, and it is definitely something we can build end-to-end for WestwoodWay.

Before I share our best fixed price and exact timeline, there is one important structural point I want to flag upfront so there are no surprises later:

Even if you launch with **only an Android Customer App on the Google Play Store** initially, a multi-restaurant marketplace still requires two supporting portals behind the scenes to operate:
1. **Customer Android App (Google Play Store)** — UK postcode discovery, menus with UK allergen indicators, offers/promo codes, Google Pay / card checkout, live order tracking, notifications, and reviews. *(We recommend building this in **Flutter** so when you expand to **iOS** later, ~90% of the code is already reusable.)*
2. **Restaurant Partner Portal (Web / Tablet-friendly)** — so your partner restaurants can log in on any tablet or counter screen, manage their menus/stock/prices, receive loud real-time order alerts, print kitchen tickets, and accept/update orders.
3. **WestwoodWay Super Admin Dashboard (Web)** — so your team can approve UK restaurants, set commission rates, configure delivery fees/zones, manage promo codes, handle refunds, and track payouts.

To give you an accurate cost and timeline tailored to how you plan to operate, could you quickly confirm these **5 points**?

1. **Delivery Model:** Will restaurants deliver orders using **their own drivers** initially (restaurant self-delivery), or will WestwoodWay manage its **own UK rider fleet** (which requires adding a dedicated **Driver Android App** with live GPS dispatch and rider payouts)?
2. **Restaurant Interface:** Is a browser/tablet-based **Restaurant Web Portal** (with sound alerts and receipt printing) good for your partner restaurants, or do you want a separate Android app on the Play Store for restaurants as well?
3. **Payments & Split Payouts:** Are you happy to use **Stripe Connect (UK)** so customer Card / Google Pay payments automatically split your platform commission and each restaurant's payout?
4. **UK Launch Rollout:** We will engineer the backend to support **all UK postcodes** from Day 1, with a "Coming soon to your postcode" waitlist capture for areas without restaurants yet. Will you also need a simple **landing website** for restaurant sign-ups and app download links?
5. **Revenue Model:** Will you charge restaurants a **percentage commission per order**, a **monthly subscription**, or both (alongside a customer service/delivery fee)?

Once you confirm these points, I will send over a clear **timeline, exact cost breakdown, and a formal proposal** tailored to WestwoodWay's launch scope.

Best regards,  
[Your Name]  
[Title / Company]

---

## 11. Client Dispatch Status (`2026-12-01`)
- **Status:** Clarification & Architecture Framing Email Queued / Sent (`2026-12-01`)
- **Summary of Sent Positioning:**
  - Confirmed feasibility of a UK-wide multi-restaurant food delivery marketplace starting with a Google Play Store Android Customer App (recommended in **Flutter** for ~90% iOS Phase 2 reuse).
  - Flagged mandatory supporting portals required alongside the Customer App: **Restaurant Partner Portal** (Web/Tablet PWA) and **WestwoodWay Super Admin Dashboard** (Web).
  - Requested confirmation on **5 scope locks** before issuing fixed cost & formal proposal: (1) Delivery Model (Track A Restaurant Self-Delivery vs. Track B WestwoodWay Rider Fleet + Driver Android App), (2) Restaurant Web/Tablet Portal vs. Restaurant Android App, (3) Stripe Connect UK GBP split payouts, (4) UK-wide postcode support + optional landing website, and (5) Revenue model (commission % vs. subscription vs. hybrid).
  - Baseline parallel mid-level team estimates held internally pending reply: **Track A (`58–65` working days)** vs. **Track B (`78–90` working days)**.


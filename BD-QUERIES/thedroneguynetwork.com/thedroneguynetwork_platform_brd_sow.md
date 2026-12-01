# The Drone Guy Network | Geoff Aquino Photography — Comprehensive BA, SOW, BRD, FRD, Technical Architecture & Client Proposal Analysis

**Document Version:** `v1.0.0` (2026-12-01)  
**Target Domain:** `https://www.thedroneguynetwork.com/`  
**Client:** Geoff Aquino — CEO & Chief Remote Pilot (*The Drone Guy Network* | *Geoff Aquino Photography*)  
**Location / Market:** Noosa, Sunshine Coast, Brisbane, Gold Coast & Queensland, Australia (plus worldwide fine art print sales)  
**Sales Owner:** Aatish Roy (`sales@mobrilz.com`) / Divya (`divya.yadav@iphoneappdevelopers.info`) — Mobrilz Private Limited  

---

## 1. Repository Relevance & Executive Feasibility Verdict

### 1.1 Relevance in `KRUTKARSHPERSONAL`
- **Classification:** Brand-new BD Query **`#58`** (`BD-QUERIES/thedroneguynetwork.com/`). No prior folder or transcript existed in `BD-QUERIES/` or `CONVERSATIONS/`.
- **Sibling Patterns in Repository:**
  - [`BD-QUERIES/paulhamilton.com/`](../paulhamilton.com/readme.md) (`W12`): Wix/Roomvu-to-WordPress migration, zero-downtime DNS/email preservation, and locking strict fixed-price deliverables.
  - [`BD-QUERIES/Kiran-Raja-Website-Automation/`](../Kiran-Raja-Website-Automation/readme.md) (`W9`): WordPress + booking calendar + automated form/email workflows for a solo founder brand.
  - [`BD-QUERIES/leslierouder.com/`](../leslierouder.com/readme.md) (`W4`): Fixed-price WordPress personal brand redesign.
  - [`BD-QUERIES/Aotearoa-Ethnic-Communities-Trust/`](../Aotearoa-Ethnic-Communities-Trust/readme.md) (`W8`): ANZ-region WordPress modernization and Accessibility Statement compliance.
  - [`CONVERSATIONS/Client-Projects-Delivery/polavida/`](../../CONVERSATIONS/Client-Projects-Delivery/polavida/readme.md): Tourism/experience showcase & event discovery layout patterns.
  - [`CONVERSATIONS/Design-And-UI/Mobrilz-Website-Redesign-And-Animation/`](../../CONVERSATIONS/Design-And-UI/Mobrilz-Website-Redesign-And-Animation/readme.md): Dark cinematic visual direction and lightweight CSS/SVG animation patterns.

### 1.2 What Does the Client Want?
Geoff Aquino wants to replace his broken Wix site with a **dual-brand commercial media, Australian tourism, fine art showcase, and self-service real estate booking platform** built on **WordPress** (no paid page builders, full ownership, unrestricted admin access, 30-day post-launch support, recorded training, zero downtime to his Wix-managed Google Workspace email `geoffaquino@thedroneguynetwork.com`), integrating his existing free/external platforms (**Cal.com**, **Tally.so**, **Rexby**, **Pixieset**, **360° virtual tour embeds**, **YouTube / Instagram / Facebook**), with an **electric blue lightning + midnight navy/black cinematic aesthetic**, local Queensland SEO, Wix 301 redirects, and **AUD $600** fixed pricing split into 3 milestones (`$180 / $240 / $180`).

### 1.3 Is This Doable? (Honest Contradiction & Commercial Reality Check)
> **CRITICAL COMMERCIAL CONTRADICTION FOR MOBRILZ:**
> **NO — the full 19-point specification Geoff sent on Dec 1 (4:48 PM) is NOT commercially viable as a bespoke build at AUD $600 (~USD $390 / ~INR 33,000).**

Look at the scope inflation inside the email chain:
1. **Aatish's Initial Offer (6:34 PM — AUD $600, 2 milestones $300/$300):** Covered a streamlined 9-item brochure/portfolio WordPress site (1 homepage redesign, built-in portfolio/video gallery, ~5 service pages, 1 quote form, trust section, broken link fixes, basic SEO + GA, Wix migration, short training).
2. **Geoff's Counter (8:32 PM — offered AUD $450, expanded to 10 blocks):** Added 12 service pages, Explore Australia + operator affiliate landing pages with click tracking, Cal.com, Tally, Rexby, Pixieset, future revenue hooks, 3 milestones (`30/40/30`), and Wix email migration guarantees.
3. **Aatish's Reply (8:44 PM — held AUD $600):** Agreed to keep AUD $600 *"by building on your existing platforms instead of duplicating them"* — asking if Geoff had embeds/APIs.
4. **Geoff's Latest Email (4:48 PM — 19-Section Enterprise SOW at AUD $600):** Now expects **2–3 homepage design mock-ups before dev**, dual-brand integration, custom animated electric-blue lightning UI, **12 dedicated commercial service pages**, **Real Estate landing page + self-service fixed-price package/extras/surcharge calculator + booking portal + private gallery links + 360° embed**, **Explore Australia hub + individual operator/destination landing pages + affiliate link click tracking**, **Pixieset curated showcase + private gallery links**, **Clients & Partners directory + Case Studies**, **Featured In media page**, **Blog/News**, **FAQ**, **Bio Links page (`/links`)**, **Downloadable Media Kit**, **Newsletter**, **Local SEO across 5 QLD locations + Schema + 301 redirects + GA4/GSC conversion tracking**, **recorded video training**, **Google Workspace email preservation**, and **3 milestones (`$180 / $240 / $180`)**.

**Real Effort vs. Price Math:**
- Delivering all 19 sections properly in custom-polished WordPress takes **~18–24 working days** (~140–190 hrs). Even at Mobrilz's quoted `$12 USD/hr` (`~AUD $18.50/hr`), that is **AUD $2,600–$3,500** of engineering/design labor.
- **How to Make It Doable Without Losing Money (The Right Approach):**
  We MUST either:
  - **Path 1 — Lock a Strict "AUD $600 Core Launch Architecture" (Template + Third-Party Embed Strategy):**
    - Use a **free, ultra-fast native WordPress Block Theme** (e.g., **Blocksy Free** or **Kadence Free** + native Gutenberg Blocks — zero paid builders, zero Elementor bloat).
    - **1 tailored homepage design concept** (with 2 revision rounds) derived directly from his existing electric-blue lightning + white drone logo branding — **not** 3 completely separate custom mockups.
    - **8–10 Core Pages + Reusable Custom Post Type (CPT) Templates:** Instead of hand-designing 30+ unique static pages, build **1 reusable Service Template** (populating up to 5–6 flagship services at launch, or all 12 using uniform structured blocks if copy/media is supplied verbatim), **1 Project/Case Study CPT**, **1 Experience/Operator CPT** (with free click-tracking slugs via *Pretty Links Free* / *Redirection*), and **1 Client/Media Logo CPT**.
    - **Real Estate Fixed-Price Calculator & Booking Portal at $0/month:** Do **NOT** build custom WordPress calculator/booking PHP plugins! Use **Tally.so (Free Tier)** conditional logic + live price calculation fields (standalone service + package + extras + travel zone surcharge = auto-calculated Total AUD) that **automatically redirects on submit to Cal.com (Free Tier)** with pre-filled booking details (name, email, selected package/total, property address, access notes).
  - **Path 2 — Present a Clean 2-Tier Choice to the Client:**
    - **Option A — Core Launch Package (AUD $600):** Fits the AUD $600 budget with explicit page limits, 1 homepage concept (+2 revisions), reusable CPT templates, Tally+Cal.com Real Estate portal, and external embeds/links.
    - **Option B — Full Turnkey Expanded Scope (AUD $1,400–$1,600) or Phase 2 Add-on (AUD $800):** Includes 2–3 original homepage concepts, custom bespoke layouts for all 12 services, pre-populated destination/operator landing pages, custom-styled Real Estate WP calculator UI, and full legacy copywriting/media optimization.

---

## 2. Live Reverse-Engineering & Platform Integration Audit (`2026-12-01`)

| Target / Platform | Verified Live Findings (`obscura` / `dig` / `whois` / `curl`) | Integration Capability (Verified) | Recommended Implementation (Zero-Subscription) |
|---|---|---|---|
| **Current Site** (`www.thedroneguynetwork.com`) | Hosted on **Wix** (`static.wixstatic.com`). Header has white drone logo + electric blue lightning banner ([`thedroneguynetwork_wix_home.png`](thedroneguynetwork_wix_home.png)). Body layout is broken (large black voids, misplaced aerial resort photo). Nav items (`Portfolio`, `Instagram`, `Video Gallery`) self-loop to `/`. Exposed Wix system pages (`/file-share`, `/notifications`, `/members`). Footer links `/blank` (Privacy), `/blank-1` (Accessibility), and shows `© 2035`. | Full export/rebuild required; Wix `pages-sitemap.xml` lists `/`, `/file-share`, `/blank`, `/blank-1` + 2 portfolio URLs (`/portfolio-collections/my-portfolio/travel-guides`, `/portfolio-collections/my-portfolio/turquoise-coastline-aerials`). | Rebuild cleanly on WordPress. Add `301` redirects from all 6 Wix URLs to their new WordPress equivalents to preserve existing search equity. |
| **DNS / Registrar / Email** (`thedroneguynetwork.com`) | **Registrar:** `Wix.com Ltd.` (Expires `2027-08-02`, `clientTransferProhibited`). **NS:** `ns10/11.wixdns.net`. **MX:** Google Workspace (`aspmx.l.google.com.`, `alt1..alt4`). **TXT:** Google verification + `v=spf1 include:_spf.google.com ~all`. **DKIM:** `google._domainkey` active. **DMARC:** `v=DMARC1; p=none;`. | Cancelling *only* the Wix Website Premium plan does **not** delete the domain or Google Workspace, **but** Wix acts as Workspace billing reseller. | Keep DNS on Wix DNS (or clone all MX/SPF/DKIM/DMARC/TXT records to Cloudflare Free first). Change **only** `@` A-record and `www` CNAME to WP host. Verify Workspace billing stays decoupled/active before cancelling Wix Website plan. |
| **Pixieset** (`thedroneguynetwork.pixieset.com`) | Live store ("Bring Australia Home") with 6 collections (`Wrecks and Relics 2025`, `K'gari`, `Whale Watching`, `Noosa`, `Lady Musgrave Island`, `Tangalooma Wrecks`) ([`thedroneguynetwork_pixieset.png`](thedroneguynetwork_pixieset.png)). Also reveals Facebook (`geoffrey.aquino`) & LinkedIn (`geoff-aquino-b3407a189`). | **NO public API** and **NO official iframe embed widget** (forcing an iframe breaks mobile responsiveness & password-protected gallery cookies). | Curate optimized WebP preview galleries in WordPress with prominent **"Shop Fine Art Prints"** buttons deep-linking to each Pixieset collection + a **"Client Gallery Access"** button to Pixieset. |
| **Rexby** (`rexby.com/geoffaquino/australia/things-to-do`) | Live *"Queensland Coast: Local's Ultimate Guide"* — **78 Spots**, 7 itineraries, interactive map, consultation & travel tips tabs. | **NO public API** and **NO official iframe embed widget**. | Build a native WordPress **Explore Australia** showcase + Destination/Operator CPT cards with direct CTAs to the Rexby guide, itineraries, and map. |
| **Cal.com** (`cal.com`) | Not yet embedded on current site; client already uses it for another business. | **Individuals Plan = $0/month (Free Forever)** — unlimited event types, Google Calendar sync, automated email/SMS reminders, reschedule/cancel links, native HTML/JS inline & popup embed, URL query pre-fill. | Embed Cal.com booking widget cleanly into `/book` and Real Estate portal. (Note: Free tier carries subtle Cal.com badge; Teams `$12–$15/mo` removes branding). |
| **Tally.so** (`tally.so`) | Client currently building enquiry/booking forms in Tally. | **Free Plan = $0/month** — unlimited forms & submissions, conditional logic, **calculated price fields**, file uploads (10MB), Google Sheets/webhook sync, native iframe/popup embed, redirect-on-submit with URL parameters. | Embed Tally forms for General Quote Request, Sponsorship/Partnerships, and the **Real Estate Pricing Calculator -> Cal.com handoff**. |
| **Socials** (`@geoffaquino`, `@thedroneguynetwork`, YouTube, FB) | `@geoffaquino` (primary IG), `@thedroneguynetwork` (secondary IG + YouTube + Threads), `facebook.com/geoffrey.aquino`. | **Instagram Basic Display API was deprecated by Meta (Dec 2024).** Graph API requires Business/Creator token refreshes & paid plugins (e.g., Smash Balloon Pro) for reliable multi-account reels. | Use **native YouTube embeds (`lite-youtube` facade)**, official selective IG/FB post embeds or curated WP showcase grid + an **editable Audience & Reach Stats block** in WP Admin (zero API, zero paid plugins). |
| **Media Features** (`tangalooma.com`, Tourism Australia Reel) | Verified live Tangalooma 2025 feature article & Tourism Australia IG Reel `DK6tVxUS2YO`. | Direct external links + screenshots/thumbnails + quote excerpts. | Dedicated **Featured In** CPT/page + homepage "As Featured By" strip linking to original articles/Reels. |

---

## 3. Graphify System, Brand & Ecosystem Map

```mermaid
flowchart TB
    subgraph BRAND["Unified Dual-Brand Identity (Midnight #050814 + Electric Blue Lightning CSS/SVG)"]
        B1["The Drone Guy Network (Primary Commercial Brand)"]
        B2["Geoff Aquino Photography (Creative & Fine Art Identity)"]
    end

    subgraph WP["WordPress Core Platform (Blocksy/Kadence Free + Native Gutenberg + Lightweight CPTs)"]
        HOME["Homepage (Compressed Video Hero + Dual Logos + Featured Media + Clients)"]
        SRV["12 Commercial Services (Hub + CPT/Template Pages)"]
        PORT["Commercial Photo & Video Portfolio + Case Studies"]
        EXP["Explore Australia Hub + Operator/Destination CPTs + Affiliate Click Tracker"]
        RE["Real Estate & Property Marketing Landing Page + 360° Tour Iframe Embeds"]
        PRINTS["Bring Australia Home (Curated Fine Art Showcase)"]
        TRUST["About Me + Our Clients + Featured In Media + Blog + FAQ + Legal"]
        LINKS["/links (Mobile Social Bio Links Page)"]
    end

    subgraph EXT["Zero-Subscription External SaaS Ecosystem"]
        TALLY["Tally.so Free (Quote Form + Real Estate Package/Extras/Travel Calculator)"]
        CAL["Cal.com Free (Slot Availability, Calendar Sync, Reminders, Reschedule)"]
        PIX["Pixieset (Print Checkout, Fulfilment & Password-Protected Client Galleries)"]
        REX["Rexby (Queensland 78-Spot Travel Guide & Itineraries)"]
        YT["YouTube / Vimeo Facade (4K Showreels & Property Videos)"]
        TOUR["360° Tour Providers (Matterport / Kuula / CloudPano Iframes)"]
        SOC["IG @geoffaquino + @thedroneguynetwork + FB + LinkedIn"]
    end

    subgraph INFRA["Infrastructure & Email Continuity"]
        DNS["Wix DNS / Cloudflare Free (MX/SPF/DKIM/DMARC Preserved)"]
        GW["Google Workspace (geoffaquino@thedroneguynetwork.com)"]
        GA["GA4 + Google Search Console + Conversion Events"]
    end

    BRAND --> WP
    RE --> TALLY
    TALLY -->|"Pre-filled Query Params on Submit"| CAL
    SRV --> TALLY
    SRV --> CAL
    RE --> TOUR
    RE -->|"Client Deliverable Links"| PIX
    PRINTS -->|"Shop Fine Art Prints / Private Galleries"| PIX
    EXP -->|"View Full Map & Itineraries"| REX
    PORT --> YT
    HOME --> SOC
    WP --> GA
    DNS --> WP
    DNS --> GW
```

---

## 4. Business Requirements Document (BRD) & Scope Matrix (SOW)

### 4.1 Business Objectives
1. Consolidate **The Drone Guy Network** (primary commercial/aviation/tourism/real estate arm) and **Geoff Aquino Photography** (personal creative/fine art/creator identity) under one high-converting dark-cinematic WordPress site.
2. Replace the broken Wix layout without interrupting **Google Workspace email** (`geoffaquino@thedroneguynetwork.com`) or losing search rankings.
3. Convert visitors across 4 revenue funnels:
   - **B2B Commercial Shoots** (Tourism, Resorts, Marine, Aviation, Brands) via Tally Quote + Cal.com Consultation.
   - **Self-Service Real Estate & Airbnb Marketing** via transparent fixed pricing + Tally Calculator + Cal.com slot booking.
   - **Tourism Affiliate & Referral Partnerships** via Explore Australia operator landing pages + tracked links + Rexby guide traffic.
   - **Fine Art Prints & Licensing** via Pixieset storefront + future stock/voucher readiness.
4. Keep recurring software/plugin subscriptions at **$0/month** beyond hosting, domain, and Google Workspace.

### 4.2 Scope Matrix: Launch (Phase 1) vs. Future-Ready Architectural Hooks

| Requirement Area | Core Launch Scope (Fits AUD $600 w/ Strict Guardrails) | Full Expanded Scope (AUD $1,400–$1,600) | Future Activation Hooks (Built-In Ready, Not Activated Now) |
|---|---|---|---|
| **Homepage & Visuals** | **1** bespoke dark navy/black + electric blue lightning CSS/SVG homepage concept (+2 revision rounds), compressed hero video loop + dual logos. | **2–3** distinct homepage mockup concepts before build + extra polish rounds. | Seasonal campaign banners / hero video swaps via WP Customizer. |
| **Commercial Services (12)** | 1 Commercial Services Hub + 1 reusable Service Template populated with **up to 6 core services** (client supplies copy/media) + structured overview cards for remaining 6 (client can clone template anytime). | All **12 dedicated individual pages** fully built, copy-formatted, and populated at launch. | Stock footage licensing catalog / instant download tags. |
| **Portfolio & Case Studies** | Categorised Portfolio Grid + Project Case Study CPT template (4–6 launch projects populated). | 12+ populated case studies with video reels and before/after sliders. | Filterable Stock Footage Licensing library. |
| **Real Estate Portal** | Dedicated Real Estate landing page + **Tally.so Free Calculator** (package + extras + travel surcharge + live total) handing off to **Cal.com Free** booking slot + generic 360° iframe field + Pixieset private gallery links. | Custom-coded native WordPress interactive pricing calculator UI synced directly via Cal.com API + custom property delivery portal page. | Stripe/WooCommerce instant deposit checkout on booking. |
| **Explore Australia & Affiliates** | Explore Australia hub + Rexby showcase + **1 reusable Operator/Destination CPT template** (3–5 launch entries populated) + free click-tracking slugs (*Pretty Links* / *Redirection*). | 15–20 pre-built destination/operator landing pages + custom affiliate UTM dashboard. | Paid Sponsored Experience badges, digital PDF guides, WooCommerce gift vouchers. |
| **Fine Art Prints (Pixieset)** | Curated Fine Art gallery grid on WP linking to all 6 Pixieset collections + Client Gallery Login link. | Custom collection sync cards + dynamic gallery filtering. | Native WooCommerce print checkout if ever migrating off Pixieset. |
| **Clients, Media & Content** | Our Clients/Partners section (CPT), Featured In media page (Tangalooma, Tourism Australia, Courier-Mail), About Me, FAQ, Blog/News, Media Kit PDF download, `/links` bio page, Newsletter (free MailerLite/Brevo/WP embed), Privacy/Terms/Accessibility. | Full press kit microsite + 5 formatted launch blog posts + interactive media carousel. | Dedicated sponsor/media-partner portal. |
| **SEO, Analytics & Migration** | RankMath/Yoast Free, Local QLD SEO metadata (Noosa, Sunshine Coast, Brisbane, Gold Coast, QLD), Schema (`LocalBusiness` + `Person`), XML sitemap, GA4 + GSC + click/form conversion events, 301 redirects from all 6 Wix URLs, zero-downtime DNS cutover. | Full keyword copywriting across 25+ pages + deep technical Schema per service/tour. | Server-side conversion API / ad pixel retargeting. |
| **Training & Support** | Recorded Loom/screen-share walkthrough videos + written handover SOP + 30 days post-launch bug/support warranty. | Live 1-on-1 training workshop + recorded library + 30 days support. | Optional ad-hoc hourly support or quarterly care retainer. |

### 4.3 Transparent Ongoing Costs Breakdown (AUD, Paid Directly by Client)

| Cost Item | Recommended Option | Year 1 Cost (AUD) | Renewal Cost (AUD) | Storage / Bandwidth / Limits & Notes |
|---|---|---|---|---|
| **WordPress Hosting** | **VentraIP Australia** (Sydney servers, LiteSpeed, cPanel, free SSL, daily backups) — *or* Hostinger Business WP | **~AUD $222/yr** (~$18.50/mo) *(Hostinger intro ~AUD $60–$95/yr)* | **~AUD $222/yr** *(VentraIP flat renewal; Hostinger jumps ~2–3x to AUD $180–$260/yr)* | 10–100 GB NVMe SSD; **Important:** Host full 4K videos on YouTube (free unlimited) & serve compressed WebP images + 1 compressed `<5MB` hero loop so hosting storage/bandwidth is never bottlenecked. |
| **Domain Renewal (`.com`)** | Existing at **Wix.com Ltd.** (or transfer to Cloudflare Registrar / VentraIP) | Paid until **2027-08-02** | **~AUD $18–$30/yr** *(Wix renewal is ~USD $15–$17 / ~AUD $25/yr; Cloudflare at-cost ~AUD $16/yr)* | Keep domain lock on; renew annually. |
| **Business Email** | Existing **Google Workspace** (`geoffaquino@thedroneguynetwork.com`) | Already active | **~AUD $10–$14.25/user/mo** (~AUD $120–$171/yr) | Purchased via Wix reseller currently; must stay active or be decoupled directly to Google Billing before cancelling Wix Website plan. |
| **WordPress Theme & Plugins** | Blocksy/Kadence Free, RankMath/Yoast Free, ACF/Pods Free, Redirection/Pretty Links Free, LiteSpeed Cache, Wordfence Free, UpdraftPlus Free | **AUD $0** | **AUD $0** | Zero mandatory paid page builders or recurring plugin licenses. |
| **Booking & Forms** | **Cal.com** (Individuals) + **Tally.so** (Free) | **AUD $0** | **AUD $0** | Unlimited forms/submissions & bookings. Only optional upgrade: Cal.com Teams (~AUD $18–$23/mo) or Tally Pro (~AUD $37/mo) if white-labeling badges later. |
| **External Store & Guides** | **Pixieset** + **Rexby** | Existing plans (**$0 extra**) | Existing plans | Unchanged from current setup. |
| **Post-Launch Support** | Mobrilz 30-day warranty included; optional post-30-day support | **AUD $0** (30 days) | Optional **AUD $25–$40/hr** ad-hoc (no mandatory retainer) | Client has full admin control to self-manage. |

### 4.4 Zero-Downtime Wix Migration & Email Protection Runbook
1. **Pre-Cutover Audit (Done):** Confirmed `thedroneguynetwork.com` is registered with Wix (`expires 2027-08-02`), uses `ns10/11.wixdns.net`, and routes mail via Google Workspace (`aspmx.l.google.com` + SPF + `google._domainkey` DKIM + DMARC).
2. **Build on Staging Subdomain / Temp URL:** Develop and test 100% of WordPress on Mobrilz staging server (`staging...` or temporary host URL) — zero impact to live Wix site or email.
3. **Google Workspace Billing Safety Check (Client Action with Wix Support):** Before touching the Wix Website plan, confirm in Wix Billing -> Subscriptions that **Google Workspace Mailbox** and **Domain Registration** are separate active subscriptions (or ask Wix Support to decouple Google Workspace billing directly to Google Admin).
4. **DNS Cutover (Zero Email Touch):**
   - Option A (Simplest): Keep nameservers on Wix DNS (`ns10/11.wixdns.net`) and update **only** the `A` record (`@`) and `CNAME` (`www`) to the new Australian WordPress host IP. MX, SPF, DKIM, and DMARC records remain untouched!
   - Option B (If moving DNS to Cloudflare Free): Export/copy every single `MX`, `TXT` (`SPF`, `google-site-verification`, `google._domainkey`), and `DMARC` record into Cloudflare *first*, verify with `dig`, then switch nameservers.
5. **SSL & 301 Verification:** Issue Let's Encrypt SSL on WordPress host, test all 6 Wix legacy URL redirects, send/receive test emails to `geoffaquino@thedroneguynetwork.com` from external Gmail/Outlook, and verify SPF/DKIM pass headers.
6. **Cancel Wix Website Plan Last:** Only after 48–72 hours of verified stability, cancel **only** the Wix Website Premium Plan (leaving Domain + Workspace Mailbox active).

---

## 5. Functional Requirements Document (FRD)

- **FR-01 Dual-Brand Header & Identity System:** Display primary *The Drone Guy Network* logo and secondary *Geoff Aquino Photography* badge/lockup harmoniously on dark `#050814` / `#0A1128` surfaces with lightweight CSS/SVG electric blue lightning (`#00D4FF` / `#2563EB`) glow effects that honor `prefers-reduced-motion` and never flash rapidly.
- **FR-02 Media-Optimized Hero & Galleries:** Hero supports compressed silent MP4/WebM background loop (`<5MB` with poster image fallback) + bold white headline + dual CTAs (`Book Now` -> Cal.com / Real Estate Portal, `Request a Quote` -> Tally). Portfolio supports category filters (Aerial, Tourism, Marine, Aviation, Real Estate, Weddings/Events) and YouTube facade video embeds.
- **FR-03 Commercial Services Architecture (12 Categories):** Dedicated Services Hub + structured CPT/page template supporting hero photo/video, scope deliverables, past project showcase, FAQ, and service-specific Quote/Book CTA.
- **FR-04 Real Estate Self-Service Fixed-Price Booking Flow:** Dedicated `/real-estate-photography/` landing page displaying fixed packages, standalone services, optional add-ons, travel zone surcharges, embedded 360° virtual tour demo iframe, embedded Tally.so interactive price-calculator form (auto-calculating Total AUD), automatic redirect/handoff to Cal.com time-slot selection, automated email confirmations/reminders, and link to Pixieset private client gallery portal.
- **FR-05 Explore Australia & Affiliate Tracking:** Dedicated `/explore-australia/` hub showcasing Queensland experiences (8 categories), linking to Rexby (`78 Spots`), plus reusable Operator/Destination CPT landing pages (`/explore/<slug>/`) with operator bio, gallery/video, direct booking link, and tracked `/go/<partner-slug>` redirect links logging click counts and GA4 outbound events.
- **FR-06 Fine Art Prints (Pixieset Bridge):** `/fine-art-prints/` page showcasing curated landscape/marine/aerial collections with `Shop Fine Art Prints` CTAs opening `thedroneguynetwork.pixieset.com/<collection>` and a `Client Gallery Login` button.
- **FR-07 Credibility & Social Proof Modules:** Editable WordPress CPTs for `Clients & Partners` (logos, testimonials, case studies) and `Featured In` (Tangalooma, Tourism Australia, Courier-Mail press cards), plus an editable `Social Reach & Campaigns` stats block highlighting `@geoffaquino` (primary), `@thedroneguynetwork` (secondary), Facebook, and YouTube.
- **FR-08 Supporting Pages & Conversion Tools:** `/about/` (pilot qualifications/story), `/bio-links/` (`/links` mobile-first link-in-bio page), `/media-kit/` (or PDF download button), `/blog/`, `/faq/`, floating WhatsApp button (`https://wa.me/61433546626`), Newsletter signup, and Legal pages (`/privacy-policy/`, `/terms-and-conditions/`, `/accessibility-statement/`).
- **FR-09 SEO, Performance & Security:** RankMath/Yoast SEO metadata targeting Noosa, Sunshine Coast, Brisbane, Gold Coast, Queensland; `LocalBusiness` & `Person` Schema; XML sitemap; 301 redirects for Wix URLs; GA4 + GSC + Tally/Cal.com/Affiliate conversion tracking; Wordfence security + anti-spam + UpdraftPlus automated backups.

---

## 6. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    WP_USER ||--o{ SERVICE_PAGE : manages
    WP_USER ||--o{ PORTFOLIO_PROJECT : publishes
    WP_USER ||--o{ EXPERIENCE_LANDING : publishes
    WP_USER ||--o{ CLIENT_PARTNER : manages
    WP_USER ||--o{ MEDIA_FEATURE : manages

    SERVICE_PAGE {
        bigint id PK
        string slug UK
        string title
        string brand_focus
        text summary
        string video_url
        string cta_type
        string tally_form_url
        string cal_event_slug
    }

    PORTFOLIO_PROJECT {
        bigint id PK
        string slug UK
        string title
        string category
        string location_qld
        string media_type
        string youtube_id
        string pixieset_url
        string tour_360_embed_url
        bigint client_id FK
    }

    EXPERIENCE_LANDING {
        bigint id PK
        string slug UK
        string title
        string category
        string region
        string operator_name
        string rexby_spot_url
        bigint affiliate_link_id FK
        string video_url
    }

    AFFILIATE_LINK {
        bigint id PK
        string short_slug UK
        string destination_url
        string partner_name
        int click_count
        datetime last_clicked_at
    }

    EXPERIENCE_LANDING ||--o| AFFILIATE_LINK : routes_via

    CLIENT_PARTNER {
        bigint id PK
        string name
        string sector
        string logo_url
        text testimonial
        boolean show_on_homepage
    }

    MEDIA_FEATURE {
        bigint id PK
        string outlet_name
        string title
        string external_url
        date published_date
        boolean show_on_homepage
    }

    REAL_ESTATE_PACKAGE {
        bigint id PK
        string name
        decimal base_price_aud
        text inclusions
        string tally_option_code
        boolean is_active
    }
```
*(Note: Booking submissions, form entries, print orders, and travel guide checkouts live inside external SaaS databases — **Tally.so**, **Cal.com**, **Pixieset**, and **Rexby** — keeping WordPress lean, GDPR/Australian-Privacy-Act safe, and $0/month in plugin overhead.)*

---

## 7. Wireframes (Low-Fidelity Structural Layouts)

### 7.1 Dual-Brand Cinematic Homepage (`/` — Desktop)
```text
+-----------------------------------------------------------------------------------+
| [Logo: The Drone Guy Network]  [By Geoff Aquino Photography]                      |
| Nav: Services | Portfolio | Real Estate | Explore Australia | Prints | About | CTA|
|                                              [Request a Quote]  [Book Now]        |
+-----------------------------------------------------------------------------------+
|  (Deep Midnight Navy #050814 + Subtle CSS Electric Blue Lightning Glow Backdrop)   |
|                    [Compressed Aerial Queensland Video Loop]                      |
|                                                                                   |
|         ELEVATE YOUR VISUAL STORY — COMMERCIAL AERIAL & TOURISM MEDIA             |
|    Noosa, Sunshine Coast, Brisbane, Gold Coast & Great Barrier Reef               |
|         [Request Commercial Quote]   [Real Estate Instant Booking]                |
+-----------------------------------------------------------------------------------+
| AS FEATURED IN: [Tourism Australia] [Tangalooma Island Resort] [The Courier-Mail] |
| TRUSTED BY:     [Partner Logo 1]    [Partner Logo 2]           [Partner Logo 3]   |
+-----------------------------------------------------------------------------------+
| TWO BRANDS, ONE VISION                                                            |
| [Card: Commercial Media & Drone Ops]      [Card: Geoff Aquino Fine Art & Travel]  |
+-----------------------------------------------------------------------------------+
| FEATURED COMMERCIAL SERVICES (Tourism | Marine | Aviation | Real Estate | Brands) |
| [Card 1]        [Card 2]        [Card 3]        [Card 4]        [View All 12 ->]  |
+-----------------------------------------------------------------------------------+
| EXPLORE AUSTRALIA (Rexby 78-Spot Guide)   | BRING AUSTRALIA HOME (Pixieset)       |
| [Whale Watching] [Reef] [Helicopter]      | [Fine Art Grid] [Shop Prints ->]      |
+-----------------------------------------------------------------------------------+
| SOCIAL REACH & CREATOR STATS (@geoffaquino Primary | @thedroneguynetwork | YT | FB|
+-----------------------------------------------------------------------------------+
| Footer: Logos | QLD Local SEO Areas | Privacy | Terms | Accessibility | © 2026    |
|                                                       [Floating WhatsApp Button]  |
+-----------------------------------------------------------------------------------+
```

### 7.2 Real Estate Photography & Self-Service Booking Portal (`/real-estate-photography/`)
```text
+-----------------------------------------------------------------------------------+
| HERO: REAL ESTATE PHOTOGRAPHY, AERIAL DRONE, FLOOR PLANS & 360 VIRTUAL TOURS      |
|       Fixed Transparent Pricing — Book Your Shoot Online in 2 Minutes             |
+-----------------------------------------------------------------------------------+
| INTERACTIVE 360 VIRTUAL TOUR DEMO (Responsive Provider-Agnostic Iframe)           |
| [Matterport / Kuula / CloudPano Embed]       [Sample Private Client Gallery ->]   |
+-----------------------------------------------------------------------------------+
| FIXED-PRICE PACKAGES & EXTRAS SUMMARY TABLE                                       |
| [Essential Photo + Drone $X]  [Luxury Video + 360 $Y]  [Airbnb Showcase $Z]       |
| Add-Ons: Floor Plan (+$) | Twilight (+$) | Social Reel (+$) | Travel Zone (+$)    |
+-----------------------------------------------------------------------------------+
| STEP 1: CONFIGURE SHOOT & CALCULATE TOTAL (Embedded Tally.so Free Calculator)     |
|  - Select Standalone / Package  [Dropdown]                                        |
|  - Check Optional Extras        [Checkboxes]                                      |
|  - Select Service Region / Zone [Sunshine Coast $0 | Brisbane +$X | Gold Coast +$Y|
|  - LIVE CALCULATED TOTAL: AUD $XXX (excl./incl. GST note)                         |
|  - Property Address, Bedroom Count, Access/Lockbox Notes, Agent Contact           |
|  [Continue to Pick Date & Time ->]  (Auto-redirects w/ URL params to Step 2)      |
+-----------------------------------------------------------------------------------+
| STEP 2: PICK DATE & TIME SLOT (Embedded Cal.com Free Scheduler)                   |
|  - Calendar Date Picker + Available Slots -> Instant Email Confirmation + ICS     |
+-----------------------------------------------------------------------------------+
```

### 7.3 Explore Australia & Operator Landing Page (`/explore-australia/` & `/explore/<operator>/`)
```text
+-----------------------------------------------------------------------------------+
| EXPLORE AUSTRALIA — CURATED BY GEOFF AQUINO (78+ Queensland Locations)            |
| Filter: [All] [Whale Watching] [Dolphins] [Helicopter] [Barrier Reef] [Resorts]   |
+-----------------------------------------------------------------------------------+
| [Card: Tangalooma Wrecks]   [Card: Lady Musgrave Reef]   [Card: Noosa Scenic Flight|
|  Photo + Reel Preview        Photo + Reel Preview         Photo + Reel Preview    |
|  [Explore / Book -> /go/..]  [Explore / Book -> /go/..]   [Get Rexby Guide ->]    |
+-----------------------------------------------------------------------------------+
| REXBY INTERACTIVE TRAVEL GUIDE BANNER: "7 Itineraries, 78 Spots" -> [Open Rexby]  |
+-----------------------------------------------------------------------------------+
```

### 7.4 WordPress Admin Management View (No-Code Client Autonomy)
```text
+-----------------------------------------------------------------------------------+
| WP ADMIN SIDEBAR (Clean, No Bloat, No Paid Builders)                              |
| - Pages (Home, About, Real Estate, Bio Links, Legal, FAQ)                         |
| - Services (12 Commercial Service Entries)                                        |
| - Portfolio & Case Studies (Photo/YouTube/360 Tour URLs)                          |
| - Explore Australia (Destinations, Operators, Affiliate /go/ Links & Click Counts)|
| - Clients & Media Features (Logos, Testimonials, Press Links)                     |
| - Social Stats & Media Kit (Editable Follower Numbers + Media Kit PDF Upload)     |
| - External Portals (Quick links to Cal.com, Tally.so, Pixieset, Rexby Dashboards) |
+-----------------------------------------------------------------------------------+
```

---

## 8. Detailed User Flows (All 6 User Types)

### 8.1 User Type 1: Commercial Media Client (Tourism Board, Resort, Aviation, Brand, Wedding/Event)

#### 1. First-Person Case Scenario
"I am a marketing manager at a Queensland resort looking for an aerial videographer and photographer for a seasonal campaign. I land on `thedroneguynetwork.com` from Google search for Sunshine Coast drone videography. Immediately, I see the dark midnight-navy cinematic hero with a smooth aerial reef video and both The Drone Guy Network commercial brand and Geoff Aquino's personal creative credentials. Right below the hero, I see Tourism Australia and Tangalooma Island Resort media features, which gives me immediate confidence. I click Services -> Tourism, Resorts & Destination Marketing, watch an embedded YouTube showreel (which loads fast without slowing down my browser), and review past case studies. Ready to enquire, I click 'Request a Quote', which opens the embedded Tally.so commercial enquiry form where I choose my service type, shoot location, target dates, and budget/brief, or I click the WhatsApp button for an urgent shoot, or 'Book Discovery Call' via Cal.com. I receive an instant confirmation email and Geoff follows up with the quote."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Commercial Client lands on Homepage via Google or Instagram -> Views Compressed Aerial Video Hero and Dual-Brand Positioning -> Scrolls to Featured In Media Strip and Client Logos -> Navigates to Commercial Services Hub or Specific Service Page -> Watches Embedded YouTube Showreel and Views Portfolio Case Study -> Downloads Commercial Media Kit PDF (Optional) -> Clicks Request a Quote or Book Discovery Call -> Fills Tally.so Enquiry Form or Selects Cal.com Discovery Slot -> Receives Automated Email Confirmation -> Client Enquiry Logged in Tally and Google Sheets for Geoff to Quote

#### 3. Assumptions & Success Criteria
- **Assumptions:** Client does not require an online checkout or instant fixed price for custom commercial campaigns; custom briefs go via Tally.so quote form or Cal.com 15-minute consultation; video showreels are hosted on YouTube/Vimeo to preserve mobile speed.
- **Success Criteria:** Visitor reaches any of the 12 service categories within 2 clicks; Tally enquiry submission and Cal.com booking events fire GA4 conversion tags cleanly; page loads under 2.5 seconds on mobile 4G.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Commercial service copy, pricing guidelines (if shown), and Commercial Media Kit PDF | Client (Geoff Aquino) |
| Compressed hero video clip (less than 5 MB MP4/WebM) and YouTube showreel links | Client (Geoff Aquino) |
| Tally.so commercial enquiry form embed URL and Cal.com discovery call link | Client (Geoff Aquino) / Configured with Development Team |
| Client logos, approved testimonials, and case study write-ups | Client (Geoff Aquino) |
| WordPress CPT templates, responsive YouTube facade, and GA4 conversion tracking | Development Team |

---

### 8.2 User Type 2: Real Estate & Property Marketing Client (Agent, Property Manager, Developer, Airbnb Host)

#### 1. First-Person Case Scenario
"I am a Noosa real estate agent or luxury Airbnb host who needs aerial photos, interior shots, a floor plan, and a 360° virtual tour by Friday without waiting days for a custom quote. I open the Real Estate Photography & Property Marketing landing page. I test the embedded interactive 360° virtual tour sample and browse the fixed-price packages and optional extras (floor plan, twilight shoot, social Reel, and Brisbane/Gold Coast travel surcharge table). Next, I open the self-service booking portal right on the page: in the Tally.so calculator step, I pick my package, tick 'Floor Plan' and 'Social Reel', select my Sunshine Coast/Noosa region, and immediately see my exact calculated total in AUD. I enter the property address, bedroom count, lockbox access instructions, and my contact details, then click 'Continue to Pick Date & Time'. It forwards my pre-filled details into the Cal.com scheduler where I select an open Friday morning slot. I instantly receive a calendar invite, automated reminder rules, and a reschedule/cancel link without paying upfront online. After the shoot, Geoff emails me my password-protected Pixieset private gallery link to download the finished photos, videos, floor plan, and 360° tour link."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Real Estate Agent opens Real Estate Landing Page -> Views Sample Gallery and Tests Embedded 360 Virtual Tour -> Reviews Fixed-Price Packages, Optional Extras, and Travel Zones -> Completes Step 1 Tally.so Self-Service Calculator Form -> Views Live Calculated Total Price in AUD before Confirming -> Enters Property Address, Access Instructions, and Contact Details -> Submits Form and Auto-Redirects to Step 2 Cal.com Scheduler -> Selects Available Shoot Date and Time Slot -> Receives Automated Booking Confirmation, Calendar Invite, and Reminders -> Reschedules or Cancels via Cal.com Link if Needed -> Receives Completed Assets via Private Pixieset Client Gallery Link

#### 3. Assumptions & Success Criteria
- **Assumptions:** No online card payment, Stripe checkout, or automated Xero/QuickBooks invoicing is required at launch (explicitly stated by client); pricing rules and travel zones can be modeled via Tally.so Free conditional logic and calculated fields; completed deliverables are hosted via Pixieset private links and external 360° tour URLs.
- **Success Criteria:** Total price calculates accurately across standalone services, packages, add-ons, and travel surcharges with zero manual math; Cal.com slot prevents double-booking against Geoff's personal Google Calendar; agent receives confirmation email within 60 seconds; zero paid WordPress booking plugins required.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Exact fixed-price packages, standalone service rates, add-on prices, service areas, travel surcharges, and booking Terms & Conditions | Client (Geoff Aquino) |
| External 360 virtual tour sample embed code/URL (e.g., Matterport, Kuula, CloudPano) | Client (Geoff Aquino) |
| Tally.so account access or form setup for calculated pricing fields | Client + Development Team |
| Cal.com account connected to Geoff's primary calendar + availability rules | Client + Development Team |
| Private client gallery delivery workflow via existing Pixieset account | Client (Geoff Aquino) |

---

### 8.3 User Type 3: Tourism Experience Browser & Fine Art Print Buyer

#### 1. First-Person Case Scenario
"I discovered Geoff Aquino's drone Reel on Instagram (`@geoffaquino`) or Tourism Australia and tapped the link in his bio, landing on his clean mobile-friendly Bio Links page (`/links`). From there, I tap 'Explore Australia Travel Guides' or 'Bring Australia Home — Fine Art Prints'. On the Explore Australia section, I filter by 'Whale Watching' and 'Great Barrier Reef', watch stunning coastal videos, read Geoff's first-hand tips, and click 'Open Full 78-Spot Queensland Map on Rexby' (or click a recommended tour operator's booking link, which passes transparently through Geoff's tracked affiliate redirect). Later, I visit the Fine Art Prints showcase on the website, browse curated Tangalooma Wrecks and Noosa coastline previews, and click 'Shop Fine Art Prints', which sends me directly to `thedroneguynetwork.pixieset.com` to select my print size, frame, and complete worldwide checkout."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Visitor taps Social Bio Link -> Lands on Mobile Bio Links Page (/links) -> Chooses Explore Australia or Fine Art Prints -> Path A: Browses Explore Australia Experiences and Operator Pages -> Clicks Tracked Affiliate Booking Link (/go/operator) or Full Rexby Travel Guide -> Path B: Browses Curated Fine Art Print Collections on WordPress -> Clicks Shop Fine Art Prints -> Redirects to Pixieset Storefront -> Selects Print Size and Completes Checkout and Fulfilment on Pixieset

#### 3. Assumptions & Success Criteria
- **Assumptions:** Rexby remains the source of truth for full itinerary purchases/maps and Pixieset remains the source of truth for print cart, payments, and lab fulfilment; WordPress does not duplicate e-commerce checkout in Phase 1.
- **Success Criteria:** `/links` page loads near-instantly on mobile social browsers (Instagram/TikTok in-app browser); all outbound Pixieset, Rexby, and affiliate links fire GA4 outbound click tracking events; affiliate `/go/` links log accurate click counts inside WordPress Admin.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Curated fine art print thumbnails, titles, and corresponding Pixieset collection URLs | Client (Geoff Aquino) |
| Rexby guide URLs, itineraries list, and Queensland destination copy/media | Client (Geoff Aquino) |
| Instagram `@geoffaquino` / `@thedroneguynetwork` social bio links priority order | Client (Geoff Aquino) |
| Mobile `/links` template, Pixieset showcase grid, and GA4 outbound event tagging | Development Team |

---

### 8.4 User Type 4: Tourism Operator & Brand Sponsorship Partner

#### 1. First-Person Case Scenario
"I run a whale watching tour boat or island resort in Queensland and want to collaborate with Geoff Aquino for sponsored content, media coverage, or an affiliate listing on Explore Australia. I visit the website, check the 'Our Clients & Commercial Partners' directory and 'Featured In' press page (seeing Tangalooma Island Resort and Tourism Australia recognition), inspect a sample operator landing page on Explore Australia to see how tours are presented, download the Commercial Media Kit PDF to check his `@geoffaquino` audience demographics and reach stats, and submit a partnership enquiry via the Brand Partnership / Sponsorship form."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Tourism Operator or Sponsor lands on Website -> Reviews Featured In Media Recognition and Client Partner Directory -> Views Editable Social Reach and Audience Stats Section -> Downloads Commercial Media Kit PDF -> Inspects Sample Explore Australia Operator Landing Page -> Clicks Brand Partnership or Sponsorship Enquiry CTA -> Submits Partnership Brief via Tally.so Form -> Receives Confirmation Email for Commercial Negotiation

#### 3. Assumptions & Success Criteria
- **Assumptions:** Operators do not self-register or log in to edit their own listings; Geoff vets partnerships offline and publishes approved operator landing pages and `/go/` affiliate links via WordPress Admin.
- **Success Criteria:** Media Kit downloads and sponsorship form submissions are tracked as distinct conversions in GA4; social reach numbers are easily editable by Geoff without touching code.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Downloadable Commercial Media Kit PDF and current audience reach/campaign metrics | Client (Geoff Aquino) |
| Tangalooma, Tourism Australia, and Courier-Mail press links, logos, and blurbs | Client (Geoff Aquino) |
| Partnership/Sponsorship Tally.so form or dedicated inquiry route | Client + Development Team |
| CPT templates for Clients/Partners, Featured In, and Operator Landing Pages | Development Team |

---

### 8.5 User Type 5: Brand Owner / Website Administrator (Geoff Aquino)

#### 1. First-Person Case Scenario
"I am Geoff Aquino managing the business between drone shoots on the Sunshine Coast. After launch, I log into my unrestricted WordPress Admin dashboard using my own admin account. Without paying a developer or touching code, I update my `@geoffaquino` follower count on the homepage stats block, upload photos from a new Moreton Island shoot to the Portfolio CPT, add a new Real Estate client testimonial, create a new Explore Australia operator landing page by duplicating the template and pasting the operator's affiliate link into the tracked `/go/` link manager, and publish a new blog post. When I change my Real Estate pricing or add a new 2-hour drone package, I simply log into Tally.so or Cal.com directly, edit the price or availability rule, and the embedded form/calendar on my WordPress site updates automatically."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Geoff logs into WordPress Admin Dashboard -> Selects Content Type (Service, Portfolio, Client, Media Feature, Experience, Blog, Social Stats) -> Adds or Edits Text, WebP Images, YouTube URL, or 360 Tour Iframe -> Publishes Update Instantly on Live Site -> Opens Affiliate Redirect Manager to Create or Check /go/ Link Clicks -> Logs into Tally.so or Cal.com Externally to Adjust Real Estate Prices, Extras, Surcharges, or Availability -> Changes Reflect Immediately in Live Website Embeds

#### 3. Assumptions & Success Criteria
- **Assumptions:** Geoff prefers managing structured WordPress CPT fields and native Gutenberg blocks over heavy drag-and-drop page builders; dynamic pricing/booking logic lives in Tally.so and Cal.com so Geoff controls pricing independently without WP code changes.
- **Success Criteria:** 100% of pages, galleries, logos, testimonials, services, experiences, affiliate links, and backgrounds are editable via WP Admin; recorded training videos cover every repeatable admin task clearly.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Recorded step-by-step video training walkthroughs and written Admin SOP | Development Team |
| Unrestricted WordPress Administrator credentials and clean CPT admin UI | Development Team |
| Independent external logins (Tally.so, Cal.com, Pixieset, Rexby, GA4, GSC) | Client (Geoff Aquino) |

---

### 8.6 User Type 6: Super Admin / Technical Handover & Hosting Owner (Dev Team -> Geoff)

#### 1. First-Person Case Scenario
"During development, I am the technical administrator setting up the WordPress staging environment, hardening security, configuring DNS and SSL, mapping the 6 Wix legacy URLs to 301 redirects, wiring GA4 and Search Console tags, verifying automated daily/weekly backups to cloud storage or server, and running end-to-end tests across mobile, tablet, and desktop. Before handover, I verify that Google Workspace email (`geoffaquino@thedroneguynetwork.com`) passes SPF/DKIM/DMARC and receives external mail cleanly after pointing the domain A-record away from Wix. At handover, I transfer full server/WP Super Admin ownership to Geoff, confirm zero proprietary lock-in or paid developer licenses, and support any post-launch fixes for 30 days."

#### 2. Arrow-Based User Story / Flowchart (No Icons)
Technical Lead Provisions Australian Hosting Account Under Client Ownership -> Builds WordPress Core, Block Theme, CPTs, and Security/Backup Stack on Staging -> Configures Wix 301 Redirects, RankMath SEO, Schema, GA4, and GSC -> Audits DNS Records and Protects Google Workspace MX, SPF, DKIM, and DMARC -> Points A and WWW Records to WordPress Host and Issues SSL Certificate -> Tests All Forms, Cal.com Booking, Affiliate Clicks, 360 Embeds, and Email Delivery -> Transfers Full Admin Ownership, Repo/Custom Code, and Training Recordings -> Provides 30-Day Post-Launch Support Window

#### 3. Assumptions & Success Criteria
- **Assumptions:** Hosting and domain accounts are registered/paid under Geoff's name and billing card; Mobrilz receives temporary collaborator/DNS/hosting access solely for build and cutover.
- **Success Criteria:** Zero email downtime during DNS cutover; Lighthouse mobile performance >= 80 (desktop >= 90); zero broken links or console errors; 100% of custom code/child-theme files owned by Geoff.

#### 4. Final Dependencies
| Dependency | Provided By |
|---|---|
| Australian WordPress hosting account access (e.g., VentraIP / Hostinger) registered in Client's name | Client (Geoff Aquino) |
| Temporary Wix DNS / collaborator access (or guided screen-share DNS update) + Google Workspace billing verification | Client (Geoff Aquino) |
| Google Analytics (GA4) & Google Search Console property access | Client + Development Team |
| Staging build, DNS cutover execution, full QA test report, and 30-day warranty | Development Team |

---

## 9. Platform & Technology Stack Evaluation (With Explicit Contradictions)

### 9.1 Recommended Platforms per User Type

| User Type | Recommended Platform | Why (Contradicting Unnecessary Complexity) |
|---|---|---|
| **Commercial Clients, Real Estate Agents, Print/Travel Browsers, Partners** | **Responsive Mobile-First Web Application (WordPress)** | 100% browser discovery via Google Search, Instagram Bio, and WhatsApp links. Nobody installs a native mobile app just to request a drone quote or book a property shoot once a month. |
| **Brand Owner / Admin (Geoff Aquino)** | **WordPress Admin Web Panel** + existing **Cal.com / Tally / Pixieset / Rexby Web/Mobile Consoles** | Gives Geoff instant mobile/desktop browser editing anywhere in Queensland without building a custom admin portal. |
| **Native Mobile App (Flutter)?** | **DO NOT BUILD (Contradicted)** | Building a Flutter mobile app adds zero revenue value here, duplicates Cal.com/Pixieset/WordPress admin functionality, breaks the AUD $600–$1,600 budget, and introduces Apple/Google store review fees and maintenance overhead. |

### 9.2 Technology Stack Comparison: WordPress vs. Laravel 13 + Livewire vs. Next.js + Node vs. Flutter

| Stack Option | Verdict for This Project | Why / Contradiction Notes |
|---|---|---|
| **WordPress (PHP 8.2+ / Native Gutenberg + Blocksy or Kadence Free + Custom Child Theme + ACF/Pods Free)** | **STRONGLY RECOMMENDED (Client-Mandated & Optimal)** | Matches Geoff's explicit requirement for *"unrestricted WordPress administrator access"*, *"native WordPress functionality"*, and *"no mandatory paid page builders"*. Gives instant CPTs, SEO, 301 redirects, media library, blog, and $0/mo plugin stack. Lightweight CSS/SVG electric-blue lightning effects run cleanly without Elementor/Divi bloat. |
| **Laravel 13 + Livewire** | **NOT RECOMMENDED (Contradicted for this brief)** | Excellent for bespoke multi-sided marketplaces or SaaS CRMs, but wrong here: Geoff explicitly asked for WordPress autonomy, blog/SEO self-management, and zero custom framework lock-in. Rebuilding CMS, media galleries, XML sitemaps, redirects, and WYSIWYG editing in Laravel wastes 15+ days unnecessarily. |
| **React / Next.js + Node.js** | **NOT RECOMMENDED (Contradicted for this brief)** | Great for headless interactive web apps, but violates *"native WordPress functionality"* and *"no unnecessary subscriptions/complexity"* — unless paired with Headless WordPress, which doubles hosting/deployment complexity and breaks WP plugin compatibility (like RankMath/Pretty Links). |
| **Flutter (Android / iOS App)** | **NOT NEEDED (Contradicted)** | Only listed below as a hypothetical benchmark to answer the parallel-team timeline question; strongly advise against building a mobile app for this business model. |

---

## 10. Parallel Mid-Level Team Timeline in Working Days (With Team Bottleneck Contradiction)

> **Benchmark Team Given in Prompt:** `1 Frontend+Backend Dev`, `1 App Dev (Flutter)`, `1 Part-Time QA Tester`, `1 Part-Time PM`.
> **TEAM ALLOCATION CONTRADICTION:**
> 1. Because this is a **web-only WordPress platform** (no mobile app), **the 1 Flutter App Developer has 0% relevant workload** and should NOT be staffed on this project (or should be swapped/omitted from costing).
> 2. Because Frontend + Backend is combined into **1 single Full-Stack Developer**, UI theming and CPT/integration work happen **sequentially** by that one developer, not in parallel — only QA testing and PM coordination overlap in parallel!

| Development Track | Realistic Duration (Working Days) | Breakdown by Phase (1 Full-Stack Dev + PT QA + PT PM) | Notes |
|---|---|---|---|
| **Track A (Recommended AUD $600 Core Launch — WordPress Native Blocks + Reusable CPTs + Tally/Cal.com/Pixieset/Rexby)** | **14 – 16 Working Days** (~3 weeks) | **Days 1–3:** Staging setup, Blocksy/Kadence child theme, dark/lightning CSS, 1 Homepage concept + 2 revisions.<br>**Days 4–8:** Core pages, CPTs (Services template + 6 core services, Portfolio, Clients, Featured In, Explore Australia + Affiliate `/go/`), `/links` page.<br>**Days 9–11:** Real Estate landing page + Tally calculator + Cal.com handoff + 360° iframe + Pixieset/Rexby/YouTube embeds + Legal pages.<br>**Days 12–14:** RankMath SEO, QLD Schema, GA4/GSC conversion events, Wix 301s, speed/mobile optimization, recorded training.<br>**Days 15–16:** PT QA cross-device testing, zero-downtime DNS/Workspace email verification & cutover. | Fits Mobrilz's 2–3 week timeline promise *only* if scope is tightly bounded to reusable templates + 1 concept! |
| **Track B (Full 19-Point Expanded WordPress Scope — 2–3 Concepts, All 12 Custom Service Pages, Pre-Populated Operator Pages)** | **20 – 24 Working Days** (~4–5 weeks) | Adds **+3 days** for 2–3 distinct homepage concepts/revisions, **+3 days** for building & populating all 12 dedicated service pages + 10+ operator/case-study pages, **+2 days** for deeper QA & content polish. | Requires **AUD $1,400–$1,600** budget to stay profitable. |
| **Track C (If Custom-Built in Laravel 13 + Livewire OR Next.js + Node — Without WordPress)** | **28 – 34 Working Days** (~6–7 weeks) | Adds **+12–14 days** to custom-code CMS admin, media uploader, blog, SEO meta manager, sitemap, 301 manager, and bespoke Real Estate pricing engine. | App Dev still 0% utilized. |
| **Track D (Hypothetical Laravel/Next + Flutter Companion App — App Dev Active in Parallel)** | **42 – 50 Working Days** (~8.5–10 weeks) | Backend/Web dev builds REST API + Web Portal (`28–34d`) while Flutter App Dev builds iOS/Android client/admin showcase app in parallel (`30–36d`), plus `+8–10d` Play Store / App Store review & QA. | **Not recommended** for Geoff's business case. |

---

## 11. Clarifications, Gaps & Design/Technical Suggestions (Questions Before Locking Final SOW)

### A. Strategic & Commercial Questions for Aatish (Internal Before Replying)
1. **AUD $600 Scope Boundary:** Are we holding **AUD $600** by locking **Track A (Core Launch: 1 homepage concept, reusable templates, up to 5–6 populated services + remaining in services hub, Tally+Cal.com free calculator)**, OR are we quoting a **Phase 1 (AUD $600) + Phase 2 (AUD $800)** / **Option B Full Scope (AUD $1,400–$1,600)** so the team doesn't burn 180+ hours for AUD $600?
2. **Homepage Mockup Count:** Geoff explicitly asked for **"two or three homepage design concepts or mock-ups before proceeding with full development."** Designing 3 completely different Figma/live mockups alone consumes a huge slice of AUD $600. Should we offer **1 tailored interactive homepage concept (with 2 revision rounds)** inside AUD $600, or **2–3 layout wireframes/style directions** in Phase 2 / higher tier?

### B. Technical & Content Clarifications Needed from Geoff Aquino
1. **Wix Account & Google Workspace Billing Check:** Can you confirm in your Wix Billing dashboard that your **Google Workspace Mailbox** and **`thedroneguynetwork.com` Domain** appear as separate active subscriptions from your Wix Website Plan? (And do you prefer keeping DNS on Wix DNS or moving DNS to Cloudflare Free?)
2. **Hosting Provider Selection:** Have you already purchased WordPress hosting (we recommend **VentraIP Australia** for flat AUD $222/yr local speed & transparent renewals, or Hostinger Business), or should we guide you through setting up your own account before Milestone 1?
3. **360° Virtual Tour Provider:** Which 360° tour tool are you planning to embed initially (Matterport, Kuula, CloudPano, or self-hosted)? Can you share one sample link/embed code for testing?
4. **Real Estate Pricing Table & Travel Zones:** Can you share your exact fixed-price packages, optional extras, and travel surcharge postcodes/regions so we can map them cleanly into the Tally.so calculator + Cal.com flow?
5. **Social Reach Stats & Media Kit:** Do you already have the **Commercial Media Kit PDF** and your exact audience/reach numbers (`@geoffaquino` vs. `@thedroneguynetwork`) ready, plus the logos/testimonials for **Our Clients** and links for **The Courier-Mail**?
6. **Logo Files & Video Assets:** Can you share vector/high-res transparent PNG/SVG logos for **both** *The Drone Guy Network* and *Geoff Aquino Photography*, along with your compressed hero clip / YouTube showreel links?
7. **Content Readiness for 12 Services & Explore Australia:** Will you provide written copy and curated photo/video sets for all **12 services** and **Explore Australia** launch destinations upfront, or should we launch with your primary 5–6 flagship services and give you reusable templates to add the rest?

### C. Creative Design & UX Suggestions to Impress Geoff
- **Visual Execution of Electric Blue Lightning:** Avoid heavy animated GIFs or strobe-like flashing (which fail WCAG accessibility and slow down mobile). Instead, layer a **deep midnight navy (`#050814` -> `#0B132B`) gradient**, a **static subtle radial electric-blue glow (`#00D4FF` / `#2563EB`)**, and a **lightweight `<12KB` inline SVG lightning vein overlay** with a slow, gentle 6-second opacity pulse (`prefers-reduced-motion` safe) strictly behind hero/section headers — keeping portfolio photo cards on clean pure `#0A0D16` dark frames so Queensland's turquoise ocean tones pop!
- **Dual-Brand Lockup:** Place **The Drone Guy Network** white drone emblem prominently top-left with a clean divider pill or sub-line **`by GEOFF AQUINO PHOTOGRAPHY`** in tracked-out cyan/silver uppercase, then spotlight **Geoff Aquino Photography** directly in the *Fine Art Prints*, *About Me*, and *Explore Australia* sections.

---

## 12. Recommended Client Email Reply (Ready to Send — No Meeting Pitch)

> **Strategy Note:** This reply directly answers all 19 sections of Geoff's email transparently, protects Mobrilz from unlimited custom scope creep at **AUD $600** by clearly locking what fits inside AUD $600 (using smart reusable WordPress templates + Tally/Cal.com free calculator), confirms zero-downtime Google Workspace email & Wix migration safety, provides the requested ongoing AUD cost breakdown, and asks only the minimal confirmations needed to issue the scope sheet and Milestone 1 invoice (`AUD $180`). **No meeting is pitched.**

---

**Subject:** Re: Ideas for Improving www.thedroneguynetwork.com — Proposed Scope, Integration Plan & Ongoing Costs (AUD $600)

Hi Geoff,

Thank you for the detailed breakdown of your vision for **The Drone Guy Network** and **Geoff Aquino Photography**. We have reviewed your live Wix website, DNS/email configuration, Pixieset store (`thedroneguynetwork.pixieset.com`), Rexby guide (`Queensland Coast — 78 Spots`), and Tangalooma feature so our plan fits your exact setup.

Below is our clear, transparent integration plan, ongoing cost breakdown, and what can be delivered cleanly within the **AUD $600 fixed-price package** (under your preferred **30% / 40% / 30%** milestone structure: **AUD $180 / AUD $240 / AUD $180**).

---

### 1. Design Direction & Brand Integration (1 Concept + Revisions Included)
* **Dual-Brand Architecture:** *The Drone Guy Network* will lead as the primary commercial brand in the main header and commercial service pages, seamlessly paired with *Geoff Aquino Photography* as the creative identity across the Fine Art Prints, Explore Australia, and About sections—both sharing one WordPress admin.
* **Midnight Navy & Electric Blue Lightning UI:** We will build on a lightweight, fast native WordPress block theme (**Blocksy or Kadence Free + Native Gutenberg**—zero paid page builders) using deep midnight black/navy backgrounds (`#050814`), crisp white typography, cyan/electric blue accents, and subtle, lightweight SVG/CSS lightning glow effects (with `prefers-reduced-motion` compliance and zero rapid flashing so your photography stands out and mobile speed stays fast).
* **Homepage Design Approval:** Within the AUD $600 package, we include **1 complete, tailored interactive homepage design concept** (built around your existing lightning/drone branding) with **up to 2 rounds of revisions** for your approval before we build out the inner pages. *(If you would like 2–3 completely separate custom homepage concepts designed upfront, we can add that as an optional upgrade—just let us know.)*

---

### 2. Platform Integrations (Zero Extra Subscriptions / Minimal API Approach)
We verified each of your external platforms so nothing is duplicated and no paid API plugins are needed:
* **Cal.com & Tally.so (Free Tiers — $0/month):** Integrated via native embeds (no API keys or paid plugins required).
  * **Simplest $0 Real Estate Self-Service Booking Portal:** Instead of paying for heavy WordPress booking/calculator plugins, we recommend connecting **Tally.so (Free)** conditional logic + live calculated price fields (Package + Standalone Services + Optional Extras + Travel Region Surcharge = Live Total Price + Property Address & Access Notes) directly into **Cal.com (Free)** on submit. Your clients see their exact total price first, then immediately lock in an available calendar slot with automated confirmations, reminders, and reschedule/cancel links—while you retain 100% independent control over pricing, extras, travel zones, and availability inside Tally and Cal.com. *(Note: Free tiers include small Tally/Cal.com badges; removing them later only requires their optional paid plans.)*
* **360° Virtual Tours:** Built using a provider-agnostic responsive embed field so you can paste any Matterport, Kuula, CloudPano, or other 360° tour link and switch providers anytime.
* **Pixieset (Bring Australia Home & Private Client Galleries):** Pixieset does not offer a public API or official iframe widget, so we will showcase curated, web-optimised preview collections directly on WordPress with prominent **Shop Fine Art Prints** buttons and **Client Gallery Login** links straight to `thedroneguynetwork.pixieset.com`, keeping all print checkout, fulfilment, and password-protected galleries untouched.
* **Rexby (Explore Australia — 78 Spots):** Similarly, Rexby does not offer a native embed widget/API. We will build a dedicated **Explore Australia** showcase on WordPress with reusable destination/operator landing page templates, tracked referral/affiliate redirect links (`/go/partner`), and direct links into your Rexby guides and interactive map.
* **Social Media (`@geoffaquino` Primary, `@thedroneguynetwork`, Facebook, YouTube):** We will avoid brittle/paid Instagram API plugins. YouTube videos will use lightweight native click-to-load embeds (for fast mobile speed), Instagram/Facebook will feature prominent links (`@geoffaquino` primary) plus selective embeds/curated showcase cards, and we will include an **editable Social Reach & Campaigns** block you can update anytime in WordPress Admin.

---

### 3. Pages & Features Included Within AUD $600 (3–4 Weeks Delivery)
To keep the project strictly within **AUD $600** with clean code and zero bloat, we structure the build around **core custom pages + reusable WordPress templates** that you can duplicate anytime without developer help:
1. **Homepage** (compressed hero aerial video loop, dual logos, Featured In media strip, key client logos, core services overview, Explore Australia & Pixieset highlights, social reach stats).
2. **About Me** (qualifications, story, commercial credentials).
3. **Commercial Services Hub + Reusable Service Template** (we will build the unified Services Hub covering all 12 categories and populate **up to 6 dedicated individual service pages** at launch using your supplied copy/media, with the clean template ready for you to clone/publish any remaining service pages anytime—or let us know if you'd like a quote to pre-build all 12 dedicated pages upfront).
4. **Portfolio & Case Studies** (filterable photo/video gallery + reusable Project Case Study template).
5. **Real Estate Photography & Property Marketing** (dedicated landing page + Tally/Cal.com fixed-price booking portal + 360° tour embed + private gallery links).
6. **Explore Australia & Operator Landing Pages** (8-category hub + Rexby link + reusable Operator/Destination CPT template with affiliate click tracking, pre-populated with 3–5 launch examples).
7. **Bring Australia Home (Fine Art Prints)** (curated Pixieset preview showcase + Shop Prints & Private Gallery links).
8. **Our Clients & Commercial Partners** (editable logos, testimonials, case study links).
9. **Featured In — Media Recognition** (Tangalooma, Tourism Australia, The Courier-Mail, press items).
10. **Blog / News**, **FAQ**, **Mobile Bio Links Page (`/links`)**, **Downloadable Commercial Media Kit**, **Newsletter Signup**, **WhatsApp Floating Button**, and **Privacy Policy, Terms & Conditions, and Accessibility Statement**.
11. **SEO, Analytics & Handover:** RankMath/Yoast Free setup (local SEO for Noosa, Sunshine Coast, Brisbane, Gold Coast & Queensland), XML sitemap, Schema markup, 301 redirects from your existing Wix URLs, GA4 + Google Search Console + enquiry/booking/affiliate click tracking, security & automated backups, recorded management training videos, and **30 days of post-launch support**.
* *(Future features—such as WooCommerce online payments, gift vouchers, stock licensing checkout, or digital downloads—are cleanly accommodated in the WordPress architecture for future activation without a redesign.)*

---

### 4. Wix Migration & Zero-Downtime Email Plan (`geoffaquino@thedroneguynetwork.com`)
We checked your domain's live DNS records: `thedroneguynetwork.com` is registered with Wix (valid until August 2027) and your email runs on **Google Workspace** via Wix DNS (`aspmx.l.google.com` MX, SPF, and Google DKIM active).
* **Zero Email Interruption:** We will build and test the entire WordPress site on our temporary staging server first. When approved for launch, we will keep your DNS records (or clone every exact MX, SPF, DKIM, and DMARC record if moved to Cloudflare Free) and update **only** the website `A` and `CNAME` records to your new WordPress host—leaving your Google Workspace email records completely untouched.
* **Cancelling Wix Website Plan Safely:** Because Wix separates Website Plans, Domain Registration, and Google Workspace Mailbox subscriptions, you can cancel **only** your Wix Website Premium plan *after* launch while keeping your domain and Google Workspace active. Before cutover, we will simply ask you to verify with Wix Support that your Google Workspace billing stays active independently when the Website plan is cancelled.

---

### 5. Transparent Ongoing Costs Breakdown (AUD — Paid Directly by You)
* **WordPress Hosting:** We recommend **VentraIP Australia** (Australian servers, LiteSpeed, SSL, daily backups, flat renewal) at **~AUD $222/year (~$18.50/month)** with no dramatic renewal hike; budget global hosts like Hostinger start lower on promo (~AUD $60–$95/year) and renew around ~AUD $180–$260/year. *(Tip: Full 4K videos will be hosted on YouTube and embedded cleanly, with only compressed WebP photos and a <5MB hero loop on your server, keeping hosting storage/bandwidth well within limits.)*
* **Domain Renewal (`.com`):** ~AUD $20–$30/year (currently paid until Aug 2027).
* **Google Workspace Email:** Continues at your existing Google Workspace plan (~AUD $10–$14.25/user/month).
* **Theme, Plugins, Cal.com & Tally.so:** **AUD $0/year** (no paid page builders or mandatory subscriptions).
* **Optional Support After 30 Days:** **AUD $0 mandatory** (optional ad-hoc updates available on request).

---

### 6. Payment Terms, Timeline & Next Steps
* **Total Fixed Price:** **AUD $600** (for the Core Launch Package outlined above)
* **Payment Milestones:** **AUD $180 (30%)** upfront -> **AUD $240 (40%)** on staging development completion & approval -> **AUD $180 (30%)** after full launch testing, email verification & handover.
* **Timeline:** **3 to 4 weeks** from Milestone 1 + receiving your logos, media assets, and Real Estate pricing table.

To finalise the written Scope & Integration Plan and prepare the Milestone 1 invoice, please reply to confirm:
1. You are happy to proceed with the **Core Launch Scope at AUD $600** (1 homepage concept with 2 revision rounds + reusable templates as outlined above), or let us know if you would like a separate quote for 2–3 upfront concepts and all 12 dedicated service pages pre-built at launch.
2. Whether you already have a WordPress hosting account or would like us to guide you in setting up VentraIP / Hostinger under your own name.
3. Your WhatsApp number so we can share design previews and progress updates directly.

Warm regards,  
**Aatish Roy**  
Mobrilz Private Limited  
https://www.mobrilz.com/

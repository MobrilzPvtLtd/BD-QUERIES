# ImageNation Film & Music Festival App (IFMF) & Social Media Community (ISMC)
**Document Type:** Business Requirements Document (BRD), Statement of Work (SOW), & Functional Requirements Specification (FRS)  
**Version:** 1.0  
**Client:** ImageNation (Gregory Gates — Harlem, NY)  
**Reference Site:** `https://imagenation.astralabs.store/#thirty`  
**Benchmarks:** SXSW GO, Coachella Official App, Sling TV (Channel Hub Metaphor)

---

## 1. The Specification: Technical Problem & Software Solution

### 1.1 The Technical Problem
ImageNation currently operates through a static/informational web presence (`imagenation.astralabs.store`) with external redirects (e.g., Eventbrite for afterparty tickets, external social links). Gregory Gates wants to evolve this into a **year-round digital ecosystem** combining:
1. A **full-featured festival guide** (schedules, personalized calendars, film/artist bios, venue maps, RSVPs/ticketing, push alerts).
2. An **independent year-round social community (ISMC)** where audiences, filmmakers, musicians, and cultural partners connect.
3. A **"Sling TV for Social Media" hub** that brings content from Instagram, TikTok, Facebook, X, LinkedIn, and Rizzle into one interface so users stay inside ImageNation instead of bouncing out.

**Why a literal "universal personal feed aggregator" is technically impossible:**  
Major social networks (Meta/Instagram, TikTok, LinkedIn, Rizzle) **strictly prohibit** third-party apps from reading a user's private home feed or performing likes/comments on arbitrary third-party posts via API. X (Twitter) gates feed reading behind expensive enterprise tiers (\$200–\$5,000+/month). Furthermore, wrapping third-party social websites in `<iframe>` or hidden WebViews violates Content Security Policies (`X-Frame-Options: DENY`) and triggers Apple App Store Guideline 4.2 rejections.

### 1.2 How Our Software Solves It (The Hybrid Hub Architecture)
Our software solves this through a **Three-Pillar Hybrid Architecture**:
1. **Native ISMC Community Engine (100% Owned):** We build an independent social network inside IFMF (profiles, follow graph, native posts, discussions, film/music discovery, UGC moderation) hosted on ImageNation's own database.
2. **Sling-Style "Channel" Aggregator (Official APIs + oEmbed):** Instead of scraping private personal feeds, ISMC organizes **Curated Channels** (e.g., *ImageNation Official*, *Filmmaker Spotlight*, *Music & DJs*, *Harlem Week Live*). Verified filmmakers, artists, and ImageNation connect their *public* Creator/Business accounts or submit post URLs. Our backend fetches metadata and playable embeds via **official oEmbed endpoints, YouTube Data API, Instagram Graph API (Business/Creator), and TikTok Display API**, caching them in Redis to save bandwidth and API quota.
3. **One-Tap Cross-Posting & In-App Browser Containment:** Users can compose once in ISMC and push/share out to Instagram, TikTok, X, Facebook, or LinkedIn via native OS Share Sheets / official Share SDKs. Tapping any external link opens an **in-app browser sheet** (`SFSafariViewController` / Chrome Custom Tabs) so the user never truly leaves the ImageNation app.

---

## 2. System Architecture & Software Logic Diagrams

### Figure 1: System Architecture
```mermaid
flowchart TD
    subgraph Client_Layer ["Client Layer"]
        MobApp["Flutter Mobile App (iOS & Android)"]
        WebAdmin["Laravel Livewire Admin & Partner Portal (Web)"]
        PubWeb["Existing 30th Anniversary Web Site (Deep Links / Embeds)"]
    end

    subgraph Gateway_Layer ["API & Security Layer"]
        CF["Cloudflare CDN / WAF / SSL"]
        API["Laravel 13 REST API Gateway (Sanctum Auth + Rate Limiter)"]
    end

    subgraph Core_Services ["Backend Services & Workers"]
        AuthSvc["Auth & Profile Service"]
        FestSvc["Festival Schedule, Map & RSVP Service"]
        SocSvc["ISMC Native Feed & Moderation Service"]
        HubWorker["Queue Worker: Social Channel Sync & oEmbed Parser"]
        NotifWorker["Queue Worker: Push Notification Dispatcher"]
    end

    subgraph Data_Storage ["Data & Media Layer"]
        PG[("PostgreSQL 16 (Users, Events, Posts, Graph)")]
        Redis[("Redis (Feed Cache, oEmbed Cache, Job Queues)")]
        S3["Cloudflare R2 / AWS S3 (Posters, Avatars, Docs)"]
        Mux["Mux / Cloudflare Stream (HLS Video Streaming)"]
    end

    subgraph Third_Party ["Third-Party Services"]
        EB["Eventbrite API / Webhooks (Tickets & RSVPs)"]
        FCM["Firebase Cloud Messaging & Apple APNs"]
        Maps["Google Maps / Mapbox SDK"]
        SocialAPIs["Meta oEmbed / YouTube API / TikTok Display / X API"]
    end

    MobApp --> CF
    WebAdmin --> CF
    PubWeb -.->|Deep Links| MobApp
    CF --> API
    API --> AuthSvc
    API --> FestSvc
    API --> SocSvc
    SocSvc --> HubWorker
    FestSvc --> NotifWorker

    AuthSvc --> PG
    FestSvc --> PG
    SocSvc --> PG
    SocSvc --> Redis
    HubWorker --> Redis
    SocSvc --> S3
    SocSvc --> Mux

    FestSvc <--> EB
    NotifWorker --> FCM
    MobApp <--> Maps
    HubWorker <--> SocialAPIs
```

### Figure 2: Software Logic Flowchart — ISMC "Channel" Sync & Bandwidth-Saving Fallback
```mermaid
flowchart TD
    Start["Trigger: Creator Links Account OR Admin Adds Channel Post URL"] --> CheckCache{"Is URL / Post ID cached in Redis?"}
    CheckCache -- "Yes (Cache Hit)" --> ReturnCached["Serve Cached JSON + Thumbnail + Embed HTML (Saves ~85% External API Calls)"]
    CheckCache -- "No (Cache Miss)" --> DetectPlatform{"Detect Source Platform"}

    DetectPlatform -- "YouTube / Vimeo" --> FetchYT["Call Official Data API / oEmbed"]
    DetectPlatform -- "Instagram / Facebook" --> CheckBiz{"Is Creator Business/Creator Account Linked?"}
    DetectPlatform -- "TikTok / X / LinkedIn" --> FetchOEmbed["Call Official oEmbed / Display API"]
    DetectPlatform -- "Rizzle / Unsupported" --> FallbackOG["Scrape OpenGraph Meta Tags (Title, Image, Description)"]

    CheckBiz -- "Yes" --> FetchMetaGraph["Call Meta Graph API (Media + Caption)"]
    CheckBiz -- "No" --> FallbackOG

    FetchYT --> ValidateResp{"Valid Response?"}
    FetchMetaGraph --> ValidateResp
    FetchOEmbed --> ValidateResp
    FallbackOG --> ValidateResp

    ValidateResp -- "Yes" --> StoreDB["Save Normalized ChannelItem to PostgreSQL + Cache in Redis (TTL 6 hrs)"]
    ValidateResp -- "No (Rate Limit / Private Post)" --> MarkDegraded["Flag Item as External-Link-Only + Notify Admin"]

    StoreDB --> RenderApp["Flutter App Renders Native Card + Embedded Player / In-App Sheet"]
    MarkDegraded --> RenderApp
```

### Figure 3: Software Logic Flowchart — Event RSVP & Smart Push Reminder
```mermaid
flowchart TD
    UserTap["Attendee Taps 'RSVP / Get Ticket' on Screening"] --> CheckType{"Is Event Free (Park Screening) or Paid (Afterparty)?"}
    CheckType -- "Free RSVP" --> CreateLocalRSVP["Create RSVP Record in PostgreSQL + Generate In-App QR Pass"]
    CheckType -- "Paid Ticket" --> OpenEB["Open Eventbrite Checkout in In-App Browser"]
    OpenEB --> EBWebhook["Eventbrite Webhook Fires 'order.placed' to Laravel API"]
    EBWebhook --> SyncTicket["Match User Email & Sync Ticket Status to PostgreSQL"]
    CreateLocalRSVP --> AddCal["Add Event to User's 'My Schedule'"]
    SyncTicket --> AddCal
    AddCal --> ScheduleJob["Dispatch Delayed Redis Job: 24h & 2h Before Start Time"]
    ScheduleJob --> SendPush["Push Worker Sends FCM/APNs Alert (Weather / Park Venue Update)"]
```

---

## 3. User Types & Detailed User Flows

We identify **5 distinct user types**:
1. **User Type 1:** General Attendee / Community Member
2. **User Type 2:** Filmmaker / Musician / Artist (Verified Creator)
3. **User Type 3:** Cultural Organization / Partner (e.g., HARLEM WEEK, Firelight Media)
4. **User Type 4:** Festival Moderator / Content Admin
5. **User Type 5:** Super Admin (Gregory Gates / ImageNation Executive)

---

### 3.1 User Type 1: General Attendee / Community Member

#### First-Person Case Scenarios
- **Onboarding & Registration:** I download the IFMF app from the App Store or Google Play. I tap "Get Started" and register using Apple Sign-In, Google Sign-In, or Email + Password. I select my interests (e.g., Independent Film, Neo-Soul, Hip Hop, Spoken Word, Harlem Events) and optionally link my social handles on my profile so friends can find me.
- **Festival Discovery & Personal Calendar:** I open the "Festival" tab. I see the 24th Annual ImageNation Outdoors schedule grouped by date and park/venue (e.g., Marcus Garvey Park, East River Plaza). I tap a film screening, read the synopsis, watch the trailer, view the 6:00 PM live music lineup and 8:00 PM film time, and tap "Add to My Schedule" + "RSVP". If it's a paid Afterparty, tapping "Get Tickets" opens Eventbrite inside an in-app browser sheet, and once purchased, my ticket syncs to my profile.
- **Venue Maps & Live Updates:** On the day of the event, I tap the "Map" icon on the event card. I see the park pin, stage/screen location, transit directions, and nearby partner spots. Two hours before sundown, I receive a push notification confirming weather/venue status.
- **ISMC Community & "Channel" Hub:** I switch to the "Community / Hub" tab. At the top, I see Sling-style Channel Pills: *For You*, *ImageNation Official*, *Filmmakers*, *Music & DJs*, *Harlem Week*. I scroll through a unified feed containing native community posts alongside embedded YouTube/Instagram/TikTok clips from verified festival artists. I like, comment, bookmark, and follow filmmakers.
- **Creating & Cross-Sharing:** I tap the "+" button, upload a photo from Marcus Garvey Park, write a caption, tag the event, and post it to the ImageNation Community. After posting, I tap "Share to Instagram Stories / X" to share a branded ImageNation card to my external social network via the native OS share sheet.

#### Arrow-Based Flowchart / User Story
`App Launch -> Sign Up / Login (Apple, Google, Email) -> Select Cultural Interests -> Land on Home (ISMC Hub) -> Browse Festival Tab -> Filter by Date or Venue -> Open Event Detail -> Tap RSVP or Buy Ticket (Eventbrite In-App) -> Event Added to My Schedule -> Receive 2h Push Reminder -> Open Venue Map -> Attend Event -> Tap Create Post (+) -> Upload Photo + Tag Event -> Publish to ISMC Feed -> Optional Share to External Socials`

#### Assumptions & Success Criteria
- **Assumptions:** Users can browse public festival schedules as guests, but must authenticate to RSVP, post, comment, or save a personal schedule. Push notification permission is requested contextually after the first RSVP.
- **Success Criteria:** Registration completes in < 30 seconds; schedule & map load in < 1.5 seconds (cached offline for park areas with weak cell signal); 100% of external social shares open cleanly without crashing the app.

---

### 3.2 User Type 2: Filmmaker / Musician / Artist (Verified Creator)

#### First-Person Case Scenarios
- **Creator Onboarding & Verification:** I register like a normal user, then go to Settings -> "Apply for Creator Badge". I enter my role (Filmmaker / Musician / DJ / Visual Artist), link my film/music project, and connect my public Instagram Business, YouTube, or TikTok account via OAuth.
- **Managing Creator Profile & Portfolio:** Once approved by an Admin, my profile displays a Verified Badge. My festival appearances (e.g., "Director Q&A at 7:30 PM") automatically link to my profile.
- **Publishing to ISMC & Syncing Channels:** I post behind-the-scenes updates, interview clips, and rehearsal photos directly to ISMC. Because my public YouTube/Instagram Creator account is linked, my new public festival-tagged reels can also be pulled into the "Filmmaker Spotlight" or "Music & DJs" Channel in ISMC so fans can watch them inside the app.
- **Engaging with Audiences Year-Round:** After the summer festival ends, I host AMA discussion threads on my film page and reply to audience comments inside ISMC.

#### Arrow-Based Flowchart / User Story
`Register Account -> Tap Apply for Creator Badge -> Submit Bio, Role, & Public Social Links -> Wait for Admin Verification -> Receive Verified Badge Push Alert -> Edit Portfolio & Film/Music Credits -> Connect Public Social Channels (OAuth) -> Post Native Update OR Auto-Sync Public Clips to ISMC Channel -> Reply to Audience Comments -> View Post Reach & Follower Count`

#### Assumptions & Success Criteria
- **Assumptions:** Creators must hold a public Creator/Business account on Meta/TikTok/YouTube for automated channel sync; personal private accounts cannot be synced via API and must use manual URL paste or native upload.
- **Success Criteria:** Creator application review takes < 48 hours; synced channel posts appear in ISMC within 15 minutes of polling or webhook trigger.

---

### 3.3 User Type 3: Cultural Organization / Partner (e.g., HARLEM WEEK, Firelight Media)

#### First-Person Case Scenarios
- **Partner Portal Access:** I receive an invite email from ImageNation and log into the Web Partner Portal.
- **Co-Branded Event & Content Submission:** I submit our co-presented event details (title, venue, time, poster, description) and our organization's social channel links for Admin approval.
- **Tracking Engagement:** During and after the festival, I log into the portal to view aggregate RSVP counts and click-throughs on our co-hosted events.

#### Arrow-Based Flowchart / User Story
`Receive Partner Invite Email -> Log in to Web Portal -> Complete Organization Profile -> Submit Co-Presented Event / Screening -> Submit Public Social Channel URLs -> Admin Approves Listing -> Event Appears in App with Partner Badge -> View Aggregate RSVP & Engagement Metrics`

#### Assumptions & Success Criteria
- **Assumptions:** Partners do not publish directly to the live app without Admin sign-off to protect festival schedule accuracy.
- **Success Criteria:** Partner submissions enter the Admin approval queue immediately with zero formatting errors.

---

### 3.4 User Type 4: Festival Moderator / Content Admin

#### First-Person Case Scenarios
- **Managing Festival Schedule & Venues:** I log into the Laravel Livewire Admin Panel. I create/edit festival editions (e.g., "24th Annual ImageNation Outdoors"), add screening nights, upload posters, attach Eventbrite URLs, and drop map coordinates for parks and afterparty venues.
- **Curating ISMC "Channels":** I manage the Sling-style Channels (*ImageNation Official*, *Revolution Awards*, *30 Years Archive*). I approve verified creators, paste or approve social post URLs into channels, and pin featured interviews to the top of the Home Hub.
- **Moderating User-Generated Content (UGC):** I open the Moderation Queue. When a user flags a comment or photo, I review it and choose to Dismiss, Hide Post, Warn User, or Suspend Account.
- **Sending Targeted Push Notifications:** When rain threatens an outdoor screening, I compose a push notification targeting only users who RSVP'd to tonight's Marcus Garvey Park event and send it immediately.

#### Arrow-Based Flowchart / User Story
`Log in to Web Admin Panel -> Navigate to Festival CMS -> Create/Update Event, Venue Pin, & Eventbrite Link -> Navigate to ISMC Channels -> Approve Creator Badges & Curate Channel Feeds -> Open Moderation Queue -> Review Flagged Posts/Comments -> Hide Content or Ban User -> Open Push Console -> Select Audience Segment -> Send Urgent Update`

#### Assumptions & Success Criteria
- **Assumptions:** Apple App Store & Google Play require active UGC moderation (report + block + 24-hour admin takedown SLA) for any app with social feeds.
- **Success Criteria:** Flagged content can be hidden from all mobile clients within 5 seconds of Admin action; targeted push notifications deliver within 60 seconds.

---

### 3.5 User Type 5: Super Admin (Gregory Gates / ImageNation Executive)

#### First-Person Case Scenarios
- **Platform Governance & Roles:** I log into the Web Admin Panel with full permissions. I create Moderator and Partner accounts and assign role permissions.
- **Year-Round Programming & Monetization Oversight:** I manage membership tiers, donation links, Revolution Awards announcements, and 30th Anniversary archive highlights.
- **Analytics & Sponsorship Reporting:** I view a dashboard showing Monthly Active Users (MAU), total RSVPs, top-performing ISMC channels, and retention between summer festival months and off-season months to share with sponsors and grantmakers.

#### Arrow-Based Flowchart / User Story
`Log in as Super Admin -> View Executive Analytics Dashboard -> Manage Admin/Moderator/Partner Roles -> Configure App-Wide Banners, Membership & Donate Links -> Audit Moderation Logs -> Export Sponsor & Grant Impact Reports (CSV/PDF)`

#### Assumptions & Success Criteria
- **Assumptions:** Super Admin has exclusive access to role management, API key configuration, and financial/sponsorship export reports.
- **Success Criteria:** Analytics dashboard loads in < 3 seconds and exports clean CSV/PDF reports for grant/sponsor reporting.

---

## 4. Final Dependencies

| Dependency | Provided By |
| :--- | :--- |
| Apple Developer Account (\$99/yr, Organization D-U-N-S verified) | Client (ImageNation) |
| Google Play Developer Account (\$25 one-time) | Client (ImageNation) |
| Brand Assets, Logos, Fonts (`Anybody`, `Ubuntu`), 30th Anniversary Media & Copy | Client (ImageNation) |
| Festival Schedule Data, Film Synopses, Artist Bios, Venue Addresses | Client (ImageNation) |
| Eventbrite Organization Account & API Key / Webhook Secret | Client (ImageNation) |
| Official Social Media Business/Creator Accounts (Instagram, Facebook, TikTok, YouTube, X) for OAuth App Review | Client (ImageNation) |
| Cloud Hosting, Managed PostgreSQL, Redis, & S3/R2 Storage Accounts | Client (billed directly) / Configured by Dev Team |
| Google Maps / Mapbox API Key & Firebase Project (FCM) | Client (billed directly) / Configured by Dev Team |
| Meta App Review Approval (Instagram/Facebook Graph API) | Third-Party Service (Meta) + Dev Team Submission |
| TikTok Developer App Review (Login Kit & Display API) | Third-Party Service (TikTok) + Dev Team Submission |
| X (Twitter) Developer API Tier (if X feed sync is enabled; \$200/mo Basic+) | Third-Party Service (X) + Client Billing |
| Mux or Cloudflare Stream Account (for native video hosting/HLS transcoding) | Third-Party Service + Client Billing |
| Flutter Mobile App, Laravel 13 + Livewire Admin/API, QA & Store Submission | Development Team |

---

## 5. Risks & Mitigations

| Risk | Severity | Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- |
| **Social API Restrictions ("Sling TV" Gap)** | Critical | Instagram, TikTok, LinkedIn, and Rizzle block personal home feed aggregation. | Set clear scope: build native ISMC + curated Creator/Brand "Channels" via official oEmbed/Creator APIs + OS Share Sheets. Document this in SOW. |
| **Meta / TikTok App Review Delays** | High | Official API approvals can take 2–6 weeks and require screencasts + privacy policy. | Start API app submissions in Week 2; use oEmbed/OpenGraph fallback so launch is never blocked by third-party review. |
| **Apple App Store Rejection (Guideline 4.2 / 1.2)** | High | Apps that look like WebView wrappers or lack UGC moderation are rejected. | Ensure 100% native Flutter UI for feeds/schedules, plus mandatory Report Post, Block User, and 24h Admin Takedown queue. |
| **X (Twitter) API Cost Escalation** | Medium | X API Basic (\$200/mo) has strict rate limits; Pro is \$5,000/mo. | Use public oEmbed for individual X post links in Phase 1; only add live X timeline sync if Client funds the API tier. |
| **Poor Cell Signal at Outdoor Parks** | Medium | Attendees at Marcus Garvey Park may struggle to load schedules/maps. | Implement offline-first SQLite/Hive caching in Flutter for festival schedules, "My Schedule", and QR passes. |
| **Video Bandwidth & Storage Costs** | Medium | Raw user-uploaded videos can crash servers or spike egress bills. | Enforce 60s/100MB upload limits in Phase 1 and route video through Mux or Cloudflare Stream (HLS adaptive bitrate). |

---

## 6. Basic Wireframes (Core Screens & CTAs)

### Screen 1: ISMC Home Hub (Sling-Style Channel Switcher)
```text
+------------------------------------------+
| [Logo: ImageNation 30]   [Search] [Bell] |
+------------------------------------------+
| CHANNELS (Horizontal Scroll Pills):      |
| [All] [*ImageNation*] [Filmmakers] [DJs] |
+------------------------------------------+
| PINNED BANNER:                           |
| "24th Outdoors: Tonight @ Marcus Garvey" |
| [View Tonight's Lineup ->]               |
+------------------------------------------+
| FEED CARD 1 (Native ISMC Post):          |
| (Avatar) @GregoryGates  [Verified]       |
| "Doors open at 6PM for Soul Train..."    |
| [        16:9 Photo / Video        ]     |
| [Like 42] [Comment 8] [Share Out ^]      |
+------------------------------------------+
| FEED CARD 2 (Synced Channel Embed):      |
| (Avatar) @ArtistName  [via YouTube]      |
| [     Playable Embedded Video      ]     |
| [Like 19] [Discuss in ISMC] [Open App]   |
+------------------------------------------+
| [Home]  [Festival]  [+]  [Map]  [Profile]|
+------------------------------------------+
```

### Screen 2: Festival Schedule & "My Calendar"
```text
+------------------------------------------+
| < Festival      [All Events | My Sched]  |
+------------------------------------------+
| [Aug 3] [Aug 10] [*Aug 17*] [Aug 24]     |
| Filter: [All Venues v] [Film & Music v]  |
+------------------------------------------+
| 6:00 PM · LIVE MUSIC                     |
| Jazzmobile & DJ Stormin' Norman          |
| Marcus Garvey Park                       |
| [ + Add to My Schedule ]  [ Details -> ] |
+------------------------------------------+
| 8:00 PM · FEATURE FILM (FREE)            |
| Soul Train Tribute                       |
| Marcus Garvey Park                       |
| [ ✓ RSVP'd (View QR) ]    [ Details -> ] |
+------------------------------------------+
| 10:30 PM · AFTERPARTY ($15-$20)          |
| Harlem Heritage Afterparty               |
| [ Get Tickets (Eventbrite) -> ]          |
+------------------------------------------+
| [Home]  [Festival]  [+]  [Map]  [Profile]|
+------------------------------------------+
```

### Screen 3: Create Post & Cross-Share Flow
```text
+------------------------------------------+
| [Cancel]       New Post        [Publish] |
+------------------------------------------+
| What's happening in the community?       |
|                                          |
| [ + Add Photo / Short Video ]            |
| [ Tag Festival Event: (Optional) v ]     |
| [ Paste Social Link (IG/TikTok/YT) ]     |
+------------------------------------------+
| After publishing, also share to:         |
| [x] Instagram Story   [ ] X / Twitter    |
| [ ] TikTok            [ ] Facebook       |
+------------------------------------------+
```

### Screen 4: User Profile & Linked Social Accounts
```text
+------------------------------------------+
| [Settings]    @FilmmakerName   [Share]   |
+------------------------------------------+
| (Avatar)   Bio: Harlem Indie Director    |
| [Verified Filmmaker]                     |
| 142 Followers   88 Following   12 Posts  |
+------------------------------------------+
| LINKED PLATFORMS (Creator Sync / Links): |
| [IG: Connected] [YT: Connected] [X: Link]|
+------------------------------------------+
| TABS: [ Posts ]  [ Saved ]  [ My RSVPs ] |
+------------------------------------------+
```

### Screen 5: Web Admin Panel (Laravel Livewire)
```text
+-------------------------------------------------------------------+
| IMAGENATION ADMIN | Dashboard | Events | Channels | UGC | Push    |
+-------------------+-----------------------------------------------+
| Quick Stats: 4,210 Users | 1,840 RSVPs | 3 Flagged Posts          |
+-------------------------------------------------------------------+
| FESTIVAL EVENTS                           [ + Add New Event ]     |
| ----------------------------------------------------------------- |
| Title                  | Date       | Venue        | RSVPs | Edit |
| Soul Train Tribute     | Aug 17     | Marcus Garvey| 612   | [..] |
| Harlem Afterparty      | Aug 17     | Heritage Ctr | 184   | [..] |
+-------------------------------------------------------------------+
| MODERATION QUEUE (App Store Compliance)                           |
| Post #904 flagged by 2 users -> [View] [Hide Post] [Ban User]     |
+-------------------------------------------------------------------+
```

---

## 7. Scope of Work (SOW) & Functional Requirements (FRS) Summary

### Phase 1: Festival Core + Native ISMC Community (MVP)
- **FR-01 Auth & Profiles:** Email/Password, Apple Sign-In, Google Sign-In, profile editing, interest tags, Creator verification request.
- **FR-02 Festival Guide:** Multi-edition schedule, film/artist detail pages, "My Schedule" sync, offline caching, interactive park/venue maps.
- **FR-03 Ticketing & RSVPs:** Free in-app RSVP with QR pass; Eventbrite integration (in-app checkout + webhook sync).
- **FR-04 Native ISMC Feed:** Create text/image posts, like, comment, follow/unfollow, bookmark, report/block UGC.
- **FR-05 Push Notifications:** Segment-based push (all users, by event RSVP, by interest) via FCM/APNs.
- **FR-06 Admin & Partner CMS:** Laravel 13 + Livewire panel for events, venues, creator approvals, UGC moderation, and push console.

### Phase 2: ISMC Multi-Platform Hub ("Sling TV" Channels)
- **FR-07 Channel Switcher:** Configurable horizontal channel bar (*Official*, *Filmmakers*, *Music*, *Partners*).
- **FR-08 Social Aggregation:** Official oEmbed + YouTube Data API + Instagram Business Graph API + TikTok Display API + OpenGraph fallback, cached in Redis.
- **FR-09 Cross-Posting:** Native OS share sheets + branded share cards to external social apps.

### Phase 3: Year-Round Media & Monetization
- **FR-10 Exclusive VOD & Archive:** HLS video streaming (Mux/Cloudflare Stream) for filmmaker interviews, Revolution Awards, and 30th Anniversary archive.
- **FR-11 Membership & Donations:** Stripe/donor integration matching ImageNation's web membership and crowdfunding flows.

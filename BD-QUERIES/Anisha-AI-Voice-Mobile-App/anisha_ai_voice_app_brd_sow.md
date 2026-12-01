# Anisha — AI-Powered Real-Time Voice Mobile Application (Android & iOS)
## Relevance Audit, Feasibility, Graphify Architecture, BA/SOW/FRD/ERD/Wireframes, User Flows, Tech Stack, Parallel Timeline, Recurring Costs & Client Email Reply

**Document Version:** `V1.0`  
**Date:** `2026-12-01`  
**Prepared For:** Ashu / Swati (Mobrilz / TrueWeb BD Pipeline)  
**Client Inquiry:** Anisha *(email addressed to Swati)*  
**Folder:** [`BD-QUERIES/Anisha-AI-Voice-Mobile-App/`](readme.md)  

---

## 1. Relevance Check & Cross-Repository Mapping

A repository-wide search across `KRUTKARSHPERSONAL` (`BD-QUERIES/`, `CONVERSATIONS/`, root `readme.md`, and OmniRoute persistent memory) confirmed **zero existing records** for **Anisha** or **Swati**. This is a **new BD Lead (#63)**.

However, several architectural patterns, recurring-cost models, and mobile delivery assets from existing `BD-QUERIES/` entries apply directly:

| Related BD Query | Node ID | Direct Reusable Relevance |
|---|---|---|
| [AI-E-Commerce-Assistant-Proposal-Planning](../AI-E-Commerce-Assistant-Proposal-Planning/readme.md) | `E1` | Multi-turn LLM session architecture, prompt-caching cost control, and SaaS recurring OPEX modeling. |
| [Digital-Audio-Course-Production-Requirements](../Digital-Audio-Course-Production-Requirements/readme.md) | `A4` | ElevenLabs voice synthesis licensing, audio quality workflows, and admin content asset management. |
| [ASK-CHEF-BRIAN-AI-DEVELOPMENT](../ASK-CHEF-BRIAN-AI-DEVELOPMENT/readme.md) | `A3` | Consumer AI assistant mobile app scoping and persona prompt safety. |
| [Daily-Memo-App](../Daily-Memo-App/readme.md) | `M5` | Flutter iOS/Android push notifications & reminder scheduling (`Remind me later`, missed-state logs), Play Store/App Store publishing, and verified live Mobrilz mobile links (`mykoreme.com`, `chalo-reisen.de`, `locafri.ch`). |
| [Moto-Vlogging-Subscription-App](../Moto-Vlogging-Subscription-App/readme.md) | `M16` | Recurring mobile subscription tiers and user account entitlement flows. |
| [fishswirlguideservice.com](../fishswirlguideservice.com/readme.md) | `M20` | Apple App Store / Google Play IAP rules, RevenueCat billing, Flutter + Laravel 13/Livewire evaluation, and mid-level parallel team sizing. |
| [varnikaindia.com](../varnikaindia.com/readme.md) & [MEP-Maintenance-App-Analysis](../MEP-Maintenance-App-Analysis/readme.md) | `M12`, `M4` | Package/phased commercial quoting and Flutter + Laravel 13/Livewire admin delivery patterns. |

---

## 2. Executive Analysis: What Does the Client Want? Is It Doable? What Is the Right Approach?

### 2.1 Unpacking the Client's Ask
Anisha is exploring an **Android & iOS mobile application** and wants a **detail-first email quotation** (explicitly asking *not* to schedule a call before reviewing details over email) covering **8 product/engineering areas** and **4 commercial questions**:

1. **8 Functional & Delivery Requirements:**
   - User registration and secure login
   - AI-powered, real-time voice interaction
   - Subscription plans and payment gateway integration
   - User profiles and progress tracking
   - Push notifications and reminders
   - Admin dashboard to manage users and content
   - Backend, database, and cloud hosting
   - Google Play Store & Apple App Store deployment + ongoing maintenance
2. **4 Commercial / Technical Questions:**
   - Package-wise pricing
   - Estimated development timeline
   - Recommended technology stack
   - Recurring costs (hosting, APIs, maintenance, third-party services)

### 2.2 Feasibility Verdict: **Yes — 100% Doable, With 3 Non-Negotiable Realities**
Technically, every feature Anisha requested is standard, production-ready in late 2026 using mature SDKs (Flutter + WebRTC/WebSocket Voice AI + RevenueCat/IAP + Laravel 13/Livewire or Node.js + FCM/APNs). However, an honest BA/Architect must surface **three realities upfront** so neither side under-budgets or gets rejected during store review:

1. **Reality 1 — Real-Time Voice AI Is Metered Per Minute (Unit-Economics Trap):**
   - Unlike static text chatbots, real-time full-duplex voice AI costs **`$0.02` to `$0.25+` per active conversation minute** depending on model choice and conversation length (because multi-turn WebSocket/WebRTC audio resends session history unless prompt caching and sliding context windows are implemented).
   - **Architectural Requirement:** The backend *must* enforce **per-tier monthly voice-minute quotas**, **idle silence timeouts**, **max session duration caps**, and **server-issued ephemeral session tokens** (never embedding AI API keys in the mobile binary).
2. **Reality 2 — Apple & Google App Store Billing Mandate (Payment Gateway Trap):**
   - Anisha asked for *"Subscription plans and payment gateway integration."* Inside iOS and Android apps, **digital AI voice subscriptions and in-app features MUST use Apple In-App Purchase (StoreKit 2) and Google Play Billing** (unless operating strictly under narrow regional external-link exemptions such as US-only App Store external links, which still carry friction and review scrutiny).
   - **Commission Impact:** Both Apple and Google charge **15%** under their Small Business / Developer programs (first `$1M USD` annual revenue) and **30%** thereafter. Using **RevenueCat** on top of Apple/Google IAP unifies cross-platform entitlements (`$0/mo` up to `$2,500` Monthly Tracked Revenue, then `1%`), while **Stripe / Razorpay** is best used only if there is a separate web checkout portal or physical/non-digital service.
3. **Reality 3 — "Progress Tracking" & "Content" Are Undefined Domains:**
   - Voice AI + progress tracking can mean **language learning**, **mental wellness/coaching**, **interview prep**, **sales training**, **fitness/habit coaching**, or **medical/tutoring**. Content structure (modules, lessons, scores, streaks, AI rubrics) changes the Admin CMS and Progress dashboard effort significantly.

### 2.3 The Right Approach: 3-Package Tiered Architecture
Because Anisha explicitly asked for **package-wise pricing** before sharing domain specifics, the smartest BD and engineering approach is a **3-Tier Package Structure** built on one clean, extensible core:

- **Package 1 — Core MVP (Launch Edition):** Fast, reliable store-ready launch covering Auth (Email/OTP + Google/Apple Sign-In), 1 core AI real-time voice persona/mode with minute-quota guardrails, Subscription paywall (2–3 tiers via Apple/Google IAP + RevenueCat), basic User Profile & Session History/Streaks, Local + Push Reminders, Essential Web Admin Dashboard (Users, Subscriptions, System Prompt/Content CRUD, Usage Logs), Cloud Setup, and Play Store / App Store submission.
- **Package 2 — Growth (Full Product Edition — *Recommended*):** Everything in MVP **plus** structured **Content Library & Guided Programs** (modules/topics linked to AI voice scenarios), **Post-Session AI Scoring & Progress Analytics** (rubric feedback, milestones, visual progress charts, transcripts), **Multi-Persona / Voice Selection**, **Smart Behavior-Triggered Push Reminders** (streak-at-risk, missed-goal nudges), **Coupon/Promo & Trial Management**, and enhanced **Admin Analytics & Cost-Per-User Telemetry**.
- **Package 3 — Scale (Enterprise / Custom AI & Multi-Language Edition):** Everything in Growth **plus** **RAG Knowledge Base Upload** (PDF/doc ingestion so the AI speaks strictly from client-curated material), **Multi-Language & Accent Switching**, **Web Companion Access** (optional browser voice client), **Advanced Safety/Compliance Guardrails** (PII redaction, topic moderation logs), **Referral/Affiliate or Team/B2B Seat Management**, and CI/CD + staging/prod cloud automation.

---

## 3. Graphify System & Domain Topology

```mermaid
flowchart TD
    subgraph CLIENTS["Client Applications (Flutter Mobile + Web Admin)"]
        GUEST["Guest / Prospective User (Mobile App)"]
        USER["Registered Free & Paid Users (Flutter iOS & Android)"]
        C_ADMIN["Content & Ops Admin (Web Browser)"]
        S_ADMIN["Super Admin / Finance Owner (Web Browser)"]
    end

    subgraph EDGE["Security, Auth & Realtime Voice Transport"]
        AUTH["Auth Gateway (JWT + Apple/Google OAuth + OTP)"]
        TOKEN_SVC["Voice Session Token & Quota Gatekeeper"]
        AUDIO_GW["Real-Time Voice Transport (WebRTC / WebSocket + VAD)"]
    end

    subgraph CORE["Backend Core & Workers (Laravel 13 + Livewire 3 / PostgreSQL + Redis)"]
        API["REST API & Webhook Engine"]
        ADMIN_UI["Livewire 3 / Filament Admin Dashboard"]
        PROGRESS["Progress, Streaks & AI Rubric Engine"]
        QUEUE["Redis Queue & Reminder Scheduler"]
        PG["PostgreSQL (Users, Subscriptions, Transcripts, Progress, Content)"]
    end

    subgraph EXT["Third-Party Services & Store Ecosystem"]
        VOICE_AI["Real-Time Voice AI (OpenAI Realtime / Gemini Live / ElevenLabs)"]
        STORE_IAP["Apple App Store IAP & Google Play Billing + RevenueCat"]
        WEB_PAY["Optional Web Payment Gateway (Stripe / Razorpay)"]
        PUSH["FCM (Android) & APNs (iOS) Push Delivery"]
        STORAGE["Object Storage (S3 / R2 for Avatars, Content & Audio Logs)"]
    end

    GUEST --> AUTH
    USER --> AUTH
    USER --> AUDIO_GW
    C_ADMIN --> ADMIN_UI
    S_ADMIN --> ADMIN_UI

    AUTH --> API
    USER --> TOKEN_SVC
    TOKEN_SVC --> API
    TOKEN_SVC --> VOICE_AI
    AUDIO_GW <-->|"Low-Latency Bidirectional Audio"| VOICE_AI

    API --> PG
    API --> PROGRESS
    API --> QUEUE
    ADMIN_UI --> API
    PROGRESS --> PG

    STORE_IAP -->|"Subscription Webhooks"| API
    WEB_PAY -->|"Optional Web Checkout Webhooks"| API
    QUEUE --> PUSH
    PUSH --> USER
    API --> STORAGE
```

---

## 4. BRD, Package-Wise SOW & Functional Requirements (FRD)

### 4.1 Business Requirements Document (BRD)
- **Business Objective:** Launch a monetizable, cross-platform (Android & iOS) consumer mobile application centered on low-latency, natural real-time AI voice conversations, backed by recurring subscription billing, habit-forming progress tracking, automated reminders, and a centralized web Admin Panel for content, user, and AI-cost control.
- **Key Success Drivers:**
  1. **Sub-Second Voice Responsiveness:** Natural turn-taking, barge-in (interrupting the AI mid-sentence), and clear status indicators (`Listening`, `Thinking`, `Speaking`).
  2. **Predictable Gross Margin:** Prevent runaway voice AI API bills through strict server-side minute allowances, hard session timeouts, silence detection, and model-tier routing (e.g., Mini/Flash vs. Flagship).
  3. **Frictionless Store Compliance:** Pass Apple App Store & Google Play Store review cleanly (account deletion button inside app, clear subscription auto-renewal disclosures, restore purchases, microphone permission rationale, and AI safety disclaimers).
  4. **Habit Retention:** Progress milestones + timely push reminders convert free/trial users into long-term subscribers.

### 4.2 Statement of Work (SOW) — Package Breakdown

| Capability Module | Package 1: Core MVP | Package 2: Growth *(Recommended)* | Package 3: Scale |
|---|---|---|---|
| **Mobile Platform (Flutter iOS & Android)** | Included | Included | Included (+ optional Web companion) |
| **User Auth & Security** | Email/Password + OTP + Google & Apple Sign-In + In-App Account Deletion | + Biometric lock option + Device session management | + SSO / Organization seats (if B2B) |
| **Real-Time AI Voice Engine** | 1 Default AI Persona, Push-to-Talk & Hands-Free VAD, Live Transcript, Minute Quota Meter | + Multiple AI Personas/Voices, Guided Scenario Prompts, Post-Call Summary & Scoring | + Custom RAG Knowledge Base (PDF/Docs), Multi-Language Switching, Moderation Guardrails |
| **Subscriptions & Payments** | Apple IAP + Google Play Billing via RevenueCat (Free + Monthly/Annual Paid) | + Free Trial, Intro Offers, Promo Codes, Upgrade/Downgrade, Grace-Period Handling | + Optional Web Checkout Portal (Stripe/Razorpay) synced to mobile entitlement |
| **Profiles & Progress Tracking** | User Profile, Total Minutes/Sessions, Basic Streak Counter, Past Transcripts | + Structured Modules/Topics, Skill/Goal Progress Bars, Score Trends, Saved Takeaways | + Custom Exportable Progress Reports & Personalized AI Next-Step Recommendations |
| **Push Notifications & Reminders** | FCM + APNs setup, User-Chosen Daily Reminder Time, Trial Expiry Alerts | + Smart Behavioral Triggers (Streak-at-Risk, Inactive 3-Day Nudge, New Content Alert) | + Timezone-Optimized Campaign Builder & Rich Deep-Linking |
| **Web Admin Dashboard** | User List, Manual Plan Override, System Prompt/Content CRUD, Basic Revenue/Usage View | + Guided Modules CMS, Push Broadcasts, Detailed AI Minute & Cost-Per-User Telemetry | + Multi-Admin RBAC (Content vs. Super Admin), Audit Logs, RAG Document Manager |
| **Deployment & Handover** | Cloud Provisioning, Staging + Prod, Play Store & App Store Submission + 30-Day Bug Warranty | + Store Optimization Checklist, Crashlytics/Sentry + 45-Day Post-Launch Support | + Load Testing, Multi-Env CI/CD + 60-Day SLA Support |

### 4.3 Functional Requirements Document (FRD)
- **FR-01 Identity, Onboarding & Compliance:** Email/Password + OTP verification, Google Sign-In, Apple Sign-In (mandatory on iOS when any third-party social login exists), password reset, onboarding preferences capture, and mandatory self-service **"Delete Account"** flow (hard/anonymized purge per Apple & Google Play policy).
- **FR-02 Real-Time Voice Interaction Pipeline:**
  - Client requests a short-lived session token from backend (`POST /api/v1/voice/sessions`).
  - Backend verifies active entitlement + remaining monthly voice minutes (`remaining_seconds > 0`), creates a `voice_session` record, and returns an ephemeral WebRTC/WebSocket token + persona config.
  - Flutter app opens microphone stream (with noise suppression/echo cancellation), supports barge-in interruption, displays live partial/final transcript, handles mid-call network drop/reconnect, and posts final duration + transcript/metrics on close (with server heartbeat fallback so crashed apps cannot bypass minute billing).
- **FR-03 Subscription Entitlements & Billing:**
  - RevenueCat SDK wraps Apple StoreKit 2 and Google Play Billing.
  - Paywall fetches live localized pricing from stores; supports Monthly, Annual, Free Trial, and **"Restore Purchases"**.
  - Server listens to RevenueCat signed webhooks (`INITIAL_PURCHASE`, `RENEWAL`, `CANCELLATION`, `BILLING_ISSUE`, `EXPIRATION`) to keep PostgreSQL entitlements authoritative and unlock/lock voice minutes within seconds.
- **FR-04 User Profile & Progress Tracking:**
  - Stores goals, preferred voice/speed, notification preferences, and timezone.
  - Tracks completed sessions, cumulative speaking minutes, daily streaks, topic/module completion percentage, and (in Growth+) AI-evaluated post-session scores and key action items.
- **FR-05 Push Notifications & Reminders:**
  - Device token registration per user/device (`fcm_token` + OS + timezone).
  - Queue worker dispatches scheduled daily reminders in the user's local timezone, respects quiet hours and opt-out toggles, and supports deep links directly into a voice session or progress screen.
- **FR-06 Admin Dashboard (Web):**
  - Role-based login (2FA enabled for Super Admin).
  - Manage users (search, view session history, grant complimentary/support minutes, suspend).
  - Manage content (AI personas, system prompts, conversation topics/modules, welcome messages, optional audio assets).
  - Monitor real-time AI consumption (minutes consumed vs. subscription revenue) and trigger manual/scheduled push campaigns.
- **FR-07 Security, Privacy & Observability:**
  - Zero AI provider API keys inside mobile app binaries.
  - TLS 1.3 in transit, AES-256 at rest, encrypted backups, Sentry/Crashlytics error tracking, structured API audit logs.

---

## 5. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USER ||--o{ USER_AUTH_PROVIDER : authenticates_via
    USER ||--o| USER_PROFILE : owns
    USER ||--o{ DEVICE_TOKEN : registers
    USER ||--o{ SUBSCRIPTION : holds
    SUBSCRIPTION_PLAN ||--o{ SUBSCRIPTION : defines
    USER ||--o{ VOICE_QUOTA_LEDGER : tracks_minutes
    USER ||--o{ VOICE_SESSION : initiates
    AI_PERSONA ||--o{ VOICE_SESSION : powers
    CONTENT_MODULE ||--o{ VOICE_SESSION : guides
    VOICE_SESSION ||--o{ VOICE_TURN : records
    VOICE_SESSION ||--o| SESSION_PROGRESS_EVALUATION : produces
    USER ||--o{ USER_MODULE_PROGRESS : advances
    CONTENT_MODULE ||--o{ USER_MODULE_PROGRESS : measures
    USER ||--o{ REMINDER_SCHEDULE : configures
    NOTIFICATION_CAMPAIGN ||--o{ NOTIFICATION_LOG : dispatches
    USER ||--o{ NOTIFICATION_LOG : receives
    ADMIN_USER ||--o{ ADMIN_AUDIT_LOG : performs
```

---

## 6. Wireframes (ASCII Layout Blueprints)

### 6.1 Mobile App Screens (Flutter — Android & iOS)

```text
+-----------------------------------+    +-----------------------------------+
|  [1] WELCOME / LOGIN              |    |  [2] HOME & PROGRESS DASHBOARD    |
+-----------------------------------+    +-----------------------------------+
|        ( App Logo / Brand )       |    |  Hi, Anisha!       [Streak: 7d]   |
|   "Your Real-Time AI Voice Guide" |    |  Remaining Voice: 42 / 60 mins    |
|                                   |    |  [===========================---] |
|  [ Continue with Google ]         |    |                                   |
|  [ Continue with Apple  ]         |    |  TODAY'S RECOMMENDED TOPIC        |
|  -------- or use email ---------  |    |  +-----------------------------+  |
|  Email: [___________________]     |    |  | Module 3: Daily Confidence  |  |
|  [ Send OTP / Continue ]          |    |  | 5-10 min guided voice call  |  |
|                                   |    |  | [   Start Voice Session   ] |  |
|  By continuing, you agree to      |    |  +-----------------------------+  |
|  Terms & Privacy Policy           |    |                                   |
|                                   |    |  YOUR PROGRESS                    |
|                                   |    |  Sessions: 14 | Avg Score: 84%    |
|                                   |    |  [Home] [Topics] [Voice] [Profile]|
+-----------------------------------+    +-----------------------------------+

+-----------------------------------+    +-----------------------------------+
|  [3] REAL-TIME VOICE SESSION      |    |  [4] SUBSCRIPTION PAYWALL         |
+-----------------------------------+    +-----------------------------------+
|  < End      04:12 / 15:00   [CC]  |    |  Unlock Unlimited Voice Coaching  |
|                                   |    |  Choose your plan:                |
|         .---------------.         |    |  +-----------------------------+  |
|        /   ((  AI   ))   \        |    |  | (*) ANNUAL PRO — Save 35%   |  |
|       |   Animated Orb    |       |    |  | $79.99/yr | 300 mins/month  |  |
|        \   "Speaking..." /        |    |  | 7-day free trial included   |  |
|         '---------------'         |    |  +-----------------------------+  |
|                                   |    |  | ( ) MONTHLY PRO             |  |
|  Live Transcript:                 |    |  | $9.99/mo  | 300 mins/month  |  |
|  AI: "Great point! How would you  |    |  +-----------------------------+  |
|       handle that in real life?"  |    |                                   |
|  You: "I would start by asking.." |    |  [ Start 7-Day Free Trial ]       |
|                                   |    |  Auto-renews. Cancel anytime in   |
|   [ Mute Mic ]    [ End Call ]    |    |  App Store / Google Play.         |
+-----------------------------------+    |  Restore Purchases | Terms | Privacy|
                                         +-----------------------------------+

+-----------------------------------+
|  [5] PROFILE, REMINDERS & SAFETY  |
+-----------------------------------+
|  Profile Photo   Anisha Sharma    |
|  Plan: Annual Pro (Renews Jan 27) |
|  Manage Subscription >            |
|  -------------------------------- |
|  REMINDERS & NOTIFICATIONS        |
|  Daily Practice Reminder   [ ON ] |
|  Reminder Time:       [ 08:30 AM ]|
|  Streak-at-Risk Alerts     [ ON ] |
|  -------------------------------- |
|  VOICE PREFERENCES                |
|  AI Voice Persona:  [ Warm / EN ] |
|  Speech Speed:      [   1.0x    ] |
|  -------------------------------- |
|  Account & Privacy                |
|  Export My Data                   |
|  [ Delete Account ]               |
+-----------------------------------+
```

### 6.2 Web Admin Dashboard (Laravel 13 + Livewire 3)

```text
+-----------------------------------------------------------------------------+
|  APP ADMIN PORTAL        [Env: Production]        Admin: SuperAdmin [2FA]   |
+-------------------+---------------------------------------------------------+
|  Navigation       |  OVERVIEW & AI UNIT ECONOMICS (Last 30 Days)            |
|  - Dashboard      |  +---------------+ +---------------+ +---------------+  |
|  - Users (1,420)  |  | Active Paid   | | Voice Mins    | | Est. AI Cost  |  |
|  - Subscriptions  |  | Subscribers   | | Used (Month)  | | vs Revenue    |  |
|  - AI Personas    |  | 318 (+14%)    | | 18,450 mins   | | $742 / $3,180 |  |
|  - Content/Topics |  +---------------+ +---------------+ +---------------+  |
|  - Voice Logs     |                                                         |
|  - Push Campaigns |  CONTENT & AI PERSONAS                                  |
|  - Cost & Quotas  |  | Persona Name | Model Tier | Prompt Ver | Status   |  |
|  - Audit Logs     |  | Coach Maya   | Realtime-M | v2.4       | Active   |  |
|  - Settings       |  | Mentor Alex  | Gemini-L   | v1.9       | Active   |  |
|                   |  [ + Add Persona / Edit System Prompt / Publish ]       |
|                   |                                                         |
|                   |  RECENT USERS & QUOTA OVERRIDES                         |
|                   |  | User        | Plan       | Mins Used | Action     |  |
|                   |  | user@ex.com | Monthly    | 295 / 300 | [+30m/Ban] |  |
+-------------------+---------------------------------------------------------+
```

---

## 7. Detailed User Flows, Arrow Flowcharts, Assumptions, Success Criteria & Final Dependencies

### User Type 1: Guest / Prospective User (Unauthenticated Mobile Visitor)

#### 1.1 First-Person Flow (Case Scenarios)
> "I find the app on the Google Play Store or Apple App Store and download it to my phone. When I open it for the first time, I see three clean onboarding slides explaining how the real-time AI voice assistant works and how my progress is tracked. On the third slide, I can choose to preview a 30-second sample voice greeting or go straight to Sign Up. If I tap 'Continue with Google' or 'Continue with Apple', the native OS sheet appears and authenticates me without typing a long password. If I prefer email, I enter my email address, receive a 6-digit OTP code, enter it, and land on a quick 2-question setup asking my goal and preferred daily reminder time. If I deny microphone or notification permissions right now, the app does not crash—it politely saves my preferences and explains why microphone access will be needed when I start my first voice call."

#### 1.2 Arrow-Based Flowchart / User Story (Text & Arrows Only)
`[Downloads App from Play Store / App Store] -> [Opens App and Views 3-Slide Onboarding] -> [Taps Optional 30s Sample Preview OR Proceeds to Auth] -> [Selects Google / Apple Sign-In OR Email + 6-Digit OTP] -> [Verifies Account and Accepts Terms/Privacy] -> [Sets Goal and Preferred Reminder Time] -> [Grants or Defers Notification Permission] -> [Enters Authenticated Home Dashboard as Free/Trial User]`

#### 1.3 Assumptions & Success Criteria
- **Assumptions:** (1) Apple Sign-In is mandatory on iOS if Google Sign-In is offered (App Store Guideline 4.8); (2) Unauthenticated guests cannot initiate live AI voice calls to prevent anonymous API cost abuse; (3) Email OTP expires in 10 minutes with rate limiting (max 5 attempts / 15 mins).
- **Success Criteria:** (1) Onboarding-to-registered conversion completes in under 45 seconds; (2) Denying push or mic permissions at onboarding degrades gracefully with clear re-prompt UI later; (3) Zero API keys exposed in client network traffic.

#### 1.4 Final Dependencies (User Type 1)
| Dependency | Provided By |
|---|---|
| Apple Developer Account (with Sign In with Apple capability) | Client |
| Google Cloud Project (OAuth 2.0 Client IDs for Android & iOS) | Client / Development Team |
| Transactional Email / SMTP Provider for OTP (e.g., Postmark / AWS SES / Resend) | Client / Development Team |
| Privacy Policy, Terms of Service & AI Disclaimer URLs | Client |
| Brand Name, App Icon, Splash Screen & Onboarding Copy | Client |

---

### User Type 2: Free / Trial Registered User (Authenticated Non-Paying or Trialing User)

#### 2.1 First-Person Flow (Case Scenarios)
> "Now that I am logged in on the Free tier, I see a small starter allowance on my dashboard—for example, 10 free voice minutes (or a 7-day trial upon starting a store subscription). I tap 'Start Voice Session'. The app asks for microphone permission with a clear message; I tap 'Allow'. Within 1 second, a live voice session opens. I speak naturally, and if the AI starts giving a long answer, I interrupt it by speaking again—it stops talking immediately and listens to me while showing live text captions below the animated orb. When my free allowance reaches 1 minute remaining, a subtle banner warns me. Once my free minutes hit zero, the call wraps up cleanly instead of cutting off mid-word, saves my session summary and streak, and presents the Subscription Paywall showing Monthly and Annual plans. If I tap 'Maybe Later', I can still view my profile, past transcripts, and progress history in read-only mode."

#### 2.2 Arrow-Based Flowchart / User Story (Text & Arrows Only)
`[Logs into Free Account] -> [Views Remaining Free Minutes on Dashboard] -> [Taps Start Voice Session] -> [Grants Microphone Permission] -> [App Requests Ephemeral Voice Token from Backend] -> [Backend Checks Quota > 0 and Opens Session] -> [User Speaks Live with Barge-In and Live Captions] -> [Receives 1-Min Warning -> Session Ends Gracefully at Quota Limit] -> [Saves Transcript and Progress] -> [Displays Subscription Paywall with Upgrade or Maybe Later Options]`

#### 2.3 Assumptions & Success Criteria
- **Assumptions:** (1) Free tier has a strict lifetime or monthly cap (e.g., 5–10 voice mins) to prevent multi-account abuse; (2) One device/account fingerprint check prevents infinite free trial looping; (3) Past transcripts and profile remain accessible even after free quota expires.
- **Success Criteria:** (1) Audio round-trip latency under 600–900 ms on normal 4G/Wi-Fi; (2) Quota reaches zero and closes session accurately within +/- 3 seconds of allowance; (3) Paywall loads localized store prices in under 2 seconds.

#### 2.4 Final Dependencies (User Type 2)
| Dependency | Provided By |
|---|---|
| Free-Tier Minute Cap & Trial Policy Rules | Client |
| Real-Time Voice AI API Account & Billing Key (OpenAI / Gemini / ElevenLabs) | Client |
| Apple App Store Connect & Google Play Console Subscription Product IDs | Client / Development Team |
| RevenueCat Project & API Keys | Client / Development Team |

---

### User Type 3: Paid Subscriber / Active User (Monthly or Annual Plan)

#### 3.1 First-Person Flow (Case Scenarios)
> "On the Paywall, I select the Annual Pro plan with a 7-day free trial and confirm payment using Face ID (Apple Pay) or Google Play Billing. Within seconds, my dashboard unlocks my full monthly voice allowance (for instance, 300 minutes) and all guided topics. Over the next weeks, I receive a daily push reminder at 8:30 a.m. my local time; tapping the notification deep-links me directly into today's topic. After each voice call, the app logs my duration, updates my 14-day streak, records my completion progress across modules, and saves a short AI summary with key takeaways I can review anytime. If I switch phones and reinstall the app, I tap 'Restore Purchases' (or log in with the same account) and my active subscription and progress sync immediately. If my renewal card fails or I cancel in the store, the app enters a grace period warning, then cleanly reverts to Free read-only status at period end without deleting my history. If I ever want to leave permanently, I go to Profile -> Delete Account, confirm, and my account and voice records are purged."

#### 3.2 Arrow-Based Flowchart / User Story (Text & Arrows Only)
`[Selects Monthly or Annual Plan on Paywall] -> [Completes Apple IAP or Google Play Billing Checkout] -> [RevenueCat Webhook Updates Backend Entitlement] -> [Unlocks Full Monthly Voice Quota and Guided Topics] -> [Receives Scheduled Local-Time Push Reminder] -> [Taps Notification Deep Link into Voice Session] -> [Completes Voice Call -> AI Saves Summary, Score, and Streak Progress] -> [Renews Automatically OR Handles Billing Grace Period / Restore Purchases / Account Deletion]`

#### 3.3 Assumptions & Success Criteria
- **Assumptions:** (1) Subscriptions auto-renew through Apple/Google stores; cancellations and refunds are managed natively via App Store / Play Store links; (2) Unused monthly voice minutes do not roll over unless explicitly requested by client; (3) Account deletion permanently anonymizes/purges PII within store-mandated SLA (immediately or within 30 days).
- **Success Criteria:** (1) Purchase-to-entitlement unlock latency under 5 seconds; (2) Scheduled reminders fire within +/- 2 minutes of user's chosen local time; (3) Restoring purchases on a second device syncs 100% of active entitlements and progress history.

#### 3.4 Final Dependencies (User Type 3)
| Dependency | Provided By |
|---|---|
| Subscription Tier Pricing, Trial Length & Monthly Minute Allowances | Client |
| Apple App Store Paid Apps Agreement & Tax/Banking Setup | Client |
| Google Play Merchant Account & Payout Setup | Client |
| Firebase Cloud Messaging (FCM) & Apple Push Notification Service (APNs) Keys | Development Team / Client |
| Domain & SSL Setup for Deep Links (`applinks` / `assetlinks.json`) | Client / Development Team |

---

### User Type 4: Content & Operations Admin (Client Team Member)

#### 4.1 First-Person Flow (Case Scenarios)
> "I log in to the web Admin Portal on my laptop with my email, password, and 2FA code. My role gives me access to Content, Personas, Push Campaigns, and User Support—without access to billing configuration or system-wide payout keys. Today I want to launch a new coaching topic: I open 'Content & Modules', create 'Module 5: Handling Difficult Conversations', write the topic description, assign it to an AI Voice Persona, edit the persona's system prompt instructions, and test the prompt in a quick admin preview before flipping status from Draft to Published. Immediately, mobile app users see Module 5 in their Topics tab. Next, I schedule a push notification for inactive users for tomorrow at 6:00 p.m. Later, a customer emails support saying a poor hotel Wi-Fi connection dropped her call and ate 10 minutes; I search her email in Users, inspect her recent session logs (duration and disconnect reason), and click 'Grant +15 Bonus Minutes' with a support note."

#### 4.2 Arrow-Based Flowchart / User Story (Text & Arrows Only)
`[Logs into Web Admin Dashboard with 2FA] -> [Opens AI Personas or Content Modules CMS] -> [Creates or Edits Topic, Voice Persona, and System Prompt] -> [Previews and Publishes Content to Live Mobile Apps] -> [Schedules Segmented Push Notification Campaign] -> [Searches User Support Ticket in Users Table] -> [Inspects Session Logs and Grants Bonus Minutes or Resolves Issue]`

#### 4.3 Assumptions & Success Criteria
- **Assumptions:** (1) Prompt changes apply to *new* voice sessions immediately without forcing a mobile app store update; (2) Content Admins cannot change RevenueCat/Store product prices or export raw payment/PII dumps without Super Admin rights; (3) Every bonus-minute grant or user suspension writes an immutable audit log entry.
- **Success Criteria:** (1) Publishing a content module reflects in mobile app API responses within 60 seconds; (2) Admin user search returns results in under 500 ms; (3) 100% of manual quota adjustments are logged with admin ID and reason.

#### 4.4 Final Dependencies (User Type 4)
| Dependency | Provided By |
|---|---|
| Initial Content Curriculum, Topics & AI System Prompts | Client |
| Voice Tone, Guardrails & Prohibited-Topic Rules | Client |
| List of Initial Admin Staff Emails & Role Assignments | Client |
| Admin Dashboard UI, RBAC & Audit Logging Implementation | Development Team |

---

### User Type 5: Super Admin / Platform Owner (Anisha / Business Owner)

#### 5.1 First-Person Flow (Case Scenarios)
> "I sign in to the Super Admin Dashboard using mandatory 2FA. At a glance, I see Active Subscribers, Churn Rate, Total Voice Minutes Consumed this month, and Estimated AI API Spend compared against Gross Subscription Revenue so I know my net margin every day. If a specific AI voice provider experiences latency or spikes in cost, I open 'Voice Engine Config', switch the default model tier (for example, from flagship to mini for Free/Trial users while keeping flagship for Annual Pro users), and set a hard daily spend circuit-breaker cap. I can also view flagged moderation alerts, manage Admin staff permissions, adjust monthly minute limits mapped to each subscription plan ID, and export monthly cohort and revenue CSV reports for my accountant."

#### 5.2 Arrow-Based Flowchart / User Story (Text & Arrows Only)
`[Signs into Super Admin Portal with Mandatory 2FA] -> [Reviews Executive KPIs: MRR, Churn, Voice Minutes, AI API Cost vs Revenue] -> [Configures Plan Minute Quotas and AI Model Tier Routing per Plan] -> [Sets Global Daily Spend Cap and Moderation Guardrails] -> [Manages Admin Roles and Reviews Audit Logs] -> [Exports Monthly Revenue and Usage Reports]`

#### 5.3 Assumptions & Success Criteria
- **Assumptions:** (1) Changing subscription dollar prices still happens in Apple App Store Connect & Google Play Console, while minute allowances and model routing per plan ID are dynamically controlled in the Super Admin panel; (2) All infrastructure accounts (AWS/DO, Apple, Google, OpenAI/Gemini/ElevenLabs, RevenueCat) remain legally owned by the client.
- **Success Criteria:** (1) Cost-vs-revenue dashboard reconciles voice session logs within +/- 2% of provider billing; (2) Daily global AI spend alert triggers email/Slack notification automatically at 80% and 100% threshold; (3) Role changes take effect on next admin action immediately.

#### 5.4 Final Dependencies (User Type 5)
| Dependency | Provided By |
|---|---|
| Cloud Hosting Account & Credit Card (AWS / DigitalOcean / GCP) | Client |
| Company Legal Entity & D-U-N-S Number (Required for Apple/Google Organization Accounts) | Client |
| Alert Email / Slack Webhook for Daily Spend Circuit-Breaker | Client |
| Full Telemetry, Margin Calculation & Store Deployment Handover | Development Team |

---

### 7.5 Consolidated Master `Final Dependencies` Table

| Dependency | Provided By |
|---|---|
| Apple Developer Program Account ($99/yr) & D-U-N-S Organization Verification | Client |
| Google Play Console Account ($25 one-time) & 12 Closed-Beta Testers (if new org account) | Client |
| Real-Time Voice AI API Account & Billing (OpenAI Realtime / Gemini Live / ElevenLabs) | Client |
| Cloud Hosting Account (AWS / DigitalOcean / GCP) + Domain Name | Client |
| Transactional Email / OTP Service (AWS SES / Postmark / Resend) | Client |
| Brand Assets (Logo, App Icon, Color Palette), Onboarding Copy & Voice Persona Prompts | Client |
| Initial Content Modules, Progress Metrics Definition & Moderation Rules | Client |
| Privacy Policy, Terms of Service & AI Usage Disclaimer Legal Pages | Client |
| RevenueCat Account Setup + Apple/Google IAP Product Configuration | Client + Development Team |
| Firebase Project (FCM Push Notifications & Crashlytics) | Development Team + Client |
| Flutter Android & iOS App Codebase, Local Storage & Real-Time Audio Client | Development Team |
| Backend API, Database Schema, Quota Gatekeeper, Push Scheduler & Web Admin Dashboard | Development Team |
| End-to-End QA Testing, Store Compliance Submission & Handover Documentation | Development Team |

---

## 8. Platform & Technology Stack Evaluation (With Explicit Contradictions)

### 8.1 Recommended Platform per User Type

| User Type | Recommended Platform | Rationale |
|---|---|---|
| **Guest / Free / Paid End Users** | **Cross-Platform Mobile App (Android & iOS)** + **Lightweight Marketing Landing Page** (`yourdomain.com` for store badges, Privacy/Terms, Deep Links) | Core value is hands-free real-time voice interaction, local-time push reminders, and native App Store / Play Store subscriptions. A tiny 1–2 page landing site is also **mandatory** for Apple/Google review (Privacy Policy, Support URL, Universal Links). |
| **Content & Ops Admin** | **Web Admin Dashboard** (`admin.yourdomain.com`) | Prompt editing, user log inspection, and push campaign scheduling require desktop tables and multi-field forms—building an admin mobile app wastes budget. |
| **Super Admin / Owner** | **Web Admin Dashboard (RBAC-Protected)** | Executive cost-vs-revenue reporting, CSV exports, and AI model/quota controls belong in a secure 2FA web portal. |

### 8.2 Tech Stack Evaluation: Flutter vs. Laravel 13 + Livewire vs. React/Next + Node.js

| Layer | Option A: **Flutter + Laravel 13 & Livewire 3 + Ephemeral WebRTC / Node Voice Relay** *(Recommended)* | Option B: **Flutter + Next.js (Admin) + Node.js (NestJS/Fastify)** | Option C: **Pure Laravel 13 + Livewire Only (No Voice Relay)** *(Contradicted)* |
|---|---|---|---|
| **Mobile App (Android & iOS)** | **Flutter (Dart)** — Single codebase for iOS & Android, mature `flutter_webrtc` / WebSocket audio streaming, `purchases_flutter` (RevenueCat), `firebase_messaging`, smooth Orb/Wave animations. | **Flutter (Dart)** (same mobile layer) or React Native. | N/A (Livewire is web-only). |
| **Backend Core & Workers** | **Laravel 13 (PHP 8.4) + PostgreSQL + Redis + Horizon** — Best-in-class speed for Auth, RBAC, RevenueCat webhooks, quota ledger, scheduled timezone push notifications, and clean REST APIs. | **Node.js (NestJS/Fastify) + Prisma/Drizzle + PostgreSQL + BullMQ**. | Laravel 13 + PHP-FPM. |
| **Real-Time Voice Transport** | **Ephemeral Token Direct WebRTC** (Flutter -> Backend mints short-lived token -> Flutter connects directly to OpenAI Realtime / LiveKit / Gemini Live) **OR** a tiny **Node.js WebSocket Audio Sidecar** for metering & custom VAD. | **Native Node.js WebSocket / WebRTC Gateway** in the same TypeScript codebase as the API. | **FAILS under concurrency:** PHP-FPM request-response workers block on persistent full-duplex PCM audio sockets. |
| **Admin Dashboard** | **Laravel 13 + Livewire 3 (or Filament)** — Builds the entire Users, Content, Prompts, Quotas, and Push Campaigns panel ~35–40% faster than custom React Admin. | **Next.js + React + Tailwind** custom admin UI (more frontend boilerplate). | Livewire works well for Admin only. |

### 8.3 Where I Explicitly Contradict Naive Assumptions
1. **Contradiction #1 — Do NOT Route Raw Real-Time Audio Through PHP-FPM / Livewire:**
   - Laravel 13 + Livewire 3 is awesome for the **Admin Panel, Auth, Billing Webhooks, Progress DB, and Push Queues**. However, if anyone proposes streaming persistent 24kHz/48kHz bidirectional audio chunks through standard PHP/Laravel FPM routes, **push back immediately**. PHP-FPM ties up one worker per open audio call and hurts latency/memory.
   - **Clean Fix:** Either use **Ephemeral WebRTC Session Tokens** (Laravel authenticates the user, checks remaining minutes, issues a 60-second client secret/room token to OpenAI Realtime / LiveKit / ElevenLabs, and receives completion/heartbeat usage updates), **OR** place a tiny stateless **Node.js WebSocket Relay** solely in front of the voice stream while Laravel 13 owns everything else.
2. **Contradiction #2 — Choose Option B (`Next.js + Node.js`) Instead of Laravel ONLY If Client Wants a Web Voice App Too:**
   - If Anisha later confirms users must *also* hold real-time voice conversations inside a desktop/mobile **web browser** (SaaS web app + mobile app), **Next.js + Node.js (NestJS) + PostgreSQL** shares TypeScript types and WebRTC/audio logic cleanly. For **Mobile-First + Web Admin Only**, **Flutter + Laravel 13/Livewire + Ephemeral WebRTC** is faster and more cost-effective.
3. **Contradiction #3 — Do NOT Use Stripe/Razorpay Inside Mobile Apps for Digital AI Subscriptions:**
   - Anisha mentioned *"Subscription plans and payment gateway integration."* Both Apple and Google reject apps that bypass IAP for digital subscriptions/AI credits. Use **RevenueCat + Apple IAP + Google Play Billing** inside the mobile apps, and add Stripe/Razorpay *only* if she explicitly adds a separate web checkout portal later.

---

## 9. Approximate Timeline in Working Days (Parallel Mid-Level Team + Bottleneck Contradiction)

### 9.1 Assumed Parallel Team
- **1 Mid-Level Full-Stack Developer** (owns BOTH Web Admin Frontend + Backend API, Database, Billing Webhooks, Push Queue, Cloud Setup)
- **1 Mid-Level Mobile App Developer** (owns Flutter Android + iOS UI, Audio/WebRTC, RevenueCat SDK, Push Handling, Store Builds)
- **0.5 Part-Time QA Tester**
- **0.5 Part-Time Project Manager**

### 9.2 Honest Bottleneck Contradiction on Parallelism
- Notice the team has **only 1 person doing BOTH Frontend Admin AND Backend API**. That **1 Full-Stack Dev is the critical-path bottleneck**—not the Flutter dev.
- If the Flutter dev waits for all backend APIs to be built first, the project drags by 30–40%.
- **Mandatory Mitigation:** During **Days 1–4**, lock the Database ERD and OpenAPI (Swagger/Postman) mock contracts. From **Day 5 onward**, the **Flutter Dev** builds Auth UI, Onboarding, Audio/Mic pipeline (against sandbox), Paywall UI, and Profile/Progress screens in parallel while the **Full-Stack Dev** builds Laravel APIs, Voice Token Gatekeeper, RevenueCat Webhooks, Push Scheduler, and Livewire Admin Panel.

### 9.3 Parallel Timeline in Working Days (By Package)

| Package | Parallel Engineering & QA Breakdown | Full-Stack Dev Effort | Flutter App Dev Effort | Parallel Calendar Duration *(Working Days)* | Calendar Weeks *(Approx.)* |
|---|---|---|---|---|---|
| **Package 1: Core MVP** | Days 1–4: Arch, DB, OpenAPI contract, Cloud setup.<br>Days 5–21: Auth/OTP/OAuth, Ephemeral Voice Token + Live Voice UI, RevenueCat IAP, Basic Progress/Streaks, Local/Daily Push Reminders, Core Livewire Admin.<br>Days 22–30: Integration, Bug Fixing, Real-Device Audio/Network Drop QA.<br>Days 31–40: Play Store & App Store Packaging, Policy Pages & Submission. | ~28–34 dev-days | ~26–32 dev-days | **35–40 Working Days** | **~7–8 Weeks** *(+ store review buffer)* |
| **Package 2: Growth *(Recommended)*** | Everything in MVP + Structured Content/Topics CMS, Multi-Persona/Voices, Post-Session AI Summary & Scoring Engine, Progress Charts, Smart Behavioral Push Triggers, Cost-vs-Revenue Telemetry & Promo/Trials. | ~42–48 dev-days | ~38–44 dev-days | **50–55 Working Days** | **~10–11 Weeks** |
| **Package 3: Scale** | Everything in Growth + Custom RAG Knowledge Base (PDF/Docs ingestion + vector search), Multi-Language Voice Switching, Moderation/PII Guardrails, Optional Web Companion Voice View, Multi-Admin RBAC & CI/CD. | ~62–70 dev-days | ~52–60 dev-days | **75–80 Working Days** | **~15–16 Weeks** |

> **External App Store & Google Play Buffer Warning:**
> - **Google Play Console (New Organization Accounts):** Google enforces a mandatory **14-day continuous closed-testing requirement with at least 12 opted-in testers** before unlocking production publishing for new personal/some newly created accounts (or D-U-N-S organization verification). Launching closed beta testing during the final 2 weeks of QA absorbs this 14-day clock in parallel.
> - **Apple App Store Review:** Typically takes 2–5 business days, plus 1–2 cycles if microphone/subscription copy or account-deletion placement needs minor tweaks.

---

## 10. Verified Recurring Operational Costs (As of `2026-12-01`)

These third-party costs are **paid directly by the client** on their own accounts (zero vendor lock-in), with realistic monthly estimates for **500 active users** vs. **2,500 active users** (assuming average active subscriber uses ~60–100 voice minutes/month):

| Recurring Cost Category | Provider Options & Verified Rates (`2026-12-01`) | Est. Monthly Cost *(Early Launch / ~500 Users, ~15k voice mins)* | Est. Monthly Cost *(Growth / ~2,500 Users, ~75k voice mins)* |
|---|---|---|---|
| **1. Real-Time Voice AI API** | **Budget Tier:** `Gemini Live` (~`$0.03–$0.07/min` real-world) or `OpenAI gpt-realtime-2.1-mini` (`$0.02–$0.05/min`).<br>**Premium Tier:** `OpenAI gpt-realtime-2.1` (`$0.07–$0.09/min` cached) or `ElevenLabs Agents` (`$0.08/min` + LLM tokens). | **`$300 – $750/mo`** *(mini/Gemini)*<br>or **`$1,050 – $1,350/mo`** *(flagship)* | **`$1,500 – $3,750/mo`** *(mini/Gemini)*<br>or **`$5,250 – $6,750/mo`** *(flagship)* |
| **2. Cloud Hosting, DB & Redis** | Managed VPS / Cloud (AWS Lightsail/ECS or DigitalOcean Droplets + Managed PostgreSQL + Redis + S3/R2 Object Storage + Automated Backups). | **`$45 – $90/mo`** | **`$120 – $250/mo`** |
| **3. Push Notifications** | **Firebase Cloud Messaging (FCM)** + **Apple APNs** | **`$0/mo`** *(Free tier)* | **`$0/mo`** *(Free tier)* |
| **4. Transactional Email / OTP** | Postmark / Resend / AWS SES | **`$0 – $15/mo`** | **`$15 – $35/mo`** |
| **5. Subscription Infrastructure** | **RevenueCat:** `$0/mo` up to `$2,500` Monthly Tracked Revenue (MTR), then **`1%`** of gross MTR. | **`$0/mo`** *(under $2.5k MTR)* | **`~$100 – $250/mo`** *(1% of MTR)* |
| **6. App Store & Play Store Fees** | **Apple Developer:** `$99/year` (`~$8.25/mo`)<br>**Google Play:** `$25` one-time<br>**Store Commission:** **`15%`** under Small Business Program (`<$1M/yr`), `30%` standard above `$1M`. | **`15%` of gross subscription revenue** + `$99/yr` | **`15%` of gross subscription revenue** + `$99/yr` |
| **7. Error Monitoring & Analytics** | Sentry / Firebase Crashlytics | **`$0/mo`** *(Free / Starter)* | **`$26 – $50/mo`** |
| **8. Ongoing Maintenance & Support (Mobrilz AMC)** | Optional monthly retainer: OS/Flutter SDK upgrades (iOS/Android annual updates), AI API model version updates, server security patching, minor fixes & uptime monitoring. | **Optional Retainer** *(typically `10–15%` of build cost/quarter or fixed monthly hours)* | **Optional Retainer** |

> **Unit Economics Reality Check for Client:** If an average subscriber pays `$12–$15/month` (`~$10.20–$12.75` net after 15% store cut) and uses `100 voice minutes/month`:
> - Using `OpenAI mini` or `Gemini Live` (`~$0.03–$0.05/min`), AI cost is `$3–$5/user/mo` → **Healthy ~60–70% gross margin**.
> - Using un-capped `Flagship Realtime` (`$0.09–$0.20/min`), AI cost can hit `$9–$20/user/mo` → **Negative margin unless capped**. This is why server-side quota caps and model routing are built into Day 1 architecture.

---

## 11. Gaps, Missing Details & Clarification Questions (Ask Before Locking Fixed Quote)

Before converting indicative ranges into a locked fixed-price SOW, we need clarity on **10 specific questions** (plus our recommended default if Anisha has not decided yet):

1. **Primary Use Case & Domain of the Voice Assistant:** What will users actually talk to the AI about (e.g., English/language practice, wellness/mental health coaching, interview prep, fitness, business mentoring, general companion)? *Suggestion: Knowing the domain determines compliance disclaimers (e.g., medical/mental health safety) and progress rubric design.*
2. **What "Progress Tracking" Means Specifically:** Is progress simple **minutes used, session count, and daily streaks**, OR does it require **structured curriculum modules + post-call AI grading/scoring + skill charts**?
3. **Voice Interaction Mode & Languages:** Do you need **English only** at launch or **multiple languages / regional accents** (e.g., Hindi, Hinglish, Arabic, Spanish)? Should users also have **text chat fallback** when in quiet/public places? *Suggestion: Always include a lightweight text-fallback toggle for low-network or public environments.*
4. **Custom Knowledge Base (RAG) vs. Prompt-Only AI:** Should the AI converse using general LLM intelligence + your system prompts, OR must it strictly pull answers from **proprietary PDFs, courses, or documents** you upload?
5. **Voice Provider & Latency Preference:** Are you open to **OpenAI Realtime Mini / Gemini Live** (`~$0.02–$0.06/min`, best cost-to-margin ratio) or do you require **ultra-expressive ElevenLabs custom/cloned voices** (`~$0.08+/min + LLM`)?
6. **Subscription Tiers, Pricing & Free Limits:** Roughly how many plans (e.g., Free Trial + Monthly + Annual) do you plan, what price point are you targeting, and how many **monthly voice minutes** should each tier include?
7. **Payment Gateway Scope:** Will subscriptions happen strictly **inside the iOS/Android apps** (mandatory Apple IAP + Google Play Billing via RevenueCat), or do you also plan to sell plans on a **marketing website** (Stripe / Razorpay)?
8. **Target Audience Geography & Data Compliance:** Which country/region are your primary users in (India, US, UK/EU, UAE)? *Suggestion: EU/UK requires strict GDPR consent & audio-retention controls; healthcare/therapy requires HIPAA-grade exclusion of standard consumer APIs.*
9. **Audio Recording Retention Policy:** Should the app store **text transcripts only** (cheapest & cleanest privacy) or also store **recorded user/AI audio files** for playback later (higher cloud storage cost + privacy consent)?
10. **UI/UX Design Readiness & Target Launch Window:** Do you already have Figma screens/branding ready, or should **UI/UX design (Figma)** be included in our package pricing? And do you have a target launch date?

---

## 12. Internal Commercial Notes (For Swati / Ashu Before Sending)

- **Pricing Calibration Note (`Updated 2026-12-01`):** Locked to Ashu's revised package timelines and pricing (`$120/working day` equivalent blended delivery rate across the parallel pod):
  - **Package 1 — Core MVP (`35–40 Working Days` / `~7–8 Weeks`):** **`$4,800 USD`**
  - **Package 2 — Growth / Full Product (`50–55 Working Days` / `~10–11 Weeks`):** **`$6,600 USD`**
  - **Package 3 — Scale / Custom RAG & Multi-Language (`75–80 Working Days` / `~15–16 Weeks`):** **`$9,600 USD`**
  - **Ongoing Maintenance & Support (Optional AMC):** **`$350 – $650 USD/month`** *(depending on SLA tier and active support hours)*
- **Zero Meeting Pitch Rule:** Strictly respected — the email directly answers all 4 items Anisha requested over email and offers a locked fixed-price milestone proposal once she confirms her preferred package and clarifies the short questions.

---

## 13. Recommended Client Email Reply (Ready to Send — No Meeting Pitch)

**Subject:** Re: Estimated Quotation, Timeline, Tech Stack & Recurring Costs — AI Voice Mobile App (Android & iOS)

Hi Anisha,

Thank you for sharing your requirements. Everything you listed—secure registration/login, real-time AI voice interaction, recurring subscriptions, user profiles and progress tracking, push reminders, an admin dashboard, cloud backend, and Play Store / App Store publishing—is completely feasible.

As requested, here is a clear breakdown over email covering **package-wise pricing, estimated timelines, recommended technology stack, and realistic recurring costs**, along with a few quick questions so we can lock in a formal fixed-price proposal whenever you are ready.

---

### 1. Package-Wise Estimated Pricing & Timelines

*(Timelines assume a dedicated parallel team: 1 Full-Stack Web/Backend Developer, 1 Flutter Mobile App Developer, plus QA and Project Management.)*

#### **Package 1: Core MVP (Launch Edition)**
- **Estimated Investment:** **USD $4,800** *(final fixed milestone schedule confirmed after scope clarification)*
- **Estimated Timeline:** **35–40 Working Days (~7–8 Weeks)** *+ App Store / Google Play review buffer*
- **What's Included:**
  - **Mobile App (Android & iOS):** Onboarding, Email/OTP + Google & Apple Sign-In, In-App Account Deletion (mandatory for store approval).
  - **Real-Time AI Voice (Core):** 1 primary AI voice persona, hands-free / push-to-talk real-time conversation with live captions, interruption handling (barge-in), and server-enforced monthly voice-minute caps.
  - **Subscriptions:** Monthly/Annual plans + Free Trial via native **Apple In-App Purchase & Google Play Billing (RevenueCat)**.
  - **Profiles & Progress:** User profile, total sessions, voice minutes used, daily streak counter, and past conversation transcripts.
  - **Push Notifications & Reminders:** User-scheduled daily practice reminders (local timezone) + trial/quota alerts.
  - **Admin Web Dashboard:** User management, manual minute/plan adjustments, AI system prompt & core content editing, and usage logs.
  - **Deployment:** Cloud server/database setup + Google Play Store & Apple App Store submission + 30-day post-launch bug warranty.

#### **Package 2: Growth (Full Product Edition — *Recommended*)**
- **Estimated Investment:** **USD $6,600**
- **Estimated Timeline:** **50–55 Working Days (~10–11 Weeks)**
- **Everything in Package 1, PLUS:**
  - **Guided Content & Structured Progress:** Categorized modules/topics, post-session AI summaries, key takeaways, skill/goal progress charts, and session scoring.
  - **Multiple AI Personas & Voices:** Users can choose preferred AI voice styles/scenarios managed from the Admin CMS.
  - **Smart Behavior-Based Push Reminders:** Automated streak-at-risk nudges, inactivity reminders, and new-content alerts.
  - **Admin Cost & Margin Telemetry:** Live view of AI voice minutes consumed vs. subscription revenue per tier, promo/trial controls, and push campaign scheduler + 45-day post-launch support.

#### **Package 3: Scale (Custom Knowledge Base & Multi-Language Edition)**
- **Estimated Investment:** **USD $9,600**
- **Estimated Timeline:** **75–80 Working Days (~15–16 Weeks)**
- **Everything in Package 2, PLUS:**
  - **Custom Knowledge Base (RAG):** Upload proprietary PDFs/courses/documents in Admin so the AI speaks strictly from your curated material.
  - **Multi-Language Support:** Multi-language voice switching & localized UI.
  - **Safety & Compliance Guardrails:** Topic moderation alerts, PII masking options, multi-role Admin permissions (Content Admin vs. Super Admin), CI/CD staging/production pipeline, and 60-day post-launch support *(optional Web Companion voice access can also be added if needed)*.

*(Note: Full UI/UX Figma design can be included within these packages or adjusted downward if your designs are already ready.)*

---

### 2. Recommended Technology Stack

- **Mobile App (Android & iOS):** **Flutter** — Single high-performance codebase for both platforms, smooth real-time audio/animation handling, native Apple/Google IAP support via **RevenueCat**, and **FCM / APNs** push notifications.
- **Backend Core, Workers & Admin Panel:** **Laravel 13 + Livewire 3 + PostgreSQL + Redis** *(or **Next.js + Node.js/NestJS** if you also want users to run live voice calls in a web browser)*.
- **Real-Time Voice Transport & Guardrails:** **Ephemeral WebRTC / WebSocket Token Architecture** (or lightweight Node.js real-time audio relay). Your backend authenticates the user, checks remaining voice minutes, and issues short-lived session tokens to the Voice AI provider (**OpenAI Realtime API / Gemini Live / ElevenLabs**) so **no API keys are ever exposed inside the app** and costs stay strictly controlled.
- **Cloud & Storage:** AWS or DigitalOcean (Managed PostgreSQL, Redis, S3-compatible storage, SSL, automated daily backups).

**Important Compliance Note on Subscriptions:**
Both Apple and Google require digital AI subscriptions used inside mobile apps to go through **Apple IAP and Google Play Billing**. Using **RevenueCat** keeps entitlements synced across iOS, Android, and your backend cleanly. (If you also plan to sell subscriptions on a separate website via Stripe or Razorpay, we can connect that as well.)

---

### 3. Estimated Recurring Costs (Paid Directly to Third-Party Providers + Optional Maintenance)

All third-party accounts remain 100% in your company's name. Typical monthly operating costs look like this:

1. **Real-Time AI Voice API (Largest Variable Cost — Usage Based):**
   - **Cost-Optimized Tier (`OpenAI Realtime Mini` / `Gemini Live`):** Approx. **$0.02 – $0.06 per voice minute** *(e.g., ~15,000 total minutes/month across your user base ≈ **$300 – $750/month**)*.
   - **Premium Expressive Tier (`OpenAI Flagship Realtime` / `ElevenLabs Conversational AI`):** Approx. **$0.07 – $0.12+ per voice minute** *(~15,000 minutes/month ≈ **$1,050 – $1,800/month**)*.
   - *How we protect your profit:* We enforce monthly minute limits per subscription tier, automatic silence timeouts, and model routing so heavy users never wipe out your margin.
2. **Cloud Hosting, Database & Storage (AWS / DigitalOcean):** **$45 – $90/month** at launch (scaling to **$120 – $250/month** as active users grow).
3. **App Store & Google Play Fees:**
   - **Apple Developer:** **$99/year** | **Google Play:** **$25 one-time**.
   - **Store Commission:** **15%** on digital subscriptions under both stores' Small Business Programs (up to $1M/year revenue; 30% above $1M).
4. **Subscription Management (RevenueCat):** **$0/month** up to $2,500 in Monthly Tracked Revenue, then **1%** of tracked revenue.
5. **Push Notifications (FCM/APNs) & Crash Monitoring:** **$0/month** on standard/starter tiers.
6. **Transactional Email / OTP (AWS SES / Postmark):** **$0 – $15/month**.
7. **Ongoing Maintenance & Support (Optional Monthly Retainer):** **USD $350 – $650/month** *(covers iOS/Android OS updates, Flutter & AI API version updates, security patches, uptime monitoring, and minor enhancements—or available on an on-demand hourly basis).*

---

### 4. A Few Quick Questions to Lock Your Exact Quote

Whenever you have a moment to reply over email, sharing brief answers to these points will help us prepare a finalized fixed-price proposal and exact delivery schedule:

1. **Use Case & Domain:** What is the core purpose of the voice assistant (e.g., language practice, coaching/wellness, interview prep, tutoring, customer companion)?
2. **Progress Tracking Depth:** Are basic streaks/minutes/transcripts enough (Package 1), or do you want structured lessons plus AI scoring/feedback after each call (Package 2)?
3. **Custom Knowledge Base & Languages:** Will the AI rely on curated system prompts, or must it answer strictly from uploaded PDFs/documents? Which languages do you need at launch?
4. **Voice Quality vs. Margin:** Do you prefer cost-efficient voices (`~$0.02–$0.06/min`) or premium expressive voices (`~$0.08+/min`), and roughly how many voice minutes will each subscription tier include?
5. **UI/UX Designs & Store Accounts:** Do you already have brand/Figma designs ready, or should full UI/UX design be included? Also, are your Apple Developer & Google Play organization accounts already set up? *(Note: New Google Play accounts may require a 14-day closed test with 12 testers before public release, which we can plan into QA.)*

Once you confirm your preferred package and these details, we will gladly put together the locked fixed-price milestone breakdown and formal proposal for your review.

Warm regards,  
**Swati**  
*(On behalf of the Engineering & Product Team)*

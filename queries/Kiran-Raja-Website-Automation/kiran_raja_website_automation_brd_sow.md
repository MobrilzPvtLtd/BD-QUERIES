# Kiran Raja — 5–8 Page Website & Zapier/n8n Automation (BA, BRD, SOW, FRD, ERD & Proposal Strategy)

---

## 1. Executive Analysis: What Does the Client Want & Is It Doable?

### 1.1 Client Context (Reverse-Engineered from Email + `kiranraja.com`)
- **Client:** Kiran Raja Nagendrappa (`contact@kiranraja.com`) — Founder at **Digistem Solutions**, NoCode/Low Code Evangelist, and Technical Advisor (`https://kiranraja.com/`).
- **Current Website State (`kiranraja.com`):** Built on **Hostinger Website Builder (Zyro)** (`assets.zyrosite.com`), static/brochure-style personal advisory profile.
- **Actual Requirement:** Kiran explicitly stated he is **not** looking to redesign `kiranraja.com` from scratch. Instead, he has **projects in the pipeline** that need a **5–8 page website with built-in automation** powered by **Zapier or n8n** covering:
  1. **Lead Capture:** Forms and CTAs that collect enquiries and store them in a central CRM or dashboard.
  2. **Online Booking:** Appointment/consultation booking with calendar sync (Google/Outlook) and automatic confirmations.
  3. **Automated Follow-Up:** Automated email (and WhatsApp/SMS, if possible) follow-ups and reminders for both new leads and booked appointments.

### 1.2 Feasibility Verdict
- **Is it Doable?** **Yes — 100% doable.** It is a standard, high-ROI web + workflow automation architecture.
- **Strategic Insight:** Because Kiran is a NoCode/Low Code evangelist with multiple pipeline projects, the cleanest solution is a **modular, repeatable Website + n8n/Zapier Blueprint** rather than over-engineered custom code.

---

## 2. Business Requirements Document (BRD) & Scope of Work (SOW)

### 2.1 Business Objectives
- Launch a fast, mobile-responsive 5–8 page conversion-focused website for a pipeline project.
- Eliminate manual lead tracking by routing all form submissions into a single central CRM/dashboard.
- Eliminate back-and-forth scheduling via self-serve consultation booking synced to the owner's calendar.
- Increase lead-to-appointment conversion and reduce no-shows using automated Email + WhatsApp/SMS reminders.

### 2.2 In-Scope Deliverables (SOW)
1. **UI/UX & Website Development (5–8 Pages):**
   - Suggested page map: Home, About, Services / Offerings, Case Studies / Projects (or Portfolio), FAQ / Process, Book a Consultation, Contact Us, Privacy Policy / Terms.
   - Mobile-first responsive design (desktop, tablet, mobile).
   - Conversion-focused CTAs ("Book a Call", "Request Quote / Enquire") on every key page.
   - Basic On-Page SEO: clean URLs, meta titles/descriptions, OpenGraph tags, XML sitemap, `robots.txt`, image alt tags, Google Analytics 4 / Search Console hookup.
   - **Revisions:** Up to **2–3 structured design/content revision rounds** pre-launch.
2. **Lead Capture & Central CRM / Dashboard:**
   - Embedded lead capture forms (hero CTA, inline enquiry, contact page) with spam protection (reCAPTCHA / Turnstile / honeypot).
   - Webhook/API integration into **n8n or Zapier** storing every lead in a central CRM or dashboard (e.g., HubSpot Free, Airtable, Notion, Google Sheets, or a lightweight custom admin panel) with status tracking (`New`, `Contacted`, `Booked`, `Qualified`, `Closed`).
3. **Appointment & Consultation Booking System:**
   - Embedded booking widget (Cal.com or Calendly) with timezone detection, buffer times, availability rules, and 2-way Google/Outlook Calendar sync.
   - Automatic calendar invite + confirmation email upon booking, plus reschedule/cancel links.
4. **Automated Follow-Ups & Reminders (Zapier or n8n):**
   - **Workflow 1 (New Lead):** Form submit -> Save to CRM -> Instant acknowledgement email to lead -> Internal alert (Email/Slack/WhatsApp) to owner -> Delayed follow-up sequence (e.g., +24h / +72h if not booked).
   - **Workflow 2 (Booked Appointment):** Booking created -> Update CRM status to `Booked` -> Instant confirmation email + WhatsApp/SMS (if enabled) -> Reminders at 24 hours before and 1 hour before the call.
   - **Workflow 3 (Reschedule / Cancel / No-Show):** Sync status changes back to CRM and notify both parties.
5. **Testing, Handover & Documentation:**
   - End-to-end testing of forms, booking sync, webhooks, email deliverability (SPF/DKIM/DMARC check), and WhatsApp/SMS triggers.
   - Loom/PDF handover guide for managing pages and viewing n8n/Zapier workflows.

### 2.3 Out-of-Scope (Unless Priced Separately)
- Native iOS/Android mobile app development.
- Custom-coding a proprietary calendar engine or CRM from scratch (unnecessary when Cal.com/HubSpot/n8n exist).
- Paid third-party SaaS subscription fees (Zapier/n8n Cloud, Cal.com Pro, WhatsApp Business API/Twilio credits, domain, hosting).
- Copywriting, professional photography/video production, or paid ad campaigns.
- Multi-language localization, e-commerce checkout/payment gateways (unless added as a phase 2 scope).

---

## 3. Functional Requirements Document (FRD)

| ID | Module | Requirement Description | Priority |
|---|---|---|---|
| FR-01 | Website Pages | System shall render 5–8 responsive pages with consistent header, footer, and mobile hamburger navigation. | Must Have |
| FR-02 | Lead Forms | Every lead form shall validate required fields (Name, Email, Phone/WhatsApp, Message/Service Interest) client- and server-side, and block bots. | Must Have |
| FR-03 | Webhook Dispatch | On valid form submission, the site shall dispatch a JSON payload to the configured Zapier/n8n webhook endpoint within 2 seconds and show a confirmation state. | Must Have |
| FR-04 | Central CRM Storage | Automation shall deduplicate by email/phone (upsert) and store lead details, source page, UTM parameters, and timestamp in the central CRM/dashboard. | Must Have |
| FR-05 | Booking Widget | Booking page/modal shall display real-time available slots synced with the owner's Google/Outlook calendar in the visitor's local timezone. | Must Have |
| FR-06 | Booking Confirmation | Upon slot selection, system shall create a calendar event (with Google Meet/Zoom link if configured) and send an instant confirmation email. | Must Have |
| FR-07 | Lead Follow-Up | n8n/Zapier shall trigger an instant welcome email to new leads and a scheduled follow-up if the lead has not booked within 24–48 hours. | Should Have |
| FR-08 | Appointment Reminders | n8n/Zapier shall send automated reminders 24 hours and 1 hour before the scheduled consultation via Email and WhatsApp/SMS (subject to API approval). | Must Have |
| FR-09 | Owner Notifications | Owner shall receive an instant notification (Email / Slack / WhatsApp) whenever a new lead submits a form or books a call. | Must Have |
| FR-10 | Basic SEO | All pages shall support editable meta title, meta description, OG image, canonical URL, and auto-generated `sitemap.xml`. | Must Have |
| FR-11 | Error Logging | Failed webhook or message deliveries in n8n/Zapier shall log errors and notify the admin/developer for retry. | Should Have |

---

## 4. Wireframes (Textual Layout Blueprints)

### 4.1 Home Page (`/` — Desktop & Mobile Responsive)
```text
+-----------------------------------------------------------------------+
| [LOGO]      Home | About | Services | Projects | Contact   [Book Call]|
+-----------------------------------------------------------------------+
| HERO SECTION                                                          |
| Headline: Clear Value Proposition for Pipeline Project                |
| Subheadline: 1-2 lines explaining target audience & outcome           |
| [Primary CTA: Book a Consultation]   [Secondary CTA: Send Enquiry]    |
+-----------------------------------------------------------------------+
| TRUST / HIGHLIGHTS BAR (3-4 key metrics or client logos)              |
+-----------------------------------------------------------------------+
| CORE SERVICES / OFFERINGS (3-4 Cards with short copy + "Learn More")  |
+-----------------------------------------------------------------------+
| HOW IT WORKS (3-Step Process) + INLINE LEAD CAPTURE FORM              |
| [Name] [Email] [Phone/WhatsApp] [Service Dropdown] [Submit Enquiry]   |
+-----------------------------------------------------------------------+
| TESTIMONIALS / CASE HIGHLIGHTS                                        |
+-----------------------------------------------------------------------+
| FOOTER: Quick Links | Contact Info | Socials | Privacy | Terms        |
+-----------------------------------------------------------------------+
```

### 4.2 Book a Consultation Page (`/book`)
```text
+-----------------------------------------------------------------------+
| [LOGO]      Home | About | Services | Projects | Contact   [Book Call]|
+-----------------------------------------------------------------------+
| Left Column (35%)                 | Right Column (65%)                |
| - Consultation Title (30 min)     | +-------------------------------+ |
| - What we will cover (3 bullets)  | | Embedded Cal.com / Calendly   | |
| - Host bio / photo                | | - Date Picker                 | |
| - Timezone note                   | | - Time Slots (auto-detected)  | |
|                                   | | - Name, Email, Phone, Notes   | |
|                                   | | [Confirm Booking]             | |
+-----------------------------------+---------------------------------+
```

### 4.3 Central CRM / Admin Dashboard (Airtable / HubSpot / Custom Panel)
```text
+-----------------------------------------------------------------------+
| PIPELINE DASHBOARD        [Filter: Status] [Search] [Export CSV]      |
+-----------------------------------------------------------------------+
| KPI Cards: [Total Leads] [New Today] [Booked Calls] [Conversion %]    |
+-----------------------------------------------------------------------+
| Name        | Email / Phone | Source   | Status  | Next Follow-Up     |
|-------------|---------------|----------|---------|--------------------|
| Rahul S.    | r@abc.com     | HomeForm | New     | Email +24h queued  |
| Priya M.    | p@xyz.com     | /book    | Booked  | Call Tomorrow 3 PM |
+-----------------------------------------------------------------------+
```

---

## 5. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    LEAD {
        uuid id PK
        string full_name
        string email UK
        string phone_whatsapp
        string source_page
        string service_interest
        string status "New | Contacted | Booked | Qualified | Closed"
        string utm_source
        datetime created_at
        datetime updated_at
    }

    APPOINTMENT {
        uuid id PK
        uuid lead_id FK
        string external_booking_id "Cal.com / Calendly ID"
        datetime start_time_utc
        datetime end_time_utc
        string timezone
        string meeting_url
        string status "Scheduled | Rescheduled | Cancelled | Completed"
        datetime created_at
    }

    AUTOMATION_LOG {
        uuid id PK
        uuid lead_id FK
        uuid appointment_id FK
        string workflow_name "n8n / Zapier workflow ID"
        string channel "Email | WhatsApp | SMS | Slack"
        string event_type "Ack | Reminder_24h | Reminder_1h | FollowUp"
        string delivery_status "Queued | Sent | Failed"
        text error_message
        datetime executed_at
    }

    ADMIN_USER {
        uuid id PK
        string name
        string email UK
        string role "Owner | Manager"
        string calendar_provider "Google | Outlook"
    }

    LEAD ||--o{ APPOINTMENT : "books"
    LEAD ||--o{ AUTOMATION_LOG : "triggers"
    APPOINTMENT ||--o{ AUTOMATION_LOG : "triggers"
    ADMIN_USER ||--o{ APPOINTMENT : "hosts"
```

---

## 6. Detailed User Flows (All User Types)

### User Type 1: Website Visitor / Prospective Lead

#### 1) First-Person Flow (Scenario-Based)
- **Scenario A — Exploring & Submitting a Lead Form:**
  1. I land on the homepage from a Google search, LinkedIn link, or referral.
  2. I read the headline, services, and about/projects pages across the 5–8 page site on my mobile phone or laptop.
  3. I decide I want more information, so I scroll to the inline enquiry form (or click "Contact Us").
  4. I enter my Name, Email, Phone/WhatsApp number, select my area of interest, and click "Submit Enquiry".
  5. I immediately see an on-screen thank-you message (with an optional prompt to book a call right away).
  6. Within 1 minute, I receive an automated acknowledgement email confirming my enquiry was received.
  7. If I do not book a call within 24–48 hours, I receive a polite automated follow-up email (and/or WhatsApp message) with a direct booking link.
- **Scenario B — Direct Consultation Booking:**
  1. I click the "Book a Call" CTA in the header or hero section and land on `/book`.
  2. The booking widget automatically detects my local timezone and shows available dates and time slots.
  3. I pick a convenient slot, enter my Name, Email, WhatsApp number, and brief context, and click "Confirm Booking".
  4. I immediately see a confirmation screen and receive a calendar invite (.ics / Google Calendar) + confirmation email + WhatsApp/SMS confirmation.

#### 2) Text-and-Arrow Flowchart / User Story
```text
Visitor lands on Website -> Browses 5-8 pages (Home, Services, About, Projects, Contact)
-> Chooses action:
   Path A (Enquiry Form): Fills Name, Email, Phone, Message -> Submits Form -> Sees Thank-You Screen -> Receives Instant Acknowledgement Email -> If not booked in 24-48h -> Receives Automated Follow-Up Email or WhatsApp
   Path B (Direct Booking): Clicks Book a Call -> Views Real-Time Calendar Slots -> Selects Date and Time -> Enters Contact Details -> Confirms Booking -> Receives Calendar Invite, Confirmation Email, and WhatsApp/SMS Confirmation
```

#### 3) Assumptions & Success Criteria
- **Assumptions:** No login/registration is required for visitors; forms use spam protection (Turnstile/reCAPTCHA); visitor provides a valid email and WhatsApp-enabled phone number.
- **Success Criteria:** Form submits in under 2 seconds; 100% of valid submissions appear in the central CRM; instant acknowledgement arrives within 60 seconds; booking widget prevents double-booking.

---

### User Type 2: Booked Client / Consultation Attendee

#### 1) First-Person Flow (Scenario-Based)
- **Scenario A — Pre-Call Reminders & Attendance:**
  1. After booking my consultation, I see the event directly on my Google/Outlook calendar with the meeting link (Google Meet/Zoom).
  2. 24 hours before my scheduled slot, I receive an automated reminder via Email and WhatsApp/SMS with the date, time, and meeting link.
  3. 1 hour before the call, I receive a final reminder so I do not miss the appointment.
  4. At the scheduled time, I click the meeting link and join the consultation.
- **Scenario B — Rescheduling or Cancelling:**
  1. Something urgent comes up, so I open my confirmation email or calendar invite and click the "Reschedule" or "Cancel" link.
  2. If rescheduling, I pick a new available slot; my calendar invite updates automatically and I receive an updated confirmation.
  3. If cancelling, the slot is freed on the host's calendar and I receive a cancellation confirmation.

#### 2) Text-and-Arrow Flowchart / User Story
```text
Booked Client receives Calendar Invite and Confirmation -> Receives 24-Hour Reminder (Email and WhatsApp/SMS) -> Receives 1-Hour Reminder (Email and WhatsApp/SMS) -> Joins Meeting via Link
-> If schedule changes: Clicks Reschedule or Cancel Link in Email -> Selects New Slot or Confirms Cancellation -> Receives Updated Calendar Invite and Confirmation
```

#### 3) Assumptions & Success Criteria
- **Assumptions:** Client checks either email or WhatsApp/SMS; calendar invite links work across Google, Outlook, and Apple Calendar.
- **Success Criteria:** Zero missed reminders; rescheduled/cancelled events update both the host calendar and the CRM status within 1 minute.

---

### User Type 3: Business Owner / Admin (Kiran Raja or Pipeline Project Owner)

#### 1) First-Person Flow (Scenario-Based)
- **Scenario A — Reviewing New Leads & Pipeline Status:**
  1. Whenever a visitor submits a form or books a call, I receive an instant alert (Email / Slack / WhatsApp).
  2. I open my central CRM/dashboard (e.g., HubSpot, Airtable, or Web Admin Panel) and see all leads in one place with their contact info, enquiry details, source page, and status (`New`, `Booked`, `Contacted`, `Closed`).
  3. Before a consultation call, I check the lead's record to review their enquiry notes.
  4. After the call, I update the lead status in the CRM (e.g., `Qualified` or `Proposal Sent`).
- **Scenario B — Managing Availability & Content:**
  1. When I block personal time on my Google/Outlook calendar, those slots automatically become unavailable on the website's booking widget.
  2. When I need to update text, images, or add a project item on the 5–8 page website, I log into the CMS/admin area and edit the page without writing code.

#### 2) Text-and-Arrow Flowchart / User Story
```text
Admin receives Instant Lead or Booking Alert -> Opens Central CRM Dashboard -> Views Lead Details and Status -> Prepares for Consultation using Calendar Event and CRM Notes -> Conducts Call -> Updates Lead Status in CRM
Admin blocks time in Google or Outlook Calendar -> Booking Widget automatically hides unavailable slots
Admin logs into Website CMS -> Edits page text or images -> Publishes updates live
```

#### 3) Assumptions & Success Criteria
- **Assumptions:** Admin maintains an active Google or Outlook calendar; admin prefers a simple CRM view over raw database tables; admin has basic familiarity with CMS/CRM editing.
- **Success Criteria:** 100% of leads and bookings are visible in one central dashboard; calendar conflicts never occur; minor content edits take under 5 minutes.

---

### User Type 4: Automation System (n8n / Zapier)

#### 1) First-Person Flow (Scenario-Based)
- **Scenario A — Processing Lead & Booking Events:**
  1. I listen for incoming webhooks from the website's lead forms and the booking platform (Cal.com / Calendly).
  2. When a payload arrives, I validate the fields, normalize the phone number (E.164 format for WhatsApp/SMS), and check if the lead already exists in the CRM.
  3. I create or update the lead record in the CRM and log the source and timestamp.
  4. I send the transactional welcome/confirmation email via SMTP/Brevo/Resend and trigger the WhatsApp/SMS template via Meta Cloud API / Twilio / Interakt.
  5. I schedule or execute delayed follow-up checks (24h/48h) and pre-appointment reminders (24h/1h before start time), stopping the follow-up sequence automatically if the lead books a call.
  6. If any API call fails, I log the error and send a failure alert to the admin/developer.

#### 2) Text-and-Arrow Flowchart / User Story
```text
Automation receives Webhook (Form Submit or Booking Event) -> Validates and Normalizes Data -> Upserts Lead in Central CRM -> Sends Instant Email and WhatsApp/SMS -> Notifies Owner -> Schedules Delayed Follow-Up or Appointment Reminders -> Checks if Lead Booked before sending Follow-Up -> Logs Execution Status -> On Error sends Admin Alert
```

#### 3) Assumptions & Success Criteria
- **Assumptions:** Client provides active API keys/accounts for email, WhatsApp/SMS, and CRM; WhatsApp Business templates are pre-approved by Meta (if using official API).
- **Success Criteria:** >99% workflow execution success rate; no duplicate CRM records for the same email/phone; follow-up stops immediately once a booking is detected.

---

## 7. Final Dependencies

| Dependency | Provided By | Details / Notes |
|---|---|---|
| Brand Assets (Logo, Colors, Fonts, Images) | Client (Kiran Raja) | Required before UI design/build starts. |
| Website Copy / Content for 5–8 Pages | Client (Kiran Raja) | Page text, service descriptions, bio, testimonials (or approval of AI-assisted draft copy). |
| Domain Name & DNS Access | Client (Kiran Raja) | Needed to point domain, configure SSL, and set up SPF/DKIM/DMARC records for email deliverability. |
| Web Hosting / VPS Account | Client (or Mobrilz if managed) | Hostinger / Vercel / DigitalOcean VPS depending on chosen stack. |
| Automation Platform Account (n8n or Zapier) | Client (Setup by Dev Team) | Self-hosted n8n on VPS (low cost) or client's Zapier paid plan. |
| Booking Tool Account (Cal.com or Calendly) | Client (Setup by Dev Team) | Connected to client's Google Workspace or Microsoft 365 calendar. |
| Google / Outlook Calendar OAuth Access | Client (Kiran Raja) | Required for 2-way calendar sync. |
| Central CRM / Dashboard Account | Client (Setup by Dev Team) | HubSpot Free, Airtable, Notion, or Google Sheets (or custom DB if custom-coded). |
| Email Sending Service (SMTP / Brevo / Resend) | Client (Setup by Dev Team) | Required for reliable automated follow-up emails without landing in spam. |
| WhatsApp / SMS Provider (Meta Cloud API / Interakt / Wati / Twilio) | Client (Kiran Raja) | **Critical:** Official WhatsApp requires a verified Meta Business Manager account, dedicated phone number, and pre-approved message templates (takes 2–5 business days). |
| Design & UAT Sign-Offs | Client (Kiran Raja) | Timely feedback during revision rounds and pre-launch testing. |

---

## 8. Platform & Technology Recommendations (With Candid Contradictions)

### 8.1 Platform Mapping by User Type
- **Website Visitor / Lead:** Responsive Web Application (Desktop + Mobile Browser).
- **Booked Client:** Responsive Web Booking Widget + Email + WhatsApp/SMS + Native Calendar Invite.
- **Business Owner / Admin:** Web-based CRM Dashboard (HubSpot/Airtable or lightweight Web Admin Panel) + Google/Outlook Calendar (already has native mobile apps!).

### 8.2 Contradicting Unnecessary Complexity
1. **Do NOT build a Flutter Mobile App:**
   - The client did not ask for a mobile app. Building a Flutter app for a 5–8 page lead-gen website and booking flow would waste budget and time. The owner gets instant mobile notifications via Email/Slack/WhatsApp and uses Google/Outlook Calendar + HubSpot/Airtable mobile apps out of the box.
2. **Do NOT build a custom Calendar Engine or custom CRM from scratch (unless specifically requested later):**
   - Kiran is a **NoCode/Low Code evangelist** who explicitly asked for **Zapier or n8n**. Reinventing timezone math, OAuth calendar sync, and CRM pipelines in custom code is slower, costlier, and harder for him to replicate across his pipeline projects.
3. **WordPress vs. Next.js + Node vs. Laravel 13 + Livewire:**
   - **Recommended Best-Fit Approach (Low-Code / Agency Standard):**
     - **Website:** **WordPress** (lightweight theme + Elementor/Bricks) OR **Next.js (React)** static/SSR site (if he wants ultra-fast Core Web Vitals & modern React codebase) — both with clean webhook forms.
     - **Booking:** **Cal.com** (open-source, generous free tier, native Google/Outlook sync + webhooks) or **Calendly**.
     - **Automation:** **n8n** (self-hosted on a \$6–\$10/mo VPS = unlimited workflows/executions, no Zapier task-limit surprises) OR **Zapier** (if client prefers zero server maintenance).
     - **Central CRM:** **HubSpot Free CRM** or **Airtable** (visual pipeline, zero custom backend maintenance).
   - **Alternative Custom-Coded Approach (If using your internal team's Next.js + Node or Laravel 13 + Livewire stack):**
     - **Frontend + Backend:** **Next.js + Node.js** (or **Laravel 13 + Livewire**) for the 5–8 page website + a custom lightweight Lead & Booking Dashboard, dispatching webhooks to **n8n/Zapier**, while still embedding **Cal.com** for calendar sync.

---

## 9. Approximate Timeline in Days

**Team Assumed (per prompt):** 1 Frontend+Backend Developer, 1 App Developer, 1 Part-Time QA Tester, 1 Part-Time PM.
- **Team Contradiction:** The **1 App Developer is 0 days / Not Required** (reallocate or omit from cost).

### Option A: Recommended Approach (WordPress or Next.js + Cal.com + n8n + HubSpot/Airtable)
| Phase | Tasks | Duration | Resources |
|---|---|---|---|
| 1. Discovery & Wireframes | Sitemap, page wireframes, CRM/automation architecture, tool accounts setup | 2 days | PM + 1 Web Dev |
| 2. UI Design & Website Build | 5–8 responsive pages, CTAs, lead forms, basic on-page SEO, 2 revision rounds | 5–6 days | 1 Web Dev |
| 3. Booking & CRM Setup | Cal.com + Google/Outlook 2-way sync, CRM pipeline fields & views | 1–2 days | 1 Web Dev |
| 4. n8n / Zapier Automations | Lead capture webhook, CRM upsert, instant email, delayed follow-ups, 24h/1h reminders, WhatsApp/SMS | 2–3 days | 1 Web Dev |
| 5. QA Testing & Launch | Cross-device testing, form/webhook stress test, email SPF/DKIM check, DNS/SSL go-live | 2 days | Part-time QA + Web Dev |
| **Total Timeline** | **End-to-End Delivery** | **12–15 working days (~2.5–3 weeks)** | *(App Dev: 0 days)* |

### Option B: Custom-Coded Stack (Next.js + Node OR Laravel 13 + Livewire + Custom Admin Panel + n8n/Zapier)
| Phase | Tasks | Duration | Resources |
|---|---|---|---|
| 1. Architecture & DB Schema | ERD, wireframes, auth & API design | 2–3 days | PM + 1 Full-Stack Dev |
| 2. 5–8 Page Frontend | Custom responsive pages, SEO, form validation | 6–7 days | 1 Full-Stack Dev |
| 3. Custom CRM/Admin Panel | Auth, lead table, status pipeline, notes, CSV export, webhook dispatcher | 5–6 days | 1 Full-Stack Dev |
| 4. Booking & n8n/Zapier Flows | Cal.com embed + webhook sync + email/WhatsApp/SMS sequences | 3 days | 1 Full-Stack Dev |
| 5. QA, Bug Fixes & Deployment | End-to-end QA, security checks, VPS/cloud deploy | 3 days | Part-time QA + Full-Stack Dev |
| **Total Timeline** | **End-to-End Delivery** | **19–22 working days (~4–4.5 weeks)** | *(App Dev: 0 days)* |

---

## 10. Recurring Monthly Costs (Client Transparency)

Kiran specifically asked *"whether any of them carry recurring monthly costs"*. Here is the exact breakdown to share transparently:
1. **Automation Engine:**
   - **n8n (Self-Hosted on VPS):** ~\$6–\$12/month (unlimited workflows & executions).
   - **n8n Cloud:** Starts ~\$20–\$24/month.
   - **Zapier:** Free tier (100 tasks/mo, no multi-step Zaps); Starter/Pro starts ~\$19.99–\$29.99/month.
2. **Booking System:**
   - **Cal.com:** \$0/month (Free plan for 1 user, Google/Outlook sync included) or \$12–\$15/user/month for team/branding removal.
   - **Calendly:** \$0/month (1 event type) or \$10–\$16/seat/month (Standard/Teams for custom reminders & webhooks).
3. **Central CRM / Dashboard:**
   - **HubSpot Free / Airtable Free / Google Sheets:** \$0/month to start (scales only if high record volume or paid seats are added).
4. **Email & WhatsApp/SMS:**
   - **Transactional Email (Brevo / Resend / Zoho):** \$0/month on free tiers (e.g., 300 emails/day on Brevo, 3,000/mo on Resend).
   - **WhatsApp Business API (Meta Cloud API / Interakt / Wati) or SMS (Twilio):** Usage-based (per-conversation/per-SMS) + optional platform fee (~\$15–\$39/mo if using a wrapper like Wati/Interakt, or \$0 platform fee + Meta per-message rates if using Meta Cloud API directly via n8n).
5. **Domain & Hosting:**
   - **Domain:** ~\$10–\$15/year (usually owned by client).
   - **Hosting:** ~\$5–\$15/month (or Vercel free/pro, Hostinger shared/VPS — note Kiran already uses Hostinger).

---

## 11. Commercial & Pricing Strategy Note (Internal for Mobrilz)
- **Why INR 19,500 won't cover this scope:** Amrita's initial email quoted **INR 19,500** for a *basic 10–12 page informational WordPress site* (no CRM, no booking sync, no n8n/Zapier, no WhatsApp/SMS).
- **Recommended Package Rate (for Option A / Custom Options — Website + Booking + n8n/Zapier + CRM):**
  - **Indicative Range:** **INR 35,000 – INR 80,000** per project depending on whether WordPress or a custom Next.js/Laravel stack is used, and whether WhatsApp API integration is included. (And if he brings multiple pipeline projects, we can offer a **multi-project retainer/template discount**!)
  - **Estimated Timeline:** **3.5 to 4 weeks** from kickoff and content/account access.
  - **Optional Post-Launch Maintenance:** INR 3,000 – 5,000/month (updates, backups, uptime & automation error monitoring), or billed on an hourly/incident basis.
  - **Payment Terms:** 50% advance on project kickoff, and 50% upon final automation testing and before going for live launch.

---

## 12. Clarifications, Gaps & Questions Before Proceeding

### Questions for You / Amrita (Internal)
1. **Pricing Tier:** Should we quote in **INR** (since Kiran is India-based / Mobrilz is in Noida and Amrita already quoted INR 19,500) or **USD**?
2. **Preferred Stack:** Do you want to pitch **WordPress + Cal.com + n8n** (fastest, lowest cost, easiest to maintain) or **Next.js + Cal.com + n8n**?
3. **Multi-Project Discount:** Since Kiran mentioned *"some projects in pipeline"*, do you want to mention a bundled/repeat-project rate?

### Questions to Clarify with Kiran Raja (Gaps in His Email)
1. **Zapier vs. n8n Preference:** Do you already have an active Zapier or n8n account, or would you prefer us to set up self-hosted n8n (to avoid Zapier's per-task monthly fees)?
2. **Central CRM Preference:** Do you already use a CRM (e.g., HubSpot, Zoho, Pipedrive, Airtable, Notion, Google Sheets), or should we set up a clean central dashboard for you?
3. **WhatsApp/SMS Readiness:** For WhatsApp automation, do you already have a Meta Business Manager / WhatsApp Business API provider (like Interakt, Wati, Aisensy, or Twilio), or should we scope Email-first with WhatsApp as an optional add-on?
4. **Content & Branding:** Will copy, logos, and brand guidelines for each pipeline project be provided by your team?
5. **Hosting & Domain:** Should the new site(s) be hosted on your existing Hostinger account or a separate hosting/VPS setup?

---

## 13. Recommended Client Email Reply (Ready to Send)

> **Subject:** RE: Reminder: Website Redesign/Upgrade/Design || Kiran Raja
>
> Hi Kiran,
>
> Thank you for clarifying your requirements — that makes complete sense, and we would be glad to support your upcoming pipeline projects.
>
> Below are the details you requested for a **5–8 page website with built-in lead capture, booking, and Zapier/n8n automation**:
>
> **1. What is Included in the Package**
> - **Design & Development:** Custom, modern 5–8 page responsive website (mobile, tablet, and desktop) with conversion-focused CTAs and lead capture forms.
> - **Revisions:** Up to 3 structured design and layout revision rounds before launch.
> - **Basic On-Page SEO:** Clean URL structure, meta titles/descriptions, OpenGraph tags, XML sitemap, image alt attributes, and Google Analytics / Search Console integration.
> - **Automation & CRM Integration:** End-to-end setup of lead capture webhooks into your central CRM/dashboard, booking calendar sync, and automated follow-up/reminder sequences.
>
> **2. Recommended Tools & Recurring Monthly Costs**
> - **Website Platform:** WordPress (for easy content updates) or Next.js (if you prefer a custom high-speed frontend) — no mandatory platform license fee.
> - **Booking System:** **Cal.com** or **Calendly** with 2-way Google/Outlook Calendar sync and automatic confirmations. Both offer **\$0/month free tiers** for single-user scheduling (paid plans start around \$10–\$15/month if team features or white-labeling are needed).
> - **Automation Engine:** **n8n** (recommended for cost efficiency — self-hosted on a ~\$6–\$12/month VPS with unlimited executions) or **Zapier** (free up to 100 tasks/month; paid plans start around \$20/month for multi-step workflows).
> - **Central CRM / Dashboard:** HubSpot Free CRM, Airtable, or Google Sheets (**\$0/month** to start).
> - **Email & WhatsApp/SMS Follow-Ups:** Transactional email via Brevo/Resend (**\$0/month** on starter tiers). WhatsApp/SMS notifications (via Meta Cloud API, Interakt, Wati, or Twilio) carry usage-based messaging charges (and optional provider fees if using a third-party WhatsApp wrapper).
>
> **3. Hosting, Domain & Post-Launch Support**
> - **Domain & Hosting:** Priced separately (or we can deploy directly on your existing hosting/VPS account).
> - **Post-Launch Support & Maintenance:** Includes 15 days of post-launch bug/automation monitoring support at no extra cost. Ongoing monthly maintenance (backups, updates, and workflow monitoring) is optional and can be priced separately if needed.
>
> **4. Indicative Package Rate & Payment Terms**
> - **Package Rate:** Because this scope includes custom workflow automation, CRM integration, and booking sync in addition to the 5–8 page build, our package typically ranges from **INR 35,000 – INR 80,000** per website (depending on whether WhatsApp API integration and custom UI components are included). If you have multiple pipeline projects with a similar blueprint, we can offer a reduced rate for subsequent builds.
> - **Estimated Timeline:** **3.5 to 4 weeks** from kickoff and content/account access.
> - **Payment Terms:** 50% advance on project kickoff, and 50% upon final automation testing and before going for live launch.
>
> To help us tailor the exact proposal for your first pipeline project, could you confirm:
> 1. Do you prefer **n8n** or **Zapier**?
> 2. Which **CRM/dashboard** (e.g., HubSpot, Airtable, Google Sheets) would you like leads stored in?
> 3. Do you already have an approved **WhatsApp Business API** account, or should we keep Email as primary with WhatsApp as an add-on?
>
> Once you confirm these details, we will share a finalized proposal with the exact cost and timeline.
>
> Best regards,
> **Amrita Singh**
> Business Development Executive | Mobrilz Private Limited
> Mob: +91-7827703220 | Web: www.mobrilz.com

---

## 14. Phase 1 Locked Scope (Post-Client Confirmation — 2026-11-30)

### 14.1 Confirmed Client Decisions
1. **Automation Engine:** Client already has a **self-hosted `n8n` setup**. Mobrilz will design, configure, and test the workflows directly inside the client's `n8n` instance (no `n8n` server provisioning needed).
2. **Central Lead & Booking Tracker:** **Google Sheets** (simple, \$0/mo, zero CRM seat overhead). We will structure a clean multi-tab/column sheet (`Leads`, `Bookings`, `Status`, `Source`, `Notes`, `FollowUp_Stage`).
3. **Follow-Up Channel:** **Automated Email Sequence** in Phase 1. **WhatsApp & SMS** are explicitly deferred to **Phase 2** (we will keep the `n8n` workflows modular so WhatsApp/SMS nodes can be plugged in later without rebuilding).

### 14.2 Locked Phase 1 Deliverables & Cost
- **Website (5–8 Pages):** Responsive, mobile-friendly design (WordPress for easy editing), up to 3 revision rounds, conversion-focused CTAs, lead capture forms, and basic on-page SEO.
- **Booking:** Cal.com (free tier) or Calendly embedded with 2-way Google/Outlook Calendar sync + instant calendar invites.
- **`n8n` Workflows (Built in Client's Self-Hosted `n8n`):**
  - *Workflow A — Lead Capture:* Website form webhook -> normalize & deduplicate -> append/update row in **Google Sheets** -> instant acknowledgement email to lead -> instant alert email to owner.
  - *Workflow B — Lead Follow-Up Sequence:* Automated email follow-up (e.g., +24h and +72h) if the lead's status in Google Sheets is not `Booked`.
  - *Workflow C — Booking & Reminders:* Booking webhook -> update lead status to `Booked` in **Google Sheets** -> send confirmation + 24h & 1h pre-call reminder emails (and handle reschedule/cancel updates).
- **Locked Package Rate (Phase 1):** **INR 40,000** (positioned cleanly within the quoted **INR 35,000 – INR 80,000** range, reflecting that `n8n` hosting is already in place, Google Sheets is used instead of a custom CRM, and WhatsApp/SMS is deferred to Phase 2).
- **Timeline:** **3.5 to 4 weeks** from kickoff and access handover.
- **Payment Terms:** **50% advance** on project kickoff, and **50% upon final automation testing** and before going for live launch.
- **Recurring Costs for Client:** **\$0/month** to start (using client's existing self-hosted `n8n`, Google Sheets, Cal.com free tier, and Brevo/Resend/Zoho free email tier — only domain/hosting apply).

### 14.3 Kickoff Inputs Required from Client
1. **Project Brief & Content:** Niche/domain, page list (5–8 pages), brand logo/colors, and copy (or bullet points for us to draft).
2. **Self-Hosted `n8n` Access:** Editor/Admin login or dedicated workspace on his `n8n` instance.
3. **Google Workspace / Google Account:** Access to the target Google Sheet (or permission to create one) + Google Calendar for booking sync.
4. **Email Sending Credentials:** SMTP / Brevo / Resend API key + DNS access (if SPF/DKIM setup is needed for his sending domain).
5. **Hosting & Domain:** Existing Hostinger/VPS credentials for staging and live deployment.

---

## 15. Next Client Email Reply (Ready to Send — Scope & Quote Confirmation)

> **Subject:** RE: Reminder: Website Redesign/Upgrade/Design || Kiran Raja
>
> Hi Kiran,
>
> Thank you for confirming those details — that keeps the setup clean, fast, and cost-effective.
>
> Based on your inputs, here is the locked **Phase 1 Scope & Package** for your first pipeline website:
>
> **1. Phase 1 Scope Summary**
> - **Website (5–8 Pages):** Responsive, mobile-friendly design (WordPress for easy editing), up to 3 revision rounds, conversion-focused CTAs, lead capture forms, and basic on-page SEO.
> - **Lead Management (Google Sheets):** Automated lead capture from all website forms into a structured **Google Sheet** (with deduplication, lead source, timestamps, and status tracking).
> - **Consultation Booking:** Embedded **Cal.com** (or Calendly) booking system with 2-way Google/Outlook Calendar sync, automatic calendar invites, and reschedule/cancel links.
> - **n8n Email Automation (on your self-hosted n8n):**
>   - Instant acknowledgement email to new leads + instant alert email to you.
>   - Automated email follow-up sequence (e.g., +24h / +72h) for leads who haven't booked yet (automatically stops once booked).
>   - Booking confirmation + automated 24-hour and 1-hour pre-call reminder emails.
>   - *Note:* We will structure the `n8n` workflows modularly so **WhatsApp/SMS** can be plugged in seamlessly in Phase 2 whenever you are ready.
>
> **2. Recurring Monthly Cost**
> - With your existing self-hosted `n8n`, **Google Sheets**, **Cal.com** free tier, and a starter transactional email service (Brevo/Resend/SMTP), your **recurring software cost is \$0/month** (aside from your domain & hosting).
>
> **3. Final Package Rate, Timeline & Payment Terms**
> - **Package Rate:** **INR 40,000** (since your `n8n` server is already set up, Google Sheets keeps CRM simple, and WhatsApp/SMS is planned for Phase 2).
> - **Timeline:** **3.5 to 4 weeks** from kickoff and access handover.
> - **Payment Terms:** **50% advance** on project kickoff, and **50% upon final automation testing** and before going for live launch.
> - **Post-Launch Support:** 15 days of post-launch bug and automation monitoring included.
>
> **Next Steps to Kick Off:**
> If you are good with this scope and quote, please share:
> 1. The project name/domain, branding/logo, and brief content for the 5–8 pages.
> 2. Access to your self-hosted `n8n` instance, Google account (for Sheets & Calendar sync), and hosting/domain details.
>
> Once received, we will share the kickoff invoice and begin right away.
>
> Best regards,
> **Amrita Singh**
> Business Development Executive | Mobrilz Private Limited
> Mob: +91-7827703220 | Web: www.mobrilz.com

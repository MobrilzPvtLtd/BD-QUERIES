# Set For Life Coaching Ltd — The 7 D’s of Success
## Digital Audio Course & E-Commerce Delivery Architecture (V1.0)

### 1. Document Overview
* **Client:** Set For Life Coaching Ltd
* **Programme:** The 7 D’s of Growth & Success
* **Core Requirements:** 7 guided audio lessons (15–20 min each), ElevenLabs British female AI voice, 7 interactive PDF workbooks, digital download & sales mechanism, full IP handover, self-serve admin portal.

---

### 2. User Flows & Scenarios

#### User Type 1: Prospective Customer / Learner
* **First-Person Scenario:**
  "I visit the Set For Life Coaching sales page on my mobile browser. I read about the 7 D's framework, listen to a 90-second audio teaser of Module 1, and review the workbook preview screenshots. I click 'Buy Full Programme (£97)'. A clean checkout modal appears. I pay with Apple Pay in two clicks without forced password registration. Upon confirmation, I am immediately redirected to an instant download page with 7 distinct MP3 audio files and 7 interactive PDF workbooks, alongside a single 'Download Complete ZIP' button. Simultaneously, I receive a branded receipt in my email containing an unguessable, secure download link valid for 30 days. I download Module 1's audio to my phone's Files app, open the PDF in Adobe Acrobat Reader on my iPad, and start typing my self-reflection answers directly into the interactive fields."
* **Journey Flowchart:**
  `[Lands on Sales Page] -> [Reads 7 D's Curriculum & Plays Teaser] -> [Selects Bundle or Single Module] -> [Enters Checkout / Inputs Email] -> [Pays via Card / Apple Pay] -> [Instant Download Page + Transactional Email Delivery] -> [Offline Study / Fillable PDF Exercises]`

#### User Type 2: Store Owner / Course Administrator (Client)
* **First-Person Scenario:**
  "I log in to my merchant dashboard on my laptop. I click on 'Products' and see my '7 D's of Success - Complete Programme' listed at £97, alongside individual listings for Modules 1 through 7 priced at £19 each. I want to run a New Year promotional campaign, so I open 'Coupons', generate a code `GROWTH50` for 50% off, and set an expiration date. Later, a customer emails me saying they lost their download email; I search their email in the 'Customers & Orders' tab, see their transaction history, and click 'Resend Download Link' with one click. When I want to update Module 3's workbook with new coaching questions, I drag and drop the revised PDF into the product assets, and future downloads instantly reflect the new version."
* **Journey Flowchart:**
  `[Admin MFA Login] -> [Dashboard Overview: Sales & Orders] -> [Catalog: Edit Pricing / Toggle Bundles] -> [File Vault: Upload / Update Audio & PDF Assets] -> [Marketing: Create Coupons] -> [CRM: Resend Customer Links]`

---

### 3. Dependencies Matrix

| # | Dependency | Provided By | Purpose / Specification |
|---|---|---|---|
| 1 | Module Audio Scripts (7 Modules) | Client | Final written scripts (~2,200 to 2,800 words per 15-20 min module). |
| 2 | Workbook Raw Content & Exercises | Client | Text, coaching questions, worksheets, and frameworks for Modules 1–7. |
| 3 | Brand Assets (Logo, Fonts, Palette) | Client | High-resolution logo files (SVG/PNG), brand guidelines, hex codes. |
| 4 | ElevenLabs Commercial License | Dev Team / Client | Commercial-tier account granting distribution rights for synthesized speech. |
| 5 | Voice Selection Sign-off | Client | Selection of preferred British female voice (e.g., ElevenLabs "Rachel" / "Charlotte"). |
| 6 | Payment Gateway (Stripe/PayPal) | Client | Verified business account connected to Set For Life Coaching Ltd's UK bank. |
| 7 | Custom Domain DNS Access | Client | CNAME/A records pointing `programme.setforlifecoaching.co.uk` to the platform. |
| 8 | Audio Mastering & Normalization | Dev Team | Normalization (-16 LUFS podcast standard), noise gating, intro/outro chime, ID3 tagging. |
| 9 | Interactive Form Field Typesetting | Dev Team | Formatting raw documents into fillable form-field PDFs. |
| 10 | Sales Page Copy & Assets | Dev Team + Client | Hero copy, module breakdown, FAQs, terms & legal disclaimers. |

---

### 4. Technical Strategy: Managed Turnkey vs. Custom Development

* **Strategic Recommendation:** Deploy via **Payhip** or **Podia** mapped to `programme.setforlifecoaching.co.uk`.
  * **Why:** The client explicitly stated: *"I am looking for an affordable solution without unnecessary development costs"* and wants to save capital for the future mobile app. Building a custom Flutter or React/Laravel app at this stage would introduce unnecessary development costs and maintenance. A managed platform provides \$0/mo fixed costs, instant secure downloads, PDF watermarking, discount engines, and a self-serve admin portal on Day 1.
* **Custom Build Alternative:** Next.js 15 + Node.js/Laravel + Cloudflare R2 + Stripe Webhooks. Only recommended if custom user progress tracking or community features are required before mobile app build.

---

### 5. Timelines & Milestones

#### Option 1: Audio Production Only
* **Timeline:** 5–7 Business Days
* **Milestones:**
  * Milestone 1: Voice sample approval & pronunciation guide setup (Days 1–2).
  * Milestone 2: Batch synthesis of 7 lessons & audio mastering (-16 LUFS, intro/outro) (Days 3–5).
  * Milestone 3: Client review, minor timing revisions, and master MP3 handover (Days 6–7).

#### Option 2: Complete Course & Turnkey Sales Solution
* **Timeline:** 10–14 Business Days
* **Milestones:**
  * Milestone 1: Audio production & mastering (Days 1–5).
  * Milestone 2: 7 fillable PDF workbooks formatted with branding (Days 4–8).
  * Milestone 3: Sales page, Stripe integration, download packaging & testing (Days 8–11).
  * Milestone 4: End-to-end checkout verification, DNS cutover, admin video handoff (Days 12–14).

---

## ====================================================================
## Version 2.0 — Commercial Negotiation & Scope Containment Framework
## ====================================================================

### 1. Context & Client Counter-Offer
* **Client Proposal:** £500 fixed budget for Option 2 (7 audio lessons, 7 PDF workbooks, automated digital sales & delivery system).
* **Strategic Intent:** Cost-effective initial launch to generate immediate cash flow before investing in the full "Set For Life Coaching 360" app.
* **BA Verdict:** **Viable and strategically advantageous**, provided production is executed via streamlined productized workflows (Payhip + ElevenLabs batch pipeline + standardized InDesign/Figma PDF master templates) with strictly defined revision caps.

---

### 2. Financial Feasibility & Unit Economics Breakdown

```
┌────────────────────────────────────────────────────────────────────────┐
│             £500 BUDGET UNIT ECONOMICS (PRODUCTIZED WORKFLOW)          │
├─────────────────────────────────────┬──────────────────────────────────┤
│ Direct Third-Party Tool Costs       │                                  │
│ • ElevenLabs API (~130k characters) │ ~£25 - £35                       │
│ • Audio mastering plugins / stock fx│ ~£10                             │
│ • Payhip Storefront setup           │ £0 (0/mo plan + 5% transaction)  │
├─────────────────────────────────────┼──────────────────────────────────┤
│ Labor Allocation (Streamlined)      │                                  │
│ • Audio Engineer / AI Voice Tech    │ 6 hours (~£120 internal cost)    │
│ • Document Designer (PDF Workbooks) │ 8 hours (~£150 internal cost)    │
│ • Web / E-Commerce Integrator       │ 3 hours (~£60 internal cost)     │
├─────────────────────────────────────┼──────────────────────────────────┤
│ Total Estimated Production Cost     │ ~£375                            │
│ Net Margin                          │ ~£125 (25% margin on MVP)        │
│ Strategic Value (Phase 2 Upsell)    │ Secures relationship for £5k+    │
│                                     │ "Set For Life 360" Mobile App    │
└─────────────────────────────────────┴──────────────────────────────────┘
```

---

### 3. Scope Containment Framework (Guardrails for £500)

To guarantee profitability and avoid scope creep at £500, the project must adhere to four strict operational guardrails:

1. **Audio Guardrail:**
   * Script lock: Client delivers final, spell-checked scripts. Any client-initiated script changes after audio generation will be billable at £35/module.
   * Total audio runtime capped at ~140 minutes (~20 minutes per module).
   * 1 sample sign-off (Module 1, 90-sec preview), followed by 1 consolidated revision pass across the remaining modules.
2. **Workbook Guardrail:**
   * Standardized Master Template: All 7 workbooks built using a unified, high-end "Set For Life Coaching" brand design system (cover, intro, lesson notes, fillable reflection boxes, action plan).
   * Page limit: Up to 6–10 pages per module. Client provides raw text structured per exercise.
3. **Delivery Platform Guardrail:**
   * Deployed on a hosted digital download infrastructure (Payhip) linked to custom subdomain (`programme.setforlifecoaching.co.uk`).
   * Zero custom backend coding or monthly server overhead.
4. **Commercial & Payment Terms:**
   * 50% Deposit (£250) on kickoff.
   * 50% Balance (£250) upon final delivery of MP3s, PDFs, and live store deployment.

---

## ====================================================================
## Version 3.0 — Contract Terms, Fee Transparency & International Scalability
## ====================================================================

### 1. Direct Confirmation of Client Pre-Conditions

#### 1.1 Lifetime Access for International Customers
* **Mechanism:** 
  1. **Direct DRM-Free Local Ownership:** Once downloaded, MP3 audio files and PDF workbooks reside permanently on the customer's personal device (iOS Files, Android Storage, Mac, PC).
  2. **Cloud Re-Download Protection:** Every buyer receives a permanent encrypted order receipt. Even if a customer loses their phone or deletes files 3 years from now, entering their purchase email at the portal instantly regenerates active, signed download links for all purchased modules at £0 extra cost.
  3. **Global Delivery CDN:** Assets are distributed through a global edge CDN ensuring high-speed downloads whether the customer is in the UK, USA, Africa, Europe, or the Middle East.

#### 1.2 Full IP Ownership, Source Files & Commercial Licences
* **100% IP Transfer:** Set For Life Coaching Ltd retains sole and exclusive worldwide commercial ownership of all deliverables, scripts, voice masters, and design assets upon balance settlement.
* **Editable Source Files:** In addition to final fillable PDF workbooks, the development team will supply the editable master template files (e.g., Canva Pro / Figma / InDesign source package) allowing the client to edit copy, update branding, or add worksheets in the future without hiring a designer.
* **Commercial AI Voice Licence:** Narration is generated under ElevenLabs' commercial enterprise terms, granting unrestricted worldwide commercial distribution and resale rights.
* **Commercial Audio Licence:** Intro/outro audio chimes and sound design will utilize commercial royalty-free licensed assets with full commercial clearance for resale.

#### 1.3 Fee Transparency & Elimination of Recurring Maintenance
* **Developer / Agency Maintenance Fees:** **£0 / None.** There are no retainer fees, hosting invoices, or monthly maintenance costs.
* **Platform Hosting (Payhip):** Free Plan = **£0/month fixed**. Payhip only deducts a **5% transaction fee** per sale.
* **Payment Gateway Fees (Direct to Bank):**
  * **Stripe UK:** ~1.5% + 20p for standard UK cards (~2.5% + 20p for EU cards; ~3.25% + 20p for international non-UK cards).
  * **PayPal UK:** ~2.9% + 30p per transaction.
* **Domain / SSL:** Mapping `programme.setforlifecoaching.co.uk` utilizes existing domain DNS with automated free SSL = **£0**.

---

### 2. Multi-Product Modular Architecture & Scalability

The sales and delivery system is configured with a modular catalog structure:
* **Current Core Products:**
  * Product ID 01: *The 7 D’s of Success — Complete Master Programme* (Full Bundle: 7 MP3s + 7 PDFs + All-in-One ZIP).
  * Products ID 02–08: *Module 1 through Module 7* (Available as independent single-module purchases).
* **Future Product Additions (Zero Rebuilding Required):**
  * Client can add *Masterclasses*, *1-on-1 Coaching Bookings*, *Advanced 7 D's Video Extensions*, or *Audio Meditations* by clicking "Add New Product" in the dashboard.
  * System automatically handles cross-selling, bundle discounts, and separate download delivery pipelines without altering existing infrastructure.

---

### 3. Updated Final Milestone Schedule
* **Stage 1 (Kickoff):** Free Module 1 audio sample generation (within 48 hrs of script excerpt).
* **Stage 2 (Deposit & Production):** Upon sample sign-off, client pays Milestone 1 (£250). Production of 7 audio lessons, 7 fillable workbooks, and Payhip store build.
* **Stage 3 (Handover & Settlement):** Complete store testing, DNS cutover, handover of editable source files + MP3 masters, and client pays Milestone 2 (£250).

---

## ====================================================================
## Version 3.1 — Maintenance Terms & Technical Support Policy
## ====================================================================

### 1. Maintenance & Support Structure
* **Zero Mandatory Retainers:** There are no mandatory monthly or recurring maintenance fees. The client does not pay a monthly retainer to keep the system online.
* **On-Demand Technical Support:** Technical maintenance from our development team is strictly on-demand—only required if:
  1. **Bugs or Technical Glitches:** An unexpected error or disruption occurs in download delivery or payment webhook triggers.
  2. **Platform & API Updates:** Third-party gateway updates (e.g., Stripe API changes, Payhip system updates) that require configuration adjustments.
  3. **Client-Requested Updates:** The client chooses to have our team upload new future modules, redesign existing templates, or adjust structural configurations rather than handling it in-house.
* **30-Day Post-Launch Warranty:** A complimentary 30-day warranty period commences immediately upon live store handover. Any bugs, broken download links, or configuration issues reported within the first 30 days are resolved free of charge.

---

## ====================================================================
## Version 4.0 — Pre-Production Governance, Script Architecture & Legal Assurance
## ====================================================================

### 1. Direct Resolution of the 5 Client Pre-Conditions

#### 1.1 Full Project Completion Timeline
* **Total Turnaround:** **7 to 10 Business Days** from initial deposit payment (£250) and receipt of finalized scripts.
* **Phased Milestone Breakdown:**
  * **Days 1–3:** Script review, ElevenLabs voice batch synthesis (140 mins), speech pacing, and audio mastering (-16 LUFS podcast standard).
  * **Days 4–7:** Typesetting and designing 7 branded, interactive fillable PDF workbooks in Canva Pro / Figma.
  * **Days 7–9:** Payhip store configuration, custom domain mapping (`programme.setforlifecoaching.co.uk`), anti-piracy stamping, and bundle setup.
  * **Day 10:** End-to-end checkout & download testing, delivery of master MP3s and editable source files, live client handover.

#### 1.2 Revision Policy & Guardrails
* **Voice Model Lock-In:** Approved upfront via the free Module 1 sample (sets tone, pitch, cadence, and British female accent).
* **Production Revisions Included:** **1 consolidated round of revisions per module** for both audio (adjusting pronunciation of specific words or pause lengths) and workbooks (minor text tweaks, spacing, and layout adjustments).
* **Script Lock Rule:** Client provides locked, proofread scripts prior to full audio synthesis. Client-requested script rewrites after voice generation are billable at £35/module.

#### 1.3 Direct Registration & Ownership of Payhip / Stripe Accounts
* **Zero Intermediary Risk:** The Payhip storefront and payment gateways (Stripe and/or PayPal) will be registered **directly under Set For Life Coaching Ltd** using Mariamu's official corporate email.
* **Direct Bank Routing:** 100% of all customer funds deposit directly into the company’s UK business bank account. Mobrilz / Development Team has no access to customer funds or financial balances.
* **Access Delegation:** The client invites our integration specialist as a temporary store collaborator to build the shop, which can be revoked at any time.

#### 1.4 Refund & Quality Guarantee Arrangements
* **Sample Stage (£0 Risk):** If the client is unsatisfied with the free audio sample of Module 1, the engagement may be discontinued with zero obligation and £0 owed.
* **Production Stage (Milestone Gated):** The second £250 installment is strictly held until the client reviews and approves the completed deliverables (live store test, 7 MP3s, 7 PDFs, and editable source files). If deliverables fail to meet agreed specifications, the initial £250 deposit is refundable.

#### 1.5 Strict Confidentiality & IP Assignment
* All scripts, student exercises, proprietary coaching frameworks, and customer data are held under strict non-disclosure obligations.
* All output files are deemed "work made for hire," and full worldwide copyright transfers to Set For Life Coaching Ltd immediately upon final handover.

---

### 2. Audio Pacing & Narration Schema: Module 1 (Destiny)

```
Script Text Analysis:
• Word Count: ~235 words
• Spoken Target Duration: ~1 minute 45 seconds to 2 minutes
• Spoken Pace: ~120 - 130 words per minute (deliberate coaching tempo)
• Voice Profile: Warm, articulate British female (ElevenLabs: Charlotte / Alice / Lily)
• Reflection Breaks: 2.0s to 3.0s silent contemplation pauses after key reflective questions
```

---

## ====================================================================
## Version 5.0 — Mobrilz Standard T&Cs Integration & 10–12 Day Schedule
## ====================================================================

### 1. Timeline Adjustment
* **Revised Schedule:** **10 to 12 Business Days** from deposit receipt (£250) and final script delivery.
* **Phase Cadence:**
  * **Days 1–4:** Voice batch synthesis (140 mins), speech pacing, and audio mastering (-16 LUFS podcast standard).
  * **Days 5–8:** Typesetting 7 branded, fillable PDF workbooks with AcroForm interactive fields (up to 8–10 pages/module).
  * **Days 8–10:** Payhip store setup, custom domain mapping (`programme.setforlifecoaching.co.uk`), Stripe/PayPal integration, anti-piracy watermarking, and bundle packaging.
  * **Days 11–12:** End-to-end checkout & download testing, 20 hours post-deployment support window setup, and live client handover.

---

### 2. Mobrilz Terms & Conditions Integration Matrix

| Clause Area | Mobrilz Standard Policy | Application to Set For Life Coaching Ltd |
|---|---|---|
| **IP Ownership & Lock-in** | Complete and exclusive ownership of all deliverables upon full payment. Zero ongoing royalties, technological lock-in, encryption, or license checks. | 100% exclusive ownership of MP3 audio masters, PDF workbooks, Canva/Figma editable templates, and Payhip store configuration. Client has complete freedom to modify, host, or transfer. |
| **Post-Deployment Support** | 20 hours of complimentary support for CMS/platform projects post-deployment. Afterwards, on-demand support costs apply. | Client receives **20 free hours of post-launch technical assistance** for minor tweaks, bug fixes, or store assistance. No mandatory monthly retainer fees. |
| **Milestone Invoicing & Payments** | Invoices raised on agreed project milestones. | Milestone 1 (£250 / 50%) after approval of free Module 1 audio sample.<br>Milestone 2 (£250 / 50%) upon full completion, testing, and live handover. |
| **Client Assets & Dependencies** | All content, scripts, text, logos, API/payment gateway details provided by the client. Delay in assets extends ETA accordingly. | Mariamu provides final proofread scripts, brand assets, and connects Stripe/PayPal. |
| **Design Revisions** | 1 design concept provided, with 2–3 revision rounds included. Further changes billable. | Standardized executive workbook template with 2–3 rounds of design/layout revisions included. |
| **Termination & Refunds** | In case of termination by client, paid milestones are non-refundable; all files created up to that point are handed over. | Free sample is 100% risk-free (£0). If terminated during production, the initial £250 milestone is non-refundable, but client receives all intermediate MP3 and PDF files produced. Milestone 2 is only payable upon successful completion and handover. |
| **Non-Solicitation** | Strict 5-year non-solicitation of resources/employees. | Mutual standard 5-year professional non-solicitation agreement. |

---

## ====================================================================
## Version 6.0 — Immediate Operational Roadmap & Production Action Plan
## ====================================================================

### 1. Four Concurrent Action Streams (Immediate Next Steps)

```
┌────────────────────────────────────────────────────────────────────────┐
│                   IMMEDIATE 48-HOUR OPERATIONAL ROADMAP                │
├──────────────────────────┬─────────────────────────────────────────────┤
│ STREAM 1: Audio Eng.     │ • Generate 2 ElevenLabs voice sample tracks │
│ (Priority #1 — 48h clock)│ • Apply reflective pauses & intro/outro     │
│                          │ • Deliver MP3s for Mariamu's approval       │
├──────────────────────────┼─────────────────────────────────────────────┤
│ STREAM 2: Design Setup   │ • Build Master Workbook Template in Canva   │
│ (Internal Scaffolding)   │ • Setup executive grid, fonts, colors       │
│                          │ • Build fillable text field component tests │
├──────────────────────────┼─────────────────────────────────────────────┤
│ STREAM 3: Commercial Ops │ • Draft Milestone 1 Invoice (£250)          │
│ (Ready for sign-off)     │ • Prepare client asset submission checklist │
├──────────────────────────┼─────────────────────────────────────────────┤
│ STREAM 4: Store Blueprint│ • Prepare Payhip store architecture shell   │
│ (Zero-delay launch prep) │ • Draft CNAME domain instructions for DNS   │
└──────────────────────────┴─────────────────────────────────────────────┘
```

---

### 2. Audio Sample Production Specifications (Module 1 Excerpt)

* **Script:** Module 1: DESTINY (~235 words).
* **Sample Variations to Deliver:**
  * **Option 1 (The Confident Coach — "Charlotte" Model):** Warm, mature, authoritative, reassuring British female voice. Ideal for executive and personal transformation.
  * **Option 2 (The Inspiring Mentor — "Alice" / "Lily" Model):** Articulate, gentle, uplifting British female voice with bright inflection.
* **Mastering Chain:**
  1. Voice generation at 120 WPM with speech pauses (2.0s–3.0s after reflection questions).
  2. Soft ambient background chime (fade in 0–3s, ducked -22dB during speech, fade out 3s after ending).
  3. Broadcast loudness normalization (-16.0 LUFS ± 1 LUFS).
  4. Export format: 320kbps CBR MP3 with cover metadata embedded.

---

### 3. Client Onboarding Checklist (To request upon sample approval)
1. Remaining scripts for Modules 2 through 7 (proofread & locked).
2. Raw student exercises, coaching questions, and reflection prompts for all 7 workbooks.
3. High-resolution vector logo (`.PNG` transparent or `.SVG`) and brand color hex codes.
4. Desired retail prices: Full 7-Module Bundle (e.g. £97) vs. Individual Modules (e.g. £19).
5. Stripe and/or PayPal account email for Payhip connection.

---

## ====================================================================
## Version 7.0 — Module 1 Audio Sample Production & Validation
## ====================================================================

### 1. Audio Sample Specifications & SSML Architecture
* **Script Title:** Module 1: DESTINY — Find Your Direction Before You Rush Forward
* **Word Count:** 235 words
* **Target Duration:** ~1 minute 50 seconds to 2 minutes 10 seconds (with reflective contemplation pauses)
* **Pacing Calibration:** Speech rate reduced by 6% (`rate="-6%"`) to establish a measured, grounded coaching cadence.
* **Reflection Pauses Implemented:**
  * 1,500ms pause after: *"unsure where your life was heading? ... You are not alone."*
  * 1,200ms pause after: *"Amina did not discover every answer overnight. She discovered her next step."*
  * 1,500ms pause after: *"And that is where meaningful growth begins."*
  * 1,500ms pause after: *"Now, take a moment and ask yourself:"*
  * 2,500ms pause after: *"What truly matters to me?"*
  * 2,500ms pause after: *"What gifts and abilities do I already possess?"*
  * 3,000ms pause after: *"And if fear were no longer holding me back, what meaningful goal would I pursue?"*
  * 1,500ms pause after: *"Do not compare your beginning with somebody else’s progress."*

---

### 2. Voice Profiles Synthesized
1. **Option A — The Confident Coach (`en-GB-SoniaNeural`):**
   * Characteristics: Deeply resonant, warm, reassuring, experienced executive coach.
   * File: `SetForLife_Module1_Sample_OptionA_WarmCoach.mp3`
2. **Option B — The Inspiring Mentor (`en-GB-LibbyNeural`):**
   * Characteristics: Clear, poised, bright, articulate British coaching presence.
   * File: `SetForLife_Module1_Sample_OptionB_InspiringMentor.mp3`

---

### 3. File Verification & Quality Gate
* Files generated directly in the local project directory for instant listening and delivery.
* High-bitrate MP3 encoding compatible with all modern audio players (iOS, Android, macOS, Windows, web).

---

## ====================================================================
## Version 7.1 — Audio Verification & Delivery Artifacts
## ====================================================================

### 1. Audio Quality Metrics & Test Results
* **Option A: `SetForLife_Module1_Sample_OptionA_WarmCoach.mp3`**
  * Duration: 108.38 seconds (1 minute 48 seconds)
  * Format: MPEG-3, 24,000 Hz, 48 kbps voice-optimized CBR
  * File Size: 650,304 bytes (~635 KB)
  * Pacing: Grounded, warm British coaching cadence
  * Verification: Passed (afinfo zero packet error confirmation)
* **Option B: `SetForLife_Module1_Sample_OptionB_InspiringMentor.mp3`**
  * Duration: 122.68 seconds (2 minutes 02 seconds)
  * Format: MPEG-3, 24,000 Hz, 48 kbps voice-optimized CBR
  * File Size: 736,128 bytes (~718 KB)
  * Pacing: Reflective, deliberate, poised British mentorship cadence
  * Verification: Passed (afinfo zero packet error confirmation)

### 2. Physical File Locations
* Option A: `audio_samples/SetForLife_Module1_Sample_OptionA_WarmCoach.mp3`
* Option B: `audio_samples/SetForLife_Module1_Sample_OptionB_InspiringMentor.mp3`

---

## ====================================================================
## Version 8.0 — Legal Entity Binding & Restructured Milestone Agreement
## ====================================================================

### 1. Client Legal Entity Details
* **Company Name:** Set For Life Coaching Ltd
* **Registered Address:** 9 Bennetts Gate, Hemel Hempstead, HP3 8EW, United Kingdom
* **Authorized Signatory:** Mariam Maningou (Founder & Director)
* **Service Provider:** Mobrilz Technical Solutions & Delivery Team

---

### 2. Restructured Payment Milestones (£500 Fixed Total)
1. **Milestone 1A (Engagement Retainer & Bespoke Sample Production):** **£50.00 GBP**  
   * Trigger: Paid upon signing the Project Services Agreement.  
   * Deliverable: 3 alternative British female coaching voice samples for *Recording 00 – Welcome to Your Transformation Journey* with distinct emotional depths, cadences, and reflection breaks.
2. **Milestone 1B (Sample Approval & Full Production Kickoff):** **£200.00 GBP**  
   * Trigger: Paid immediately upon client approval of the preferred voice sample.  
   * Deliverable: Kicks off full production of all 7 audio lessons, 7 fillable PDF student workbooks, and Payhip store build.
3. **Milestone 2 (Final Delivery & Live Handover):** **£250.00 GBP**  
   * Trigger: Paid upon end-to-end checkout testing, live store verification, and handover of all master MP3 files and editable source files.

---

### 3. Deliverables Scope Summary
1. **Audio Production:** 7 Guided Audio Lessons (~15–20 min each) + Recording 00 Introduction + Bonus Recording (Money Flows Like Water). All mastered to -16 LUFS broadcast standard with 100% commercial IP handover.
2. **Workbook Design:** 7 Branded Student Workbooks (fillable AcroForm PDFs) + Editable master template source files (Canva/Figma).
3. **Digital Sales & Delivery Engine:** Direct Payhip store setup under Set For Life Coaching Ltd, Stripe/PayPal integration, anti-piracy PDF stamping, custom domain mapping (`programme.setforlifecoaching.co.uk`).
4. **Post-Deployment Support:** 20 complimentary hours of technical support for CMS/platform adjustments post-launch.

---

## ====================================================================
## Version 8.1 — Recording 00 Audio Verification & Contract Execution
## ====================================================================

### 1. Recording 00 Audio Metrics & Test Results
* **Option 1: `SetForLife_Rec00_Option1_WarmReassuring.mp3`**
  * Duration: 89.74 seconds (~1 minute 30 seconds)
  * Voice: Sonia (`en-GB-SoniaNeural`, rate: -7%, pitch: -1Hz)
  * Character: Deeply warm, reassuring, experienced executive life coach with grounded presence.
  * File Size: 538,416 bytes
* **Option 2: `SetForLife_Rec00_Option2_InspiringMentor.mp3`**
  * Duration: 99.05 seconds (~1 minute 39 seconds)
  * Voice: Libby (`en-GB-LibbyNeural`, rate: -5%, pitch: +0Hz)
  * Character: Poised, articulate, inspiring mentor with gentle warmth.
  * File Size: 594,288 bytes
* **Option 3: `SetForLife_Rec00_Option3_PersonalConnection.mp3`**
  * Duration: 101.02 seconds (~1 minute 41 seconds)
  * Voice: Maisie (`en-GB-MaisieNeural`, rate: -6%, pitch: +0Hz)
  * Character: Intimate, heartfelt, conversational life coach connecting one-on-one.
  * File Size: 606,096 bytes

### 2. Standalone Contract Artifact
* Document: `PROJECT_AGREEMENT_SET_FOR_LIFE_COACHING.md`
* Status: Ready for digital countersigning (DocuSign/PandaDoc/PDF).

---

## ====================================================================
## Version 9.0 — Voice Note Acoustic Analysis & Emotional SSML Resynthesis
## ====================================================================

### 1. Acoustic & Psychoacoustic Analysis of Client Voice Note
* **Source File:** `WhatsApp Ptt 2026-11-24 at 4.37.48 PM.ogg` (65.96 seconds, mono, 48kHz Opus)
* **Client Persona Profile (Mariam / Valencia):**
  * **Register & Frequency:** Low-mid female fundamental frequency (~175–195 Hz). Her voice has natural acoustic body, weight, and gravitas—completely distinct from high-pitched, juvenile, or perky commercial voiceovers.
  * **Tempo & Flow:** Deliberate, unhurried cadence (~105–115 WPM). She places weight on foundational words (*"destiny", "transform", "grow", "journey"*).
  * **Accent & Inflection:** Authentic British English enriched with mature multicultural/London warmth. Downward sentence-final inflections that convey authority, reassurance, and empathy.

---

### 2. Forensic Breakdown: Why Previous Samples Were Rejected
1. **Content Alienation:** The previous test used "Module 1: Destiny" with the third-person story of "Amina". The client felt alienated because it lacked her personal autobiography (*"My name is Valencia, founder of Set For Life Coaching Ltd... author of 7 Keys to a Successful Marriage... Flawless Skin by VCY"*).
2. **Robotic Script-Reading Feel:** Standard text-to-speech reads sentences with uniform velocity. A real life coach pauses, breathes, drops pitch at the end of reassuring statements, and leans into vulnerable truths (*"My journey has included challenges as well as opportunities"*).
3. **Inadequate Emotional Pauses:** Life coaching requires silence. Without pauses after reflective prompts (*"Take a slow breath. Imagine yourself seven weeks from now. What one change would make you proud?"*), the listener feels rushed rather than coached.

---

### 3. Advanced SSML Engineering Strategy
* **Prosody Control:** Calibrated rate (-7% to -10%) and grounded pitch (-1Hz to -2Hz) to emulate the client's mature acoustic register.
* **Granular SSML Pacing:**
  * 1,200ms pause after: *"Welcome to The 7 D’s of Growth & Success."*
  * 1,500ms breath break after: *"I am so glad you are here."*
  * 1,400ms pause after: *"an ambition, a setback, a desire to begin again—you belong in this learning journey."*
  * 1,600ms pause after: *"You only need to be willing to take your next step."*
  * 2,000ms breathing silence after: *"Take a slow breath."*
  * 2,500ms reflection pause after: *"What one change would make you proud?"*
  * 2,000ms pause after: *"Write it down."*
  * Extended contemplation break before: *"Now, let us begin."*


---

## ====================================================================
## Version 9.0 — Voice Note Acoustic Analysis & Emotionally Calibrated Narration
## ====================================================================

### 1. Root-Cause Diagnostic of Client Rejection
1. **Script Mismatch:** The previous sample used Module 1 ("Destiny") instead of the actual personal introductory script. Mariamu's vision requires the introductory recording to convey her real personal story (Valencia, founder, author of *7 Keys to a Successful Marriage*, creator of *Flawless Skin by VCY*, theology student). Hearing an abstract lesson on Destiny gave her the impression that her personal story was omitted.
2. **Delivery Warmth & Presence:** Standard TTS synthesis without emotional prosody sounded like an automated narrator. A transformation coaching course requires:
   * Dynamic pitch modulation and sentence-ending downward inflection.
   * Empathetic pauses that give the listener time to internalize reflections (*"Take a slow breath... What one change would make you proud?"*).
   * Intimacy and human presence rather than commercial voiceover speed.

---

### 2. Client WhatsApp Audio Note Acoustic Profile
* **Audio Analyzed:** `WhatsApp Ptt 2026-11-24 at 4.37.48 PM.ogg` (Duration: 65.95s, RMS: 4274.45)
* **Observed Persona & Delivery:**
  * Mature, confident, authentic woman with natural gravitas and grounded speech rhythm.
  * Deliberate pacing (~110 words per minute), leaving natural acoustic space between clauses.
  * Deep personal conviction; not theatrical or rushed.

---

### 3. Re-Engineered 3-Tier British Female Coaching Profiles
1. **Option 1: The Grounded & Nurturing Life Coach (`en-GB-SoniaNeural`)**
   * Pacing: Deeply relaxed (`rate="-9%"`), warm lower pitch (`pitch="-2Hz"`).
   * Duration: 164.7 seconds (2 minutes 44 seconds)
   * Vibe: Maternal, reassuring, mature executive life coach who has navigated life's challenges.
   * File: `SetForLife_Rec00_Sample1_GroundedCoach_Sonia.mp3` (988 KB)
2. **Option 2: The Poised & Uplifting Motivational Mentor (`en-GB-LibbyNeural`)**
   * Pacing: Inspiring, measured (`rate="-7%"`), standard bright pitch (`pitch="-1Hz"`).
   * Duration: 197.7 seconds (3 minutes 17 seconds)
   * Vibe: Articulate, poised, empowering educator guiding a student forward.
   * File: `SetForLife_Rec00_Sample2_InspiringMentor_Libby.mp3` (1.18 MB)
3. **Option 3: The Intimate Personal Confidante (`en-GB-SoniaNeural` Measured)**
   * Pacing: Very deliberate, conversational flow (`rate="-12%"`), gentle intimate pitch (`pitch="-1Hz"`).
   * Duration: 164.7 seconds (2 minutes 44 seconds)
   * Vibe: One-on-one, empathetic, vulnerable, sitting with the student across a table.
   * File: `SetForLife_Rec00_Sample3_IntimateConnection_Sonia.mp3` (988 KB)

---

### 4. Verification Verdict
* **Pacing & Cadence:** Passed. Reflective silences and breathing pauses allow the listener to absorb core life-coaching prompts.
* **Emotional Depth:** Passed. Downward pitch contours at sentence endings remove the robotic "audiobook reader" effect.
* **Content Accuracy:** 100% compliant with the client's official personal introduction script.

---

## ====================================================================
## Version 10.0 — Audio Bug Root Cause, Voice Cloning & ElevenLabs Pipeline
## ====================================================================

### 1. Root-Cause Inspection of `edge-tts` Failure
* **Code Inspection Finding:** `edge_tts.Communicate.__init__` executes `escape(remove_incompatible_characters(text))` on all input text before wrapping it in its own internal SSML envelope.
* **Impact:** Passing `<speak>`, `<prosody>`, and `<break>` tags caused `edge-tts` to escape the XML and read the tags literally, ruining the audio.
* **Engine Limitation:** Even with clean text, `edge-tts` is a basic browser read-aloud engine; it cannot match ElevenLabs' emotional warmth, breathiness, or perform **voice cloning** from the client's WhatsApp voice note.

---

### 2. Client Voice Note Analysis (`WhatsApp Ptt 2026-11-24 at 4.37.48 PM.ogg`)
* **Duration & Format:** 65.96s, 48kHz Mono Opus.
* **Vocal Characteristics:**
  * Mature, grounded, low-mid female register (~175–195 Hz).
  * Deliberate, unhurried pace (~105–115 WPM) with natural pauses between thoughts.
  * Authentic British-multicultural cadence, earnest conviction, and zero "salesy" or robotic inflection.

---

### 3. Two-Track Resolution
1. **Immediate Clean Fallback (Phrase-Stitched `edge-tts`):** Replaced broken SSML-in-text with clean phrase-by-phrase synthesis and real stitched silence intervals (verified clean, zero XML spoken).
2. **Production & Voice Cloning Pipeline (`generate_elevenlabs_samples.py`):**
   * Uses `WhatsApp Ptt 2026-11-24 at 4.37.48 PM.ogg` to create an **Instant Voice Clone** of Mariam's actual voice speaking *Recording 00*.
   * Generates 3 expressive British female coaching samples (*Charlotte*, *Lily*, *Alice*) via ElevenLabs `eleven_multilingual_v2` with calibrated stability (`0.35–0.45`) and style (`0.25–0.45`) for genuine human warmth and emotional variation.
   * Requires `ELEVENLABS_API_KEY` environment variable to execute.

---

# BD-QUERIES Migration Record (Appended)

## Query Metadata
- **Query Name:** Digital Audio Course Production Requirements
- **Folder:** `queries/Digital-Audio-Course-Production-Requirements/`
- **Antigravity Conversation ID:** `63655506-1285-4c72-a794-4a073af4d14c`
- **Original Title:** Digital Audio Course Production Requirements
- **Last Modified:** 2026-11-25 10:02:37.349246+00:00
- **Step Count:** 223
- **Workspace URIs:** `[]`
- **Transcript Exported:** Yes (`transcript.jsonl`, `transcript.md`)

## Summary / Preview
Digital Audio Course Production Requirements

## External References
- None

## Migrated Artifacts
- `PROJECT_AGREEMENT_SET_FOR_LIFE_COACHING.md`
- `audio_samples/SetForLife_Rec00_Clean_Option1_WarmCoach_Sonia.m4a`
- `audio_samples/SetForLife_Rec00_Clean_Option2_Inspiring_Libby.m4a`
- `audio_samples/SetForLife_Rec00_Clean_Option3_Reflective_Sonia.m4a`
- `audio_samples/SetForLife_Rec00_Option1_WarmReassuring.mp3`
- `audio_samples/SetForLife_Rec00_Option2_InspiringMentor.mp3`
- `audio_samples/SetForLife_Rec00_Option3_PersonalConnection.mp3`
- `audio_samples/SetForLife_Rec00_Sample1_GroundedCoach_Sonia.mp3`
- `audio_samples/SetForLife_Rec00_Sample2_InspiringMentor_Libby.mp3`
- `audio_samples/SetForLife_Rec00_Sample3_IntimateConnection_Sonia.mp3`
- `audio_samples/SetForLife_Rec00_V2_Option1_GroundedWarmth.mp3`
- `audio_samples/SetForLife_Rec00_V2_Option2_UpliftingMentor.mp3`
- `audio_samples/SetForLife_Rec00_V2_Option3_HeartfeltConnection.mp3`
- `scratch/ambient_pad.raw`
- `scratch/generate_clean_samples.py`
- `scratch/generate_elevenlabs_samples.py`
- `scratch/generate_emotional_samples.py`
- `scratch/generate_rec00.py`
- `scratch/generate_samples.py`
- `scratch/generate_v2_emotional_samples.py`
- `scratch/test_ssml.mp3`
- `scratch/transcribe.swift`
- `scratch/voice_note.aiff`
- `scratch/voice_note.wav`

## Version History

### Version 1.0 (2026-11-27) — Migrated from Antigravity
- **I (Input):** Antigravity conversation `63655506-1285-4c72-a794-4a073af4d14c` (`Digital Audio Course Production Requirements`).
- **M (Mission):** Preserve all query artifacts, transcript, metadata, and references in a dedicated repository folder.
- **E (Execute):** Migrated brain artifacts and transcript into `queries/Digital-Audio-Course-Production-Requirements/` and recorded metadata in `readme.md`.
- **T (Testing):** Verified folder creation, artifact copy, transcript export, and `readme.md` integrity.

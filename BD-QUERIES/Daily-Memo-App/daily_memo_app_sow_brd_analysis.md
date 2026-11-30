# Daily Memo App — SOW, BRD & Technical Implementation Blueprint (v1.0)

## Executive Summary
This document provides an exhaustive Business Requirements Document (BRD), Scope of Work (SOW), User Flows, Tech Stack Analysis, and Execution Plan for the **Daily Memo App**, requested by **André Carretoni** via email to **Mobrilz**. 

---

## 1. What Does the Client Want?
The client wants a minimalist, voice-enabled daily reminder mobile application specifically tailored for **elderly users (seniors)**. 
Key attributes:
* **Target Audience:** Older adults who experience mild forgetfulness (medications, doctor appointments, daily chores) and may suffer from impaired vision, reduced hand dexterity/tremors, or minimal technology experience.
* **Core Value Proposition:** Single-screen experience ("Today" view), ultra-simple navigation (Yesterday / Today / Tomorrow), and two-tap or voice-powered reminder creation where an AI assistant parses natural spoken language into structured reminders (Title, Time, Recurrence, Icon, Color).
* **Strategic Intent:** The client is using this straightforward project to evaluate Mobrilz's development capabilities, communication quality, code delivery, and reliability before commissioning larger, more complex applications.

---

## 2. Is It Doable?
**Yes, 100% doable and highly viable.**
The combination of modern cross-platform frameworks (Flutter), reliable on-device/cloud speech recognition, fast LLM structured parsing (OpenAI GPT-4o-mini / Claude 3.5 Haiku), and native mobile background alarm managers allows this app to be built cleanly, reliably, and within a compact budget and timeline.

---

## 3. Recommended Approach & Architecture (The Right Approach)

### Offline-First Architecture with Cloud Backup
Because the primary use case involves critical events like taking heart medication or attending doctor appointments:
1. **Local Native Alarms:** Reminders must be scheduled directly on the device using native system alarm services (`AlarmManager` with `USE_EXACT_ALARM` on Android, `UNNotificationRequest` on iOS). The app must ring alarms even when there is no internet connection or when the phone is in battery-saving "Doze" mode.
2. **AI Voice Parsing Pipeline:**
   * **Step A (Voice Input):** Native on-device speech-to-text captures the senior's voice instantly in real-time, displaying live transcript text on screen with large fonts.
   * **Step B (Slot Filling via LLM):** The transcribed text is sent to a lightweight backend endpoint that invokes an LLM with strict JSON schema outputs.
   * **Step C (Clarification / Slot Completion):** If a vital detail is missing (e.g., "Remind me to see Dr. Miller" without a time or date), the AI returns a friendly, single-sentence prompt: *"What time is your appointment with Dr. Miller?"*
   * **Step D (Summary & Confirmation):** A large, high-contrast confirmation card appears with a prominent "Save" button and simple one-tap adjusters.

---

## 4. User Flows by User Type

### User Type 1: Elderly Primary User (Senior)

#### 1️⃣ First-Person Case Scenarios
* **Scenario A — Waking Up & Checking Today's Schedule:**
  *"I open the app on my phone. It opens directly to today's date. At the top, I see today's date in huge, clear letters. Right below it, I see my morning blood pressure pill scheduled for 8:00 AM with a red pill symbol. Below that is an 'Anytime Today' section showing 'Call Mary' with a blue telephone symbol. I tap the big green checkmark next to my pill to mark it as taken. The pill card turns soft grey with a gentle confirmation sound so I know I already took it."*
* **Scenario B — Adding a Reminder by Voice:**
  *"I need to remember my doctor's appointment next Tuesday at 10 AM. I tap the large round microphone button at the bottom of the screen. A friendly screen opens with a glowing ring that says 'I am listening'. I say: 'Remind me to go to Dr. Smith next Tuesday at 10 in the morning'. The app shows a big card: 'Dr. Smith', 'Tuesday, Dec 1 at 10:00 AM', with a stethoscope symbol and green color. It asks: 'Does this look right?'. I tap the big 'Yes, Save' button. Done in 5 seconds."*
* **Scenario C — Receiving an Alarm:**
  *"At 10:00 AM, my phone makes a pleasant but distinct chime and displays a full-screen alert with huge text: 'Time for Dr. Smith'. It gives me two big buttons: 'I'm Doing It Now' and 'Remind Me in 15 Minutes' (Snooze). I tap 'I'm Doing It Now', and the alarm stops."*

#### 2️⃣ Arrow-Based Flowchart (Text & Arrows)
`Open App` ──> `Today Screen (Auto-Loaded)` ──> `View Timed & Anytime Reminders` ──> `Tap Checkbox` ──> `Reminder Marked Done (Visual/Haptic Feedback)`
`Today Screen` ──> `Tap Large "Add" / Mic Button` ──> `Speak or Type Reminder` ──> `Speech-to-Text Transcription` ──> `AI Slot Filling` ──> [If details missing: `AI Audio/Text Follow-up Question` ──> `User Replies`] ──> `Summary Confirmation Card Displayed` ──> `User Taps "Save"` ──> `Local Native Alarm Scheduled` ──> `Returned to Today Screen`

#### 3️⃣ Assumptions & Success Criteria
* **Assumptions:** The senior may have tremors or poor vision; touch targets must be at least 56x56 pixels. Speech input may have pauses or slight stuttering, requiring flexible STT silence detection (minimum 2.5 seconds pause threshold).
* **Success Criteria:** A senior can view today's schedule within 1 second of opening the app and create a new reminder in under 15 seconds without assistance.

---

### User Type 2: Family Member / Caregiver (Secondary User)

#### 1️⃣ First-Person Case Scenarios
* **Scenario A — Pairing with Senior's App:**
  *"I install the Daily Memo App or open the web link on my laptop. I choose 'I am a Caregiver'. I enter a 6-digit pairing code shown on my father's phone. Instantly, my father's name appears on my dashboard, and I can see his daily reminder list."*
* **Scenario B — Adding a Medication Remotely:**
  *"My father was prescribed a new antibiotic twice a day. From my office, I open my caregiver dashboard, select my father's profile, and click 'Add Reminder'. I input 'Amoxicillin 500mg', 9:00 AM and 9:00 PM, repeat daily for 7 days. I click 'Push to Phone'. The reminder syncs to his phone automatically via background push notification."*
* **Scenario C — Monitoring Adherence:**
  *"At 9:30 AM, I check my dashboard. I see a green checkmark indicating my father marked his 9:00 AM Amoxicillin as taken. If he hasn't taken it by 10:00 AM, the app notifies me with an alert: 'Dad hasn't marked his 9:00 AM medication as done yet'."*

#### 2️⃣ Arrow-Based Flowchart (Text & Arrows)
`Caregiver Login / Web Portal` ──> `Select Senior Profile (or Pair via 6-digit Code)` ──> `View Senior's Today / Week Timeline` ──> `Click "Add Reminder"` ──> `Fill Form (Title, Time, Recurrence, Category)` ──> `Save & Cloud Sync` ──> `FCM Push to Senior's Device` ──> `Senior Device Silently Updates SQLite & Schedules Alarm` ──> `Caregiver Sees Live Adherence Status (Done / Pending / Overdue)`

#### 3️⃣ Assumptions & Success Criteria
* **Assumptions:** Caregivers need visibility but should not override the senior's feeling of autonomy. Senior must explicitly authorize the caregiver via an easy 1-step pairing code.
* **Success Criteria:** Real-time synchronization within <3 seconds over cellular/Wi-Fi; instant notification to caregiver if critical reminders remain unacknowledged after a configurable grace period (e.g., 30 minutes).

---

### User Type 3: Super Admin / Platform Manager

#### 1️⃣ First-Person Case Scenarios
* **Scenario A — Monitoring System Health & AI Costs:**
  *"I log into the web admin console. I see a summary of active app installations, daily voice transcription queries, and OpenAI API token consumption. I can see average API latency and cost per user."*
* **Scenario B — Managing Categories, Icons & Default Prompts:**
  *"We want to add a new category for 'Physiotherapy & Exercises'. In the admin panel, I upload a new high-contrast icon, set a default teal color token, and update the AI system prompt so when a user says 'exercises' or 'stretching', the AI automatically tags it with this new category."*

#### 2️⃣ Arrow-Based Flowchart (Text & Arrows)
`Admin Login (Secure Web Portal)` ──> `Dashboard Overview (Active Users, Sync Events, AI Usage)` ──> `Manage Category Presets (Icons, Colors, Keywords)` ──> `Manage Prompt Engineering / LLM Configurations` ──> `View Error Logs / Failed Notification Reports` ──> `Export Analytics / System Health Metrics`

#### 3️⃣ Assumptions & Success Criteria
* **Assumptions:** Admin access requires standard role-based access control (RBAC) with secure session handling.
* **Success Criteria:** Full visibility into API costs, zero downtime during prompt updates, instant category sync to mobile clients.

---

## 5. Final Dependencies Table

| Dependency | Provided By | Notes / Impact |
| :--- | :--- | :--- |
| **Google Play Developer Account** | Client (André Carretoni) | Client confirmed he already has an active account ready. |
| **Apple Developer Account (Optional for iOS)** | Client | Required if releasing to iOS App Store ($99/year fee). |
| **OpenAI / Claude API Key** | Client or Dev Team (Billed to Client) | For natural language parsing & structured slot filling. |
| **Speech-to-Text Engine** | Native Device API / OpenAI Whisper | Native STT (Free on device); Whisper API for edge cases. |
| **Cloud Hosting Server (VPS / Cloud)** | Client (e.g., DigitalOcean, Hetzner, AWS) | ~$10–$20/month for Laravel API, PostgreSQL/MySQL, and Redis. |
| **Firebase Account (FCM)** | Development Team / Client | Free tier covers push notifications and analytics. |
| **Brand Colors, Logo & App Name Confirmation** | Client | Needed for splash screen, launcher icon, and store listings. |
| **Third-Party Sound Assets (Audible Chimes)** | Development Team | High-frequency / elder-friendly audio tones for alarms. |

---

## 6. Technology Stack Evaluation & Recommendation

| Component | Recommended Technology | Alternative Option | Rationale |
| :--- | :--- | :--- | :--- |
| **Mobile Application** | **Flutter (Dart)** | React Native | Flutter provides superior deterministic rendering, built-in high-contrast accessibility widgets, first-class offline SQLite support, and mature native background alarm plugins. |
| **Backend API & Web Admin** | **Laravel 11 / 13 (PHP) + Livewire** | Node.js (NestJS / Express) + React | Laravel + Livewire allows the backend API and the Caregiver/Admin web portal to be built in one unified codebase with built-in queueing, auth, and ORM in half the time of Node+React. |
| **Database** | **SQLite (On-Device) + PostgreSQL / MySQL (Cloud)** | Firebase Firestore | SQLite guarantees 100% offline functionality. Cloud SQL provides relational integrity for multi-tenant accounts, caregiver pairing, and audit logs. |
| **AI NLP & Voice Parsing** | **OpenAI GPT-4o-mini (JSON Schema)** | Claude 3.5 Haiku / Local NLP | GPT-4o-mini provides sub-400ms latency, 99.8% schema adherence for slot filling, multi-language translation, and costs less than $0.0005 per reminder. |
| **Push & Notifications** | **Native AlarmManager (Android) & UNNotification (iOS)** + FCM | OneSignal | Alarms MUST ring locally without relying on internet or push notification delivery delays. |

---

## 7. Approximate Timeline in Days (Sprint Plan)

**Assumed Team Setup:**
* 1 Mobile App Developer (Flutter)
* 1 Full-Stack / Backend Developer (Laravel + Livewire)
* 1 Part-Time QA Tester (Elderly usability, OEM battery sleep testing)
* 1 Part-Time Project Manager / Business Analyst

| Phase / Sprint | Duration | Tasks & Deliverables |
| :--- | :--- | :--- |
| **Sprint 1: Architecture, Setup & UI Foundation** | **8 Working Days** | • Project repo, CI/CD pipeline, and design tokens.<br>• Flutter app shell with senior design system (large typography, high contrast).<br>• Single-screen "Today" view with date switcher (Yesterday / Today / Tomorrow).<br>• Local SQLite database setup. |
| **Sprint 2: Reminder Core & Native Alarm Engine** | **8 Working Days** | • Manual Add Reminder modal (Title, Time, Recurrence, Icon, Color).<br>• Recurrence engine: Daily, custom weekdays (Mon-Wed-Fri), monthly.<br>• Native Exact Alarm scheduling with sound & full-screen notification.<br>• Reboot receiver (reschedules all alarms after phone restarts).<br>• Mark as done / undo interaction. |
| **Sprint 3: AI Voice Input & Slot-Filling Engine** | **8 Working Days** | • Speech-to-text integration (one-tap voice recording).<br>• Backend API integration with LLM structured parsing.<br>• Follow-up conversational clarification question flow.<br>• Confirmation summary screen with one-tap edits.<br>• Multi-language voice and text testing. |
| **Sprint 4: Cloud Sync, Auth & Caregiver Web Portal** | **8 Working Days** | • Senior authentication (simplified phone OTP or 6-digit PIN).<br>• Bidirectional offline-first sync between phone and cloud.<br>• Caregiver Livewire dashboard: Pair with senior, view status, push reminders.<br>• Super Admin management panel. |
| **Sprint 5: Usability Testing, Hardening & Store Deployment** | **8 Working Days** | • Screen reader (TalkBack & VoiceOver) testing.<br>• Background Doze-mode battery optimization bypass testing (Samsung, Xiaomi, Pixel).<br>• Google Play Store production submission.<br>• Apple App Store TestFlight build and submission.<br>• Final documentation & source code handover. |
| **Total Timeline** | **40 Working Days (~8 Calendar Weeks)** | **Ready for App Store & Play Store Launch.** |

---

## 8. Gaps, Open Questions & Recommended Clarifications

1. **Caregiver / Family Remote Access in V1:**
   * *Question:* Should family members be able to add or check reminders remotely via a web link in Version 1, or should V1 be strictly a standalone app on the senior's phone to keep it as simple and rapid as possible?
   * *Recommendation:* Launch V1 as a standalone on-device app first to reach the Play Store in 4–5 weeks, then roll out Caregiver Cloud Sync in V1.1.
2. **Post-Alarm Persistence & Snoozing:**
   * *Question:* If the senior does not hear or dismiss the alarm at 8:00 AM, should it re-chime every 10 or 15 minutes until acknowledged, or should it simply stay as a persistent banner on the lock screen?
   * *Recommendation:* Implement a 15-minute auto-snooze (up to 3 times) to ensure critical medication isn't missed.
3. **Completed Reminders Visibility:**
   * *Question:* When a reminder is checked off as done, should it disappear from the screen, or stay visible with a strikethrough/dimmed state?
   * *Recommendation:* Keep it visible in a dimmed/greyed-out state at the bottom of the list with a green checkmark so seniors have visual confirmation that they already took their pill today.
4. **Untimed Reminders Notification Time:**
   * *Question:* Untimed tasks currently notify at 08:00 AM. Should users be able to adjust this morning alert time (e.g., 07:00 AM or 09:00 AM) in settings?
   * *Recommendation:* Yes, provide a simple single-setting slider for "Morning Summary Time" defaulting to 08:00 AM.
5. **Target Platforms for Launch:**
   * *Question:* Since the client has an active Google Play Store account, should we launch on Android first, or build simultaneously for both Android and iOS from day one?
   * *Recommendation:* With Flutter, 95% of the codebase is shared, so we can develop for both concurrently, launching Android first on his account, followed immediately by iOS.

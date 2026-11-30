# Daily Memo App — Fixed-Price Milestone Proposal & Client Reply (v2.0)

**Client:** André Carretoni (`carretoni.com`, Switzerland)  
**Agency:** Mobrilz Pvt. Ltd. (BD Contact: Kundan Kumar)  
**Date:** November 30, 2026  

---

## 1. Confirmed V1 Scope & Phased Roadmap

Based on André's confirmation, the project is structured into a fast, lean **V1 Standalone Android Launch** followed by two cleanly decoupled optional phases:

| Phase | Scope | Platform | Status |
| :--- | :--- | :--- | :--- |
| **V1 (Core Launch)** | Standalone Senior Reminder App (offline-first, native exact alarms, 10-min re-chimes up to 3x, `"Missed"` state, `"Remind me later"` snooze, dimmed completed tasks with green checkmark, optional AI voice parsing + 100% offline typing-only mode, multilingual). | **Android** (Google Play Store — Client's existing account) | **Confirmed for V1** |
| **Phase 2 (Optional)** | iOS Port & Apple App Store Launch (reusing ~95% of Flutter codebase + iOS `UNNotificationRequest` / Time-Sensitive notification adapter + VoiceOver QA). | **iOS** (Apple App Store) | **Quoted Separately** |
| **Phase 3 (Optional)** | Caregiver Web Portal & Cloud Sync (6-digit pairing, EU/Swiss-hosted Laravel + Livewire portal, remote reminder push, missed-medication alerts, Super Admin console). | **Web + Cloud Sync** | **Quoted Separately** |

---

## 2. Architecture Updates (Flutter iOS-Readiness, Alarms & Swiss Privacy)

### A. Flutter Codebase Structured for Straightforward iOS Expansion
- **Clean Layer Separation:** UI, state management, and local SQLite repository layers are 100% platform-agnostic Dart.
- **Abstracted Alarm Interface:** Platform-specific scheduling is isolated behind an `AlarmScheduler` interface:
  - **V1 (Android):** `AndroidAlarmScheduler` using `AlarmManager` (`USE_EXACT_ALARM`) + `BOOT_COMPLETED` broadcast receiver + full-screen high-contrast notification intent.
  - **Phase 2 (iOS):** Drop-in `IosAlarmScheduler` using `UNUserNotificationCenter` / Time-Sensitive notifications without touching business logic or UI screens.

### B. Persistent Alarm & Today Screen State Machine
1. **Scheduled Time (`T+0`):** Full-screen high-contrast alarm rings with large buttons: **`I'm Doing It Now`** (Done) and **`Remind Me Later`** (Snooze: 15 min / 30 min / 1 hr).
2. **Unconfirmed Re-Chimes:** If neither button is tapped, the alarm automatically re-chimes every **10 minutes, up to 3 times** (`T+10m`, `T+20m`, `T+30m`).
3. **`"Missed"` State:** If still unconfirmed after the 3rd re-chime, the alarm stops ringing and the item remains clearly visible on the **Today** screen with a high-contrast **`Missed`** badge so the senior sees it immediately upon opening the phone.
4. **Completed State:** Tapping **`I'm Doing It Now`** or the Today screen checkbox marks the item done; it **stays on the Today screen in a dimmed state with a clear green checkmark**.

### C. Swiss FADP (revDSG) & EU GDPR Privacy Architecture
- **100% Local Health Data Storage (V1):** Because V1 is standalone, **all reminders, medication names, schedules, and completion logs stay exclusively on the user's Android device** inside an **AES-256 encrypted SQLite database (SQLCipher)**. Zero personal health data is stored on Mobrilz or third-party servers.
- **Optional AI Mode & What Is Sent to OpenAI:**
  - Speech-to-Text (STT) runs **on-device** first via Android's native speech recognizer—raw audio does not need to be uploaded.
  - Only when the user chooses to use AI parsing is the **ephemeral single-sentence text transcript** (e.g., *"Take blood pressure pill at 8 AM"*) sent over TLS to a **stateless EU/Swiss-hosted proxy** (no database logging, no user ID, no device ID, no IP retention) and forwarded to the **OpenAI API** under **Zero Data Retention / No Training** terms.
  - The AI returns structured JSON (`title`, `time`, `recurrence`, `icon`, `color`) and is immediately discarded.
- **100% No-AI / Offline Typing-Only Mode:**
  - A prominent toggle in Settings (**`AI Voice Assistant: On / Off`**) lets the user disable AI completely. When **Off**, **zero network calls** are made—the app works 100% offline with clean, large-button manual typing and quick-pick time/recurrence chips.
- **Zero Trackers:** No advertising SDKs, no behavioral analytics trackers, and a clear in-app Privacy Notice aligned with the **Swiss Federal Act on Data Protection (FADP / revDSG)** and **GDPR**.
- **Phase 3 (Future Cloud Sync):** When the Caregiver Portal is added later, hosting will be provisioned in **Switzerland (e.g., Exoscale Zurich / Infomaniak) or EU (Frankfurt)** with a formal Data Processing Agreement (DPA) and end-to-end TLS + encrypted storage.

### D. Multilingual Support (V1)
- **Recommended V1 Languages (5 Languages):** **English (Default)** + **German, French, Italian** (covering all three main Swiss national languages) + **Spanish or Portuguese** (or any 4th/5th language of André's choice).
- **How Translations Are Handled:**
  1. **App UI & Labels:** Managed via standard Flutter `.arb` localization files (`flutter_localizations`), making it effortless to add new languages in future updates without code changes.
  2. **Voice Input (STT):** Uses the device's native speech engine in the user's selected language.
  3. **AI Slot-Filling & Follow-Up Questions:** The AI prompt receives the active `locale` code so it parses natural spoken dates/times and asks clarification questions in the exact same language.
  4. **Translation QA:** Native/reviewed `.arb` strings (we can generate initial translations and provide a clean spreadsheet for André's review before release).

### E. Real Senior Usability Testing (Pre-Release)
- **Moderated Senior UAT (5–8 Participants aged 65+):** Testing font legibility, 56×56dp+ touch targets, speech pause tolerance, alarm dismissal, `"Remind me later"` flow, and `"Missed"` state clarity.
- **Accessibility & Device Hardening:** Android **TalkBack** verification, 150%–200% system font scaling checks, and real-device **Doze-mode / battery-optimization** testing across Samsung, Xiaomi, and Google Pixel devices.
- **Client Field Testing:** We will also provide a **Google Play Internal Testing / APK build** so André can test the app directly with older adults in his own network in Switzerland before public launch.

---

## 3. Fixed-Price Milestone Schedule

### V1: Standalone Android Senior App — **$3,600 USD Fixed Price** (6 Calendar Weeks)

| Milestone | Key Deliverables | Timeline | % | Fixed Price |
| :--- | :--- | :--- | :---: | :---: |
| **M1: Architecture, Senior UI/UX & Local Core** | • Clickable Figma designs & senior accessibility design tokens (56×56dp+ targets, high contrast)<br>• iOS-ready Flutter project architecture (`AlarmScheduler` abstraction)<br>• Single-screen **Today / Yesterday / Tomorrow** view<br>• Encrypted local SQLite (SQLCipher) database | **Weeks 1–2** | 25% | **$900 USD** |
| **M2: Offline Native Alarm & Persistence Engine** | • Manual reminder creation/editing & recurrence engine (daily, weekdays, monthly)<br>• Native Android `AlarmManager` (`USE_EXACT_ALARM`) + `BOOT_COMPLETED` broadcast receiver<br>• 10-min re-chime (up to 3x) → **`Missed`** state + **`Remind me later`** snooze<br>• Dimmed completed items with green checkmark | **Weeks 2–4** | 25% | **$900 USD** |
| **M3: Optional AI Voice, Privacy & Multilingual** | • On-device STT + stateless EU/Swiss proxy + OpenAI Zero-Retention JSON slot-filling & follow-up prompt<br>• **`AI Voice Assistant: On / Off`** toggle (100% offline typing-only mode)<br>• 5 languages in V1 (English default + German, French, Italian + 1 additional) via `.arb` files | **Weeks 4–5** | 25% | **$900 USD** |
| **M4: Senior Usability Testing, Launch & Handover** | • Usability testing with real older users + TalkBack & OEM battery/Doze testing (Samsung, Xiaomi, Pixel)<br>• Internal Test build for André's Swiss field testing<br>• Google Play Store production release on André's account<br>• Full Git source code, Figma files & documentation handover + 30-day post-launch bug-fix warranty | **Week 6** | 25% | **$900 USD** |
| **Total V1 (Android Standalone)** | **Production-ready Android app live on Google Play + Full IP Handover** | **6 Weeks** | **100%** | **$3,600 USD** |

---

### Optional Phase 2: iOS Version & App Store Launch — **$1,200 USD Fixed Price** (3 Calendar Weeks)
*(Can be triggered immediately after V1 Android launch or anytime later)*

| Milestone | Key Deliverables | Timeline | % | Fixed Price |
| :--- | :--- | :--- | :---: | :---: |
| **P2-M1: iOS Adapter & Store Launch** | • `IosAlarmScheduler` (`UNUserNotificationCenter` + Time-Sensitive notifications)<br>• iOS UI/Human Interface polish, VoiceOver & iOS battery/background testing<br>• TestFlight beta + Apple App Store submission on André's Apple Developer account<br>• Updated Git source code handover | **3 Weeks** | 100% | **$1,200 USD** |

---

### Optional Phase 3: Caregiver Web Portal & Cloud Sync — **$2,800 USD Fixed Price** (4–5 Calendar Weeks)
*(Quoted separately for future expansion; hosted in Switzerland/EU for FADP/GDPR compliance)*

| Milestone | Key Deliverables | Timeline | % | Fixed Price |
| :--- | :--- | :--- | :---: | :---: |
| **P3-M1: Cloud Backend & Sync** | • Swiss/EU-hosted Laravel + PostgreSQL API<br>• Simplified senior auth + 6-digit Caregiver pairing code<br>• Encrypted bidirectional offline-first sync & FCM background push | **Weeks 1–2** | 50% | **$1,400 USD** |
| **P3-M2: Caregiver & Admin Portals** | • Caregiver web dashboard (view adherence, add/edit reminders remotely, missed-medication alerts)<br>• Super Admin console (system health, AI cost monitoring, category presets)<br>• End-to-end testing & full source code handover | **Weeks 3–5** | 50% | **$1,400 USD** |

---

## 4. Sent Client Email Reply (Nov 30, 2026)

---

**Subject:** Re: Daily Memo App — Fixed-Price Proposal, Swiss Privacy & Phased Roadmap

Hi André,

Thank you for the clear and decisive feedback. Aligning on an **offline-first, Android-first standalone senior app** for V1 is the smartest way to get a rock-solid product into users' hands quickly while keeping your initial investment lean.

Below are the answers to each of your points, along with our fixed-price milestone proposal.

---

### 1. Confirmed V1 Behavior & Architecture
- **Caregiver Portal & iOS:** Excluded from V1 so we can launch Android rapidly. Both are quoted below as separate optional phases, and we will structure the Flutter codebase with clean platform abstraction layers (`AlarmScheduler` interface) so adding iOS in Phase 2 is straightforward.
- **Persistent Alarms:** Unconfirmed alarms will **re-chime every 10 minutes, up to 3 times**. If still unconfirmed, the alarm stops and the reminder remains clearly visible on the Today screen marked as **`Missed`**. A simple **`Remind me later`** snooze option will also be included on the alarm screen.
- **Completed Tasks:** Checked-off items stay on the Today screen in a **dimmed state with a clear green checkmark** for visual reassurance.

---

### 2. Privacy & Swiss Data Protection (FADP / GDPR)
Because reminders can contain sensitive health and medication details, we have designed V1 around strict **data minimization**:
- **Local-Only Storage in V1:** All reminders, schedules, and completion history are stored **exclusively on the senior's phone** inside an **AES-256 encrypted SQLite database (SQLCipher)**. No personal health data is stored on our servers.
- **What Is Sent to OpenAI (When AI Is Enabled):**
  - Speech-to-Text runs **on-device** first, so raw audio does not need to leave the phone.
  - Only the **single-sentence text snippet** for that reminder is sent over TLS through a **stateless EU/Swiss proxy** (no logging, no user/device IDs) to OpenAI's API under **Zero Data Retention / No-Training** terms, returning only structured reminder fields.
- **100% Offline / No-AI Mode (Typing Only):** A clear toggle in Settings (**`AI Voice Assistant: On / Off`**) lets the user disable AI completely. When turned off, **zero network calls** are made and the app functions 100% offline via manual typing.
- **No Trackers:** Zero advertising or third-party behavioral tracking SDKs, with an in-app privacy notice aligned with **Swiss FADP (revDSG)** and **EU GDPR**. (For the optional Phase 3 Caregiver Portal, hosting will be provisioned in Switzerland or the EU.)

---

### 3. Languages & Translation Handling
- **V1 Languages:** **English (default)** plus **4 additional languages**—we recommend **German, French, Italian** (covering Switzerland's main languages) and **Portuguese or Spanish** (or any combination you prefer).
- **How Translations Work:**
  - **UI Strings:** Managed via standard Flutter `.arb` localization files so additional languages can be added easily later.
  - **Voice & AI Follow-Up:** On-device speech recognition runs in the user's selected language, and the AI prompt receives the active language code so it parses spoken dates/times and asks follow-up questions in that same language. We will also share a translation sheet for your review before release.

---

### 4. Testing With Real Older Users & Full Handover
- **Senior Usability Testing:** Milestone 4 includes moderated testing with real older adults (checking font legibility, 56×56dp+ tap targets, alarm dismissal, and voice pause tolerance), Android **TalkBack** accessibility checks, and battery/Doze testing across Samsung, Xiaomi, and Pixel devices. We will also share an internal Play Store test build so you can test with seniors in your own network in Switzerland before going live.
- **Full Handover:** Upon final milestone completion, 100% of the **Git source code, Figma design files, documentation, and Google Play release assets** are handed over to you on your own Google Play account.

---

### 5. Fixed-Price Milestone Proposal

#### **V1: Standalone Android Senior App — $3,600 USD Fixed Price (6 Weeks)**
1. **Milestone 1 — Senior UI/UX, Architecture & Encrypted Local Core (Weeks 1–2) — $900 USD (25%)**  
   *Deliverables:* Figma design files & senior accessibility tokens; iOS-ready Flutter architecture; Today / Yesterday / Tomorrow single-screen UI; encrypted local SQLite database.
2. **Milestone 2 — Native Offline Alarm & Persistence Engine (Weeks 2–4) — $900 USD (25%)**  
   *Deliverables:* Manual add/edit & recurrence engine; Android `AlarmManager` exact alarms + reboot rescheduler; 10-min re-chimes (up to 3x) → `Missed` state; `Remind me later` snooze; dimmed completed items with green checkmark.
3. **Milestone 3 — Optional AI Voice, Privacy Toggle & Multilingual (Weeks 4–5) — $900 USD (25%)**  
   *Deliverables:* On-device STT + stateless Zero-Retention OpenAI parsing & follow-up prompt; `AI Voice Assistant: On / Off` toggle (100% offline typing-only mode); 5 languages (English + 4 others).
4. **Milestone 4 — Senior Usability Testing, Play Store Launch & Handover (Week 6) — $900 USD (25%)**  
   *Deliverables:* Real senior UAT + TalkBack & OEM Doze testing; internal test build for your review; Google Play production release on your account; full Git source code, Figma files & 30-day bug-fix warranty.

#### **Optional Phase 2: iOS App & Apple App Store Launch — $1,200 USD Fixed Price (3 Weeks)**
- *Deliverables:* iOS `UNUserNotificationCenter` / Time-Sensitive alarm adapter, VoiceOver & iOS polish, TestFlight & Apple App Store submission on your Apple Developer account, updated source code handover.

#### **Optional Phase 3: Caregiver Web Portal & Cloud Sync — $2,800 USD Fixed Price (4–5 Weeks)**
- *Deliverables:* Swiss/EU-hosted backend API, 6-digit senior-caregiver pairing, encrypted bidirectional sync, Caregiver web dashboard (remote reminder push & missed-medication alerts), and Admin console.

---

### 6. Live App Store Examples
Here are three live applications developed by our team:
1. **[mykoreme.com]** — https://play.google.com/store/apps/details?id=com.koreme.app / https://apps.apple.com/us/app/mykoreme/id6784136161 *(KoreMe is a patient healthcare and therapy management platform that helps patients manage their ongoing medical treatments, prescriptions, bloodwork, consent forms, and communication with healthcare providers through one centralized application.)*
2. **[chalo-reisen.de]** — https://play.google.com/store/apps/details?id=com.chalo.reisen/ / https://apps.apple.com/us/app/chalo-reisen/id6800291823 *(Chalo! Reisen is a Germany-based travel and tour operator specialising in experiential, adventure, cultural, and wellness holidays across India.)*
3. **[locafri.ch]** — https://play.google.com/store/apps/details?id=com.locafri.app / https://apps.apple.com/us/app/locafri/id6749140247 *(LocaFri is an online vehicle rental and car booking platform based in Switzerland that allows customers to search, compare, and reserve vehicles for specific dates and durations.)*

Please let me know if this fixed-price structure and V1 scope look good to you, and which 4 additional languages you would like included alongside English. Once confirmed, we can send over the formal Milestone 1 kickoff agreement.

Best regards,  
**Kundan Kumar**  
Senior Business Development Manager, Mobrilz Pvt. Ltd.

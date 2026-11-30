# Strategic Master Plan & Business Analysis: AI-IoT Warehouse Monitoring Platform (PoC to White-Label SaaS)
**Client / Partner:** Power Bank Inc., Japan (President & CEO: Tetsuya Nii)  
**Technology Partner:** Mobrilz India  

---

## Change Log & Revision History

- **Version 1.0 (Nov 21, 2026):** Initial executive analysis, core user roles, high-level architecture options, preliminary timeline, and initial scoping questions.
- **Version 2.0 (Nov 25, 2026):** Comprehensive Business Analysis Document (SOW + BRD + FRD + ERD + ASCII Wireframe Layouts + In-depth First-Person User Journeys + Arrow Flowcharts + Rigorous Final Dependencies Matrix + Technical Stack Analysis comparing Flutter, Laravel 13/Livewire vs. React/Next.js/Node.js + Day-by-Day Sprint Schedule + Client Alignment Strategy).

---

# [VERSION 1.0 ARCHIVE]

### 1. Executive Summary & Client Intent Analysis (v1.0)
*(Refer to git commit/version history for v1.0 baseline)*

---

# [VERSION 2.0: MASTER BUSINESS ANALYSIS & TECHNICAL SPECIFICATION]

## 1. Scope of Work (SOW) & Business Requirements Document (BRD)

### 1.1 Business Objective & Market Context
Power Bank Inc. aims to introduce an advanced, AI-powered industrial IoT warehouse monitoring solution tailored for Japanese third-party logistics (3PL), cold-storage, and automated fulfillment centers. 
Japan's logistics market faces severe labor shortages ("2024 Problem" driver overtime caps), rigorous food/pharma temperature compliance regulations (HACCP / Ministry of Health, Labour and Welfare guidelines), and escalating electricity tariffs.
The system provides:
1. **Real-time environmental tracking** (preventing spoilage and regulatory fines).
2. **Industrial battery and charging station health monitoring** (safeguarding forklift fleets, preventing thermal runaway, and optimizing energy use).
3. **White-label multi-tenancy** (allowing Power Bank Inc. to license the platform to independent warehouse operators across Japan with custom branding).

### 1.2 Core Scope of the Proof-of-Concept (PoC)
- **Module 1: Ingestion & Device Gateway:** High-throughput MQTT broker ingestion with telemetry validation.
- **Module 2: 2D Floor Plan & Digital Twin:** Interactive floor plan viewer showing active sensor locations, operational statuses, and live sensor tooltips.
- **Module 3: Dynamic Threshold & Escalation Engine:** User-configured rules (e.g., Temperature > 4°C for 5 minutes) dispatching push notifications, SMS, and emails.
- **Module 4: Battery & Power Bank Diagnostic AI:** Telemetry analytics flagging abnormal voltage drops, internal temperature spikes, and charging cycle degradation.
- **Module 5: Mobile Floor Inspection App (Flutter):** Barcode/QR sensor commissioning, active alarm acknowledgment, offline caching, and photographic incident logging.
- **Module 6: Japanese Localization & Multi-Tenant White-Labeling:** Multi-tenant database partitioning, custom subdomains, logo/palette configuration, and strict Japanese typography/date formatting.

---

## 2. Comprehensive User Flows & First-Person Case Scenarios

### 2.1 User Type 1: Warehouse Floor Operator / Field Maintenance Technician
- **Primary Interface:** Mobile App (iOS / Android — Flutter)

#### 1. First-Person Case Scenario
> "I am Sato, an equipment technician at a cold-storage facility in Yokohama. I carry a rugged Android terminal. My primary job is physical verification, maintenance, and responding to sudden alerts on the warehouse floor.
>
> When my shift starts, I open the app and log in using my 4-digit PIN. My home screen shows my assigned facility and a summary of active sensors in my zone. If a cooling unit malfunctions, the app emits a high-priority sound and vibration. I tap the banner to see the alert details: 'Cold Storage Room 3, Sensor #12: Temperature at 7.2°C (Threshold: 4.0°C)'. 
>
> I tap 'Acknowledge', which immediately updates the manager's portal so they know I am handling it. I walk to the unit, inspect the cooling compressor, discover an iced valve, fix it, and tap 'Log Maintenance Action'. I snap a photo of the repaired valve, select the root cause from a dropdown ('Defrosting Valve Stuck'), enter a brief note in Japanese, and tap 'Resolve Incident'. 
>
> If I need to install a replacement sensor, I tap 'Pair Sensor', scan the physical QR code on the sensor casing, assign it to 'Rack B-04', and watch the app run a 5-second handshake test confirming live signal reception. The app works even when I step inside shielded refrigeration rooms because all actions cache locally and sync the second I regain connectivity."

#### 2. Arrow-Based Flowchart (Text Only)
```text
Open Mobile App -> Enter 4-Digit PIN / Biometrics -> Dashboard Loaded (Assigned Zone) -> Audio/Vibration Push Alert Received -> Tap Alert Banner -> View Telemetry History (15-min Curve) -> Tap "Acknowledge Incident" -> Inspect Physical Equipment On-Site -> Tap "Log Action" -> Capture Inspection Photo -> Select Root Cause (Dropdown) -> Type Japanese Maintenance Notes -> Tap "Resolve & Close" -> Local Cache Syncs to Cloud -> Dashboard Returns to Normal Monitoring
```

**Sensor Commissioning Flow:**
```text
Tap "Add Sensor" -> Open Camera Scanner -> Scan Hardware QR Code / MAC Address -> Select Facility Zone -> Enter Sensor Label -> Press Physical Sensor Test Button -> Mobile App Receives Test Ping -> Signal Strength & Battery Confirmed -> Tap "Complete Commissioning" -> Sensor Placed on Digital Floor Plan
```

#### 3. Assumptions & Success Criteria
- **Registration & Auth:** Accounts are pre-provisioned by Facility Managers; operators do not self-register. They authenticate via employee ID + PIN or corporate Single Sign-On (SSO).
- **Offline Resilience:** SQLite local database caches up to 500 actions and telemetry pings during network dropouts.
- **Success Criteria:** Zero data loss during offline usage; alert delivery to device in under 3 seconds; camera QR scanning reads industrial barcodes within 500ms.

---

### 2.2 User Type 2: Warehouse Facility Manager / Operations Lead
- **Primary Interface:** Web Operations Portal (Desktop & Tablet)

#### 1. First-Person Case Scenario
> "I am Tanaka, the Operations Manager overseeing daily fulfillment at our distribution center. I sit in the central control room and keep the Web Operations Portal open on my dual-monitor workstation.
>
> When I log in, I see our 2D floor plan layout. Every sensor is plotted as a colored marker (Green = Stable, Yellow = Warning, Red = Breach). I can hover over any freezer rack, forklift battery bay, or packing station to see live telemetry graphs.
>
> I configure operational rules through a visual rule builder. For example: 'If Battery Bay Charger #2 exceeds 48°C or draws over 60A for more than 3 consecutive minutes, trigger Critical Alert, dispatch SMS to On-Duty Electrician, and notify Slack channel #warehouse-alerts'. 
>
> When Sato acknowledges and resolves the incident on his mobile app, my screen updates dynamically without needing a page refresh. Every Monday morning, I open the 'Reporting & Compliance' tab, select 'Weekly Japanese Cold-Chain HACCP Log', and export a formal PDF showing 100% temperature compliance with official Japanese date formatting and digital audit signatures."

#### 2. Arrow-Based Flowchart (Text Only)
```text
Access Web Portal via Browser -> Enterprise Login & MFA -> Facility Selection -> 2D Interactive Floor Plan Displays -> Live Sensor Data Streams via WebSockets -> Hover on Marker -> View Instant Mini-Chart -> Click "Rule Builder" -> Select Metric (Temperature / Amperage / Vibration) -> Define Condition and Duration -> Select Escalation Contact Group (SMS/Email/Push) -> Save Rule -> Live Alert Triggers on Screen -> Watch Operator Sato "Acknowledge" Status -> Sato Submits Photo & Fix -> Incident Closes -> Open Compliance Module -> Export Japanese Audit Report (PDF/Excel)
```

#### 3. Assumptions & Success Criteria
- **Browser Compatibility:** Chrome, Edge, and Safari on modern desktop/tablet screens (minimum 1280px resolution).
- **Floor Plan Upload:** Supports standard SVG or PNG architectural drawings; managers can drag and drop sensor pins to calibrate physical (X, Y) coordinates.
- **Success Criteria:** Sub-second visual update on alert trigger; zero full-page reloads for telemetry; PDF generation executes in under 2 seconds.

---

### 2.3 User Type 3: Enterprise Tenant Admin (Logistics Client Executive)
- **Primary Interface:** Web Executive Portal (Desktop)

#### 1. First-Person Case Scenario
> "I am Yamamoto, Director of Logistics for a national 3PL enterprise operating 8 regional distribution centers across Japan. I do not look at individual sensor pings. I look at macro performance, risk exposure, and operating costs.
>
> When I log in, I see a nationwide map of Japan with our 8 facilities. Each facility displays an aggregated health score, current electrical load, and open compliance exceptions. I notice our Osaka facility's energy consumption spiked by 14% this month. I drill down and see the AI Anomaly Detection widget highlighting that our battery charging stations are running during peak grid tariff hours rather than off-peak night cycles.
>
> I also manage company-wide access. I can invite new facility managers, assign them to specific warehouses, revoke departed staff access, and monitor our overall device quota."

#### 2. Arrow-Based Flowchart (Text Only)
```text
Access Executive Portal -> Login -> Nationwide Logistics Map View -> Review Regional KPIs (Uptime, Electrical Cost, Open Incidents) -> Click Facility "Osaka DC" -> Drill Down into Energy Consumption -> Review AI Anomaly Insight (Peak Tariff Charging Inefficiency) -> Export Executive Financial & ESG Summary -> Navigate to User Management -> Click "Add Facility Manager" -> Input Name, Corporate Email, Assign Facility Permission -> Send Japanese Invitation Email
```

#### 3. Assumptions & Success Criteria
- **Data Rollup:** Pre-aggregated hourly and daily metric tables allow fast rendering across millions of historical data points.
- **Success Criteria:** Multi-site executive dashboard loads in under 2.0 seconds; aggregate reports reflect real-time facility statuses accurately.

---

### 2.4 User Type 4: Super Admin (Power Bank Inc. Master Operator)
- **Primary Interface:** Super Admin Web Panel (Desktop)

#### 1. First-Person Case Scenario
> "I am Nii-san, CEO of Power Bank Inc. My role is managing the commercial expansion of this platform across Japan. When our sales team closes a deal with a new logistics customer (e.g., 'Marubeni Logistics Partner'), I open the Super Admin Console.
>
> I click 'Provision New Tenant'. I enter their company name, Japanese corporate number, and assign their dedicated subdomain (`marubeni.powerbank-iot.jp`). I upload their corporate logo, set their primary brand color, and select their subscription quota: 5 facilities, 50 gateways, and 1,000 sensors.
>
> The system automatically sets up their tenant database isolation and generates their API ingestion keys. I can also view our global system operations: total incoming telemetry packets per second, active cloud server loads in AWS Tokyo, and global AI inference quotas."

#### 2. Arrow-Based Flowchart (Text Only)
```text
Super Admin Portal Login -> Global Master Dashboard -> View Global Tenants, Gateways, and Ingestion Rate -> Click "Create Tenant" -> Enter Company Name, Tax ID, and Contact Details -> Configure Custom CNAME Subdomain -> Upload Brand Logo & Theme Hex Code -> Set Device and User Quotas -> Click "Provision Tenant" -> Database Schema and Gateway Keys Auto-Generated -> System Dispatches Japanese Onboarding Email to Client Admin -> Monitor Live Ingestion Status
```

#### 3. Assumptions & Success Criteria
- **White-Label Theming:** Fully dynamic CSS variable injection and multi-tenant domain routing.
- **Success Criteria:** Complete tenant provisioning takes less than 3 minutes without server downtime or code deployment.

---

## 3. ASCII Wireframe Layouts

### 3.1 Mobile Floor Inspection App (Flutter)
```text
+---------------------------------------+
|  [=] Yokohama DC - Zone B     [User] |
+---------------------------------------+
|  (!) ACTIVE ALERTS (1 CRITICAL)       |
|  +---------------------------------+  |
|  | [CRITICAL] 11:24 AM             |  |
|  | Cold Room 3 - Sensor #12        |  |
|  | Current: 7.2°C  (Limit: 4.0°C)  |  |
|  | [ ACKNOWLEDGE ]  [ VIEW DETAILS]|  |
|  +---------------------------------+  |
|                                       |
|  MONITORED EQUIPMENT IN YOUR ZONE     |
|  +---------------------------------+  |
|  | Forklift Battery Bank A   [OK]  |  |
|  | 24.8°C | 98% SoC | 52.4V        |  |
|  +---------------------------------+  |
|  | Cold Storage Unit 1       [OK]  |  |
|  | 2.1°C  | 65% Humidity           |  |
|  +---------------------------------+  |
|  | Cold Storage Unit 2       [OK]  |  |
|  | 1.8°C  | 62% Humidity           |  |
|  +---------------------------------+  |
|                                       |
|  [ + PAIR NEW SENSOR ]                |
|  [ QUICK OFFLINE SYNC: CONNECTED ]    |
+---------------------------------------+
|  [Home]      [Alerts]      [Settings] |
+---------------------------------------+
```

### 3.2 Web Operations Portal: 2D Digital Twin Floor Plan (Desktop)
```text
+----------------------------------------------------------------------------------------------------+
| POWER BANK IoT | Tokyo Bay Distribution Center    | Filter: [All Zones v] | Search: [ Q ] | [Tanaka v] |
+----------------------------------------------------------------------------------------------------+
| [Overview] [2D Floor Plan] [Rule Builder] [AI Anomaly] [Reports] [Settings]                         |
+----------------------------------------------------------------------------------------------------+
| 2D Interactive Facility Map                                          | Real-time Telemetry Feed    |
| +------------------------------------------------------------------+ | Selected: Cold Room 2 (S-04)|
| |                                                                  | | Status: NORMAL              |
| |   [Zone A: Dry Storage]            [Zone B: Cold Chain]          | | Current Temp: 2.4°C         |
| |   (o) S-01 (OK)                    (o) S-03 (OK)                 | | Humidity: 58%               |
| |   (o) S-02 (OK)                    (!) S-04 [7.2°C ALERT]        | | Power Draw: 3.2 kW          |
| |                                                                  | | --------------------------- |
| |                                                                  | | 1-Hour Temperature Trend    |
| |   [Zone C: Battery Charging]       [Zone D: Loading Docks]       | | 8°C |         /\            |
| |   (o) B-01 (OK)                    (o) D-01 (Gate Open)          | | 4°C |--------/--\---------  |
| |   (o) B-02 (Charging - 42°C)       (o) D-02 (Gate Closed)        | | 0°C +---------------------  |
| |                                                                  | | 10:00 10:30 11:00 11:30     |
| +------------------------------------------------------------------+ | --------------------------- |
| Quick Actions: [+ Add Sensor Pin]  [Edit Floor Bounds]  [Export View]| Open Incident: Assigned Sato|
+----------------------------------------------------------------------------------------------------+
```

---

## 4. Final Dependencies Matrix

| Dependency | Category | Provided By | Responsibility & Deliverable Detail |
| :--- | :--- | :--- | :--- |
| **Physical IoT Hardware Test Kits** | Hardware | **Client (Power Bank Inc.)** | Sample temperature/humidity sensors, CT power clamp sensors, and industrial edge gateway hardware sent to Mobrilz lab. |
| **Hardware Payload & Protocol Specs** | Engineering Data | **Client / Hardware OEM** | Hex/JSON packet structure, Modbus register maps, MQTT topic hierarchies, and encryption key exchange specs. |
| **AWS Cloud Japan Account** | Cloud Infrastructure| **Client (Power Bank Inc.)** | Dedicated AWS account configured in Tokyo region (`ap-northeast-1`) with billing setup for EC2/ECS, RDS, and S3. |
| **Warehouse Architectural CAD / SVG Plans** | Digital Asset | **Client (Power Bank Inc.)** | Scaled 2D architectural vector floor plans of the pilot warehouse for digital twin coordinate mapping. |
| **Japanese Technical Localization Review** | Domain QA | **Client (Power Bank Inc.)** | Native review and approval of logistics industry terminology, Keigo formality, and reporting text. |
| **Apple & Google Developer Organization Accounts** | App Store Publishing | **Client (Power Bank Inc.)** | Registered enterprise developer accounts in Japan for publishing the white-label Flutter mobile app. |
| **Third-Party SMS Gateway (Twilio Japan or AWS SNS)** | Communication API | **Development Team (Configured using Client Account)** | Setup of transactional SMS and voice call dispatch for critical temperature/fire alerts. |
| **Full Platform Codebase & Architecture** | Core Engineering | **Development Team (Mobrilz)** | Complete software delivery including backend API, MQTT broker ingestion, frontend portal, mobile app, and AI models. |

---

## 5. Technology Stack Evaluation & Architectural Justification

### 5.1 Deep Evaluation: Mobile
- **Recommendation:** **Flutter (Dart)**
- **Justification:** Flutter is superior for this use case because it produces high-performance native compiled binaries for both iOS and Android from a single codebase. More importantly, industrial warehouses frequently use specialized rugged Android handheld scanners (such as Zebra TC-series or Honeywell ScanPal). Flutter has native hardware plugin support for integrated 1D/2D laser scanners, camera QR scanning, background Bluetooth Low Energy (BLE) beacon discovery, and resilient local SQLite offline caching.

### 5.2 Deep Evaluation: Web Frontend & Backend

#### Option 1: Laravel 13 + Livewire
- **Pros:** Fast development speed for traditional relational data models; excellent built-in authentication, queue management, and admin panels.
- **Cons:** Livewire relies on server-side DOM diffing communicated over AJAX/WebSockets. For high-frequency industrial telemetry (hundreds of sensor readings arriving every second), Livewire creates unnecessary server-side memory overhead and network chattiness. Furthermore, rendering dynamic 2D canvas floor plans with interactive drag-and-drop sensor pins is clunky inside Livewire and requires heavy custom Alpine.js / JavaScript canvas work anyway.

#### Option 2 (Recommended): Next.js / React (Frontend) + Node.js / NestJS (Backend) + TimescaleDB
- **Pros:**
  - **Frontend:** React with TypeScript gives full access to industrial-grade HTML5 Canvas / WebGL libraries (such as Konva.js, Pixi.js, or Fabric.js) specifically designed for rendering interactive 2D digital twin warehouse maps with smooth pan, zoom, and live status pulses.
  - **Backend Ingestion:** Node.js (via Fastify or NestJS) runs an asynchronous non-blocking event loop ideally suited for processing thousands of incoming MQTT sensor packets per second without thread exhaustion.
  - **Database:** PostgreSQL combined with the **TimescaleDB extension** transforms standard PostgreSQL into a high-performance time-series database. It supports automatic data chunking, 90%+ telemetry compression, and hyper-functions for calculating time-weighted temperature averages and rollups.

#### Alternative Pragmatic Hybrid Option:
If Mobrilz's backend engineering team has deep mastery in Laravel:
- Use **Laravel 13 for the Core Business API** (Tenancy, Authentication, Roles, Billing, and Report Generation).
- Use a lightweight **Node.js microservice solely for the high-speed MQTT telemetry ingestion pipeline**.
- Use **Next.js / React for the Frontend Portal**.
- Use **Flutter for the Mobile App**.

---

## 6. Implementation Timeline & Day-by-Day Sprint Plan

**Team Allocation:**
- 1 Backend Developer (Full-time)
- 1 Frontend Developer (Full-time)
- 1 Flutter Mobile Developer (Full-time)
- 1 QA Engineer (Part-time, 50%)
- 1 Project Manager / Solution Architect (Part-time, 50%)

**Total Duration:** 45 Working Days (~9 Weeks)

| Sprint / Phase | Duration | Core Deliverables & Milestones |
| :--- | :--- | :--- |
| **Sprint 1: Core Architecture & Data Ingestion** | Days 1 – 10 (2 Weeks) | - Multi-tenant database schema setup (PostgreSQL + TimescaleDB).<br>- EMQX / AWS IoT Core MQTT broker configuration.<br>- Telemetry ingestion microservice with simulated sensor packet generator.<br>- Authentication and role-based access control (RBAC). |
| **Sprint 2: Rule Engine & Mobile Core** | Days 11 – 20 (2 Weeks) | - Dynamic rule builder engine (threshold and duration evaluator).<br>- Alert notification dispatcher (FCM push, SMS, email).<br>- Flutter mobile app shell: authentication, offline SQLite cache, and QR code sensor scanner. |
| **Sprint 3: 2D Digital Twin & Operations Portal** | Days 21 – 30 (2 Weeks) | - Interactive 2D floor plan canvas viewer with sensor pin plotting.<br>- Real-time WebSocket streaming of sensor telemetry to web dashboard.<br>- Mobile field incident acknowledgment, photo capture, and action logging. |
| **Sprint 4: AI Anomaly Detection & Reporting** | Days 31 – 38 (1.5 Weeks) | - Isolation Forest / statistical ML model for detecting battery degradation and temperature spikes.<br>- Automated Japanese PDF/Excel compliance reporting engine (HACCP format).<br>- Tenant executive multi-facility overview dashboard. |
| **Sprint 5: White-Label Theming, E2E Testing & Hardening**| Days 39 – 45 (1.5 Weeks) | - Dynamic white-label branding engine (subdomains, logos, palettes).<br>- Stress testing with 500+ simulated sensors.<br>- Security vulnerability audit, localization verification, and deployment documentation. |

---

## 7. Strategic Client Communication & Gaps Identified

### 7.1 Key Questions & Information Gaps for Power Bank Inc.
1. **IoT Sensor & Gateway Specs:** What are the exact communication protocols of the sensors intended for the pilot (e.g., Modbus RTU over RS-485, LoRaWAN, BLE, or 4G LTE-M)?
2. **Edge Hardware Ownership:** Does Power Bank Inc. manufacture their own edge gateway, or will an off-the-shelf industrial gateway (e.g., Advantech, Raspberry Pi CM4 Industrial) be selected?
3. **Battery Monitoring Metrics:** For equipment monitoring, what telemetry is accessible from the forklift/power bank chargers (e.g., voltage, amperage, State of Charge, cell temperature)?
4. **Cloud Region Requirements:** Is AWS Tokyo (`ap-northeast-1`) required for compliance, or does the client have existing accounts with NTT or Sakura Cloud?
5. **Physical Hardware vs. Simulator:** Can physical hardware test kits be dispatched to Mobrilz, or will the initial demonstration and PoC phase be validated via software-based digital twin simulators?

---

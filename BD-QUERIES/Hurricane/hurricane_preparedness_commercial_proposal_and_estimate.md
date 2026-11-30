# Commercial Proposal & Project Estimate (v1.3)
## Hurricane Preparedness Application: South Shore, Suffolk County, NY

---

### Project Overview & Commercial Terms
- **Project Name:** Suffolk County South Shore Hurricane Preparedness & Emergency Response Platform
- **Platforms Covered:** iOS (Native via Flutter), Android (Native via Flutter), and Responsive Web Administrative Portal (Laravel / Livewire / Filament)
- **Target Geography:** South Shore of Suffolk County, Long Island, NY (Babylon, Islip, Brookhaven, Southampton, East Hampton, Fire Island)
- **Contract Type:** Fixed-Price Turnkey Milestone SOW
- **Total Development Investment:** **$7,920 USD**
- **Delivery Timeline:** **50–55 Working Days (~10.5 to 11 Calendar Weeks)**
- **Intellectual Property (IP):** 100% full client ownership of all custom source code, assets, and database schemas upon final milestone completion
- **Post-Launch Warranty:** 30 calendar days of comprehensive bug-fixing, patch management, and store submission monitoring included at zero additional cost

---

### Dedicated Development Team Composition
To execute this platform within the 50–55 working-day window, a dedicated multi-disciplinary team is allocated:
1. **Fullstack Backend & Web Engineer (1.0 FTE):** Specialist in Laravel 11/12, Livewire 3, FilamentPHP 3, PostgreSQL with PostGIS extension, and external emergency API pipelines (NOAA NWS, 511NY, USGS, MTA).
2. **Cross-Platform Mobile Application Engineer (1.0 FTE):** Specialist in Flutter (iOS & Android), local SQLite database caching, offline vector mapping, background geolocation, Apple Critical Alerts, and native SMS distress intents.
3. **Quality Assurance & Systems Tester (0.5 FTE):** Dedicated part-time QA executing cross-device compatibility, edge-case network disconnect simulations (simulating coastal cellular collapse), and store guideline verification.
4. **Solutions Architect & Project Manager (0.5 FTE):** Dedicated part-time sprint coordinator managing milestone reviews, technical documentation, and weekly progress reporting.

---

### Milestone Breakdown, Deliverables & Payment Schedule

```
+---------------------------------------------------------------------------------------------------------+
| Milestone 1 (Days 1–11): Architecture, PostGIS Spatial Engine & Multi-API Ingestion        [20% - $1,584] |
+---------------------------------------------------------------------------------------------------------+
| Milestone 2 (Days 12–22): Livewire/Filament Admin Command Center & Shelter Management      [20% - $1,584] |
+---------------------------------------------------------------------------------------------------------+
| Milestone 3 (Days 23–36): Flutter Mobile App Core (Offline GIS & Evacuation Navigation)    [25% - $1,980] |
+---------------------------------------------------------------------------------------------------------+
| Milestone 4 (Days 37–47): Inability-to-Evacuate Engine, Transit Clocks & SOS Beacon        [20% - $1,584] |
+---------------------------------------------------------------------------------------------------------+
| Milestone 5 (Days 48–54): Stress Testing, Store Deployment, IP Handover & Warranty         [15% - $1,188] |
+---------------------------------------------------------------------------------------------------------+
| TOTAL TURNKEY INVESTMENT: $7,920 USD                                                                   |
+---------------------------------------------------------------------------------------------------------+
```

#### Detailed Milestone Deliverables:

#### Milestone 1: Architecture, Spatial DB & Multi-API Ingestion Engine
- **Duration:** Days 1–11 (Weeks 1–2)
- **Payment:** 20% ($1,584 USD)
- **Deliverables:**
  - Complete PostgreSQL 16+ database setup with PostGIS 3.4+ spatial extension configured for Long Island coordinates.
  - Ingestion and polygon indexing of official Suffolk County Storm Surge Zones (Zones 1–4).
  - Automated background queue worker polling **511NY API** for active road closures, flooded thoroughfares, and bridge wind restrictions.
  - Automated background worker ingesting **NOAA / NWS alerts** (`FIPS 036103`) every 5 minutes.
  - API connectors for **MTA GTFS-RT** (LIRR Babylon & Montauk branch suspensions) and **USGS Great South Bay coastal tide gauges**.
  - Secure REST API skeleton with JWT / API key authentication for mobile client handshakes.

#### Milestone 2: Livewire / Filament Admin Command Center
- **Duration:** Days 12–22 (Weeks 3–4)
- **Payment:** 20% ($1,584 USD)
- **Deliverables:**
  - Production-ready Administrative Web Portal built with Laravel 11/12, Livewire 3, and FilamentPHP 3.
  - Role-Based Access Control (Super Admin vs. Field Coordinator vs. Shelter Intake Staff) with Two-Factor Authentication (2FA).
  - Emergency Shelter Management module: Real-time capacity trackers, status toggles (`Open`, `Filling`, `Full`, `Closed`), pet accommodation tags, and medical generator flags.
  - Road Hazard Dispatch module: Field queue to inspect, verify, and broadcast crowdsourced and responder-submitted road blockage pins.
  - Emergency Broadcast Authoring module with double-confirmation safeguards preventing accidental dispatches.

#### Milestone 3: Flutter Mobile App Core (Offline GIS & Dynamic Navigation)
- **Duration:** Days 23–36 (Weeks 5–7)
- **Payment:** 25% ($1,980 USD)
- **Deliverables:**
  - Complete Flutter application running on iOS and Android devices.
  - Offline-first SQLite local database: Pre-bundles initial shelter catalog, emergency hotlines, and flood safety guides directly inside the app installation.
  - Instant Storm Surge Zone Checker: Matches user GPS location or typed street address against PostGIS/local polygons to indicate Zone 1–4 risk status.
  - Interactive Vector Map engine (Mapbox GL / MapLibre) with custom layer toggles (Shelters, Flood Zones, Supply Depots).
  - Turn-by-turn evacuation routing directing users toward high-ground inland corridors (NY-27, I-495) while actively detouring around 511NY-reported flooded roads.

#### Milestone 4: Inability-to-Evacuate Engine & Emergency Life-Safety Systems
- **Duration:** Days 37–47 (Weeks 8–9)
- **Payment:** 20% ($1,584 USD)
- **Deliverables:**
  - Public Transit Status Board & Shutdown Countdown Clock (LIRR Babylon/Montauk branches, Suffolk County Transit buses, Fire Island ferries).
  - "Evacuation Window Closing" calculation alerting residents when approaching high-tide surge will submerge local escape routes.
  - **Shelter-in-Place / Vertical Evacuation Mode:** Guided offline life-safety directives (main breaker electrical shutoff, attic escape rules).
  - **Low-Bandwidth Emergency SOS Beacon:** Native offline SMS encoding that transmits exact GPS coordinates and household size to emergency contacts or 911 text dispatch when 4G/5G data is down.
  - Ultra-low battery conservation dark mode for critical power emergencies.
  - Post-storm generator carbon monoxide safety and municipal power restoration guidance.

#### Milestone 5: Stress Testing, Store Deployment, IP Handover & Warranty
- **Duration:** Days 48–54 (Weeks 10–11)
- **Payment:** 15% ($1,188 USD)
- **Deliverables:**
  - Network-kill stress testing: Simulating zero-connectivity conditions on Fire Island and coastal Babylon to verify 100% offline access.
  - Apple App Store submission, metadata optimization, and Apple Review guideline approval (including Critical Alerts entitlement application).
  - Google Play Console submission and production release.
  - Complete 100% source code repository handover (GitHub/GitLab) and administrative credentials.
  - 30-Day post-launch warranty covering any defects, bugs, or OS-level compatibility updates.

---

### Ongoing Operational Costs (OPEX) Estimation

Because the platform leverages free public-sector emergency feeds, monthly maintenance costs are extraordinarily low:

| Service / Infrastructure | Purpose | Monthly Cost (Est.) |
| :--- | :--- | :--- |
| **Cloud Hosting (VPS + Managed DB)** | Production Ubuntu 24.04 server + Managed PostgreSQL/PostGIS (DigitalOcean / Hetzner / AWS) | $25.00 – $40.00 / mo |
| **Push Notification Service** | Google Firebase Cloud Messaging (FCM) + Apple APNs | **$0.00** (Free tier covers millions of pushes) |
| **Emergency Data APIs** | NOAA NWS, NYS 511, USGS Tide Gauges, MTA GTFS-RT, OpenFEMA | **$0.00** (100% Free Public APIs) |
| **Apple Developer Account** | Required for iOS App Store listing | $99.00 / year (~$8.25 / mo) |
| **Google Play Developer Account** | Required for Android Play Store listing | $25.00 one-time fee |
| **TOTAL ESTIMATED MONTHLY RUNNING COST** | | **~$35.00 – $48.00 / month** |

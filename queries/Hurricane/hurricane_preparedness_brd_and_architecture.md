# Hurricane Preparedness Application: South Shore, Suffolk County, NY
## Master Business Requirements Document (BRD v1.1), User Journeys & Architectural Blueprint

---

## 1. Executive Feasibility & Strategic Scope Analysis (v1.1)

### What Does the Client Want?
The client is developing a mobile-first emergency response and hurricane preparedness platform specifically tailored to the **South Coast / South Shore of Suffolk County, Long Island, New York** (spanning high-vulnerability barrier islands and coastal townships including Babylon, Islip, Brookhaven, Southampton, East Hampton, and Fire Island).

In their latest feedback, the client underscored a critical reality:
> *"The ability and more importantly the inability to use any evacuation routes by car or public transportation should be considered. Road closures, flooding are critical information. Can you suggest any other features that would be helpful to those that are experiencing an extreme weather event?"*

During severe hurricanes on Long Island's South Shore (such as Superstorm Sandy, Hurricane Gloria, and recent tropical storm surges):
1. **Evacuation Corridors Fail Early:** Key arteries such as Montauk Highway (NY-27A), Ocean Parkway, Dune Road, and low-lying approaches to the Robert Moses Causeway and Smith Point Bridge submerge hours before the storm makes landfall.
2. **Vehicular Entrapment:** Driving in saltwater surges destroys vehicle electronics within seconds, causing cars to stall and completely block narrow evacuation routes.
3. **Public Transit Suspensions:** The Long Island Rail Road (LIRR Babylon & Montauk branches), Suffolk County Transit buses, and Fire Island Ferries suspend operations 12–36 hours prior to landfall due to high wind thresholds (39–50 mph) and submerged tracks.
4. **The "Point of No Return":** Residents who delay evacuation find themselves trapped with water entering the ground floor, power lines arcing, and 911 dispatchers unable to deploy high-water rescue vehicles until peak winds subside.

Therefore, the app must not only plan successful evacuations, but also actively manage the **inability to evacuate** through dynamic route closure tracking, transit cutoff alerts, and an offline **Shelter-in-Place / Emergency Beacon mode**.

---

### Is This Doable?
**Yes, 100% doable and technically sound.**
Official United States federal, state, and county meteorological and transportation feeds are publicly accessible at zero cost:
- **511NY Developer API (NYS Department of Transportation):** Real-time road closures, flooded thoroughfares, lane blockages, and bridge wind restrictions.
- **MTA GTFS-RT / Transit Alert Feeds:** Real-time Long Island Rail Road (LIRR) branch suspensions, track flooding, and service halts.
- **USGS Coastal WaterWatch Tide Gauges:** Real-time coastal water height sensors positioned along Great South Bay (e.g., Lindenhurst, Bay Shore, Patchogue, Shinnecock) tracking live surge vs. flood stages.
- **NOAA / National Weather Service (NWS) API (`api.weather.gov`):** Real-time hurricane watches, coastal surge advisories, and flash flood warnings filterable by Suffolk County FIPS (`036103`).
- **OpenFEMA API:** Real-time federal disaster declarations, individual assistance centers, and emergency lodging info.
- **Suffolk County GIS Public Data:** Official storm surge zone shapefiles (Zones 1–4) and municipal emergency shelters.

---

## 2. Additional Critical Features for Extreme Weather Events

Based on emergency management best practices on Long Island, we propose the following high-impact features:

1. **Dynamic Road Closures & Impassable Route Navigation:**  
   Directly flags roads submerged by storm surge or blocked by downed wires (via 511NY and verified first-responder reports). Routing algorithms dynamically avoid low-lying coastal flood zones.
2. **Public Transit & Ferry Cutoff Countdown:**  
   Live status board for LIRR (Babylon & Montauk branches), Suffolk County Transit buses, and Fire Island ferries. Displays a clear countdown clock: *"Last train departs Babylon at 14:15. All rail service suspended thereafter."*
3. **"Evacuation Window Closing" Alert (Point of No Return):**  
   Calculates high-tide peak surge times against local road elevations. Alerts residents: *"Surge inundation on Montauk Hwy expected by 16:00. Safe vehicular evacuation ends in 2 hours."*
4. **Shelter-in-Place & Vertical Evacuation Mode:**  
   Activates automatically if a resident is cut off and cannot leave. Provides survival guidance: move to highest interior floor, turn off main electrical breaker (preventing saltwater fires), and critical safety rules (e.g., *never enter a sealed attic without an emergency axe or roof hatch*).
5. **Offline Emergency SOS Beacon & Low-Bandwidth Check-in:**  
   When cellular voice/data fails, allows a user to generate a compressed GPS distress beacon sent via queued SMS to local emergency contacts and 911 text-to-dispatch: *"STRANDED: 2 Adults, 1 Child. Water at porch level. Battery 8%."*
6. **PSEG Long Island Outage & Live Wire Warnings:**  
   Visual overlay of neighborhood power outages, estimated restoration timelines, and hazard pins for arcing/downed live utility lines.
7. **Post-Storm Generator & Carbon Monoxide Safety Guide:**  
   In past disasters, more fatalities occurred from portable generator carbon monoxide poisoning than from wind. Includes mandatory safety alerts: keep generators 20+ feet from windows, do not backfeed grid lines.
8. **Emergency Resource & Fuel Tracker:**  
   Tracks gas stations operating on backup generators (critical when power is down and fuel is scarce), clean water refill stations, and charging hubs.

---

## 3. Detailed User Breakdown & First-Person User Journeys

---

### User Type 1: General Resident / Evacuee (Car or Public Transit Evacuation)
*Context: A homeowner in Mastic Beach or Babylon attempting to evacuate north before storm surge cuts off access.*

#### 1️⃣ First-Person User Flow & Step-by-Step Scenario
> **Scenario: 36 Hours to 12 Hours Before Landfall — Navigating Around Closures**
>
> *"I live in Mastic Beach, right on the bay in Surge Zone 1. A major hurricane is 24 hours away.
> 
> * **Step 1 (Status & Transit Check):** I open the app. The home screen displays a severe alert: **'Zone 1 Mandatory Evacuation in Effect.'** Underneath, an urgent transport banner shows: **'LIRR Montauk Branch: Service Suspends at 18:00 today. Suffolk Transit Buses: Suspended at 16:00.'**
> * **Step 2 (Checking Vehicular Route Feasibility):** I plan to drive my family to my sister's house in Central Suffolk. I tap 'Evacuation Route'. The app warns: **'Neighborhood Road Closures Active: Neighborhood Rd & Commack Rd flooded (14 inches water reported via 511NY). Do not drive through standing water.'**
> * **Step 3 (Dynamic High-Ground Routing):** The app plots a route that directs me immediately away from low-lying coastal parkways, steering me directly toward William Floyd Parkway North up to Sunrise Highway (NY-27) and the Long Island Expressway (I-495).
> * **Step 4 (Evacuation Window Countdown):** A prominent timer at the top of my screen warns: **'High Tide Surge Expected: 17:30. Safe vehicular exit from Mastic Beach peninsula closes in 3 hours 15 mins.'**
> * **Step 5 (Safe Arrival & Family Ping):** Once I reach safety above the surge line, I tap the one-touch **'I Am Safe'** button, which sends a pre-formatted SMS with my location to my family group, saving my remaining battery."*

#### 2️⃣ Arrow-Based User Journey Flowchart
```
[Launch App]
  ──> [View Mandatory Evacuation Zone Alert & Transit Shutdown Clock]
  ──> [Select 'Evacuate by Car' or 'Public Transit']
  ──> [System Evaluates 511NY Live Closures & Submerged Coastal Corridors]
  ──> [Dynamic Rerouting via High-Ground Roads (William Floyd Pkwy / NY-27)]
  ──> [Monitor Live Evacuation Cutoff Timer (High Tide vs Route Clearance)]
  ──> [Cross Inland to Safe Zone]
  ──> [One-Tap 'I Am Safe' SMS Broadcast to Pre-Set Emergency Contacts]
```

#### 3️⃣ Assumptions & Success Criteria
- **Assumptions:** 
  - Drivers often misjudge water depth on flooded roads (6 inches of water stalls cars; 12 inches floats them).
- **Success Criteria:** 
  - Road closure data ingested from 511NY reflects on the mobile map within 60 seconds of state publication.
  - Route planning explicitly excludes any road segment flagged with active water hazards.

---

### User Type 2: Stranded / Cut-Off Resident (Unable to Evacuate / Shelter-in-Place)
*Context: A resident on Fire Island or a low-lying South Shore pocket who missed the evacuation window, lost power, and is trapped by rising floodwaters.*

#### 1️⃣ First-Person User Flow & Step-by-Step Scenario
> **Scenario: 6 Hours Before Landfall — Trapped by Surge, Zero Transit Available**
>
> *"I am in Lindenhurst. I waited too long to leave, and now the water has breached Montauk Highway. My car is submerged in the driveway, all ferries and buses are shut down, and cell signal has dropped to 1 bar.
> 
> * **Step 1 (Activating Shelter-in-Place Mode):** I open the app. Because it detects I am in Zone 1 and all surrounding roads are marked closed, the app surfaces a prominent prompt: **'Cannot Evacuate? Tap for Immediate Shelter-in-Place Protocol.'**
> * **Step 2 (Utility Cutoff & Life-Safety Directives):** The app gives me immediate, high-priority instructions:
>   - *'Switch off main electrical breaker immediately before water contacts baseboard outlets (salt water causes fires).'*
>   - *'Move to the highest interior floor or second story.'*
>   - *'WARNING: DO NOT climb into a closed attic unless you have an axe or roof escape hatch.'*
> * **Step 3 (Emergency SOS Beacon Generation):** Water is rising up the stairs. I tap the red **'Emergency SOS Beacon'** button. I select: *'Water Entering Living Space - 2 Adults, 1 Senior, 1 Dog'*.
> * **Step 4 (Low-Bandwidth Transmission):** Because 5G is dead, the app automatically converts the distress beacon into a compact, pre-formatted SMS message with my exact GPS coordinates, sending it directly to the Suffolk County 911 Text-to-Dispatch portal and my emergency contacts.
> * **Step 5 (Battery Conservation Protocol):** The app automatically switches into ultra-low battery mode (black background, minimum brightness, background radios throttled) while displaying vital offline first-aid and flood survival manuals."*

#### 2️⃣ Arrow-Based User Journey Flowchart
```
[User Trapped / All Roads Closed / Transit Suspended]
  ──> [Tap 'Cannot Evacuate / Shelter-in-Place Mode']
  ──> [Follow Critical Survival Protocol: Breaker Shut-Off & Vertical Move]
  ──> [Generate Emergency SOS Beacon (Select Household Count & Threat Level)]
  ──> [App Encodes GPS Coordinates & Transmits via Low-Bandwidth SMS / Text-to-911]
  ──> [App Enters Ultra-Low Power Dark Mode with Offline Survival Guide]
```

#### 3️⃣ Assumptions & Success Criteria
- **Assumptions:** 
  - Voice calls to 911 often fail due to network congestion during peak hurricanes; SMS text packets often succeed when voice calls drop.
- **Success Criteria:** 
  - SOS beacon generation operates 100% offline using native device SMS capabilities.
  - Critical safety guidance (breaker shutoff, attic escape rules) accessible without any internet connection.

---

### User Type 3: Municipal Coordinator / Field First Responder (Road Hazard & Shelter Admin)
*Context: A volunteer firefighter or town public works supervisor patrolling South Shore streets in a high-axle vehicle.*

#### 1️⃣ First-Person User Flow & Step-by-Step Scenario
> **Scenario: Active Storm Patrol — Marking Impassable Roads & Hazard Reporting**
>
> *"I am a volunteer firefighter patrolling the Babylon South Shore district.
> 
> * **Step 1 (Mobile Coordinator Login):** I open the Mobile Admin portal on my field tablet.
> * **Step 2 (Reporting a Blocked / Flooded Road):** At the intersection of Montauk Highway and Little East Neck Road, a 50-foot tree has collapsed across all lanes with live wires sparking.
> * **Step 3 (Pin Drop & Verification):** I tap **'Report Road Hazard'**, drop an exact GPS pin, select **'Downed Live Wires / Road Completely Blocked'**, snap a photo, and set estimated clearance to 'Unknown'.
> * **Step 4 (Instant Public Broadcast):** Within 3 seconds of tapping 'Submit', the central API updates. Any resident attempting to route through that intersection is immediately diverted around the hazard."*

#### 2️⃣ Arrow-Based User Journey Flowchart
```
[Field Coordinator Authenticates via Tablet/Mobile Web]
  ──> [Select 'Report Critical Hazard / Road Blockage']
  ──> [Drop GPS Pin on Map & Categorize (Flooded / Tree Down / Arcing Wire)]
  ──> [Set Severity: Caution vs. Road Completely Impassable]
  ──> [Submit -> Live System Syncs to Public Mobile App in <5 Seconds]
```

#### 3️⃣ Assumptions & Success Criteria
- **Assumptions:** 
  - First responders need a 2-tap reporting interface that requires minimal typing while wearing safety gear.
- **Success Criteria:** 
  - Hazard pins propagate to all active mobile routing caches in under 5 seconds.

---

### User Type 4: Super Administrator (System Owner & Emergency Operations Center)
*Context: The platform administrator coordinating with the Suffolk County Emergency Operations Center (EOC).*

#### 1️⃣ First-Person User Flow & Step-by-Step Scenario
> **Scenario: Ingesting Transit Halts & Authorizing Curfews**
>
> *"I am managing the centralized backend from an EOC workstation.
> 
> * **Step 1 (Multi-Source Ingestion Monitor):** I review the dashboard feeds. The 511NY integration shows 47 active road closures; the MTA feed confirms LIRR Montauk branch suspension.
> * **Step 2 (Broadcasting Transit Cutoff Notification):** I select the 'Public Transit Halts' module and confirm a broadcast push alert to all registered South Shore devices: **'LIRR and Suffolk Transit have suspended all services. Roads are rapidly becoming impassable. If you have not evacuated, initiate Shelter-in-Place immediately.'**
> * **Step 3 (Safety Override Review):** I inspect crowdsourced hazard reports submitted by residents and verify them before promoting them to official status on the map."*

#### 2️⃣ Arrow-Based User Journey Flowchart
```
[Super Admin Login with 2FA]
  ──> [Inspect Automated Feeds: 511NY, MTA GTFS, USGS Coastal Gauges]
  ──> [Triage & Verify Field/Crowdsourced Hazard Reports]
  ──> [Issue Targeted Emergency Push Notification with Transit Cutoff Details]
  ──> [Review System-Wide Evacuation Telemetry & Active Shelter Capacities]
```

---

## 4. Final Dependencies Matrix (v1.1)

| Final Dependencies | Provided By | Notes & Critical Path Impact |
| :--- | :--- | :--- |
| **511NY Developer API (NYS DOT)** | Third-Party Service (NY State DOT / Free) | Real-time road closures, flooding, lane blockages, bridge closures. Free API key registration required. |
| **MTA GTFS-RT & Service Alert Feeds** | Third-Party Service (MTA / Free) | Real-time status for Long Island Rail Road (Babylon & Montauk branches). |
| **USGS WaterWatch Coastal Tide Gauges** | Third-Party Service (US Geological Survey / Free) | Real-time water level data along Great South Bay & Shinnecock Bay to measure live storm surge vs flood thresholds. |
| **NOAA / NWS Public API (`api.weather.gov`)** | Third-Party Service (US Gov / Free) | Live hurricane warnings, surge advisories, wind speed. |
| **Suffolk County Storm Surge Inundation GeoJSON Shapefiles** | Public Open Data / Client | Vector polygons for Storm Surge Zones 1–4. |
| **Official Shelter Directory Baseline Data** | Client / Suffolk County OEM Public Records | Initial spreadsheet or database of designated emergency shelters, school gyms, pet accommodations, and generator capacities. |
| **Mapping & Routing SDK (Mapbox GL or MapLibre / OpenStreetMap)** | Third-Party Service (Mapbox or Open-Source) | Map rendering and vector tile display. MapLibre + OpenStreetMap provides a 100% free open-source solution; Mapbox offers turn-by-turn routing SDKs. |
| **Push Notification Infrastructure (FCM + APNs)** | Development Team + Client Developer Accounts | Firebase Cloud Messaging project setup (Google) + Apple Developer Program APNs Auth Key (.p8) for iOS high-priority notifications. |
| **Apple Developer Account & Google Play Console** | Client | Necessary to publish the iOS app on the App Store ($99/year) and Android app on Google Play ($25 one-time). |
| **Production Cloud Hosting Infrastructure (AWS / DigitalOcean / Hetzner)** | Client or Dev Team on Client's Behalf | Production VPS (Ubuntu 24.04), Managed PostgreSQL + PostGIS, Redis caching server, SSL certificates, and backup storage. |

---

## 5. Platform Recommendations by User Type

| User Type | Recommended Platform | Primary Justification |
| :--- | :--- | :--- |
| **General Residents & Stranded Evacuees** | **Mobile App (iOS & Android)** | **Mandatory.** Native mobile apps provide push notifications, background geofencing, native SMS distress generation, and local SQLite caching of road closures and shelters when cell service fails. |
| **Family Members / Secondary Public Access** | **Responsive Web App (PWA)** | Accessible for desktop/laptop users outside the hurricane zone checking on loved ones or reviewing county shelter status. |
| **Shelter Staff & Field Coordinators** | **Responsive Web Admin Panel** | Fast, lightweight web portal optimized for iPads/tablets to adjust shelter capacity, log evacuees, and report road hazards. |
| **Super Administrators & Dispatchers** | **Desktop Web Admin Panel** | Full command center with 2FA, data feeds monitoring (511NY, MTA, NOAA), broadcast authoring, and audit logging. |

---

## 6. Technology Stack Evaluation & Definite Recommendation

### Mobile Application: **Flutter (Dart) — Definite Choice**
*Why Flutter over React Native or Native Swift/Kotlin:*
1. **Single Codebase for iOS & Android:** Saves ~40% development time while ensuring identical offline logic across both platforms.
2. **Robust Offline SQLite & Vector Caching:** Flutter handles pre-bundled SQLite databases and local vector tile caches (`sqflite` + `maplibre_gl`) effortlessly, ensuring the app remains fully functional without an internet connection.
3. **Hardware-Level SMS & Power Management:** Direct integration with native SMS intents to fire emergency SOS beacons even when 4G/5G data is down.

---

### Backend & Admin Portal: **Laravel 11/12 (Livewire 3 + FilamentPHP 3) vs. Node.js (NestJS) + Next.js (React)**

| Feature / Dimension | Option A: Laravel (Livewire 3 + FilamentPHP 3) | Option B: Node.js (NestJS) + Next.js (React) |
| :--- | :--- | :--- |
| **Admin Panel Build Velocity** | **Exceptional (1–2 weeks).** FilamentPHP provides enterprise-grade CRUD, role permissions, 2FA, search, and charts out of the box with zero boilerplate. | Moderate (3–4 weeks). Requires building custom React tables, form validators, state managers, and auth flows. |
| **Geospatial (GIS) & Polygon Matching** | Excellent. Native Laravel Eloquent integration with PostgreSQL + PostGIS (`ST_Contains`, `ST_DWithin` to check if a user coordinate falls inside Surge Zone 1). | Excellent. Uses Prisma / TypeORM / Knex with PostGIS. |
| **Background Cron & Multi-API Polling (511NY, NOAA, MTA)** | Built-in Queue & Scheduler (`php artisan schedule:run`) with retry backoff, worker throttling, and failure logging. | Requires external queue manager (BullMQ + Redis) with custom workers. |
| **Real-Time WebSockets** | Laravel Reverb / Soketi provides native WebSocket broadcasting for shelter updates. | Socket.io or native WebSockets are natural to Node.js. |
| **Developer Maintenance Overhead** | Very low. Clean MVC structure, built-in migration system, standardized security, and highly readable. | Moderate. Requires coordinating two distinct frameworks (NestJS backend + Next.js frontend). |

> **Architect's Definite Recommendation:**  
> **Laravel 11/12 (with Livewire 3 & FilamentPHP 3) + PostgreSQL (PostGIS) + Redis + Flutter.**  
> *Reasoning:* FilamentPHP allows us to deliver a complete, polished, multi-tier admin dashboard for shelter staff and super admins in half the time, leaving more development budget for offline mobile stability, route closures, and GIS precision.

---

## 7. Development Timeline & Labor Breakdown (v1.1)

### Team Composition
- **1 Fullstack Backend & Web Developer** (Laravel, Livewire/Filament, PostgreSQL/PostGIS, 511NY & NOAA API Connectors)
- **1 Mobile App Developer** (Flutter iOS & Android, Offline SQLite, Mapbox/GIS, Push & SMS Engines)
- **1 QA Engineer / Tester (Part-Time)** (Functional, Geo-fencing, Offline Network Emulation, UI/UX validation)
- **1 Project Manager / BA (Part-Time)** (Sprint planning, SOW management, client reporting, QA coordination)

---

### Sprint Schedule & Timeline (Total: 48 Working Days / ~9.5 Calendar Weeks)

```
Sprint 1 (Days 1–10)   : Architecture, PostGIS Spatial DB & Multi-API Ingestion (511NY, NOAA, MTA)
Sprint 2 (Days 11–20)  : Livewire/Filament Admin Command Center & Shelter/Road Hazard CMS
Sprint 3 (Days 21–32)  : Flutter Mobile App Core (Offline GIS, Zone Detection & Route Navigation)
Sprint 4 (Days 33–42)  : Inability-to-Evacuate Engine, Transit Shutdown Clocks & Emergency SOS Beacon
Sprint 5 (Days 43–48)  : Offline Simulation Testing, App Store Submission & Launch Readiness
```

#### Detailed Breakdown by Days:
* **Sprint 1: Spatial DB & Multi-API Connectors (Days 1 – 10)**
  - Setup PostgreSQL + PostGIS schema with geospatial indexing for roads, shelters, and surge zones.
  - Build scheduled ingestion workers for:
    - 511NY API (active road closures, flooded thoroughfares).
    - NOAA / NWS API (`FIPS 036103` hurricane warnings).
    - MTA GTFS-RT (LIRR Babylon/Montauk branch service status).
    - USGS Coastal Tide Gauges (water level vs. flood stage).
* **Sprint 2: Livewire / Filament Admin Command Center (Days 11 – 20)**
  - Multi-tier role permissions: Super Admin vs. Field Coordinator vs. Shelter Staff.
  - Shelter management: Real-time capacity counter (`Open`, `Filling`, `Full`), pet admission rules, generator power status.
  - Road Hazard Dispatcher: Review and verify field-reported road closures and flooded streets.
  - Emergency Broadcast authoring module with double-confirmation safeguards.
* **Sprint 3: Flutter Mobile Core & Offline GIS Engine (Days 21 – 32)**
  - Flutter base configuration for iOS and Android.
  - SQLite local database implementation: Pre-bundles entire baseline shelter catalog, emergency contacts, and road networks directly inside the initial app install.
  - GPS & Street Address Surge Zone Checker: Matches user location against PostGIS/local polygons to display instant evacuation zone status.
  - Dynamic route rendering avoiding active 511NY road closures.
* **Sprint 4: Inability-to-Evacuate Engine & Emergency SOS (Days 33 – 42)**
  - Public Transit Status Board & Countdown Timer (LIRR, buses, ferries).
  - Evacuation Cutoff Window calculation (tide peak vs road submergence).
  - Shelter-in-Place / Vertical Evacuation guide (breaker shutoff, flood safety).
  - Low-bandwidth Emergency SOS Beacon (encoded SMS transmission).
  - Battery-conservation ultra-low power dark mode.
* **Sprint 5: Stress Testing, Offline Emulation & App Store Submission (Days 43 – 48)**
  - Rigorous network-kill testing (simulating cell tower collapse on South Shore).
  - UI/UX polish across small and large iPhone/Android screens.
  - Apple App Store & Google Play Console submission and compliance review.

---

## 8. Updated Entity-Relationship Data Model (ERD v1.1)

```
+------------------------+          +--------------------------+
|       users            |          |         shelters         |
+------------------------+          +--------------------------+
| id (PK)                |          | id (PK)                  |
| name                   |          | name                     |
| email                  |          | address                  |
| password               |          | town (e.g., Babylon)     |
| role (admin/coord)     |          | location (PostGIS Point) |
| created_at             |          | capacity_total           |
+-----------+------------+          | capacity_current         |
            |                       | status (open/full/closed)|
            | 1:N                   | is_pet_friendly (bool)   |
            v                       | has_medical_power (bool) |
+------------------------+          | contact_phone            |
|   emergency_broadcasts |          | updated_by (FK -> users) |
+------------------------+          +--------------------------+
| id (PK)                |
| author_id (FK -> users)|          +--------------------------+
| headline               |          |       road_hazards       |
| body                   |          +--------------------------+
| severity (order/warn)  |          | id (PK)                  |
| target_zones (JSON)    |          | source (511NY / Field)   |
| transit_alerts (JSON)  |          | hazard_type (flood/wire) |
| sent_at                |          | location (PostGIS Point) |
| delivery_count         |          | road_name (Montauk Hwy)  |
+------------------------+          | is_impassable (bool)     |
                                    | reported_at              |
+------------------------+          | verified_by (FK -> users)|
|     transit_status     |          +--------------------------+
+------------------------+
| id (PK)                |          +--------------------------+
| agency (LIRR/SCT/Ferry)|          |       tide_gauges        |
| line_name (Montauk Br) |          +--------------------------+
| status (active/halted) |          | id (PK)                  |
| suspension_time        |          | station_name (Lindenhurst|
| notes                  |          | water_height_feet        |
+------------------------+          | flood_stage_status       |
                                    | recorded_at              |
+------------------------+          +--------------------------+
|      supply_depots     |
+------------------------+          +--------------------------+
| id (PK)                |          |      weather_alerts      |
| name                   |          +--------------------------+
| depot_type (sand/water)|          | id (PK)                  |
| location (GIS Point)   |          | noaa_event_id (unique)   |
| operating_hours        |          | event_title              |
| status (active/empty)  |          | severity / urgency       |
| has_generator (bool)   |          | raw_geojson_polygon      |
+------------------------+          | effective_at / expires_at|
                                    +--------------------------+
```

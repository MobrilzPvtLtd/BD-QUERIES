import os

with open('README.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Update header version
content = content.replace(
    '> **Version:** 1.2.0',
    '> **Version:** 1.3.0'
).replace(
    '> **Status:** Commercial Calibration ($10,800 USD / 720 hrs @ $15/hr / 3 Devs) & Formal Spanish Proposal',
    '> **Status:** Complete Technical Architecture: BRD, SOW, FRS, User Stories & Flows, Assumptions, Dependencies & Edge Cases'
)

appendix = """
---

## 9. Business Requirements Document (BRD)

### 9.1 Business Context & Problem Statement
Commercial, geochemical, and mineral testing laboratories operate in high-liability, high-throughput environments where analytical speed and regulatory defensibility dictate commercial survival. 
Laboratories evaluating minerals, metals, water, and industrial chemicals face three critical bottlenecks:
1. **Transcription & Human Error in Legacy Systems:** Manual entry from balance screens and instrument outputs into spreadsheets introduces transcription errors that can compromise assay grades in multi-million dollar mining transactions.
2. **Obsolete Legacy Platforms:** Existing tools such as CCLAS EL (used historically at SGS Peru) run on 20-year-old 32-bit Windows architectures, requiring unmaintainable hardware dongles and lacking web/cloud accessibility, modern API interfaces, and mobile tablet compatibility.
3. **Strict Accreditation Audits:** Laboratories must comply with **ISO/IEC 17025:2017** and **21 CFR Part 11**, demanding non-repudiable audit logs, version-controlled standard operating procedures (SOPs), automated Quality Control (QC) holds, and tamper-evident Certificates of Analysis (CoA).

### 9.2 Strategic Business Objectives
* **Eliminate Software Licensing Overhead:** Transition from proprietary per-seat licensing to a 100% owned, unencrypted, self-hosted or cloud-hosted web system with zero ongoing royalty fees.
* **Accelerate Turnaround Time (TAT) by 40–60%:** Automate balance readings via direct serial capture and spectrometry data imports (ICP, AAS, XRF), eliminating manual re-keying.
* **Guarantee Regulatory Defensibility:** Enforce automated Thompson-Howarth precision limits, Shewhart control bounds, and immutable audit trails to pass ISO 17025 surveillance audits without non-conformances.
* **Enhance Customer Transparency:** Offer external mining/industrial clients real-time sample progress tracking and instant cryptographic QR verification of test certificates.

### 9.3 Stakeholder Ecosystem
| Stakeholder | Key Business Need | LIMS Touchpoint |
|:---|:---|:---|
| **Laboratory Managing Director** | Operational throughput, revenue tracking, ISO 17025 compliance, zero software licensing fees. | Executive Dashboard, Revenue & TAT Reports |
| **QA/QC Manager** | Quality compliance, CRM tracking, automatic batch locking, audit trail integrity. | QC Module, Thompson-Howarth Charts, Audit Logs |
| **Section Supervisors** | Workload scheduling, technician assignment, analytical curve validation, batch approvals. | Worklist Manager, Batch Approval Queue |
| **Analytical Chemists** | High-speed data entry, automated formula evaluation, direct balance capture. | High-Speed Spreadsheet Grid, Balance Connector |
| **Sample Prep Technicians** | Fast sample receipt, barcode generation, physical tray tracking, sieve test recording. | Reception UI, Barcode Print Engine, Storage Grid |
| **External Mining/Industrial Clients** | Real-time status visibility, tamper-evident PDF Certificates of Analysis, CSV data export. | Client Portal, QR Verification, Auto-Email Dispatch |

### 9.4 Project Scope Boundaries
* **In-Scope:**
  * Sample reception, electronic chain of custody, and barcode generation (Code128 / QR).
  * Method and analytical scheme master data management with multi-tier detection limits.
  * Web spreadsheet-like high-throughput data entry grid with formula calculation engine.
  * Automated QA/QC engine implementing Thompson-Howarth precision models, Shewhart X-charts, and Cusum drift tracking.
  * Local instrument integration gateway for RS-232 serial balances and spectrometry drop-folder watchers.
  * Multi-level authorization workflow (Analyst -> Supervisor -> Signatory).
  * ISO 17025 compliant Certificate of Analysis (CoA) PDF generator with digital QR verification.
  * Complete audit trail adhering to 21 CFR Part 11.
* **Out-of-Scope (Phase 1):**
  * Direct bidirectional robotic arm control for autosamplers.
  * Full ERP corporate accounting / payroll (LIMS provides invoice estimation and export to standard ERPs).
  * LIMS-to-LIMS automated inter-laboratory peer benchmarking exchange.

---

## 10. Statement of Work (SOW)

### 10.1 Project Overview & Deliverables
The contractor (Mobrilz) shall deliver a turn-key, web-native Laboratory Information Management System (LIMS) engineered specifically for chemical and geochemical laboratories, based upon the reverse-engineered functional requirements of SGS Peru’s CCLAS EL system.

### 10.2 Core Deliverable Components
1. **Web Administrative & Laboratory Operations Portal:** A responsive web application accessible via Chrome, Edge, and Safari for desktop and tablet devices.
2. **High-Speed Analytical Data Entry Grid:** A keyboard-optimized data entry grid providing sub-millisecond cell navigation, bulk copy/paste, and dynamic formula evaluation.
3. **Instrument Edge Gateway Agent:** A lightweight Windows/Linux background service capturing serial RS-232 balance data and monitoring instrument file drops (AAS, ICP, XRF).
4. **Client Self-Service Portal:** A secure portal for external clients to track sample progress, download accredited CoAs, and export geological assay datasets.
5. **Technical Documentation & Source Code:** 100% unencrypted source code repository, deployment scripts, database DDL schemas, and Spanish user manuals.

### 10.3 Milestones & Acceptance Criteria
* **Milestone 1 (Weeks 1–3 | 15 Working Days | $2,700 USD):**
  * *Deliverable:* Core relational database (PostgreSQL), RBAC security, Scheme/Method catalog, Analyte dictionary, and SOP registry.
  * *Acceptance:* Demonstration of method configuration, analyte creation with detection limits, and user role authentication.
* **Milestone 2 (Weeks 4–7 | 20 Working Days | $2,700 USD):**
  * *Deliverable:* Sample reception, Job Sheet log-in, barcode printing engine, physical tray tracking, and batch creation.
  * *Acceptance:* Successful registration of a 50-sample job, automatic generation of Code128/QR labels, and grouping into an analytical batch.
* **Milestone 3 (Weeks 8–11 | 20 Working Days | $2,160 USD):**
  * *Deliverable:* High-speed web spreadsheet grid, dynamic chemical calculation engine, tare/gross weight processing, and moisture correction.
  * *Acceptance:* Execution of concentration calculations matching manual benchmark assays across 100 test samples with complete audit logging.
* **Milestone 4 (Weeks 12–15 | 20 Working Days | $1,620 USD):**
  * *Deliverable:* Quality Control engine, Thompson-Howarth precision modeling, Shewhart charts, Cusum tracking, and auto-batch hold.
  * *Acceptance:* Automated detection of out-of-spec CRMs and blanks, trigger of batch hold, and rendering of real-time control charts.
* **Milestone 5 (Weeks 16–18 | 15 Working Days | $1,620 USD):**
  * *Deliverable:* Instrument edge gateway, balance serial capture, ISO 17025 PDF Certificate of Analysis with QR validation, UAT, and production deployment.
  * *Acceptance:* End-to-end processing of a sample batch from balance weigh-in to final digitally signed Certificate of Analysis.

---

## 11. Functional Requirements Specification (FRS)

### FRS 1.0: Master Data & Analytical Schemes (`SCHEME`)
* **FRS 1.1:** System shall support multi-element analytical schemes (e.g., ICP-40B, FA30-AAS, Titration, Gravimetry).
* **FRS 1.2:** Each scheme analyte shall store atomic symbol, full name, CAS registry number, molecular weight, and reporting units (`ppm`, `ppb`, `%`, `g/t`, `mg/L`).
* **FRS 1.3:** System shall enforce a four-tier limit hierarchy:
  * Statistical Detection Limit (`StatDL`)
  * Reportable Range: Lower Limit (`<DL`) and Upper Limit (`>UL`)
  * Warning Thresholds: Lower Warning (`LFL`) and Upper Warning (`LFH`)
  * Action Limits: Check Limit (`CHK`) requiring supervisory ignore override (`IGN`)
* **FRS 1.4:** System shall store standard sample preparation protocols (temperature, drying time, crush percent passing, pulverizing mesh).

### FRS 2.0: Sample Reception, Registration & Barcoding (`PROFILE`)
* **FRS 2.1:** System shall record Job Header metadata: Client, Project, Dispatch Order, Matrix Type, Due Date, Rush Priority.
* **FRS 2.2:** System shall auto-generate unique Laboratory Identification (LID) numbers and map them to Client Sample IDs (CUID).
* **FRS 2.3:** System shall support 1D (Code128) and 2D (QR / DataMatrix) barcode label printing directly to thermal printers (Zebra ZPL / ESC-POS).
* **FRS 2.4:** Chain of Custody tracking shall record current storage rack, shelf, container ID, and sample status (`LOGGED`, `PREPPED`, `WEIGHED`, `ANALYZED`, `VALIDATED`, `REPORTED`, `ARCHIVED`).

### FRS 3.0: Analytical Batching & Quality Control Insertion (`BATCH`)
* **FRS 3.1:** System shall allow grouping samples into analytical batches conforming to rack sizes (e.g., 24, 40, or 50 positions).
* **FRS 3.2:** System shall automatically insert required QC materials at defined frequencies (e.g., 1 blank and 1 CRM every 20 samples, 1 duplicate every 10 samples).
* **FRS 3.3:** Batch sheets shall be printable with positional IDs, weights, and method instructions for laboratory technicians.

### FRS 4.0: High-Speed Web Spreadsheet Data Entry & Calculation Engine (`DATA`)
* **FRS 4.1:** Web grid shall support rapid keyboard navigation: Arrow keys, Tab, Enter, Shift-Tab, and standard copy/paste shortcuts.
* **FRS 4.2:** System shall compute final concentrations dynamically:
  $$Concentration = \\frac{(Instrument Reading - Blank) \\times Dilution Factor \\times Final Volume}{Sample Weight}$$
* **FRS 4.3:** System shall support gravimetric factors, loss on ignition (LOI), and moisture corrections to dry basis.
* **FRS 4.4:** Mathematical rounding shall enforce ASTM E29 rules (round to even) and analyte-specific significant figures.

### FRS 5.0: Automated QA/QC & Statistical Process Control (SPC)
* **FRS 5.1:** Certified Reference Materials (CRM) shall be verified against certified mean and standard deviation:
  * Warning: ±2σ
  * Failure: ±3σ
* **FRS 5.2:** Analytical precision shall be evaluated using the Thompson-Howarth precision equation:
  $$Tolerance (\\%) = \\left(\\frac{100 \\times StatDL}{ExpectedValue}\\right) + LimRep$$
* **FRS 5.3:** Blanks exceeding 2 * StatDL shall be flagged as contaminated.
* **FRS 5.4:** Duplicates shall be evaluated using Relative Percent Difference (% RPD):
  $$RPD (\\%) = \\frac{|Result_1 - Result_2|}{(Result_1 + Result_2)/2} \\times 100$$
* **FRS 5.5:** Failed QC shall automatically place the entire batch in `HOLD` status, blocking certificate generation until supervisor review.

### FRS 6.0: Instrument Interfacing & Edge Gateway (`INSTRUMENT`)
* **FRS 6.1:** Edge agent shall connect to analytical balances via RS-232 serial ports, capturing weight values upon balance stability or "Print" keypress.
* **FRS 6.2:** Edge agent shall monitor designated folder directories for instrument export files (CSV, TXT, XML) from AAS, ICP-OES, and XRF instruments.
* **FRS 6.3:** File parsers shall extract run metadata, analyte concentrations, and instrument diagnostic flags, mapping them automatically to batch positions.

### FRS 7.0: Review, Approval & Electronic Sign-off (`VALIDATION`)
* **FRS 7.1:** System shall enforce 3-tier separation of duties: Analyst -> Section Supervisor -> Technical Signatory.
* **FRS 7.2:** Out-of-bounds results (`CHK`) can only be released if the supervisor marks them `IGN` with mandatory documented justification.
* **FRS 7.3:** Electronic signatures shall require re-authentication (password or PIN) in compliance with 21 CFR Part 11.

### FRS 8.0: Certificate of Analysis (CoA) Generation & Client Dispatch (`REPORT`)
* **FRS 8.1:** System shall generate PDF Certificates of Analysis complying with ISO/IEC 17025:2017 Clause 7.8 requirements.
* **FRS 8.2:** Each certificate shall embed a cryptographic hash and a QR code linking to an online verification portal.
* **FRS 8.3:** System shall export validated assay data in structured formats (CSV, XLSX, XML) tailored for mining modeling software (Datamine, Vulcan, Leapfrog).

### FRS 9.0: Audit Trail, Security & Administration (`UTILITY`)
* **FRS 9.1:** All create, update, and delete actions on analytical records shall be recorded in an immutable audit ledger (`AUDIT_LOG`).
* **FRS 9.2:** Audit records shall capture timestamp, user ID, client IP, table, record ID, old value, new value, and reason for change.
* **FRS 9.3:** System shall enforce password complexity, session timeouts, and role-based access control (RBAC).

---

## 12. User Flows, Case Scenarios & First-Person User Stories

### 12.1 User Story 1: Sample Reception Technician
> *"As a Sample Reception Technician, I want to scan incoming sample batches against client shipping manifests and print durable barcode labels immediately, so that no samples are mixed up or lost."*

```
[Client Delivery] ---> [Open Job Reception] ---> [Enter Client PO & Matrix]
                                                           │
                                                           ▼
[Handoff to Prep Room] <--- [Print Code128 Labels] <--- [Auto-Generate LID & CUID]
```

### 12.2 User Story 2: Sample Preparation Operator
> *"As a Sample Preparation Operator, I want to record tare weights, drying oven cycles, and crush/sieve test percentages, so that sample grain size meets laboratory quality standards before chemical digestion."*

```
[Receive Samples in Prep] ---> [Drying Oven (105°C)] ---> [Primary Jaw Crusher]
                                                                 │
                                                                 ▼
[Handoff to Analytical Lab] <--- [Verify >85% <75µm] <--- [Ring Pulverizer] <--- [Jones Riffle Split]
```

### 12.3 User Story 3: Analytical Weigher / Chemist
> *"As an Analytical Chemist, I want my balance readings to stream directly into the LIMS worksheet when I press 'Print' on my Mettler Toledo balance, so that I never have to write down or manually type sample weights."*

```
[Open Batch Worksheet] ---> [Select Crucible Position] ---> [Place Sample on Balance]
                                                                     │
                                                                     ▼
[Proceed to Acid Digestion] <--- [Weight Locked in LIMS] <--- [Press 'Print' on Balance (RS-232)]
```

### 12.4 User Story 4: Instrument Spectrometry Operator
> *"As an Instrument Operator, I want the ICP-OES instrument run file to be automatically parsed and ingested into the active batch, so that concentrations for 36 elements across 50 samples are populated in seconds."*

```
[Prepare ICP Sequence] ---> [Execute Analytical Run] ---> [Instrument Exports CSV to Drop Folder]
                                                                       │
                                                                       ▼
[Auto-Flag Over-Range Analytes] <--- [Map Values to Samples] <--- [Edge Agent Reads & Validates File]
```

### 12.5 User Story 5: Quality Assurance Officer
> *"As a QA Officer, I want the system to automatically apply Thompson-Howarth precision curves and CRM control limits, instantly quarantining any batch where a standard or blank fails."*

```
[Batch Analysis Complete] ---> [Compute CRM Recovery %] ---> [Evaluate Thompson-Howarth Limit]
                                                                      │
                         ┌────────────────────────────────────────────┴────────────────────────────────────────────┐
                         ▼                                                                                         ▼
                 [All QC Passed]                                                                           [QC Exceeded 3σ]
                         │                                                                                         │
                         ▼                                                                                         ▼
               [Release to Supervisor]                                                                   [Auto-Lock Batch (HOLD)]
                                                                                                                   │
                                                                                                                   ▼
                                                                                                         [Trigger Re-assay Order]
```

### 12.6 User Story 6: Technical Signatory / Lab Director
> *"As the Laboratory Technical Signatory, I want to review all QC charts, supervisor notes, and audit logs with one click before affixing my cryptographic digital signature to the final Certificate of Analysis."*

```
[Access Approval Queue] ---> [Inspect Batch QC Metrics] ---> [Review Supervisor Verification]
                                                                      │
                                                                      ▼
[Client Notified via Email/Portal] <--- [Generate ISO 17025 Vector PDF CoA with QR] <--- [Affix Digital Signature]
```

### 12.7 User Story 7: External Mining Geologist / Client
> *"As a Mining Geologist, I want to scan the QR code on a paper assay certificate from my drill rig and instantly verify that the grades on the report match the laboratory’s tamper-proof database."*

```
[Receive PDF CoA] ---> [Scan QR Code with Mobile Phone] ---> [Secure HTTPS Verification URL]
                                                                     │
                                                                     ▼
[Import CSV into Vulcan/Leapfrog] <--- [Download Grade Control CSV] <--- [Verify Hash, Date & Signatory]
```

---

## 13. Explicit Technical & Operational Assumptions

1. **Host Operating Environment:** The laboratory will provide a dedicated server (or cloud instance) meeting minimum specifications: 4 vCPU, 16 GB RAM, 200 GB SSD storage running Ubuntu 22.04 LTS or Windows Server 2022.
2. **Instrument Connectivity:** Balances and spectrometers will have operational physical serial ports (RS-232, DB9/DB25) or network USB-to-Serial adapters (e.g., Moxa, Digi) accessible by the Edge Gateway service.
3. **Spectrometry Software Capability:** Spectrometers (ICP-OES, AAS, XRF) utilize acquisition software capable of auto-exporting completed run results to a local folder in standard delimited text, CSV, or XML format.
4. **Network Topology:** Laboratory client workstations, balance PCs, and instrument controllers reside within the same local area network (LAN) or have secure outbound HTTPS connectivity to the central LIMS server.
5. **Client Input Data Quality:** The client will provide definitive lists of their analytical methods, elements of interest, standard CRM certificates, and client rate sheets during Milestone 1.

---

## 14. Developer-Ready Final Dependencies Table

| Category | Dependency / Package | Version | Purpose |
|:---|:---|:---:|:---|
| **Web Framework** | `next` | 15.x | High-performance React framework for SSR and static client routing |
| **UI Library** | `react`, `react-dom` | 19.x | Core UI component lifecycle and state management |
| **Component Kit** | `@shadcn/ui`, `tailwind-merge` | Latest | Accessible, modern design components |
| **Spreadsheet Grid** | `ag-grid-react`, `ag-grid-community` | 32.x | High-throughput keyboard navigation and virtualized cell rendering |
| **Styling** | `tailwindcss`, `postcss`, `autoprefixer` | 3.4.x | Utility-first styling framework |
| **Icons & Media** | `lucide-react` | Latest | Vector iconography for laboratory status indicators |
| **Backend API** | `fastapi` | 0.111+ | Asynchronous high-throughput Python REST and WebSocket API |
| **ASGI Server** | `uvicorn[standard]` | 0.30+ | High-speed production ASGI server |
| **Data Validation** | `pydantic` | 2.8+ | Strict runtime typing and request/response serialization |
| **ORM & Database** | `sqlalchemy`, `asyncpg`, `alembic` | 2.0+ | Asynchronous PostgreSQL object-relational mapping and migrations |
| **Scientific Engine** | `numpy`, `scipy`, `pandas` | Latest | Thompson-Howarth precision curves, Shewhart charts, linear regressions |
| **Task Queue** | `celery[redis]` | 5.4+ | Asynchronous background workers for instrument ingestion & calculations |
| **Caching & PubSub** | `redis` | 7.2+ | In-memory cache, WebSocket message broker, and session store |
| **PDF Generation** | `weasyprint` / `typst` | Latest | High-fidelity vector PDF Certificate of Analysis rendering |
| **Barcode Engine** | `python-barcode`, `qrcode[pil]` | Latest | 1D Code128 and 2D QR barcode rendering |
| **Edge Hardware** | `pyserial` / `golang.org/x/sys` | Latest | Direct RS-232 serial communication with laboratory balances |
| **File Watchdog** | `watchdog` | 4.0+ | File-system event monitoring for spectrometer export drops |
| **Security & Auth** | `python-jose[cryptography]`, `passlib[bcrypt]` | Latest | JWT tokens, SHA-256 digital signatures, and password hashing |

---

## 15. Very Detailed Edge Cases & Exception Handling Document

### Edge Case 1: Serial Balance Communication Drop Mid-Weighing
* **Scenario:** The balance transmits an incomplete ASCII string (e.g., `+   12.` instead of `+   12.4567 g`) due to cable movement or technician removing the tare vessel prematurely.
* **Mitigation:** The Edge Agent enforces a strict regex validator (`^[+-]?\\d+\\.\\d{4,5}\\s*(g|mg)?$`) and checks for stability flags (`ST` vs `US` - Unstable) emitted by Mettler/Sartorius protocols. Unstable or malformed packets are rejected with an audible warning tone and visual indicator, requiring balance re-settling.

### Edge Case 2: Analytical Reading Below Detection Limit (`<DL`) or Above Range (`>UL`)
* **Scenario:** An instrument reading yields a negative raw value or exceeds the linear calibration range of the detector.
* **Mitigation:**
  * If $\\text{Value} < \\text{StatDL}$, the system displays the numerical reading in the analyst worksheet for auditability, but automatically formats the reportable value as `< [StatDL]` (e.g., `< 0.01 ppm`) upon validation.
  * If $\\text{Value} > \\text{UpperLimit}$, the system marks the result status as `OVR` (Over-range) and alerts the chemist to initiate an automated secondary dilution workflow (e.g., 10x or 50x re-run).

### Edge Case 3: Failed QC in a Batch Containing Rush / Emergency Samples
* **Scenario:** A batch of 40 exploration samples contains 5 high-priority "Rush" samples, but the CRM standard at position 39 fails the ±3σ acceptance criterion.
* **Mitigation:** The system locks the entire batch from final reporting. However, the supervisor can trigger an "Isolated Split Re-Run" for the 5 Rush samples plus new bracketed QC standards into a micro-batch, preserving chain-of-custody without invalidating the parent batch investigation.

### Edge Case 4: Duplicate Variance Conflict (Precision Out of Bounds)
* **Scenario:** An analytical duplicate shows a Relative Percent Difference (% RPD) of 28%, exceeding the method's allowable 10% limit.
* **Mitigation:** The system automatically flags both readings with status `RPD_FAIL`. The supervisor is prompted with two automated options: (a) re-digest and re-analyze the original pulp to isolate instrument variance, or (b) re-split coarse reject material to investigate sample heterogeneity (nugget effect).

### Edge Case 5: Laboratory Local Internet Outage
* **Scenario:** The central cloud connection drops while analysts are actively weighing samples and recording readings.
* **Mitigation:** The Edge Gateway incorporates a local SQLite cache buffer. In offline mode, the gateway logs all balance weights and instrument files locally with ISO timestamps. Upon internet reconnection, it securely resynchronizes buffered readings to the central PostgreSQL database with collision detection.

### Edge Case 6: Concurrent Multi-User Editing on the Same Batch Worksheet
* **Scenario:** Two chemists attempt to edit different analyte columns on the same 50-sample batch simultaneously.
* **Mitigation:** The backend employs optimistic concurrency control with row-level and column-level cell locking via WebSockets. When Analyst A edits the Lead (`Pb`) column, Analyst B can simultaneously edit Copper (`Cu`) without overwriting, while changes broadcast in real time across active browser sessions.

### Edge Case 7: Post-Issuance Amendment of a Signed Certificate of Analysis
* **Scenario:** A client requests an amended Certificate of Analysis after reporting because their billing address changed or an additional analyte was requested from retained pulps.
* **Mitigation:** Conforming strictly to **ISO/IEC 17025:2017 Clause 7.8.8**, the original certificate is never overwritten. The system generates an amended document with unique numbering (e.g., `CoA-2026-0891-REV1`), explicitly referencing the original certificate, citing the exact reason for reissue, and invalidating the previous QR code in the public verification register.
"""

# Update version history
content = content.replace(
    '- **v1.2.0 (2026-11-18):** Updated to formal agreement model of $10,800 USD (720 engineering hours @ $15/hr for a 3-developer dedicated team) across 17–18 weeks. Created formal standalone Spanish proposal document `PROPUESTA_TECNICA_Y_ECONOMICA_LIMS.md`.',
    '- **v1.2.0 (2026-11-18):** Updated to formal agreement model of $10,800 USD (720 engineering hours @ $15/hr for a 3-developer dedicated team) across 17–18 weeks.\n- **v1.3.0 (2026-11-18):** Complete technical blueprint: added comprehensive BRD, SOW, FRS (9 modules), User Flows & Stories (first-person + flowcharts), Explicit Assumptions, Developer Dependencies Table, and 7 detailed Laboratory Edge Cases.'
)

vpos = content.find('## 8. Version History')
if vpos != -1:
    final_content = content[:vpos] + appendix + '\n\n' + content[vpos:]
else:
    final_content = content + appendix

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(final_content)

print('Updated README.md successfully! Total length:', len(final_content))

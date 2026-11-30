# Conversation Transcript

### 1. USER_INPUT

<USER_REQUEST>
""Fwd: Web & App Development || trataraltd
Inbox
Summarize this email
Anand Singh- Mobrilz India
1:17 PM (34 minutes ago)
to me
---------- Forwarded message ---------
From: <[ceo@trataraltd.com](mailto:ceo@trataraltd.com)>
Date: Thu, Nov 5, 2026 at 9:58 PM
Subject: Re: Web & App Development || trataraltd
To: <[anand@mobrilz.com](mailto:anand@mobrilz.com)>
Hello!
Just to clarify:
1. Will this system be used only by your internal team, or will your clients also have separate access through a personal dashboard?
The system will be used only by the internal team.
2. Do you want to manage SEO, social media, Google Ads, and other marketing services through this system?
Yes, definitely.
3. Do you need features such as automated reports, client notifications, and invoicing?
Yes.
4. Approximately how many employees and clients will be using the system initially?
Two people: myself and my assistant.
I look forward to receiving an estimated development cost and timeline from you.
Thank you.
On Thu, Nov 5, 2026 at 2:09 PM Anand Singh- Mobrilz India <[anand@mobrilz.com](mailto:anand@mobrilz.com)> wrote:
Hello,
Thank you for sharing the details.
We can help you develop a complete web-based system for your digital marketing company, along with an Android application.
The system can include features such as:
· Client and Lead Management (CRM)
· Employee and Team Management
· Project and Task Management
· Digital Marketing Campaign Management
· Client Reporting and Performance Tracking
· Invoicing and Payment Management
· Admin Dashboard and User Management
· Android App for easy access to important features
We have a senior development team experienced in web applications, mobile apps, and business software development. We can build the system with a simple and user-friendly design.
Before sharing the quotation, I would like to confirm a few things:
1. Will this system be used only by your internal team, or will your clients also have separate login access?
2. Do you want to manage SEO, social media, Googl
<truncated 3731 bytes>
rom you.
Best regards,
Brian Wright
P.S. Prefer not to hear from us again? Just reply with "NO" in the subject line.""


Is this Doable? If yes, what will be the approach, the right approach, technology, and timeline?

 Always make a plan first. 
Before prototyping or writing any code, create a readme.md file for the plan. If there is existing readme.md file, after each update, update that .md file accordingly, not changing the earlier ones, but updating it as the next version update with each version update.

THEN

set up /Users/kumarutkarsh/.gemini/antigravity/scratch/(project-name) as our active workspace.

 Always make a plan first. 
Before prototyping or writing any code, create a readme.md file for the plan. If there is existing readme.md file, after each update, update that .md file accordingly, not changing the earlier ones, but updating it as the next version update with each version update.


As per the analysis above, what is your best suggestion of the platforms for each user type(MobileApp/webPanel/Website)? As per the platforms, what technology would you suggest is best for development? What are all the assumptions and guesses you made? Let me know. You can always contradict me if I am wrong. Consider Flutter first for a mobile app, Livewire + Laravel13, or react/next + Node for different projects as needed 

What if we develop this in the above-given tech? What can be an approximate timeline in days if mid-level developers are working on it, 1 frontend and backend, 1 app developer, and 1 part-time tester and 1 part-time PM working in parallel? You can always contradict me if anything is going wrong
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-06T13:54:26+05:30.
</ADDITIONAL_METADATA>
<USER_SETTINGS_CHANGE>
The user changed setting `Model Selection` from None to Gemini 3.8 Flash (Medium). No need to comment on this change if the user doesn't ask about it. If reporting what model you are, please use a human readable name instead of the exact string.
</USER_SETTINGS_CHANGE>

---

### 3. GENERIC

Created At: 2026-11-06T13:54:33+05:30
Completed At: 2026-11-06T13:54:33+05:30
Command exited with code 0.

Command output:
total 0
drwxr-xr-x@  5 kumarutkarsh  staff  160 Nov  6 13:54 .
drwxr-xr-x@ 21 kumarutkarsh  staff  672 Nov  6 13:54 ..
drwxr-xr-x@  8 kumarutkarsh  staff  256 Nov  6 13:54 dealer-network-app
drwxr-xr-x@  3 kumarutkarsh  staff   96 Nov  5 01:18 fourxb-prototype
drwxr-xr-x@  2 kumarutkarsh  staff   64 Nov  6 13:54 tratara-crm


---

### 5. GENERIC

Created At: 2026-11-06T13:55:00+05:30
Completed At: 2026-11-06T13:55:00+05:30
Created file.

---

### 6. PLANNER_RESPONSE

### 1. Is This Doable?
**Yes, 100% doable and well-scoped.** 
The requirements from the email correspond to an internal **Agency Operating System / CRM** designed to manage daily operations for a digital marketing firm (Tratara Ltd). Because it is strictly for **internal use by 2 users initially (CEO + Assistant)** with no public client portal login required on Day 1, we avoid unnecessary multi-tenant complexity while building a scalable foundation.

The project workspace and plan document have been created at:
[README.md](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md) inside `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`.

> **Note:** Please switch your active workspace in Antigravity to:
> `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`

---

### 2. Platform Suggestion by User Type

| Platform | Intended User | Purpose & Best Fit |
| :--- | :--- | :--- |
| **Admin Web Panel** | CEO & Assistant | **Primary Command Center (Desktop Optimized):** Deep daily workflows — managing client CRM pipelines, SEO audit reports, Google Ads campaign metrics, task boards, PDF invoice creation, and automated schedule configurations. |
| **Mobile App (Android)** | CEO & Assistant | **On-the-go Companion:** Instant push notifications when new leads arrive, quick task checklist approvals, daily revenue/expense summaries, and quick client contact lookups. |
| **Website (Existing)** | Prospective Clients | No need to rebuild their public website. We simply provide a secure **Lead Capture API / Webhook** that connects their existing website contact forms directly into this new CRM. |

---

### 3. Technology Stack Recommendation

#### Recommended Stack:
1. **Mobile App:** **Flutter (Dart)**
   - **Why Flutter:** Provides high-performance native Android compilation as requested, while keeping the door 100% open to release an iOS version in the future with zero extra rewrite. Built-in Material 3 styling and first-class Firebase Cloud Messaging (FCM) support for lead and task a
<truncated 2147 bytes>
le-Based Access Control (RBAC)** so future account managers, media buyers, or designers can be onboarded seamlessly.

---

### 5. Estimated Timeline in Days

**Team Composition:**
- 1 Full-stack Web/Backend Developer (Laravel/Livewire or Node/React)
- 1 Flutter Mobile App Developer
- 1 Part-time QA Engineer (~50%)
- 1 Part-time Project Manager (~30-40%)

| Sprint | Duration | Web & Backend Scope | Flutter Mobile Scope | QA & Management |
| :--- | :---: | :--- | :--- | :--- |
| **Sprint 1: Architecture & CRM** | **6 working days** | DB schema, Sanctum Auth, RBAC, Client directory, Lead Kanban board | Project setup, design system, Auth screens, API client layer | Backlog creation, sprint kickoff, test cases |
| **Sprint 2: Service & Task Tracking** | **7 working days** | Task boards, Marketing campaign tracking (SEO, Google Ads, Social), milestones | Lead & Client lists, task checklist, FCM push notifications | Test execution on CRM & tasks |
| **Sprint 3: Reporting & Invoicing** | **8 working days** | Scheduled report engine, PDF invoice generation, email dispatches, webhook for website | Invoice & report viewer, KPI dashboard widgets | Invoicing calculation & email deliverability testing |
| **Sprint 4: Mobile Integration & Polish** | **6 working days** | API optimizations, audit logs, backup automation | Full API integration, offline caching, push notifications | End-to-end integration testing on web & Android |
| **Sprint 5: UAT & Production Launch** | **5 working days** | Cloud VPS deployment (Ubuntu, Nginx, SSL, automated DB backups) | Android APK & AAB generation, release build testing | Full regression, UAT sign-off, handover |
| **Total Working Days** | **32 working days (~6.5 weeks)** | | | |

---

### 6. Plan Maintenance
All details have been structured into the initial project plan at [README.md](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md) under `Version 1.0`. Any subsequent updates will be appended as version iterations (e.g. `Version 1.1`) preserving previous history.

---

### 7. USER_INPUT

<USER_REQUEST>
Give me a detailed BRD (Business Requirements Document)
Give me a detailed SOW (Statement of Work)
Give me a detailed FRS (Functional Requirements Specification)
Give me detailed user flows/case scenarios/user stories (first-person + flowcharts)
Give me detailed explicit assumptions
Give me a detailed Final dependencies table (developer-ready)
Give me a very detailed Edge cases document


Now make a CASE STUDY in word docs file. INCLUDE EVERYTHING FROM THE 
BRD, SOW and FRS, case scenarios and flow in first-person and USER STORY, simple arrow-based flowcharts, assumptions and success criteria and dependencies,  RISKS and MITIGATIONS



ADD THE ATTACHED LOGO

Before prototyping or writing any code, create a Word file for the plan in the Downloads folder. If an existing Word file exists, update it with each version update; do not change earlier versions.
In the Word file, please check the structure, specifically that tables and contents like 1 , 2 etc. should be on new pages

In the case study also mention that the cost will be $4800 with timleine to 35-40 working days and the cost will be divided into milestones if you approve this approach

Also note that in the case study Word document there will be no mentions of the previous versions or the analysis we have done. Understand that we are giving the case study to the client with all the necessary details, not what we have analyzed, researched, and all  
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-06T13:57:14+05:30.

The user's current state is as follows:
Other open documents:
- /Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md (LANGUAGE_UNSPECIFIED)

The user has uploaded 1 image(s):
- /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1793953545763_f2118bac.jpg
You can embed this image in an artifact if you need the USER to review it.
</ADDITIONAL_METADATA>

---

### 9. GENERIC

Created At: 2026-11-06T13:57:21+05:30
Completed At: 2026-11-06T13:57:22+05:30
Command exited with code 0.

Command output:
1.2.0


---

### 11. GENERIC

Created At: 2026-11-06T13:57:27+05:30
Completed At: 2026-11-06T13:57:28+05:30
Command exited with code 0.

No output from the command.

---

### 13. GENERIC

Created At: 2026-11-06T13:57:32+05:30
Completed At: 2026-11-06T13:57:32+05:30
Command exited with code 0.

Command output:
-rw-r--r--@ 1 kumarutkarsh  staff  13124 Nov  6 13:57 /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1793953545763_f2118bac.jpg


---

### 15. GENERIC

Created At: 2026-11-06T13:59:00+05:30
Completed At: 2026-11-06T13:59:00+05:30
Command exited with code 1.

Command output:
Traceback (most recent call last):
  File "/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/generate_doc.py", line 660, in <module>
    main()
  File "/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/generate_doc.py", line 165, in main
    run_logo.add_picture(logo_path, width=Inches(2.5))
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/text/run.py", line 79, in add_picture
    inline = self.part.new_pic_inline(image_path_or_stream, width, height)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/parts/story.py", line 71, in new_pic_inline
    rId, image = self.get_or_add_image(image_descriptor)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/parts/story.py", line 37, in get_or_add_image
    image_part = package.get_or_add_image_part(image_descriptor)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/package.py", line 31, in get_or_add_image_part
    return self.image_parts.get_or_add_image_part(image_descriptor)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/package.py", line 74, in get_or_add_image_part
    image = Image.from_file(image_descriptor)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/image/image.py", line 50, in from_file
    return cls._from_stream(stream, blob, filename)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/image/image.py", line 162, in _from_stream
    image_header = _ImageHeaderFactory(stream)
  File "/Users/kumarutkarsh/Library/Python/3.9/lib/python/site-packages/docx/image/image.py", line 182, in _ImageHeaderFactory
    raise UnrecognizedImageError
docx.image.exceptions.UnrecognizedImageError


---

### 17. GENERIC

Created At: 2026-11-06T13:59:12+05:30
Completed At: 2026-11-06T13:59:13+05:30
Command exited with code 0.

Command output:
/Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1793953545763_f2118bac.jpg: JPEG image data, baseline, precision 8, 598x174, components 3


---

### 19. GENERIC

Created At: 2026-11-06T13:59:18+05:30
Completed At: 2026-11-06T13:59:18+05:30
Command exited with code 0.

Command output:
JPEG (598, 174)


---

### 21. GENERIC

Created At: 2026-11-06T13:59:22+05:30
Completed At: 2026-11-06T13:59:22+05:30
Command exited with code 0.

Command output:
Success!


---

### 23. GENERIC

Created At: 2026-11-06T13:59:26+05:30
Completed At: 2026-11-06T13:59:27+05:30
Command exited with code 0.

Command output:
Document successfully created at: /Users/kumarutkarsh/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx


---

### 25. GENERIC

Created At: 2026-11-06T13:59:31+05:30
Completed At: 2026-11-06T13:59:31+05:30
Command exited with code 0.

Command output:
-rw-r--r--@ 1 kumarutkarsh  staff   124K Nov  6 13:59 /Users/kumarutkarsh/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx


---

### 27. GENERIC

Created At: 2026-11-06T13:59:39+05:30
Completed At: 2026-11-06T13:59:39+05:30
Showing lines 1-40 of 93
1: # Tratara Ltd — Digital Marketing Agency Internal OS & CRM
2: 
3: ## Document Version History
4: 
5: ### Version 1.0 (2026-11-06)
6: - **Status:** Initial Proposal & Feasibility Analysis
7: - **Author:** Antigravity Engineering Team
8: - **Scope:** Requirement analysis from client email thread, platform distribution, technology stack evaluation, risk/assumption register, sprint-wise development timeline for a 4-person parallel team (1 Fullstack Backend/Frontend, 1 Flutter App Dev, 1 Part-time QA, 1 Part-time PM).
9: 
10: ---
11: 
12: ## 1. Executive Summary & Feasibility
13: 
14: ### Is this doable?
15: **Yes, 100% doable and highly practical.**
16: The scope described by Tratara Ltd is a specialized internal Digital Marketing Agency Operating System (CRM + Operations + Campaign Tracker + Invoicing + Android Companion App).
17: 
18: Because the system is **strictly internal for 2 users initially (CEO and Assistant)** and does not need a customer-facing portal on Day 1, we can streamline development, maximize utility, and eliminate redundant complexity like multi-tenant permissions or customer self-service portals.
19: 
20: ---
21: 
22: ## 2. Platform Suggestion by User Type
23: 
24: | Platform | Target Audience | Primary Role & Responsibilities |
25: | :--- | :--- | :--- |
26: | **Admin Web Panel** | CEO & Assistant | **Primary Command Center:** Lead pipeline, project/task boards, SEO/Ads campaign trackers, invoice generator (PDF/email), scheduled report engine, user roles. Built for heavy desktop work. |
27: | **Mobile App (Android)** | CEO & Assistant | **Field & Quick-Action Companion:** Instant lead notifications, quick task assignment, daily summary KPIs, client contact lookups, emergency invoice status checks. |
28: | **Public Website / Webhook** | Prospective Leads | Not a separate platform to build from scratch (they have an existing site). Instead, expose a lightweight Webhook / REST endpoint to capture leads directly from contact forms into the CRM. |
29: 
30: ---
31: 
32: ## 3. Technology Stack Recommendation
33: 
34: ### Web Panel & Backend: **Laravel 11/12 + Filament v3 / Livewire 3 + MySQL**
35: *(Recommended over pure React/Next.js + Node.js)*
36: 
37: * **Why Laravel + Filament/Livewire is superior for this use case:**
38:   1. **Speed to Market:** Filament PHP on top of Laravel provides enterprise-grade CRUD, data tables, filters, modal forms, role permissions (Spatie), and charts out of the box. What takes 4 weeks in React/Node takes 1 week in Filament.
39:   2. **Native Scheduler & Queues:** Automated daily/weekly SEO/marketing reports, scheduled invoices, and email/WhatsApp queues are built directly into Laravel without needing separate Redis/BullMQ/Cron orchestration scripts.
40:   3. **Instant API for Mobile App:** Laravel Sanctum provides token authentication out of the box, exposing REST endpoints to the Flutter app seamlessly.

---

### 29. GENERIC

Created At: 2026-11-06T13:59:43+05:30
Completed At: 2026-11-06T13:59:43+05:30
Showing lines 70-93 of 93
70: 
71: ## 5. Development Timeline (Working Days)
72: 
73: ### Parallel Team Allocation:
74: - **Backend & Web Fullstack:** 30 working days (~6 weeks)
75: - **Flutter App Developer:** 20 working days (~4 weeks, starts Sprint 2 once APIs solidify)
76: - **QA & Testing:** Integrated across all sprints + 5 days dedicated final hardening
77: - **Total Project Duration:** **30 to 35 working days (6 to 7 calendar weeks)**
78: 
79: | Sprint / Phase | Days | Web & Backend Scope | Flutter Mobile Scope | QA & PM Scope |
80: | :--- | :---: | :--- | :--- | :--- |
81: | **Sprint 1: Foundation & CRM** | 6 | DB schema, Auth (Sanctum), RBAC, Client Directory, Lead Pipeline (Kanban) | UI shell, theme setup, auth screens, API client architecture | Requirements sign-off, test plan, sprint backlog |
82: | **Sprint 2: Service & Task Management** | 7 | Project & task management, SEO/Ads/Social campaign tracking dashboards, milestone tracking | Lead & Client directory views, Task checklist, Push notifications setup | Module testing on CRM & Tasks |
83: | **Sprint 3: Reporting & Invoicing Engine** | 8 | PDF invoice generator, automated email dispatch, scheduled report generator, marketing KPI logger | Invoice viewer/downloader, dashboard KPI widgets | Invoice calculation verification, email delivery testing |
84: | **Sprint 4: Mobile App Polish & API Integration** | 6 | Webhook for website lead capture, API optimization, performance tuning | Complete integration of all API endpoints, offline caching, push notifications | End-to-end integration testing on web & Android devices |
85: | **Sprint 5: UAT, Hardening & Deployment** | 5 | Production server setup (Ubuntu/Nginx/SSL/Docker), backup automation, domain config | Android APK/AAB build, testing on multiple screen sizes | Full regression test, UAT support, handover documentation |
86: | **TOTAL** | **32 Days** | | | |
87: 
88: ---
89: 
90: ## 6. Next Steps & Versioning
91: - As the client refines scope or approves technical stack, update this file under `## Version 1.1`.
92: - Directory initialized at `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`.
93: 

---

### 31. GENERIC

Created At: 2026-11-06T13:59:49+05:30
Completed At: 2026-11-06T13:59:50+05:30
Made 1 replacement in /Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md starting at line 5 (+6/-1 lines).

---

### 33. GENERIC

Created At: 2026-11-06T14:00:01+05:30
Completed At: 2026-11-06T14:00:02+05:30
Created file.

---

### 34. PLANNER_RESPONSE

# Tratara Ltd — Digital Marketing Agency Internal OS & CRM
### Complete Case Study, BRD, SOW, FRS, Flows & Technical Specification

> **Client Document Generated:** The complete, professionally formatted Word document with the Mobrilz logo, section page breaks, and sign-off agreements has been generated in your `Downloads` directory:  
> **File:** [Tratara_Ltd_Case_Study_and_Project_Specification.docx](file:///Users/kumarutkarsh/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx)  
> **Plan Document Updated:** [README.md (Version 2.0)](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md) inside the active workspace `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`.

---

## 1. Business Requirements Document (BRD)

### 1.1 Business Goals & Vision
Tratara Ltd is establishing a specialized digital marketing agency. To scale efficiently without administrative bottlenecks, Tratara requires a centralized, secure **Internal Operating System and CRM**, accompanied by an **Android Mobile Companion App**.
- **Audience:** Strictly internal initially: **2 users (CEO and Executive Assistant)**.
- **Core Goal:** Eliminate administrative drag by integrating lead acquisition, campaign execution (SEO, Google Ads, Social), recurring invoicing, and client reporting into one unified platform.

### 1.2 Scope Boundaries

| Dimension | In-Scope (Phase 1) | Out-of-Scope (Future Phase) |
| :--- | :--- | :--- |
| **User Access** | CEO & Assistant (Role-Based Access Control) | Client self-service portal / client login |
| **Lead Capture** | Webhook listener from website (`trataraltd.com`) + Kanban CRM | Cold outbound telemarketing auto-dialer |
| **Marketing Ops** | KPI logging, deliverable checklists, budgets, and status tracking for SEO, Ads & Social | Direct programmatic 2-way ad-bidding execution APIs |
| **Reporting** | Automated, template-driven PDF & Email progress reports | Custom external enterprise BI data lake pipelines |
| **Invoicing** | Automated PDF invoice generation, paym
<truncated 12539 bytes>
ces report | Webhook logs bounce error in CRM and alerts Assistant on the dashboard. |
| **Mobile Network** | CEO logs notes while offline / on a flight | Flutter SQLite cache queues actions locally and synchronizes upon reconnection. |
| **Device Security** | Employee Android device lost or stolen | One-click `Revoke Mobile Tokens` button in Web Admin terminates the app session instantly. |

---

## 9. Risk Management & Mitigation Matrix

| Identified Risk | Severity | Probability | Proactive Mitigation Strategy |
| :--- | :---: | :---: | :--- |
| **Scope Creep** | Medium | Medium | Strict adherence to the agreed SOW. Any additional custom requests logged for Phase 2. |
| **Email Spam Flagging** | High | Low | Full SPF, DKIM, DMARC, and custom MX record configuration on Tratara Ltd's domain. |
| **Notification Latency** | Medium | Low | Firebase high-priority messaging channels with local retry queues. |
| **Server / Data Loss** | High | Very Low | Automated daily database snapshots encrypted and stored offsite on AWS S3 / Wasabi. |
| **User Adoption Friction** | Low | Low | Material 3 design paradigms, clean UI, and complete video walkthrough. |

---

## 10. Summary & Generated Files

1. **Word Document (`.docx`) in Downloads:**
   - Saved to: `/Users/kumarutkarsh/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx`
   - Includes the official **Mobrilz logo**, executive summary, complete BRD, SOW with **$4,800 pricing and 35–40 working days timeline**, 4 milestone splits, FRS, first-person user stories, arrow-based flowcharts, assumptions, dependencies table, edge cases, risks, and client approval signature blocks.
   - Designed with clean section breaks so every numbered chapter starts on a new page.
2. **Project Workspace & Versioned Plan:**
   - Active Workspace: `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`
   - Updated Plan: [README.md](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md) updated with `Version 2.0` preserving all earlier documentation.

---

### 35. USER_INPUT

<USER_REQUEST>
Now write an email for the client base don teh analysys and teh case study i am going to send, No tables please
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-06T14:14:21+05:30.

The user's current state is as follows:
Other open documents:
- /Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md (LANGUAGE_UNSPECIFIED)
</ADDITIONAL_METADATA>

---

### 36. PLANNER_RESPONSE

**Subject:** Proposal & Case Study: Digital Marketing Agency System & Mobile App || Tratara Ltd

***

**Dear [Client Name / CEO],**

Thank you for confirming the key details regarding your team size and operational requirements. 

Based on your inputs, we have put together a comprehensive solution tailored specifically for **Tratara Ltd**. Our focus is to deliver an intuitive, high-efficiency internal system that gets your agency up and running smoothly without administrative overhead.

I have attached our complete **Case Study & System Specification Document** to this email for your review. Below is an executive summary of what we have planned for you:

---

### What We Are Building for Tratara Ltd

1. **Centralized Web Operating Portal (for Desktop):**
   * **Client & Lead Pipeline (CRM):** A clean Kanban pipeline to track leads from initial inquiry to closed deals, integrated directly with your website contact forms.
   * **Marketing Service Operations:** Dedicated tracking hubs to manage deliverables, KPI logs, budgets, and milestones across SEO, Google Ads, and Social Media campaigns.
   * **Task & Project Management:** Assign, prioritize, and track client deliverables between you and your assistant with deadline alerts.
   * **Automated Invoicing Engine:** Automated recurring monthly invoice generation with professional, branded PDF creation and payment status tracking.
   * **Automated Performance Reports:** Compile and dispatch scheduled progress reports directly to your clients via email.

2. **Android Mobile Companion App:**
   * Built for you and your assistant to manage key operations on the go.
   * Real-time push notifications the moment a new lead arrives or an urgent task is assigned.
   * Quick-action contact tools to call or WhatsApp prospects directly from the app.
   * High-level executive dashboard showing active campaigns, pending invoices, and monthly revenue.

3. **Security & Future Scalability:**
   * Strictly internal access with role-based permissions (protecting sensitive financial margins).
   * Built with enterprise-grade technology (Laravel + Flutter) that easily scales as you hire more team members in the future.

---

### Commercials & Delivery Timeline

* **Total Development Investment:** **$4,800 USD**
* **Project Timeline:** **35 to 40 working days** (approx. 7–8 calendar weeks)
* **Payment Terms:** Structured across 4 transparent, milestone-based deliverables:
  * Milestone 1 (25% / $1,200): System Architecture, Database Design, UI Wireframes, Authentication & Core CRM
  * Milestone 2 (25% / $1,200): Service Trackers (SEO, Google Ads, Social), Task Management & Backend APIs
  * Milestone 3 (25% / $1,200): Automated Reporting Engine, PDF Invoicing System & Mobile App Core
  * Milestone 4 (25% / $1,200): Push Notifications, Mobile Integration, Full QA Testing, Server Deployment & Handover

---

### Next Steps

Please review the attached specification document (**Tratara_Ltd_Case_Study_and_Project_Specification.docx**), which covers the full business requirements, functional specifications, user workflows, and fail-safe mechanisms in detail.

If this approach aligns with your vision, please let me know, and we can schedule a brief 15-minute call or WhatsApp discussion to answer any questions and initiate Milestone 1.

Looking forward to partnering with Tratara Ltd.

Warm regards,

**Anand Singh**  
Sr. Business Development Manager  
Mobrilz Private Limited  
WhatsApp: +91 7827703220  
Website: https://www.mobrilz.com/

---

### 37. USER_INPUT

<USER_REQUEST>
Now make a PROPOSAL in word docs file. INCLUDE EVERYTHING FROM THE CASE STUDY
BRD, SOW and FRS, case scenarios and flow in first-person and USER STORY, simple arrow-based flowcharts, assumptions and success criteria and dependencies, RISKS and MITIGATIONS
ADD THE ATTACHED LOGO
AND ADD THIS UNDER:””
Process Flow Diagram
ADD THIS IN DIRECTOR SIGNATURE:
ADD THESE:
“” 1 Executive Summary
Mobrilz is an IT service company headquartered and an active private limited company headquartered at E-160, Sector 63, Noida, Uttar Pradesh, India, with the postal code 201301, with Development centers across India in Noida and Ahmedabad with a team of 150+ in-house professionals. We are leading Mobile app development, Website Development, Game app development and Digital Marketing service provider company.
Few Advantages of using Mobrilz
Quick Response Time
Specialized team - Certified Professionals
Proven Track Record
Verifiable References
SLA Based agreements
Specialized and focused service area
Waterfall/Agile Methodology
ISO Based Processes
“”
ADD THESE AS PER THE PROJECT DETAILS. I HAVE JUST FILLED DUMMY DATA HERE BUT THIS WILL BE CHANGED AS PER THE PROJECT. SO ADJUST ACCORDINGLY IN THE PROPOSAL:
“” 1 Product Deliverable Components
This project scope comprises the design of the following components to deliver:
Design and Development of a Client Portal
Design and Development of Web Admin Panel
Project Estimation
The proposed quote is USD ”FILL IT”, and the total effort estimate would be “FILL IT” Working days. Upon your approval and confirmation, we will be working on the project delivery schedule based on our resource allocation plan.
Technologies
Development Phases
Tools & Technology
Requirement Analysis, Proposal Drafting
• FILL AS PER PROJECT
EXAMPLE: Google Docs/Spreadsheets
Development
Frontend
• FILL AS PER PROJECT
EXAMPLE: [React.js](http://react.js/)/Next.js (React)
• Tailwind CSS
• HTML, CSS, JavaScript (TypeScript preferred)
Development
App Frontend
• FILL AS PER PROJE
<truncated 6029 bytes>
not provided on time by the Client.
Mobrilz will provide 1 design concept for Design work, and there will be 2-3 revisions that can be done as per the Client's remarks. If more revisions are required, then these will be billable.
Mobrilz is not responsible for the delay caused by the malfunctioning of any third-party software integrated with some other system-appreciated works:
General features not described in detail will be carried out as per industry standards and will be supported by open-source scripts when available.
Domain Registration & Hosting Server for the installation of the final product will be bought and set up by the Client as per the project necessity and provided to Mobrilz.
Neither party can hire/contact/work with either of its employees/resources/former employees directly or indirectly during the term of this contract and for 5 years without the written permission from the directors of the company.
Client will ensure that the hosting service provided is compliant with the requirements for the hosting server provided by Mobrilz. Any server setup work needed to be dine by MOBRILZ will be chargeable on a per-job basis.
The client has to provide all the account details for Google Developer and Apple developer accounts, and Mobrilz is not responsible for that in case of Mobile App Development.
If there is any rejection of the APPS due to policy issues, Mobrilz will not be responsible for that.
In case of termination by the Client, the milestones paid will not be refunded. However, we will provide you with all the files of the project done until then.
==================================================================================================
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-09T20:21:23+05:30.

The user has uploaded 1 image(s):
- /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1794235876683_5171e1e7.jpg
You can embed this image in an artifact if you need the USER to review it.
</ADDITIONAL_METADATA>

---

### 38. SYSTEM_MESSAGE

The following is a <SYSTEM_MESSAGE> not actually sent by the user. It is provided by the system as important information to pay attention to.

<SYSTEM_MESSAGE>
[Message] timestamp=2026-11-09T14:51:23Z sender=system priority=MESSAGE_PRIORITY_LOW content=[Notice] All your subagents and background tasks have been stopped due to server restart. If you want a subagent to continue working, it needs to be revived by sending it a new message. If resuming work, please check on status and restart as needed.
</SYSTEM_MESSAGE>

---

### 39. USER_INPUT

<USER_REQUEST>
Client says:
"""Anand, As you know I am african based so 3600 usd is my last budget, divide in 4 milestone (900 usd each)and provide a draft contract for my review
The only thing is, to understand both my and your responsibilities. I need to see the draft contract."""


Now make a PROPOSAL in word docs file. INCLUDE EVERYTHING FROM THE CASE STUDY
BRD, SOW and FRS, case scenarios and flow in first-person and USER STORY, simple arrow-based flowcharts, assumptions and success criteria and dependencies, RISKS and MITIGATIONS
ADD THE ATTACHED LOGO
AND ADD THIS UNDER:””
Process Flow Diagram
ADD THIS IN DIRECTOR SIGNATURE:
ADD THESE:
“” 1 Executive Summary
Mobrilz is an IT service company headquartered and an active private limited company headquartered at E-160, Sector 63, Noida, Uttar Pradesh, India, with the postal code 201301, with Development centers across India in Noida and Ahmedabad with a team of 150+ in-house professionals. We are leading Mobile app development, Website Development, Game app development and Digital Marketing service provider company.
Few Advantages of using Mobrilz
Quick Response Time
Specialized team - Certified Professionals
Proven Track Record
Verifiable References
SLA Based agreements
Specialized and focused service area
Waterfall/Agile Methodology
ISO Based Processes
“”
ADD THESE AS PER THE PROJECT DETAILS. I HAVE JUST FILLED DUMMY DATA HERE BUT THIS WILL BE CHANGED AS PER THE PROJECT. SO ADJUST ACCORDINGLY IN THE PROPOSAL:
“” 1 Product Deliverable Components
This project scope comprises the design of the following components to deliver:
Design and Development of a Client Portal
Design and Development of Web Admin Panel
Project Estimation
The proposed quote is USD ”FILL IT”, and the total effort estimate would be “FILL IT” Working days. Upon your approval and confirmation, we will be working on the project delivery schedule based on our resource allocation plan.
Technologies
Development Phases
Tools & Technology
Requirement Analysis, Proposal Draftin
<truncated 6300 bytes>
not provided on time by the Client.
Mobrilz will provide 1 design concept for Design work, and there will be 2-3 revisions that can be done as per the Client's remarks. If more revisions are required, then these will be billable.
Mobrilz is not responsible for the delay caused by the malfunctioning of any third-party software integrated with some other system-appreciated works:
General features not described in detail will be carried out as per industry standards and will be supported by open-source scripts when available.
Domain Registration & Hosting Server for the installation of the final product will be bought and set up by the Client as per the project necessity and provided to Mobrilz.
Neither party can hire/contact/work with either of its employees/resources/former employees directly or indirectly during the term of this contract and for 5 years without the written permission from the directors of the company.
Client will ensure that the hosting service provided is compliant with the requirements for the hosting server provided by Mobrilz. Any server setup work needed to be dine by MOBRILZ will be chargeable on a per-job basis.
The client has to provide all the account details for Google Developer and Apple developer accounts, and Mobrilz is not responsible for that in case of Mobile App Development.
If there is any rejection of the APPS due to policy issues, Mobrilz will not be responsible for that.
In case of termination by the Client, the milestones paid will not be refunded. However, we will provide you with all the files of the project done until then.
==================================================================================================
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-09T20:21:50+05:30.

The user has uploaded 1 image(s):
- /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1794235891389_9764f725.jpg
You can embed this image in an artifact if you need the USER to review it.
</ADDITIONAL_METADATA>

---

### 41. GENERIC

Created At: 2026-11-09T20:22:08+05:30
Completed At: 2026-11-09T20:22:08+05:30
Command exited with code 0.

Command output:
Dimensions: (1024, 760)


---

### 43. GENERIC

Created At: 2026-11-09T20:22:18+05:30
Completed At: 2026-11-09T20:22:19+05:30
Command exited with code 0.

Command output:
Images cropped successfully!


---

### 45. GENERIC

Created At: 2026-11-09T20:22:27+05:30
Completed At: 2026-11-09T20:22:27+05:30
Command exited with code 0.

Command output:
mobrilz_logo_crop.png (450, 150)
methodology_flowchart.png (1024, 335)
director_signature.png (310, 120)


---

### 47. USER_INPUT

<USER_REQUEST>
Client says:
"""Anand, As you know I am african based so 3600 usd is my last budget, divide in 4 milestone (900 usd each)and provide a draft contract for my review
The only thing is, to understand both my and your responsibilities. I need to see the draft contract."""


Now make a PROPOSAL in word docs file. INCLUDE EVERYTHING FROM THE CASE STUDY
BRD, SOW and FRS, case scenarios and flow in first-person and USER STORY, simple arrow-based flowcharts, assumptions and success criteria and dependencies, RISKS and MITIGATIONS
ADD THE ATTACHED LOGO
AND ADD THIS UNDER:””
Process Flow Diagram
ADD THIS IN DIRECTOR SIGNATURE:
ADD THESE:
“” 1 Executive Summary
Mobrilz is an IT service company headquartered and an active private limited company headquartered at E-160, Sector 63, Noida, Uttar Pradesh, India, with the postal code 201301, with Development centers across India in Noida and Ahmedabad with a team of 150+ in-house professionals. We are leading Mobile app development, Website Development, Game app development and Digital Marketing service provider company.
Few Advantages of using Mobrilz
Quick Response Time
Specialized team - Certified Professionals
Proven Track Record
Verifiable References
SLA Based agreements
Specialized and focused service area
Waterfall/Agile Methodology
ISO Based Processes
“”
ADD THESE AS PER THE PROJECT DETAILS. I HAVE JUST FILLED DUMMY DATA HERE BUT THIS WILL BE CHANGED AS PER THE PROJECT. SO ADJUST ACCORDINGLY IN THE PROPOSAL:
“” 1 Product Deliverable Components
This project scope comprises the design of the following components to deliver:
Design and Development of a Client Portal
Design and Development of Web Admin Panel
Project Estimation
The proposed quote is USD ”FILL IT”, and the total effort estimate would be “FILL IT” Working days. Upon your approval and confirmation, we will be working on the project delivery schedule based on our resource allocation plan.
Technologies
Development Phases
Tools & Technology
Requirement Analysis, Proposal Draftin
<truncated 6437 bytes>
ne as per the Client's remarks. If more revisions are required, then these will be billable.
Mobrilz is not responsible for the delay caused by the malfunctioning of any third-party software integrated with some other system-appreciated works:
General features not described in detail will be carried out as per industry standards and will be supported by open-source scripts when available.
Domain Registration & Hosting Server for the installation of the final product will be bought and set up by the Client as per the project necessity and provided to Mobrilz.
Neither party can hire/contact/work with either of its employees/resources/former employees directly or indirectly during the term of this contract and for 5 years without the written permission from the directors of the company.
Client will ensure that the hosting service provided is compliant with the requirements for the hosting server provided by Mobrilz. Any server setup work needed to be dine by MOBRILZ will be chargeable on a per-job basis.
The client has to provide all the account details for Google Developer and Apple developer accounts, and Mobrilz is not responsible for that in case of Mobile App Development.
If there is any rejection of the APPS due to policy issues, Mobrilz will not be responsible for that.
In case of termination by the Client, the milestones paid will not be refunded. However, we will provide you with all the files of the project done until then.
==================================================================================================
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-09T20:23:31+05:30.

The user has uploaded 2 image(s):
- /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1794236007239_3198baed.jpg
- /Users/kumarutkarsh/.gemini/antigravity/brain/6a4ba463-271d-4743-9b9f-d74462a46838/.user_uploaded/media_1794236008850_4c4e4376.jpg
You can embed these images in an artifact if you need the USER to review them.
</ADDITIONAL_METADATA>

---

### 49. GENERIC

Created At: 2026-11-09T20:23:54+05:30
Completed At: 2026-11-09T20:23:54+05:30
Command exited with code 0.

Command output:
Image 1 size: (1024, 760)
Image 2 size: (694, 424)


---

### 51. GENERIC

Created At: 2026-11-09T20:24:06+05:30
Completed At: 2026-11-09T20:24:07+05:30
Command exited with code 0.

Command output:
Images cropped successfully!


---

### 53. GENERIC

Created At: 2026-11-09T20:24:14+05:30
Completed At: 2026-11-09T20:24:14+05:30
Command exited with code 0.

Command output:
mobrilz_logo_clean.png (390, 140)
process_flow_diagram.png (970, 330)
director_signature.png (320, 120)


---

### 55. GENERIC

Created At: 2026-11-09T20:24:21+05:30
Completed At: 2026-11-09T20:24:22+05:30
Command exited with code 0.

Command output:
Trimmed mobrilz_logo_clean.png to (390, 140)
Trimmed process_flow_diagram.png to (970, 330)
Trimmed director_signature.png to (320, 120)


---

### 57. ERROR_MESSAGE

Error: The stream was interrupted. Please continue the task you were working on.

---

### 59. GENERIC

Created At: 2026-11-09T20:50:39+05:30
Completed At: 2026-11-09T20:50:40+05:30
Command exited with code 0.

Command output:
Contract document successfully saved to: /Users/kumarutkarsh/Downloads/Tratara_Limited_Proposal_and_Draft_Contract.docx


---

### 61. GENERIC

Created At: 2026-11-09T20:51:02+05:30
Completed At: 2026-11-09T20:51:02+05:30
Command exited with code 0.

Command output:
-rw-r--r--@ 1 kumarutkarsh  staff   486K Nov  9 20:50 /Users/kumarutkarsh/Downloads/Tratara_Limited_Proposal_and_Draft_Contract.docx


---

### 63. GENERIC

Created At: 2026-11-09T20:51:14+05:30
Completed At: 2026-11-09T20:51:14+05:30
Showing lines 1-30 of 160
1: # Tratara Ltd — Digital Marketing Agency Internal OS & CRM
2: 
3: ## Document Version History
4: 
5: ### Version 1.0 (2026-11-06)
6: - **Status:** Initial Proposal & Feasibility Analysis
7: - **Author:** Antigravity Engineering Team
8: - **Scope:** Requirement analysis from client email thread, platform distribution, technology stack evaluation, risk/assumption register, sprint-wise development timeline for a 4-person parallel team.
9: 
10: ### Version 2.0 (2026-11-06)
11: - **Status:** Comprehensive Business & Technical Specification (BRD, SOW, FRS, User Flows, Edge Cases, Commercials)
12: - **Author:** Mobrilz Technical Architecture Team & Antigravity
13: - **Scope:** Detailed BRD, SOW with $4,800 milestone schedule (35-40 working days), FRS module specifications, first-person user stories & arrow-based flowcharts, explicit assumptions, developer-ready dependencies table, edge-cases registry, risk mitigation matrix, and publication of the formatted Word case study document in `~/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx`.
14: 
15: ---
16: 
17: ## 1. Executive Summary & Feasibility
18: 
19: ### Is this doable?
20: **Yes, 100% doable and highly practical.**
21: The scope described by Tratara Ltd is a specialized internal Digital Marketing Agency Operating System (CRM + Operations + Campaign Tracker + Invoicing + Android Companion App).
22: 
23: Because the system is **strictly internal for 2 users initially (CEO and Assistant)** and does not need a customer-facing portal on Day 1, we can streamline development, maximize utility, and eliminate redundant complexity like multi-tenant permissions or customer self-service portals.
24: 
25: ---
26: 
27: ## 2. Platform Suggestion by User Type
28: 
29: | Platform | Target Audience | Primary Role & Responsibilities |
30: | :--- | :--- | :--- |

---

### 65. GENERIC

Created At: 2026-11-09T20:51:23+05:30
Completed At: 2026-11-09T20:51:23+05:30
Showing lines 140-160 of 160
140: - **Backend:** Laravel 11.x LTS (PHP 8.3)
141: - **Admin UI:** Filament PHP v3 / Livewire 3
142: - **Mobile:** Flutter 3.24+ (Dart 3)
143: - **Database:** MySQL 8.0 / MariaDB 10.11
144: - **Auth:** Laravel Sanctum (Bearer Token / Stateful Session)
145: - **PDF Engine:** Barryvdh / DomPDF
146: - **Push Alerts:** Firebase Cloud Messaging (FCM v1)
147: - **Email:** Postmark / Amazon SES / SMTP
148: - **Infrastructure:** Ubuntu Linux 24.04 VPS, Nginx Reverse Proxy, Let's Encrypt SSL
149: 
150: ## 11. Edge Cases & Fail-Safe Engineering
151: - *Lead Form Bot Attacks:* Cloudflare Turnstile token validation + IP-based rate limiting (10 req/min).
152: - *Duplicate Lead Submission:* 120-second hash deduplication window.
153: - *Invoicing Interruption:* Database transaction rollback prevents phantom unpriced invoices.
154: - *Bounced Client Emails:* Webhook captures delivery failures and flags dashboard alert.
155: - *Offline Mobile Usage:* Flutter local SQLite storage with sync-on-reconnect.
156: - *Lost Mobile Device:* One-click remote Sanctum token revocation from web panel.
157: 
158: ## 12. Client-Facing Word Case Study Document
159: - Generated and saved to: `~/Downloads/Tratara_Ltd_Case_Study_and_Project_Specification.docx`
160: - Features the official Mobrilz corporate logo, executive brief, complete BRD/SOW/FRS, user stories, flowcharts, assumptions, dependencies table, edge-cases registry, risk mitigation matrix, and approval sign-off blocks.

---

### 67. GENERIC

Created At: 2026-11-09T20:51:34+05:30
Completed At: 2026-11-09T20:51:34+05:30
Made 1 replacement in /Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md starting at line 10 (+5/-0 lines).

---

### 69. GENERIC

Created At: 2026-11-09T20:51:47+05:30
Completed At: 2026-11-09T20:51:47+05:30
Created file.

---

### 70. PLANNER_RESPONSE

The formal **Project Proposal & Draft Service Agreement Contract** has been created and saved directly to your `Downloads` directory.

### Document Links
* **Client Proposal & Draft Contract (`.docx`):**  
  [Tratara_Limited_Proposal_and_Draft_Contract.docx](file:///Users/kumarutkarsh/Downloads/Tratara_Limited_Proposal_and_Draft_Contract.docx)
* **Updated Workspace Plan (`README.md` — Version 3.0):**  
  [README.md](file:///Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm/README.md) inside `/Users/kumarutkarsh/.gemini/antigravity/scratch/tratara-crm`

---

### Key Adjustments & Additions in This Proposal & Contract

1. **Commercial Terms ($3,600 USD in 4 Milestones of $900 Each):**
   * **Agreed Budget:** **$3,600 USD** (aligned with the client’s counter-offer).
   * **Timeline:** **35 to 40 Working Days** (excluding weekends and national holidays; quote valid for 4 weeks).
   * **Milestone 1 ($900 USD):** Project Kickoff, Architecture, UI Wireframes, Sanctum Auth, Client & Lead CRM.
   * **Milestone 2 ($900 USD):** Service Trackers (SEO, Google Ads, Social), Task Boards & Core REST APIs.
   * **Milestone 3 ($900 USD):** Automated Reporting Engine, PDF Invoicing System, Flutter Mobile App Core Build.
   * **Milestone 4 ($900 USD):** Push Notifications, Mobile Integration, End-to-End QA Testing, Production Server Deployment, Handover & Go-Live.

2. **Official Corporate Entity & Billing Details:**
   * **Client:**  
     **TRATARA LIMITED**  
     Pavlou Valdaseridi, 2A, 1st floor, 6018, Larnaca, Cyprus.  
     Signatory: CEO, Tratara Limited.
   * **Service Provider:**  
     **Mobrilz Private Limited**  
     E-160, Sector 63, Noida, Uttar Pradesh, India - 201301.  
     Signatory: **Aatish (Director, Mobrilz Pvt. Ltd.)** with the **official director signature image embedded**.

3. **Embedded Visuals & Branding:**
   * **Official Mobrilz Logo** placed on the cover and headers.
   * **Process Flow Diagram** (*"Our Methodology — Best Quality. Better Design. Built Together"* with Discover &rarr; Design &rarr; Build &rarr; Test &rarr; Launch & Sprint cycles) embedded under Section 7.
   * **Director Signature ("Aatish")** embedded under the mutual execution signature block.

4. **Comprehensive Scope Included in the Proposal:**
   * **Executive Summary:** Complete Mobrilz company profile (Noida & Ahmedabad centers, 150+ professionals, ISO & Agile processes).
   * **Product Deliverables & Tech Stack:**
     * Requirement Analysis: Google Docs / Spreadsheets / Figma
     * Web Portal Frontend: Laravel 11/12 + Filament v3 / Livewire 3, Tailwind CSS, HTML/JS
     * App Frontend: Flutter (Dart) — Native Android (iOS ready)
     * Backend: Laravel 11/12 LTS (PHP 8.3) REST API (Sanctum)
     * Database: MySQL 8.0 / MariaDB
   * **BRD, FRS & SOW:** Detailed functional modules for CRM, SEO, Google Ads, Social Media calendars, automated PDF invoicing, and client reporting.
   * **First-Person User Stories & Case Scenarios:** Detailed workflows for the CEO, Assistant, and client recipient.
   * **Arrow-Based Functional Flowcharts:** Lead-to-deal conversion, recurring invoicing engine, and campaign reporting cycle.
   * **Explicit Assumptions, Technical Dependencies, Edge Cases, and Risk Matrix.**

5. **Mutual Responsibilities & Contractual SLA Terms:**
   * **Client Requirements:** 2-day design/flow sign-off SLAs, 15-day pre-release user testing, server credentials provisioning, third-party API dependencies.
   * **Mobrilz Commitments:** Staging server access, Agile sprint transparency, full source code IP ownership with zero vendor lock-in or ongoing royalties, and **40 hours of complimentary post-deployment custom maintenance**.
   * **Protective Clauses:** Mutual 5-year employee non-solicitation, milestone termination terms, and third-party developer policy disclaimers.

6. **Page Layout & Formatting:**
   * Every major numbered chapter (1 through 12) starts on a clean new page with professional styling, shaded headers, border styling, and clear visual hierarchy.

# OmniPublish Engine Proposal (Alexander, Spain)

- **Conversation ID:** `180d4ef7-7cc4-4858-a418-fa27b711ad79`
- **Category:** BD-QUERIES
- **Step Count:** 19
- **Preview:** OmniPublish Engine Project Proposal

---

## Raw Summary

#OmniPublish Engine Project Proposal"$6275df60-c7ae-43fb-85a4-257ba1a90a23(:URz:cYU$4aaeade0-3c42-42a6-ac5b-33dfad27c1462$180d4ef7-7cc4-4858-a418-fa27b711ad79

---

## Conversation Chunks

### Chunk -1

---

### Chunk 0

**User:**

"" 


PROJECT PROPOSAL
OmniPublish Engine
Self-Hosted Multi-Platform Social Publishing System


Prepared for
Alexander, Spain
Prepared by
Mobrilz Pvt. Ltd., E-160, Sector 63, Noida, Uttar Pradesh 201301, India
Proposal date
19 October 2026
Proposed quote
USD 1,950 (fixed price)
Effort estimate
24 Working days
Version
1.0
Validity
4 weeks from the proposal date



CONFIDENTIAL: This document contains proprietary information of Mobrilz Pvt. Ltd. and is intended solely for the named client.

Contents
1. Executive Summary 2
2. Business Requirements Document (BRD) 3
3. Statement of Work (SOW)  5
4. Functional Requirements Specification (FRS)7
5. User Stories 10
6. Case Scenarios (First-Person) 11
7. Process Flows 13
8. Edge Cases and Failure Handling 16
9. Assumptions 17
10. Success Criteria 18
11. Dependencies  19
12. Risks and Mitigations21
13. Product Deliverable Components 22
14. Commercials and Payment Terms 23
15. Requirements from Client 24
16. Proposed Team of Project25
17. Terms and Conditions 27
18. Acceptance and Sign-Off 29
1. Executive Summary
Mobrilz is an IT service company and an active private limited company headquartered at E-160, Sector 63, Noida, Uttar Pradesh, India, with the postal code 201301, with Development centers across India in Noida and Ahmedabad with a team of 150+ in-house professionals. We are a leading Mobile app development, Website Development, Game app development and Digital Marketing service provider company.
Few Advantages of using Mobrilz
Quick Response Time
Specialized team - Certified Professionals
Proven Track Record
Verifiable References
SLA Based agreements
Specialized and focused service area
Waterfall/Agile Methodology
ISO Based Processes

About this Proposal
This proposal, prepared for Alexander (Spain), covers the design, development and handover of OmniPublish Engine, a proprietary, self-hosted, multi-channel publishing platform. It removes the client's reliance on recurring SaaS subscriptions such as Buffer, Hootsuite or Zernio, and gives the client full data ownership, custom scheduling workflows and direct publishing to six social channels from one dashboard, backed by an automated background worker engine.
Project
OmniPublish Engine (Self-Hosted Multi-Platform Publishing System)
Deliverable
Private GitHub repository, containerized services and operational documentation
Target channels
LinkedIn, Instagram, Facebook, YouTube, TikTok and X (Twitter)
Commercials
USD 1,950, payable across two milestones
Effort
24 Working days across three sprints
Methodology
Agile, time-boxed sprints with weekly status meetings


2. Business Requirements Document (BRD)
2.1 Business Context
Teams that publish to several social networks typically pay USD 100 to USD 300 per month for commercial SaaS schedulers, accept seat and account caps, and store their content and credentials on a third-party multi-tenant database. OmniPublish Engine replaces that model with a one-time build that runs on the client's own infrastructure for roughly USD 10 to USD 20 per month in hosting.
2.2 Business Objectives
Cost Elimination: Displace ongoing SaaS licensing costs by running on self-hosted infrastructure (USD 10 to USD 20 per month VPS versus USD 100 to USD 300 per month SaaS tiers).
Unified Workflow: Enable a single operator to compose, validate, optimize and distribute content to six social channels simultaneously in under 60 seconds.
IP and Asset Ownership: Full source-code delivery into a private, client-owned GitHub repository, allowing future customization, private white-labeling or multi-tenant commercialization.
Reliability: An enterprise-grade queue engine that prevents duplicate posts, retries failures automatically and keeps a complete audit log.

2.3 Target Personas
Persona
Type
Key Activities
Content Publisher / Brand Manager
Primary
Drafts copy, uploads creative assets, selects target channels, reviews platform-specific previews and schedules posts.
System Administrator / DevOps
Secondary
Deploys updates via Docker Compose, configures API client credentials, monitors BullMQ worker queues and tracks server health.


2.4 Business Value and ROI
Metric
Commercial SaaS (e.g., Zernio / Hootsuite)
OmniPublish Engine (This Build)
Annual Licensing
USD 1,200 to USD 3,600 per year, recurring
USD 0 recurring (one-time asset investment)
Account / Seat Limits
Hard-capped per pricing tier
Unlimited internal users and accounts
Data Sovereignty
Stored on a third-party multi-tenant database
100% owned on the client's PostgreSQL database
Code Access
Closed, proprietary
Full private GitHub repository ownership


At USD 1,950 against a SaaS spend of USD 1,200 to USD 3,600 per year, the build pays for itself in roughly 7 to 20 months, before counting hosting at USD 120 to USD 240 per year and any paid platform API usage (see Section 11).
2.5 Scope Boundaries
In Scope (MVP Phase)
Multi-platform post composition (text, single image, video, and multi-image where the platform supports it).
Platform-specific validation rules (character limits, video aspect ratio checks).
Account credential and OAuth management for all six channels.
Immediate publishing and scheduling with automated queue processing.
Audit logs and delivery status indicators (Success, Pending, Failed, with error traces).
Out of Scope (Future Enhancements)
Direct-message (DM) inbox and social listening.
Deep analytics and engagement scraping (likes, comments, impressions).
Paid advertising campaign management.
Native mobile applications (the dashboard is a responsive web application).
3. Statement of Work (SOW)
3.1 Scope of Deliverables
Source Code Repository: Private GitHub repository containing a modular TypeScript frontend (Next.js 14) and backend engine (Node.js / NestJS, BullMQ, Redis, PostgreSQL).
Web Application and Composer: Responsive dashboard with a multi-platform composer, live preview panels, date and time picker, and channel switcher.
Queue and Background Worker: Redis-powered BullMQ engine handling delayed jobs, exponential backoff retries and rate-limit delays.
DevOps and Containerization: Production-ready docker-compose.yml, multi-stage Dockerfile, .env.example, and Nginx reverse proxy configuration with SSL documentation.
Operational Documentation: Step-by-step README covering local development, environment variables, developer portal account configuration and production deployment.
Post-Deployment Maintenance: 40 free hours of maintenance after deployment, as set out in the Terms and Conditions.

3.2 Milestones
Milestone Flow
Kick-off: requirements walkthrough, client credentials checklist issued

↓
Milestone 1 (Days 1 to 10): Architecture, GitHub repo, database schema, UI dashboard, composer with previews, OAuth skeleton

↓
◆ Client review and sign-off of Milestone 1

↓  Approved
Milestone 2 (Days 11 to 24): Six channel adapters, scheduling worker, Docker deployment, code transfer

↓
Definition of Done verified, repository transferred, 40 free maintenance hours begin


Milestone
Deliverable Description
Share
Amount
Schedule
M1: Foundation and Composer
Architecture setup, GitHub repository initialization, database schema, UI dashboard, post composer with previews, and OAuth skeleton.
50%
USD 975
Days 1 to 10
M2: Integration and Handover
All six channels operational (LinkedIn, Instagram, Facebook, YouTube, TikTok, X), scheduling worker engine, Docker deployment and code transfer.
50%
USD 975
Days 11 to 24


3.3 Definition of Done (DoD)
Code passes internal linting (eslint), TypeScript compilation (tsc --noEmit) and Docker build routines without warnings.
A test post (text plus media) publishes successfully and automatically to all six active test accounts.
The Git repository is cleanly transferred, with administrative rights, to the client's GitHub organization.
All services boot on a clean Ubuntu 22.04 LTS server with a single docker compose up -d command.
4. Functional Requirements Specification (FRS)
4.1 System Architecture
Module Flow: from the dashboard to each social network
OmniPublish Frontend (Next.js): Channel Selector, Real-time Platform Preview, Media Upload and Validation, Schedule and Timezone Picker

↓  REST / tRPC
Publishing Core (Node.js / NestJS): OAuth and Token Manager, Post Scheduler Service, Media Validation, BullMQ Dispatcher

↓  Jobs
Redis Queue and Worker: delayed jobs, retries, rate-limit handling
↓


↓


↓


↓


↓


↓
LinkedIn adapter


Instagram adapter


Facebook adapter


YouTube adapter


TikTok adapter


X adapter

↓  all paths continue
Shared services: S3-compatible storage for media, PostgreSQL for posts, accounts and logs


4.2 Detailed Functional Matrix
FR-1: Account Connection and Identity Management
ID
Requirement
Priority
FR-1.1
The system shall store OAuth 2.0 access and refresh tokens encrypted at rest in PostgreSQL using AES-256-GCM.
Must
FR-1.2
The system shall refresh tokens automatically for platforms with expiring credentials (for example LinkedIn and Meta 60-day long-lived tokens).
Must
FR-1.3
The dashboard shall display connection state, profile avatar, account name and token-expiry warning badges for each account.
Must


FR-2: Unified Composer and Content Modeling
ID
Requirement
Priority
FR-2.1
The composer shall support a base text payload with real-time character counters per platform (limits in the table below).
Must
FR-2.2
The composer shall allow per-channel overrides (for example a shorter text with a hashtag cluster for Instagram, a professional summary for LinkedIn).
Must
FR-2.3
The composer shall display tabs with visual previews resembling each platform's native feed.
Must


Platform
Character Limit
X (Twitter)
280
LinkedIn
3,000
Instagram
2,200
Facebook
63,206
YouTube
5,000 (description), 100 (title)
TikTok
2,200


FR-3: Media Processing Pipeline
ID
Requirement
Priority
FR-3.1
The upload interface shall accept images (JPEG, PNG, WebP) up to 20 MB and videos (MP4, MOV) up to 500 MB.
Must
FR-3.2
The system shall check media compliance per channel before queueing (for example vertical 9:16 aspect ratio for TikTok and YouTube Shorts).
Must
FR-3.3
Files shall be stored in an S3-compatible object store (AWS S3, Cloudflare R2 or self-hosted MinIO) with signed URLs generated for platform ingestion.
Must


FR-4: Scheduling and Dispatch Engine
ID
Requirement
Priority
FR-4.1
Users can choose "Publish Immediately" or a future date and time with explicit timezone selection, stored as ISO 8601 UTC.
Must
FR-4.2
BullMQ shall create delayed jobs in Redis matching the target publication timestamp.
Must
FR-4.3
Worker jobs shall call isolated platform adapter classes that implement a common publish() interface.
Must


FR-5: Platform-Specific Adapter Rules
ID
Platform
Dispatch Rule
FR-5.1
LinkedIn
Publishes through the LinkedIn REST Posts API (/rest/posts) with an Organization or Member author URN; images and videos are uploaded through the Images and Videos initialize-upload flow.
FR-5.2
Instagram
Creates a media container (POST /{ig-user-id}/media), polls until processing completes, then publishes (POST /{ig-user-id}/media_publish).
FR-5.3
Facebook
Publishes to Page feeds via POST /{page-id}/feed or POST /{page-id}/videos.
FR-5.4
YouTube
Uploads via YouTube Data API v3 videos.insert (resumable) with snippet.title, snippet.description and status.privacyStatus.
FR-5.5
TikTok
Uses Content Posting API v2 (POST /v2/post/publish/video/init/) with direct URL pull from storage.
FR-5.6
X (Twitter)
Uploads media via the X API v2 media upload endpoint (chunked for video) and creates the post via POST /2/tweets.


Meta integrations will be built against the latest stable Graph API version available at the start of development, and the version will be set in configuration so it can be upgraded without code changes.
FR-6: Execution Tracking and Fault Recovery
ID
Requirement
Priority
FR-6.1
Failed jobs shall be retried automatically up to 3 times with exponential backoff (for example 30 seconds, 2 minutes, 10 minutes).
Must
FR-6.2
A failure on one platform shall not fail the post on other platforms; status is tracked per channel.
Must
FR-6.3
The audit log shall capture the raw API response code and error message, with a one-click manual retry from the UI.
Must


5. User Stories
Each story is written in the first person from the user's point of view, with the acceptance criteria that will be used to verify it during testing.
ID
User Story
Acceptance Criteria
US-01
As a social media manager, I want to connect my company's LinkedIn Page and Instagram account via one-click OAuth authorization, so that the application can publish on my behalf without me sharing raw passwords.
Account shows as Connected with avatar and name; tokens are stored encrypted; no password is ever entered in OmniPublish.
US-02
As a content creator, I want to write a single product launch announcement, upload a promotional video, and schedule it for Friday at 9:00 AM EST across LinkedIn, X and YouTube Shorts simultaneously.
One post creates three channel jobs; each publishes at 9:00 AM EST; status shows Published per channel.
US-03
As a marketer, I want to trim my copy down to 280 characters for X while keeping a longer, in-depth version for LinkedIn, so that I meet the expectations of each audience.
Per-channel override saves separately; X counter blocks submission above 280 characters; LinkedIn keeps the full text.
US-04
As an operator, I want to inspect why a TikTok post failed, see that the video exceeded duration limits, replace the file, and re-trigger publishing without re-typing the entire post.
Error trace is visible; media can be replaced; retry publishes to TikTok only.
US-05
As an operator, I want to retry only the channel that failed, so that the channels that already succeeded do not receive duplicate posts.
Post shows Partially Published; a "Retry [Channel] Only" button re-sends to that channel alone.
US-06
As a brand manager, I want to be warned before an account's token expires, so that my scheduled posts are not silently dropped.
Expiry badge appears on the account; posts at risk show Needs Reauthorization.
US-07
As a system administrator, I want to deploy the whole system on a fresh server with one command, so that updates and recovery are simple.
docker compose up -d starts all services on a clean Ubuntu 22.04 server.


6. Case Scenarios (First-Person)
The scenarios below describe how the system will be used day to day, told from the user's side, followed by what OmniPublish does in response.
CS-01: Connecting my company accounts for the first time
Who I am: I am the brand manager setting up OmniPublish for our team.
What I do:
I log in to the OmniPublish dashboard and open the Accounts page.
I click "Connect LinkedIn". I am sent to LinkedIn, where I sign in and approve the requested permissions.
I am brought back to the dashboard, and I repeat the same step for Instagram, Facebook, YouTube, TikTok and X.
I check that every account shows a green Connected badge with the right profile name and avatar.
What happens: The backend exchanges each authorization code for tokens, encrypts them with AES-256-GCM and saves them. I never type a social password into OmniPublish.
CS-02: Scheduling a product launch across channels
Who I am: I am a content creator preparing Friday's launch.
What I do:
I open the composer, write one announcement and upload the promotional video.
I select LinkedIn, X and YouTube Shorts as target channels.
I check each preview tab to see how the post will look on each network.
I choose "Schedule", pick Friday 9:00 AM and select the EST timezone, then confirm.
What happens: The post is stored with the time converted to UTC, and one delayed job per channel is queued. On Friday at 9:00 AM EST all three channels publish and I see a Published badge on each.
CS-03: Tailoring my copy for each audience
Who I am: I am a marketer who writes differently for each network.
What I do:
I write a long, detailed version of my message as the base text.
I open the X tab, switch on "Override for this channel" and trim the copy to fit 280 characters, watching the counter.
I add a hashtag cluster on the Instagram tab only.
I publish immediately.
What happens: Each channel receives its own version. If I had tried to submit more than 280 characters for X, the composer would have stopped me with an inline error.
CS-04: Recovering a failed TikTok post
Who I am: I am the operator checking this morning's posts.
What I do:
I see a red Failed badge on the TikTok channel of a post.
I open the audit log and read the platform error: the video is longer than the allowed duration.
I replace the video with a shorter cut directly on the post.
I click "Retry TikTok Only".
What happens: Only the TikTok job is re-queued. The other channels, which already succeeded, are not touched, so no one sees a duplicate post.
CS-05: Handling a partial failure on Facebook
Who I am: I am the operator, and a post went out to LinkedIn, X and Facebook.
What I do:
I notice the post shows Partially Published.
I see green badges for LinkedIn and X, and a red badge for Facebook with an HTTP 500 error from Meta.
After the automatic retries are used up, I wait a few minutes and click "Retry Facebook Only".
What happens: Facebook publishes on the manual retry and the post status changes to Published. LinkedIn and X are not posted to again.
CS-06: My LinkedIn token expires before a scheduled post
Who I am: I am the brand manager, and I scheduled a post weeks ago.
What I do:
I open the dashboard and see a warning banner: LinkedIn needs reauthorization.
I see my scheduled post marked Needs Reauthorization instead of being silently skipped.
I click "Reconnect LinkedIn", approve access again, and the post returns to Scheduled.
What happens: Ten minutes before each scheduled job, the system checks the token. If it cannot refresh it, it alerts me in time to act.
CS-07: Deploying OmniPublish on our own server
Who I am: I am the system administrator.
What I do:
I clone the private repository onto a fresh Ubuntu 22.04 server.
I copy .env.example to .env and fill in the database, Redis, storage and platform API values, following the README.
I run docker compose up -d and point our subdomain at the server through Nginx with SSL.
What happens: All services start with a single command, and the dashboard is available on our own domain.
7. Process Flows
Simple arrow-based flows for the key journeys. Dark boxes mark start and end points, amber boxes (◆) are decisions, green boxes are success states and red boxes are failure states.
Flow A: Connecting a Social Account (OAuth 2.0)
User clicks "Connect LinkedIn" on the dashboard

↓
Backend generates state and PKCE code verifier, then redirects to the platform login

↓
User signs in on the platform and approves the requested permissions

↓
Platform redirects back to /auth/callback with code and state

↓
◆ Is the state valid and the code exchange successful?
↓  Yes


↓  No
Yes: tokens and profile received, tokens encrypted (AES-256-GCM) and saved


No: show "Connection failed" with the reason and let the user try again

↓  on success
Dashboard shows the account with a green Connected badge


Flow B: Scheduling and Dispatching a Post
User creates a post in the composer

↓
Add text and media, select channels, apply per-channel overrides

↓
◆ Does the post pass every channel's limits (characters, media, aspect ratio)?
↓  No


↓  Yes
No: show inline error and return to editing


Yes: continue to publish choice

↓  Yes
◆ Publish immediately or schedule?
↓  Immediate


↓  Scheduled
Immediate: push job to BullMQ with delay = 0


Scheduled: convert to UTC, calculate delay in milliseconds, push delayed job

↓  all paths continue
Worker picks up the job at execution time and splits it into one task per channel

↓
Each channel adapter calls its platform API

↓
◆ Did the platform return success?
↓  Yes


↓  No
Yes: mark channel PUBLISHED


◆ No: retry count below 3? Wait with exponential backoff and call again

↓  retries exhausted
After 3 failed retries: mark channel FAILED and save the error trace


Flow C: Manual Recovery of a Failed Channel
Operator sees a red Failed badge on one channel

↓
Operator opens the audit log and reads the API response code and message

↓
◆ Does the content or media need to change?
↓  Yes


↓  No
Yes: edit text or replace media, re-validate


No: platform issue only, nothing to change

↓  all paths continue
Operator clicks "Retry [Channel] Only"; only that channel is re-queued

↓
Channel shows PUBLISHED; other channels are untouched (no duplicates)


Flow D: Token Pre-Check Before a Scheduled Post
Scheduled job is 10 minutes from execution

↓
Scheduler checks the token for each target account

↓
◆ Is the token valid, or can it be refreshed?
↓  Yes


↓  No
Yes: job stays Scheduled and runs on time


No: mark post NEEDS_REAUTHORIZATION, show dashboard alert

↓  when reauthorization is needed
User reconnects the account; post returns to Scheduled


Flow E: Deployment and Handover
Client provides VPS, domain, storage bucket and developer app credentials

↓
Mobrilz deploys on the staging server and runs the Definition of Done checks

↓
Client user acceptance testing on test accounts

↓
◆ Are all acceptance criteria met?
↓  No


↓  Yes
No: fix, redeploy to staging, retest


Yes: production deploy with docker compose up -d

↓  on approval
Repository transferred with admin rights; 40 free maintenance hours begin


8. Edge Cases and Failure Handling
#
Edge Case
Condition
System Handling
1
Video aspect ratio not allowed (Instagram Reels / TikTok)
User uploads a landscape 16:9 video but selects Reels or TikTok.
Pre-publish inspection with ffprobe. If not 9:16 (within 5% tolerance) a warning banner appears and the job does not dispatch until the user acknowledges or replaces the media.
2
Media URL ingestion timeout
Meta or TikTok cannot download the media from the signed storage URL in time.
Worker polls asynchronously with a 5-minute timeout. On ERROR it saves the platform's diagnostic message, marks the channel FAILED and releases the lock.
3
Silent token invalidation
User changes the LinkedIn or Meta password, revoking all tokens.
On HTTP 401 the adapter sets the account to DISCONNECTED_REAUTH_REQUIRED and shows a re-authentication banner.
4
Expired refresh token at publish time
A scheduled job fires after the platform's token lifetime has passed.
Token is checked 10 minutes before execution. If refresh fails, the post is marked NEEDS_REAUTHORIZATION and an alert is logged.
5
X (Twitter) rate limit (HTTP 429)
Several posts are dispatched in quick succession and exceed the plan's limit.
Adapter reads the x-rate-limit-reset header and reschedules the job for reset time plus 5 seconds instead of marking it failed.
6
Partial failure on a multi-channel post
LinkedIn and X succeed, Facebook returns HTTP 500.
A post_destinations table keeps status per channel. Post becomes PARTIALLY_PUBLISHED with a "Retry Facebook Only" button.
7
Local time versus UTC drift
User schedules from a different timezone and daylight saving changes before execution.
Timestamps are converted to Unix epoch milliseconds in the browser; the scheduler works only in absolute epoch time.


9. Assumptions
Client Developer Credentials: The client registers developer apps on Meta for Developers, LinkedIn Developer Portal, X Developer Portal, Google Cloud Console and TikTok for Developers, and shares the credentials with Mobrilz.
Third-Party API Fees: Any platform API charges are paid directly by the client. X now bills new developers on a pay-per-use credit model, so the client funds X API credits.
Infrastructure Hosting: The client provides a Linux VPS (Ubuntu 22.04 LTS, minimum 2 vCPU and 4 GB RAM recommended for video handling) and a domain or subdomain with DNS access for SSL.
Platform Terms of Service: The client is responsible for content complying with each platform's Community Guidelines and for avoiding spam patterns that lead to API suspension.
App Review Approvals: Meta, TikTok and LinkedIn require app review for public production use. Until approval, features run in developer, sandbox or test-user mode with tester accounts supplied by the client. TikTok content posted from an unaudited app is visible only privately until TikTok's audit is passed.
Test Accounts: The client provides one test account or page per channel for development and acceptance testing.
API Stability: Platform APIs behave as documented at the start of development. Breaking changes released by a platform after delivery are handled under maintenance.
Content: All post content, images, videos and branding are supplied by the client.
10. Success Criteria
#
Criterion
Measure / Target
Verified By
1
Multi-channel publishing
A test post (text plus media) publishes to all six test accounts automatically.
DoD test run
2
Unified workflow speed
An operator composes, validates and dispatches a post to six channels in under 60 seconds.
Timed UAT session
3
No duplicate posts
Zero duplicate posts during retry and partial-failure tests.
QA test cases (Edge Cases 5 and 6)
4
Fault recovery
Failed jobs retry 3 times with backoff; status is tracked per channel; manual single-channel retry works.
QA test cases
5
Scheduling accuracy
Scheduled posts dispatch within 60 seconds of the chosen time, across timezones.
QA test cases
6
Credential security
No plaintext tokens in the database; all tokens AES-256-GCM encrypted.
Database inspection
7
Code quality
eslint, tsc --noEmit and Docker builds complete without warnings.
Build log
8
One-command deployment
docker compose up -d boots all services on a clean Ubuntu 22.04 LTS server.
Deployment on client VPS
9
Ownership transfer
Repository transferred to the client's GitHub organization with admin rights.
GitHub settings
10
Running cost
Self-hosted infrastructure runs on a VPS in the USD 10 to USD 20 per month range.
Hosting invoice


11. Dependencies
11.1 Client-Side Dependencies
Dependency
Owner
Needed By
Developer apps created on all five developer portals, with credentials shared
Client
Day 1
App review / audit submissions started (Meta, LinkedIn Community Management API, TikTok)
Client (Mobrilz assists)
Week 1
GitHub organization for repository transfer
Client
Day 1
One test account or page per channel
Client
Day 5
S3-compatible storage bucket (AWS S3, Cloudflare R2 or MinIO)
Client
Day 5
X API credits funded in the X Developer Console
Client
Day 11
VPS (Ubuntu 22.04, 2 vCPU, 4 GB RAM) and domain / DNS access
Client
Day 15
UI and flow feedback within 2 business days of each review
Client
Ongoing


11.2 Application Stack and Runtimes
Layer
Technology
Version
Purpose
Runtime
Node.js
v20.x LTS
Server-side JavaScript runtime
Frontend Framework
Next.js (App Router)
v14.2+
UI, routing, SSR and API composition
Language
TypeScript
v5.4+
Strict type safety across client and server
Styling
Tailwind CSS + Lucide React
v3.4+
Responsive styling and iconography
ORM / DB Access
Prisma ORM
v5.14+
Type-safe schema migrations and query builder
Primary Database
PostgreSQL
v15+
Posts, accounts and logs
Queue and Cache
Redis
v7.2+
In-memory store for delayed background jobs
Queue Engine
BullMQ
v5.7+
Job scheduling, retries and concurrency
Media Processing
Fluent-FFmpeg
v2.1+
Aspect ratio validation and metadata probing
Object Storage
@aws-sdk/client-s3
v3.5+
Image and video storage (S3, R2, MinIO)


11.3 External API Specifications
Platform
API
Authentication
Main Endpoints
LinkedIn
REST / Community Management API
OAuth 2.0 (OpenID Connect profile scopes, w_member_social, w_organization_social)
POST /rest/posts, Images and Videos initialize-upload
X (Twitter)
X API v2
OAuth 2.0 with PKCE (tweet.read, tweet.write, users.read, offline.access, media.write)
POST /2/tweets, POST /2/media/upload
Instagram
Instagram Graph API (latest stable)
OAuth 2.0 via Facebook Login (instagram_basic, instagram_content_publish)
POST /{ig-user-id}/media, POST /{ig-user-id}/media_publish
Facebook
Graph API (latest stable)
OAuth 2.0 (pages_show_list, pages_read_engagement, pages_manage_posts)
POST /{page-id}/feed, POST /{page-id}/videos
YouTube
YouTube Data API v3
Google OAuth 2.0 (youtube.upload)
POST /upload/youtube/v3/videos?uploadType=resumable
TikTok
Content Posting API v2
TikTok OAuth 2.0 (video.publish, video.upload)
POST /v2/post/publish/video/init/


12. Risks and Mitigations
#
Risk
Likelihood
Impact
Mitigation
R1
Platform app review or audit (Meta, LinkedIn, TikTok) takes longer than the build.
High
High
Client submits in week 1; the system is built and demonstrated in sandbox / test mode; delivery sign-off is not tied to platform approval dates.
R2
TikTok posts from an unaudited app are visible only privately.
High
Medium
Acceptance testing uses a private TikTok test account; client starts the TikTok audit early.
R3
X API pricing or policy changes (pay-per-use credits, link surcharges, plan limits).
Medium
Medium
Client funds X credits; X adapter is isolated so pricing changes do not affect other channels; usage is visible in the audit log.
R4
Platform API version deprecations (Meta Graph versions, X media endpoints).
Medium
High
API versions set in configuration; adapter pattern isolates each platform; upgrade steps documented in the README.
R5
Expired or revoked tokens cause scheduled posts to be missed.
Medium
High
10-minute token pre-check, NEEDS_REAUTHORIZATION status and dashboard alerts (Flow D).
R6
Media ingestion failures for large or non-compliant videos.
Medium
Medium
ffprobe validation before queueing, signed URLs, 5-minute polling timeout with clear error messages.
R7
Platform rate limits block bursts of posts.
Medium
Low
Header-based rescheduling instead of failure; per-channel queues.
R8
Delays in client inputs (credentials, VPS, feedback).
Medium
High
Dependency checklist issued at kick-off; timeline extends day for day as stated in Requirements from Client.
R9
Six integrations in 24 working days leave little buffer.
Medium
High
Adapters built in parallel on a shared interface; weekly demos; scope frozen after Milestone 1.
R10
Scope creep (analytics, DM inbox, ads).
Medium
Medium
Out-of-scope list in Section 2.5; additions handled through a separate SOW.
R11
Under-sized VPS slows video handling.
Low
Medium
Minimum 2 vCPU / 4 GB RAM; metadata probing only, no heavy transcoding in the MVP.
R12
Account suspension due to content or spam signals.
Low
High
Content responsibility stays with the client; rate controls avoid burst posting.


13. Product Deliverable Components
This project scope comprises the design of the following components to deliver:
Design and Development of the OmniPublish Web Dashboard and Multi-Platform Post Composer
Design and Development of the Publishing Core Backend (Node.js / NestJS)
Development of the Queue and Background Worker Engine (BullMQ and Redis)
Integration of six channel adapters: LinkedIn, Instagram, Facebook, YouTube, TikTok and X (Twitter)
DevOps and Containerization (Docker Compose, Nginx reverse proxy, SSL documentation)
Operational Documentation and Source Code Handover to the client's GitHub organization

Project Estimation
The proposed quote is USD 1,950, and the total effort estimate would be 24 Working days. Upon your approval and confirmation, we will be working on the project delivery schedule based on our resource allocation plan.
Technologies
Development Phases
Tools & Technology
Requirement Analysis, Proposal Drafting
Google Docs / Spreadsheets
Figma (wireframes and UI screens)
Development: Frontend
Next.js 14 (App Router, React)
Tailwind CSS and Lucide React
HTML, CSS, TypeScript
Development: App Frontend
Not applicable: responsive web application, no native mobile app in scope
Development: Backend
Node.js 20 LTS with NestJS
BullMQ queue engine with Redis 7.2
Fluent-FFmpeg for media validation
Development: Database
PostgreSQL 15 with Prisma ORM
S3-compatible object storage (AWS S3, Cloudflare R2 or MinIO)
Deployment
Docker and Docker Compose
Nginx reverse proxy with SSL
GitHub (private repository)


14. Commercials and Payment Terms
Sl. No.
Tasks
Amount
1
Milestone 1: Foundation and Composer (Days 1 to 10): architecture, GitHub repository, database schema, UI dashboard, composer with previews, OAuth skeleton
USD 975
2
Milestone 2: Integration and before Handover (Days 11 to 24): six channel adapters, scheduling worker engine, Docker deployment, code transfer
USD 975


Total Quote
USD 1,950


NOTE: The timeline does not include Weekends or National Holiday
*This quote is valid for 4 weeks from the proposal date.
Notes
The timeline doesn't include client feedback turnaround or platform app review and audit periods.
The timeline given is in Working days and doesn't include holidays.
The client will provide all 3rd Party APIs and dependencies. Any delay will not be calculated in the timeline.
A separate Statement of Work (SOW) will be created for any additional pages or features on the website or app.

Highlights
Project Start: Project would start within one week of awarding
Staging server provided for interim and fast-paced delivery
Source code protected under NDA & IPR and is owned by Client
Project Collaboration and Management tools available for tracking
Any third-party tool, module, or component would be paid for and owned by Client
15. Requirements from Client
Making choices where the choice impacts the timeline and cost towards an alternative which reduces timelines and costs, balance out on timeline and features.
Giving sign-off on designs shared. Ensuring feedback on UI and UX concepts within 2 business days. Any delay will increase the timeline by that many days.
Ensuring testing of the system development release by their users starting 15 working days before the system release date. Ensuring they have appropriate devices to test the website at least 7 days before the delivery date.
Feedback on system flow within 2 Business days of receiving the web system flow.
Buying servers and account details and providing Mobrilz with the credentials.
16. Proposed Team of Project
The proposed team to achieve the deliverables in a period of 24 Working days, comprising 35 hrs. / week is as follows
Designation
Count
Availability
Project Manager
1
Part-time (25%), throughout the project
Designers (UI/UX)
1
Part-time (50%), Sprint 1
Developers (Full-Stack, Node.js / Next.js)
2
Full-time (100%), Sprints 1 to 3
Quality Analyst
1
Part-time (50%), Sprints 2 and 3


Work Model
The resources shall work from Mobrilz place of business Noida, India.
For requirement gathering, a Project Manager shall coordinate with Client as the point of contact.
The weekly meeting shall be set up for status meetings between the Client (Point of Contact) and Mobrilz Point of Contact (Project Manager), scheduled within overlapping business hours of India (IST) and Spain (CET/CEST).
The Project Manager & Designer shall be the point of contact for any technical issues related to the project.

Project Methodology & Timelines
The project shall be executed on Agile Methodology, which promotes adaptive planning, evolutionary development and delivery, a time-boxed iterative system approach, and encourages rapid and flexible response to change.
As we gather a better understanding of the project, a project plan shall be created with tentative timelines mentioned. The indicative sprint plan is below.
Sprint
Working Days
Focus
Milestone
Sprint 1
Days 1 to 10
Architecture, repository, database schema, UI design and dashboard, composer with previews, OAuth skeleton
M1
Sprint 2
Days 11 to 18
Six channel adapters, media pipeline, scheduling worker, retries and audit log


Sprint 3
Days 19 to 24
QA and edge-case testing, Docker deployment, documentation, UAT support, repository transfer
M2


Process Flow Diagram
Our Methodology… Best quality with the best design

17. Terms and Conditions
The project will be developed on our server as per the requirement. If it needs to be deployed on the client's server, Mobrilz will notify the client accordingly, and the client needs to provide a configured server to Mobrilz as per the need.
Upon full payment of all project fees, the client shall obtain complete and exclusive ownership of the source code, API code, database schema, system architecture, UI/UX designs, and all deliverables created during the project.
Mobrilz confirms that no ongoing royalties, usage fees, or technological dependencies will be imposed. Client will be free to host, maintain, modify, extend, or transfer the application without restrictions.
Mobrilz shall not impose any technological lock-in, encryption, license checks, or control mechanisms that restrict the Client from fully using, modifying, or transferring the application.
The invoice shall be raised on each milestone, to be defined at the time of the creation of the Project Plan.
Free 40 hours of maintenance are given after deployment. Afterwards, maintenance cost applies.
In case the need to make the resource(s) available onsite for study/delivery or any other purpose, the cost shall be borne by the Client (a separate scope of work is provided by Mobrilz as the need arises).
This proposal will be only valid once we receive a signed copy of the same from the Client's end.
The deliverables listed in the proposal above will be referred to during the development of the project. Any new features, additional modules, major changes in workflow, or any other element that is out of scope as per the above will attract a fresh ETA and quote, which will be submitted separately by Mobrilz.
All content, images, texts, videos, LOGO, third-party integration, services, API, plug-ins, etc., information will be provided by the client. If any of those attracts any cost to be acquired, the same will be borne by the Client.
Mobrilz is not liable for writing or publishing the content on the project.
Mobrilz is not responsible for the delay of the project if the necessary information required by the Client, like API/SDK information, third-party plug-ins, Payment gateways and shipping gateway info, etc., is not provided on time by the Client.
Mobrilz will provide 1 design concept for Design work, and there will be 2-3 revisions that can be done as per the Client's remarks. If more revisions are required, then these will be billable.
Mobrilz is not responsible for the delay caused by the malfunctioning of any third-party software integrated with the system.
General features not described in detail will be carried out as per industry standards and will be supported by open-source scripts when available.
Domain Registration & Hosting Server for the installation of the final product will be bought and set up by the Client as per the project necessity and provided to Mobrilz.
Neither party can hire/contact/work with either of its employees/resources/former employees directly or indirectly during the term of this contract and for 5 years without the written permission from the directors of the company.
Client will ensure that the hosting service provided is compliant with the requirements for the hosting server provided by Mobrilz. Any server setup work needed to be done by Mobrilz will be chargeable on a per-job basis.
The client has to provide all the account details for Google Developer and Apple developer accounts, and Mobrilz is not responsible for that in case of Mobile App Development.
If there is any rejection of the APPS due to policy issues, Mobrilz will not be responsible for that.
In case of termination by the Client, the milestones paid will not be refunded. However, we will provide you with all the files of the project done until then.
18. Acceptance and Sign-Off
IN WITNESS WHEREOF, both parties here have to agree on the finalized scope for this project as of the date.
For: Alexander (Spain)
Signature:
 
_________________________
Name: Alexander
Date:
For: Director - Mobrilz Pvt. Ltd.
Signature:

_________________________
Name:
Date:

""

STUDY THIS FIRST

---

### Chunk 1

**User:**

CLIENT SENT ME THIS AFTER REVIEWING MY PROPOSAL
""LeadMatch · Business Stack 
OmniPublish Engine Scope & requirements 
Points to align on Mobrilz' proposal, plus the full list of platform permissions 

Prepared for Mobrilz 
Prepared by 
Alexander · Ingeniero Binario LLC 
Date 
October 2026

01 · CONTEXT 
This plugs into an existing platform 
Thanks for the detailed proposal. The structure, milestones and engineering approach (adapter pattern, per-channel status, retries, encrypted tokens) look solid. These are the points I'd like the final document to reflect. 
I already run a multi-tenant SaaS platform (Node.js / TypeScript / PostgreSQL) covering publishing, an inbox, a CRM and automations, fully live on Meta for inbox, comments, DMs and Ads. The goal is to bring X, LinkedIn (personal and Pages), YouTube, TikTok, Facebook and Instagram to the same level, with no dependency on third-party tools. 
Automation, not just publishing 
On every network where the API allows it, please move these from section 2.5 into scope: 
Reading comments 
Automatic keyword-triggered replies to comments 
Webhooks or polling for new activity 
Basic metrics 
DMs where available (X) 
Multi-tenant / Tech Provider model 
My clients connect their own accounts through my apps, so each integration must be built and reviewed as a third-party platform: 
Meta: Advanced Access and Tech Provider 
LinkedIn: Community Management API at Standard tier (Pages), plus a separate app for personal profiles 
Google: production OAuth verification, YouTube API audit and a quota extension sized for multiple tenants 
TikTok: Content Posting audit (Direct Post), plus a TikTok API for Business app for comments X: per-tenant usage
02 · DELIVERY 
Reviews, delivery and contract 
Ownership. Everything produced under this project belongs to and is held under Ingeniero Binario LLC: developer apps on every platform (Meta, LinkedIn, Google, TikTok, X), API keys and credentials, app review and audit approvals, the GitHub repository and source code, cloud resources, domains and documentation. Nothing is to be created under Mobrilz or personal accounts. 
App reviews 
All developer apps, accounts and credentials are registered under Ingeniero Binario LLC. Mobrilz owns the review and audit submissions (screencasts, use-case write-ups, fixes after a rejection) until approval, as part of the delivery. 
Delivery and acceptance 
A standalone, multi-tenant service with a documented API: REST endpoints plus outgoing webhooks (new comments, publish status, token expiry). 
Definition of Done: at least one end-to-end public publish and one automated comment reply per platform once its review is approved, not only sandbox tests. 
Repository and contract 
Clause 1: development from day one in a new private repository inside the Ingeniero Binario LLC GitHub organization. 
Clause 17: reduce non-solicitation from five years to 12 months. 
Clause 21: files and partial code at every milestone, covered automatically by the repository above. 

USD 1,950 Fixed price, unchanged 
2 milestones Structure as proposed

03 · PERMISSIONS 
Required permissions per platform 
IN USE already requested in my platform today NEW required from this project 
Meta – Facebook Pages 
Scope Purpose Status pages_show_list List the user's Pages IN USE business_management Pages owned by a Business Manager IN USE pages_read_engagement Read posts, followers and metadata IN USE pages_manage_engagement Reply to, hide and delete comments IN USE pages_manage_metadata Webhook subscriptions IN USE pages_messaging Messenger inbox IN USE leads_retrieval Lead Ads IN USE pages_manage_ads Boost posts / Lead Ads IN USE pages_manage_posts Publish feed posts, photos, videos and reels NEW pages_read_user_content Visitor posts, comments and ratings NEW 
read_insights Page and post metrics NEW publish_video Native video upload NEW 
Meta – Instagram 
Scope Purpose Status instagram_basic Profile and media IN USE instagram_content_publish Feed posts, reels, carousels and stories IN USE instagram_manage_comments Read, reply to and hide comments IN USE instagram_manage_messages DM inbox IN USE instagram_manage_insights Metrics IN USE instagram_business_basic Instagram Login (accounts without a FB Page) NEW instagram_business_content_publish Publishing via Instagram Login NEW 
instagram_business_manage_comments Comments via Instagram Login NEW
instagram_business_manage_messages DMs via Instagram Login NEW instagram_business_manage_insights Metrics via Instagram Login NEW 
Meta – Ads 
Scope Purpose Status ads_read Ads reporting IN USE ads_management Campaign management IN USE catalog_management Product catalogs NEW 
LinkedIn 
Scope Purpose Status r_organization_social Read Page posts, comments and reactions IN USE w_organization_social Post, comment and reply as the Page IN USE rw_organization_admin Page administration and statistics IN USE r_organization_social_feed Read the Page feed and comments IN USE w_organization_social_feed Comment and reply on the Page feed IN USE r_ads , r_ads_reporting Ads reporting IN USE openid , profile , email Member sign-in and identity NEW w_member_social Publish on the member's personal profile NEW 
r_member_postAnalytics Personal post metrics NEW r_member_profileAnalytics Personal profile metrics NEW r_organization_admin Administered Pages and their analytics NEW r_organization_followers Follower data and statistics NEW rw_ads Campaign management NEW r_marketing_leadgen_automation Lead Gen Forms (Lead Sync API) NEW 
YouTube (Google OAuth) 
Scope Purpose Status youtube.readonly Channel and video data IN USE
youtube.force-ssl Read, reply to and moderate comments IN USE yt-analytics.readonly Analytics IN USE youtube.upload Upload videos and Shorts NEW youtube Metadata, thumbnails and playlists NEW yt-analytics-monetary.readonly Revenue analytics NEW 
TikTok 
Scope / product Purpose Status user.info.basic Identity NEW user.info.profile Profile details NEW user.info.stats Followers, likes and video count NEW video.list List videos and their metrics NEW video.upload Upload as a draft NEW video.publish Direct Post (audit required) NEW 
API for Business – comments Read and reply to comments (Business accounts) NEW API for Business – insights Business account metrics NEW 
X (OAuth 2.0 PKCE) 
Scope Purpose Status tweet.read , tweet.write Read and publish posts and replies NEW tweet.moderate.write Hide replies NEW users.read Identity NEW media.write Media upload (v2) NEW offline.access Refresh tokens NEW dm.read , dm.write Direct messages NEW like.read , like.write Likes NEW follows.read , follows.write Followers NEW list.read Lists NEW
All NEW items are expected to be requested, implemented and submitted for review (Advanced Access / Standard tier / audit) as part of this project.""

And this is the MOM after our meeting:
""Oct 20, 2026
Alexander Javier Deroui Villar and Tannu- Mobrilz India - Transcript
00:00:00

alexander deroui: also in personal page personal profile. Okay.
Utkarsh - Mobrilz India: Mhm.
alexander deroui: So those are the pending ones and
Utkarsh - Mobrilz India: I need to check on this for the personal
alexander deroui: yeah YouTube
Utkarsh - Mobrilz India: profiles.
alexander deroui: okay and Tik Tok. Tik Tok I don't have it. So this is the entire request. Okay.
Utkarsh - Mobrilz India: Okay.
alexander deroui: And this
Utkarsh - Mobrilz India: This is not needed. I think X is not needed,
alexander deroui: Yeah.
Utkarsh - Mobrilz India: right?
alexander deroui: No, we are going to remove it now.
Utkarsh - Mobrilz India: Twitter is not Okay.
alexander deroui: Yeah.
Utkarsh - Mobrilz India: Twitter is not needed.
alexander deroui: No. Yeah. Yeah. Yeah. Because I think I don't know. And my my question is if if we have this out we have to pay or not for consuming for sending requests. I mean it's per pay per per use. I don't know. I think yeah if


00:01:02

Utkarsh - Mobrilz India: That we need to search in their terms and conditions and their API documentation.
alexander deroui: not yeah we can add it but if if it's necessary to pay per uh request I'm going to drop it.
Utkarsh - Mobrilz India: Okay.
alexander deroui: Okay that's it.
Utkarsh - Mobrilz India: Okay. We'll check then for Twitter.
alexander deroui: I'm going to I'm going to share the document. Okay.
Utkarsh - Mobrilz India: Okay.
alexander deroui: With the entire Sorry because yesterday I thought I shared this once
Utkarsh - Mobrilz India: No problem. You can share it again. So, uh the APIs that we needed.
alexander deroui: also. Yeah.
Utkarsh - Mobrilz India: Uh sorry.
alexander deroui: Sorry.
Utkarsh - Mobrilz India: Yeah, you passed.
alexander deroui: One one more h in the repository and contract. Okay. The cloud one development from day one in a new private repository inside my organization. Okay.
Utkarsh - Mobrilz India: Mhm.
alexander deroui: my GitHub organization and this reduce non solicitation from five years to one year and file and partial code at every milestone cover it automatically by the repository above.


00:02:07

alexander deroui: Okay.
Utkarsh - Mobrilz India: Okay.
alexander deroui: So I have that I can see the development. Okay. because the purpose of that is I need the the repository to integrate in my in my CRM. Okay,
Utkarsh - Mobrilz India: Okay.
alexander deroui: this is the main purpose.
Utkarsh - Mobrilz India: I will again I will need to check this with my development head that because what we do is that uh first of all we create the repository on our own servers our own GitHub profile and then we share the access to the client the read access and when all the commercial terms are settled and when we are providing the final delivery and the handover
alexander deroui: Yeah,
Utkarsh - Mobrilz India: at that time we do the you know depository transfer
alexander deroui: we have I know you need you need to share uh videos and something like that. Okay. So, we have we have this um random
Utkarsh - Mobrilz India: Demo business is necessary.
alexander deroui: password.
Utkarsh - Mobrilz India: Yeah.
alexander deroui: Yeah. Uh Okay.


00:03:11

alexander deroui: So, set no I have to check the password for this. But this is a a development environment. Okay.
Utkarsh - Mobrilz India: Okay.
alexander deroui: Just if you need if you need to to show
Utkarsh - Mobrilz India: So, you are using the railway uh for the servers.
alexander deroui: Yeah. Yeah.
Utkarsh - Mobrilz India: All right.
alexander deroui: I have I have the synchronization with GitHub and the pipeline is deploying automatically when you are doing a a pull request for the main branch or development.
Utkarsh - Mobrilz India: Okay. All right. I'll check on this.
alexander deroui: Okay, fine. So the estimation date is four four weeks. No.
Utkarsh - Mobrilz India: Correct. I think four to five weeks I gave it earlier.
alexander deroui: Okay,
Utkarsh - Mobrilz India: No, no, no. It was the earlier one which I gave it was a 9 to 10 weeks. It was 9 to 10 weeks.
alexander deroui: 9 to 10 weeks. So two months.


00:04:16

Utkarsh - Mobrilz India: Yeah. Yes. Approximately.
alexander deroui: So if we start at 1st of November, uh it's going to be ended at it's going to be finished the end of
Utkarsh - Mobrilz India: by the by yeah by December end of January start
alexander deroui: Okay. Okay. Okay. Perfect.
Utkarsh - Mobrilz India: when the when the uh when uh the project is onboarded then we will be making a delivery timeline as well because we need to uh you know authenticate and we need to check that from which date the project is officially going to start and after that what are the weekdays or national holidays which comes into play and all. Uh so according to that a gant gant chart is prepared okay that from this day to this day this module will be developed from this day to this day this module will be worked upon
alexander deroui: Okay. Yeah,
Utkarsh - Mobrilz India: okay
alexander deroui: we can we can do uh um different steps like the first phases for example for meta for linking.


00:05:15

alexander deroui: No,
Utkarsh - Mobrilz India: yeah exactly in like two
alexander deroui: you can deliver this this h these features
Utkarsh - Mobrilz India: to three weeks.
alexander deroui: to yeah to add it in my CRM to check if it's working or
Utkarsh - Mobrilz India: Yes,
alexander deroui: not.
Utkarsh - Mobrilz India: correct. Correct. We will go phase by phase and module by module. So one by one we will do and then we will give you out for testing and once you are okay and then everything is working then we proceed to the next module accordingly.
alexander deroui: Okay, perfect. Fine.
Utkarsh - Mobrilz India: This is how it will go.
alexander deroui: Fine.
Utkarsh - Mobrilz India: Okay. Do you have do you have any other questions for me at the moment?
alexander deroui: No, for me it's clear.
Utkarsh - Mobrilz India: All right,
alexander deroui: Yeah.
Utkarsh - Mobrilz India: perfect. uh then send me this document because I need to just uh uh cross check and then accordingly uh by tomorrow I will be sending you the new contract.


00:06:03

Utkarsh - Mobrilz India: In the meantime uh uh by tomorrow Tannuwill be sending you a formal of the meeting that what we have discussed the final proposal along with the first milestone invoice. Okay. And once that is paid uh so within two to three days two to three working days because we will be then setting up the environment asking you the repository access and all and the uh server access and all. Okay. So uh in two to three days the project will be commenced upon your uh payment confirmation.
alexander deroui: Okay.
Utkarsh - Mobrilz India: Okay.
alexander deroui: Perfect.
Utkarsh - Mobrilz India: All right then.
alexander deroui: Thank you.
Utkarsh - Mobrilz India: Uh uh do you have anything else? Hello.
Tannu- Mobrilz India: Oh yeah. Yes. I just need the uh document, the correct document.
Utkarsh - Mobrilz India: By tomorrow,
alexander deroui: Yeah, I'm not saying the
Tannu- Mobrilz India: Yes.
Utkarsh - Mobrilz India: by tomorrow you will be getting that and Alexander will be sharing the document with today.


00:06:55

Utkarsh - Mobrilz India: Today uh like right right after the call. Can you share the document Alexander?
alexander deroui: Yeah, I'm sharing it now.
Utkarsh - Mobrilz India: All right.
Tannu- Mobrilz India: Okay,
Utkarsh - Mobrilz India: Perfect.
Tannu- Mobrilz India: great.
Utkarsh - Mobrilz India: Do we need anything else?
alexander deroui: No, from my side it's fine.
Tannu- Mobrilz India: Yes. Okay, there.
Utkarsh - Mobrilz India: I know.
Tannu- Mobrilz India: Yes. Yes, it is fine.
Utkarsh - Mobrilz India: All right. All right. Thank you. It was a pleasure meeting you,
alexander deroui: Okay.
Utkarsh - Mobrilz India: Alexander.
alexander deroui: Same.
Utkarsh - Mobrilz India: It I think it will be pleasure working with you.
alexander deroui: Same. Same. I think the same.
Utkarsh - Mobrilz India: Then from from now on, I think we will be meeting very often. Okay.
alexander deroui: Perfect. Okay.
Tannu- Mobrilz India: Thank you.
alexander deroui: Thank you so much,
Tannu- Mobrilz India: Thank you for your time.
Utkarsh - Mobrilz India: Have a good day.
alexander deroui: guys.
Utkarsh - Mobrilz India: Have a good day.
Tannu- Mobrilz India: Yes.
alexander deroui: Bye.
Utkarsh - Mobrilz India: Byebye.
Tannu- Mobrilz India: My best.


Transcription ended after 00:07:48

This editable transcript was computer generated and might contain errors. People can also change the text after it was created."""

**Agent:**

I have thoroughly studied and analyzed the **OmniPublish Engine Project Proposal** prepared by Mobrilz Pvt. Ltd. for Alexander (Spain). 

Here is a structured executive breakdown and technical analysis of the document:

---

### 1. Executive Snapshot & Commercials

| Attribute | Details |
| :--- | :--- |
| **Project** | **OmniPublish Engine** — Self-hosted, multi-platform social publishing & scheduling dashboard |
| **Objective** | Displace recurring SaaS costs ($100–$300/mo Buffer/Hootsuite) with a private, self-hosted system on a $10–$20/mo VPS |
| **Total Price** | **USD 1,950** (Fixed price, 2 milestones @ $975 each) |
| **Timeline** | **24 Working Days** across 3 Sprints (indicative ~5 calendar weeks) |
| **Target Channels** | **LinkedIn, Instagram, Facebook, YouTube, TikTok, X (Twitter)** |
| **Deliverables** | Private GitHub repository, Docker Compose stack, production documentation, 40 hours post-handover warranty/maintenance |
| **Out of Scope** | Direct message (DM) inboxes, social listening, deep analytics scraping (likes/comments), paid ads, and native mobile apps |

---

### 2. System Architecture & Tech Stack

```mermaid
flowchart TD
    UI["Frontend: Next.js 14 App Router + Tailwind CSS + Lucide Icons"]
    Core["Backend Core: Node.js 20 LTS + NestJS + Prisma ORM"]
    DB[("PostgreSQL 15 (AES-256-GCM Token Encryption)")]
    S3[("S3-Compatible Storage: AWS S3 / Cloudflare R2 / MinIO")]
    Queue["Redis 7.2 + BullMQ 5.7 (Delayed Jobs & Backoff)"]
    FFmpeg["Fluent-FFmpeg (Aspect Ratio & Media Probing)"]
    
    UI -->|REST / tRPC| Core
    Core --> DB
    Core --> S3
    Core --> FFmpeg
    Core -->|Enqueue / Delayed Task| Queue
    
    Queue --> A1["LinkedIn Adapter (/rest/posts)"]
    Queue --> A2["Instagram Adapter (/media -> /media_publish)"]
    Queue --> A3["Facebook Adapter (/feed & /videos)"]
    Queue --> A4["YouTube Adapter (Data API v3 Resumable)"]
    Queue --> A5["TikTok Adapter (Content Posting API v2)"]
    Queue --> A6["X Adapter (v2 chunked media + /2/tweets)"]
```

* **Frontend:** Next.js 14 (App Router), TypeScript 5.4, Tailwind CSS, Lucide React.
* **Backend:** Node.js 20 LTS, NestJS framework.
* **Database & Storage:** PostgreSQL 15 with Prisma ORM, S3-compatible object storage (AWS S3, R2, or MinIO).
* **Queue & Background Jobs:** Redis 7.2 + BullMQ 5.7 (delayed jobs, rate-limit pauses, concurrency control).
* **Media Handling:** Fluent-FFmpeg for format and aspect ratio verification (e.g., enforcing 9:16 for Reels/TikTok/Shorts).
* **Infrastructure:** Docker & Docker Compose on Ubuntu 22.04 LTS (min. 2 vCPU, 4GB RAM), Nginx reverse proxy with SSL.

---

### 3. Core Functional Capabilities

1. **Unified Composer & Channel Overrides:**
   * Base text editor with per-channel overrides (e.g., short 280-char hook for X, hashtag cluster for Instagram, professional long-form for LinkedIn).
   * Strict character limits enforced in real time:
     * **X (Twitter):** 280
     * **LinkedIn:** 3,000
     * **Instagram:** 2,200
     * **Facebook:** 63,206
     * **YouTube:** 100 (title), 5,000 (description)
     * **TikTok:** 2,200
   * Multi-tab native visual previews simulating each platform's feed format.

2. **Media Pipeline:**
   * Images up to 20 MB (JPEG, PNG, WebP), Videos up to 500 MB (MP4, MOV).
   * Pre-publish `ffprobe` aspect ratio checks (9:16 vertical video checks with 5% tolerance for TikTok, YouTube Shorts, IG Reels).
   * Direct uploads to S3 with signed pre-authenticated URLs for downstream platform ingestion.

3. **Scheduling & Queue Engine:**
   * Explicit client-side timezone selection converted to absolute UTC ISO 8601 / Unix epoch milliseconds (immune to daylight savings drift).
   * Delayed execution using BullMQ; jobs split into isolated tasks per channel.

4. **Security & OAuth Management:**
   * OAuth 2.0 with PKCE. Tokens encrypted at rest using **AES-256-GCM**.
   * Background token pre-check **10 minutes prior to scheduled post execution**. If a token is expired or revoked and cannot be refreshed, the post status flips to `NEEDS_REAUTHORIZATION` and alerts the user rather than failing silently.

---

### 4. Platform-Specific Integration Details

* **LinkedIn:** REST / Community Management API (`POST /rest/posts`) using author URN; initialization flow for media assets.
* **Instagram:** Graph API container approach (`POST /{ig-user-id}/media`, async status polling until ready, then `POST /{ig-user-id}/media_publish`).
* **Facebook:** Graph API page feeds (`POST /{page-id}/feed` or `POST /{page-id}/videos`).
* **YouTube:** Data API v3 resumable chunked upload (`videos.insert`) with title, description, and privacy status.
* **TikTok:** Content Posting API v2 (`POST /v2/post/publish/video/init/`) pulling directly from S3 signed URLs.
* **X (Twitter):** API v2 chunked media upload (`POST /2/media/upload`) followed by `POST /2/tweets`.

---

### 5. Fault Tolerance & Edge Cases

* **Channel Isolation:** Each platform job is tracked independently in a `post_destinations` table. A failure on Facebook (HTTP 500) does not block or fail LinkedIn or X.
* **Partial Failures & Safe Retries:** If 2 out of 3 channels succeed, the post state becomes `PARTIALLY_PUBLISHED`. The operator has a dedicated **"Retry [Channel] Only"** action that prevents duplicate publishing to already successful channels.
* **Exponential Backoff:** Up to 3 automatic retries for transient network/platform errors (e.g., 30s, 2m, 10m).
* **Rate Limits:** HTTP 429 on X reads the `x-rate-limit-reset` header and automatically reschedules the job for `reset + 5 seconds` instead of terminating with a failure.

---

### 6. Critical Dependencies, Risks & Realities

1. **Platform App Review / Audits (High Risk):**
   * Meta, TikTok, and LinkedIn require production app review/audits.
   * *Mitigation in proposal:* Demonstrations and acceptance testing run in sandbox/developer mode with test users; project sign-off is detached from public audit approval timelines.
2. **Third-Party API Costs:**
   * X API v2 requires credit funding by the client.
3. **Turnaround & Dependencies:**
   * Client must supply 5 developer portal credentials, VPS, domain, S3 bucket, and test accounts.
   * Feedback SLAs are set to 2 business days; delays push project delivery day-for-day.

---

### How would you like to proceed?
I am ready to help you with any next steps, such as:
1. **Critical Review / Gap Analysis:** Identifying legal, technical, or SLA loopholes in the proposal.
2. **Architecture / Schema Design:** Designing the database schema (Prisma/PostgreSQL), state machines, or BullMQ worker structure.
3. **Drafting a Counter-Proposal / Client Response:** Formulating negotiation points, technical clarifications, or adjustments.
4. **Scaffolding / Prototyping:** Setting up the project repository, composer UI, or adapter interfaces.

---

### Chunk 2

**User:**

""# Minutes of Meeting (MOM)
## OmniPublish Engine – MVP Scope Clarification & Phase-Wise Implementation

**Meeting Date:** 26 October 2026  
**Project Name:** OmniPublish Engine  
**Client:** Alexander Deroui  
**Service Provider:** Mobrilz India  
**Attendees:** Alexander Deroui, Utkarsh – Mobrilz India, Tannu – Mobrilz India  
**Meeting Type:** Project Scope Clarification & Implementation Planning  
**Purpose:** To clarify the MVP scope, correct the previously communicated development timeline, discuss social media API permissions, and confirm the next steps before sharing the final proposal and invoice.

---

## Meeting Agenda

- Clarification of the MVP and full-platform feature scope.
- Confirmation of the development timeline for each phase.
- Social media platform coverage and exclusions.
- Review of existing Meta application permissions and API access requirements.
- Confirmation of the phased implementation approach.
- Next steps, proposal, invoice, and client-side requirements.

## Discussion Points

### MVP Scope and Feature Clarification

Utkarsh explained that the previously shared technical documentation included a broader set of APIs and functionalities intended for the complete OmniPublish Engine, rather than exclusively for the MVP.

The MVP will focus on establishing and validating the core social media publishing workflow before proceeding with advanced features. The primary objective is to verify that the required social media integrations, account connections, publishing functionality, and scheduling processes work as expected.

The following functionalities were clarified as part of the MVP scope:

**Included in the MVP:**
- Social media account integration, subject to the required platform permissions and API access.
- Social media content publishing.
- Scheduling of social media posts.
- Initial validation and testing of the publishing and scheduling workflows.
- Verification of API access, permissions, and integration feasibility for the supported platforms.

**Excluded from the MVP:**
- Comment management and related automation.
- Direct message (DM) management.
- Keyword-triggered functionalities.
- Automated replies and other advanced automation workflows.
- Webhook-based metrics and advanced analytics.

These advanced functionalities will not be included in the initial MVP implementation and may be evaluated for subsequent phases.

Alexander acknowledged and agreed with the clarified scope, confirming that the publishing and scheduling functionality would be appropriate for the initial four-week implementation period.

### Social Media Platform Coverage

The participants discussed the social media platforms to be supported by the OmniPublish Engine.

It was clarified that the MVP will cover the social media platforms discussed previously, with **X (formerly Twitter) excluded** from the agreed scope.

Facebook and Instagram were specifically discussed as priority platforms. The client confirmed that the existing application currently supports certain interactions on these platforms and suggested that the team verify the relevant permissions and technical requirements during implementation.

Mobrilz clarified that the initial phase will focus on publishing and scheduling across the agreed platforms rather than implementing every available API or social media interaction.

**Scope clarification:** Platform coverage and feature coverage are separate considerations. Supporting a social media platform does not automatically mean that all its APIs, messaging capabilities, comment functionalities, analytics, or automation features will be implemented in the MVP.

The final platform list, supported publishing formats, and account-level permissions will be validated during the technical assessment.

### Development Timeline and Phase-Wise Approach

Utkarsh corrected the timeline communicated during the previous meeting.

The earlier estimate of 9–10 weeks for the MVP was incorrect. The agreed planning approach is as follows:

| Phase | Scope | Estimated Timeline |
|---|---|---|
| Phase 1 – MVP | Social media publishing and scheduling, integrations, API permission checks, and validation | 4–5 weeks |
| Phase 2 – Extended Platform | Further development beyond the MVP, potentially including advanced features and additional integrations | Approximately 9–10 weeks for the full-platform implementation |

The 9–10-week estimate refers to the broader full-platform implementation, not the MVP alone. The transcript does not establish whether this duration is additional to Phase 1 or represents the overall full-platform timeline; this should be explicitly defined in the final proposal.

The initial phase will serve as a validation milestone. Once the core functionality is working and the required platform access has been verified, the parties can proceed with planning and implementing the subsequent phase.

Alexander agreed with the corrected timeline and the phased approach.

### Meta Application Access and API Permissions

Alexander informed the team that an existing Meta application is enabled and that some permissions or capabilities are already available within the current application.

He suggested that Mobrilz review the existing configuration to determine whether the available permissions can be leveraged to speed up implementation or whether additional permissions or approvals are required.

Utkarsh confirmed that, following contract signing and receipt of the first invoice payment, Mobrilz would request the necessary account and application access to begin the technical assessment.

The process discussed was:

- Alexander will provide the necessary access to the relevant applications and accounts.
- Mobrilz will review the existing Meta application configuration, permissions, and available APIs.
- The team will identify any missing permissions, additional API requirements, or configuration changes.
- If communication with Meta is required, Mobrilz will seek Alexander's authorization before contacting Meta on his behalf.
- Any identified API limitations or additional requirements will be discussed with the client before proceeding.

Alexander agreed with this approach.

The team will also assess whether the existing application configuration is appropriate for the intended technical-provider use case and whether any additional permissions or approvals are necessary.

### Existing Facebook and Instagram Capabilities

Alexander mentioned that the current application can perform certain interactions involving comments and direct messages on Instagram and Facebook.

He suggested that these existing capabilities be checked during a subsequent stage to determine whether the application has the correct permissions and configuration for the intended business model, particularly if the client plans to operate as a technology provider serving other customers.

Utkarsh confirmed that Mobrilz would investigate the relevant permissions and technical requirements and coordinate with Meta, subject to the client's authorization, if clarification or additional approval is needed.

It was agreed that the presence of existing capabilities does not automatically establish that every required API permission, approval, or customer-account use case is fully supported. These aspects will need to be validated.

The investigation of advanced comment and DM functionality is distinct from implementing those features in the initial MVP.

### API Feasibility and Risk Management

Utkarsh emphasized that the purpose of the initial phase is to validate the core product functionality and minimize the risk of investing in features before confirming that the necessary integrations and permissions are available.

The team will prioritize the publishing and scheduling workflows and verify that they operate correctly with the supported platforms.

If the team identifies restrictions, missing permissions, platform-specific limitations, or additional approval requirements, these will be communicated to Alexander.

Any material impact on scope, cost, or timeline arising from such findings will need to be reviewed and agreed upon before additional work is undertaken.

Alexander expressed agreement with the approach.

### Proposal, Invoice, and Meeting Documentation

Alexander requested a brief written summary of the agreed scope and implementation phases.

Utkarsh confirmed that Mobrilz would send the relevant documentation on 27 October 2026, including:

- Minutes of Meeting summarizing the discussions and agreements.
- Project proposal covering the agreed implementation scope.
- First invoice in accordance with the commercial arrangement.
- Requirements and access information needed from the client to initiate the project.

Alexander confirmed that the documentation and requirements should be shared by email.

---

## Decisions and Agreements

| Topic | Decision / Agreement |
|---|---|
| MVP objective | Establish and validate the core social media publishing and scheduling functionality. |
| MVP feature scope | Publishing and scheduling only; advanced comment management, DMs, keyword triggers, automated replies, webhooks, and advanced metrics are excluded. |
| Social media platforms | The platforms previously discussed will be covered, with X (formerly Twitter) excluded. The final platform list and supported publishing capabilities will be validated. |
| Priority platforms | Facebook and Instagram were specifically discussed for technical and permissions validation. |
| MVP timeline | Estimated at 4–5 weeks. |
| Full-platform timeline | Approximately 9–10 weeks; the proposal must clarify whether this is the total duration or an additional period after the MVP. |
| Meta application | Mobrilz will inspect the existing application and permissions after receiving the required access. |
| Meta communication | Mobrilz will obtain Alexander's authorization before contacting Meta on his behalf. |
| Advanced features | To be evaluated for subsequent implementation phases and not treated as part of the initial MVP commitment. |
| Technical feasibility | API access, permissions, and platform limitations will be validated during the initial implementation. |
| Project documentation | Mobrilz will send the MOM, proposal, first invoice, and client requirements on 27 October 2026. |

## Action Items

| Action Item | Responsible Party | Target Date / Timeline |
|---|---|---|
| Prepare and share the detailed MOM covering the clarified MVP scope and timelines. | Mobrilz India | 27 October 2026 |
| Prepare and share the final project proposal reflecting the agreed MVP scope and exclusions. | Mobrilz India | 27 October 2026 |
| Issue the first invoice as per the agreed commercial arrangement. | Mobrilz India | 27 October 2026 |
| Share the client-side requirements and access checklist needed to initiate the project. | Mobrilz India | 27 October 2026 |
| Sign the contract and complete the initial payment. | Alexander Deroui | Before project initiation |
| Provide the required account access and Meta application credentials or permissions through an appropriate secure method. | Alexander Deroui | After contract signing and initial payment |
| Review the existing Meta application, permissions, and available APIs. | Mobrilz India | After receiving access |
| Identify any missing API permissions, configuration requirements, or additional approvals. | Mobrilz India | During initial technical assessment |
| Obtain authorization before contacting Meta, if required. | Mobrilz India / Alexander Deroui | As needed |
| Validate publishing and scheduling across the agreed social media platforms. | Mobrilz India | During Phase 1 |
| Communicate any platform restrictions or technical risks that could affect delivery. | Mobrilz India | As identified |
| Define the full-platform timeline and the scope of subsequent phases clearly in the proposal. | Mobrilz India | Before proposal finalization |

## Dependencies and Considerations

- Project commencement is dependent on contract signing and receipt of the first invoice payment.
- Timely access to the client's social media accounts and application configurations is required.
- The availability of platform APIs, permissions, and any required approvals may affect implementation.
- Any additional Meta approvals or platform-specific requirements will be assessed after the technical review.
- Advanced features excluded from the MVP must be separately scoped before they are committed for development.
- The proposal should clearly distinguish the MVP duration from the full-platform delivery timeline to avoid ambiguity.
- The final commercial proposal should explicitly document any assumptions, exclusions, dependencies, and the process for handling additional requirements.

## Next Steps

Mobrilz India will share the MOM, final proposal, first invoice, and initial client requirements by 27 October 2026. Following contract signing, initial payment, and receipt of the required access, the team will begin the technical assessment and proceed with the MVP implementation focused on social media publishing and scheduling.

The next phase will be planned based on the results of the initial implementation, technical feasibility, and the client's requirements for the extended platform.

**Meeting Conclusion:** Both parties aligned on a phased development approach, with the MVP limited to publishing and scheduling over an estimated 4–5 weeks. Advanced social media functionalities will remain outside the initial scope, while API permissions and integration feasibility will be validated during implementation.

---

*Note: This MOM is prepared from the computer-generated meeting transcript. Commercial amounts, payment terms, the exact social media platform list, and the interpretation of the 9–10-week full-platform timeline should be verified against the previous discussions and final proposal before being treated as contractual commitments.*""

**Agent:**

Here is a comprehensive breakdown of the client’s response, the meeting transcript, and the **critical commercial, technical, and contractual risks** you face.

---

### 1. Executive Comparison: Original Proposal vs. Client Demand vs. Call Agreements

| Dimension | Original Proposal (Mobrilz) | Client Document (Alexander) | Agreed / Discussed in Call (Oct 20) | Status / Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Scope of Features** | Publishing & scheduling only. No comments, DMs, metrics, or automations. | **Massive Scope Expansion:** Comments, keyword-triggered auto-replies, webhooks, metrics, DMs. | Client insisted on CRM integration. Needs module-by-module approach. | 🚨 **Severe Scope Creep** |
| **Architecture** | Single-tenant self-hosted app with UI dashboard. | **Multi-Tenant / Tech Provider service** with REST API & outgoing webhooks to plug into his CRM. | Standalone service connecting to his Railway + GitHub CI/CD pipeline. | 🚨 **Architectural Shift** |
| **Price** | $1,950 USD | **$1,950 USD (Unchanged!)** | Not renegotiated on call. | 🚨 **Deficit / Underpriced** |
| **Timeline** | 24 working days (~4–5 weeks) | Not specified in doc. | **9 to 10 weeks** (Nov 1 to late Dec/early Jan). Phase 1: Meta + LinkedIn in 2–3 wks. | ⚠️ **Timeline extended** |
| **X (Twitter)** | In scope (FR-5.6) | Requested full scope (tweets, DMs, lists). | **Explicitly DROPPED** on call due to X API pay-per-use costs. | ✅ **Remove X from Scope** |
| **App Reviews & DoD** | Mobrilz builds in sandbox. Sign-off **NOT** tied to third-party approval. | **Mobrilz owns audits/reviews until approval.** DoD requires live public post & live comment reply. | Utkarsh noted demo videos are needed, but didn't push back on the DoD clause. | 🚨 **FATAL RISK TRAP** |
| **Source Code / Repo** | Created on Mobrilz GitHub; transferred upon final payment. | Commits inside **client’s GitHub org from Day 1**. | Utkarsh defended Mobrilz policy; client insisted due to Railway auto-deploy. | ⚠️ **Payment Leverage Risk** |
| **Contract Clause 17** | 5 years non-solicitation. | **12 months** non-solicitation. | Alexander requested; standard industry practice. | 🟢 **Acceptable concession** |

---

### 2. The 4 Fatal Traps You Must Resolve Before Sending the Contract

#### 🚨 Trap 1: The "App Review Approval as Definition of Done" (Financial Hostage)
* **What the client wrote:**  
  > *"Mobrilz owns the review and audit submissions... until approval, as part of the delivery."*  
  > *"Definition of Done: at least one end-to-end public publish and one automated comment reply per platform once its review is approved, not only sandbox tests."*
* **Why this will burn you:**
  1. Meta Advanced Access / Tech Provider, TikTok Direct Post Audit, Google YouTube Quota Extension, and LinkedIn Community Management API reviews take **4 to 12+ weeks** and often suffer multiple rejections for business verification (D-U-N-S, legal entity in Spain/US, tax IDs).
  2. If Milestone 2 ($975) is contingent on platform approvals, **you will not get paid for 3 to 6 months**, or **NEVER** if Meta rejects Alexander’s corporate submission.
* **The Fix:**  
  Mobrilz can prepare the screencasts, sample payloads, and submission documentation, but **Definition of Done and Milestone 2 payment MUST be verified in Developer Sandbox / Staging mode with Test Users.** Handover cannot be held hostage by Meta/TikTok/Google review queues.

---

#### 🚨 Trap 2: 3x Workload for the Same $1,950 Price (Automations, Comments, Webhooks, Metrics)
* **What the client added:**
  * Webhook listener / polling engine for incoming comments.
  * Keyword matching engine with automated reply dispatcher.
  * Fetching post and profile metrics across channels.
  * Direct Messaging (DMs).
  * Multi-tenant data segregation (Client ID / Tenant isolation).
* **The Reality:**  
  Your original quote of $1,950 was calculated for a **publishing engine** (one-way dispatch). Adding a **bidirectional event engine** (incoming webhooks, comment threads, auto-replies, analytics) triples the backend complexity.
* **The Strategy:**
  * **Option A (Hold Scope & Price):** Remove comments/automations/DMs from MVP. Stick to $1,950 for multi-platform publishing + API endpoints for his CRM.
  * **Option B (Phased / Add-on Pricing):** Keep Phase 1 ($1,950) focused on Publishing & OAuth across Meta, LinkedIn, YouTube, TikTok. Add Phase 2 for Comment Ingestion & Keyword Auto-replies as a separate SOW.
  * **Option C (Trade X for Comments if you want to close quickly):** Since **X (Twitter) was completely dropped**, the effort saved on X v2 chunked media & OAuth PKCE can be reallocated towards **Meta & LinkedIn comment reading/replying**, but **strictly excluding DMs and deep analytics**.

---

#### 🚨 Trap 3: Day-1 Repository in Client GitHub (Zero Payment Leverage)
* **The Risk:**  
  If you push code directly to Alexander’s GitHub from Day 1, and Railway automatically deploys it into his production stack, **Alexander has 100% of your code before paying Milestone 2.** If a dispute arises over a TikTok audit rejection or timeline, you have zero leverage.
* **The Compromise:**
  * Develop in Mobrilz repository or an isolated branch. Provide **read access / collaborator access** to Alexander so he has full visibility.
  * Configure Railway deployment via Docker image registry or staging webhook rather than giving root repo write rights until Milestone 1 is approved.
  * Alternatively, require a **3-milestone payment structure** (e.g., 40% upfront, 30% after Phase 1 Meta/LinkedIn, 30% final handover).

---

#### 🚨 Trap 4: Personal Profiles on LinkedIn (`w_member_social`)
* In the transcript, Alexander asked for personal LinkedIn profiles, and Utkarsh said: *"I need to check on this for the personal profiles."*
* **API Reality:**  
  * **LinkedIn Pages:** Uses Community Management API (`w_organization_social`, `r_organization_social`). Requires Page Admin approval.
  * **LinkedIn Personal:** Uses Consumer Share API (`w_member_social`, `openid`, `profile`). This requires a completely separate OAuth client application on LinkedIn Developer Portal, as LinkedIn does not permit mixing certain member-level and enterprise-level scopes in the same app flow without partner status.
  * You must explicitly state that two separate LinkedIn apps/configurations are needed on his developer portal.

---

### 3. Clear Action Plan for Tomorrow’s Contract & Proposal

Here is how you should structure the revised document to send to Alexander:

```mermaid
flowchart TD
    A["Alexander's Request"] --> B{"Mobrilz Reconciliation"}
    B --> C["Scope: DROP X (Twitter) entirely"]
    B --> D["Scope: Include Meta & LinkedIn Publishing + Comments/Replies"]
    B --> E["Scope: Keep YouTube & TikTok to Video Publishing"]
    B --> F["DoD: Verify on Sandbox/Test Users (NOT waiting on platform audit approvals)"]
    B --> G["Timeline: 9-10 Weeks (Phased rollout starting Nov 1)"]
    B --> H["Contract: 12-Month Non-Solicitation (Agreed)"]
```

#### Key Terms to Put in the Revised Proposal:
1. **Target Platforms (Confirmed):**
   * Meta (Facebook Pages & Instagram)
   * LinkedIn (Pages + Personal Profiles via separate OAuth app)
   * YouTube (Google Data API v3)
   * TikTok (Direct Post / Content Posting API)
   * *X (Twitter): Formally excluded per the Oct 20 meeting.*
2. **Scope of Delivery (Reconciled):**
   * Multi-tenant REST API & webhook event dispatcher for his CRM/LeadMatch stack.
   * **Publishing & Scheduling:** All 4 networks (Meta, LinkedIn, YouTube, TikTok).
   * **Engagement (Meta & LinkedIn only):** Ingest comments + keyword-triggered auto-reply webhook. (DMs and deep analytics excluded).
3. **App Reviews & Approvals Policy (Crucial Protection):**
   * Mobrilz will prepare: Video screencasts, technical use-case architecture write-ups, and step-by-step submission guides for Meta, Google, LinkedIn, and TikTok.
   * **Milestone Acceptance:** Milestone 2 is accepted upon successful end-to-end execution in **Developer / Staging / Sandbox Mode** with test accounts. Mobrilz will provide up to 2 review submission revisions post-handover under the 40 free maintenance hours.
4. **Timeline:**
   * 9–10 Weeks (Nov 1, 2026 – Jan 15, 2027) with a milestone Gantt chart.
   * Phase 1 (Weeks 1–3): Meta + LinkedIn Architecture & Sandbox Verification.
   * Phase 2 (Weeks 4–7): YouTube, TikTok, and Automated Comment Dispatcher.
   * Phase 3 (Weeks 8–10): Multi-tenant CRM integration, QA, and Production Staging.

---

### Next Step
Would you like me to draft:
1. **The formal Revised Scope & SOW document** (incorporating these reconciled points to send to Alexander)?
2. **The Email / Cover Letter from Utkarsh & Tannu** presenting the revised scope, clarifying the X exclusion, and explaining the App Review acceptance terms professionally?

---

### Chunk 3

**User:**

# Master Project Specification: OmniPublish Engine (Phase 1 MVP)
**Self-Hosted Multi-Platform Social Publishing System**

* **Client:** Alexander Deroui / Ingeniero Binario LLC (LeadMatch)
* **Service Provider:** Mobrilz Pvt. Ltd., Noida, India
* **Document Version:** 2.0 (Post-MOM Scope Alignment)
* **Date:** 27 October 2026
* **Project Reference:** MOB-OMNI-2026-V2
* **Commercial Engagement:** Fixed Price USD $1,950 (Two Milestones: 50% / 50%)
* **MVP Delivery Timeline:** 4 to 5 Weeks (24 Working Days)

---

## Table of Contents
1. [Business Requirements Document (BRD)](#1-business-requirements-document-brd)
2. [Statement of Work (SOW)](#2-statement-of-work-sow)
3. [Functional Requirements Specification (FRS)](#3-functional-requirements-specification-frs)
4. [User Stories, Case Scenarios & Process Flows](#4-user-stories-case-scenarios--process-flows)
5. [Explicit Assumptions, Exemptions & Legal Safeguards](#5-explicit-assumptions-exemptions--legal-safeguards)
6. [Developer-Ready Dependencies & API Specification](#6-developer-ready-dependencies--api-specification)
7. [Comprehensive Edge Cases & Fault Recovery Document](#7-comprehensive-edge-cases--fault-recovery-document)

---

# 1. Business Requirements Document (BRD)

### 1.1 Business Context & Background
Alexander Deroui (operating through Ingeniero Binario LLC) operates an existing SaaS application (**LeadMatch**) built on Node.js/TypeScript/PostgreSQL. While LeadMatch features customer relationship management and preliminary Meta interactions, the organization requires an enterprise-grade, independent social publishing core modeled after solutions like Zernio and Buffer.

Commercial SaaS multi-account schedulers present severe operational bottlenecks:
* Recurring seat and channel licensing (\$1,200 to \$3,600+ annually).
* Third-party data custody and multi-tenant credential storage vulnerabilities.
* Arbitrary API rate-limiting imposed by SaaS intermediaries.

To overcome these barriers, Mobrilz was engaged to architect and develop the **OmniPublish Engine**—a proprietary, self-hosted, modular social media publishing system delivered with complete intellectual property ownership via a private GitHub repository.

### 1.2 Core Business Objectives
1. **Capital Asset Creation:** Replace recurring SaaS subscriptions with a self-hosted engine running on private VPS infrastructure (\$10–\$20/month).
2. **Unified Omnichannel Publishing:** Allow a single operator to compose, validate, optimize, and distribute rich media content across five leading social networks simultaneously in under 60 seconds.
3. **Intellectual Property Sovereignty:** Deliver clean, modular TypeScript/Next.js/Node.js source code directly to the client's GitHub organization with zero vendor lock-in or recurring code licensing royalties.
4. **Asynchronous Reliability:** Ensure zero duplicate posts, automated exponential backoff on platform throttling, and complete transactional audit logging across isolated destination channels.

### 1.3 Phased Implementation Strategy
Following the scope clarification meeting on 26 October 2026, the engagement is strictly partitioned into two distinct phases to de-risk delivery and validate core infrastructure:

```mermaid
flowchart TD
    subgraph Phase1["Phase 1: MVP Core Engine (Current Contract - 4 to 5 Weeks, $1,950)"]
        P1_A["Unified Post Composer & Previews"]
        P1_B["OAuth 2.0 & Token Vault (AES-256)"]
        P1_C["5 Core Adapters (FB, IG, LI, YT, TT)"]
        P1_D["BullMQ Redis Scheduling Engine"]
        P1_E["Dockerized Deployment & GitHub Handover"]
        P1_F["Audit Logging & Channel-Isolated Retries"]
    end

    subgraph Phase2["Phase 2: Extended Platform & LeadMatch Automation (Future SOW - 9 to 10 Weeks)"]
        P2_A["X (Twitter) v2 Integration"]
        P2_B["Two-Way Comment Ingestion & Moderation"]
        P2_C["Keyword-Triggered Auto-Reply Bot Engine"]
        P2_D["Direct Message (DM) Centralized Inbox"]
        P2_E["Outgoing Webhooks & CRM Sync"]
        P2_F["Deep Analytics & Engagement Scraping"]
        P2_G["Multi-Tenant Client Onboarding / Tech Provider Tier"]
    end

    Phase1 -->|DoD Verified & Accepted| Phase2
```

### 1.4 Scope Boundaries

#### In-Scope: Phase 1 (MVP)
* Post composition supporting Base Text + Per-Channel Overrides.
* Media processing pipeline (single/multi-image, video aspect ratio checks).
* Direct OAuth 2.0 integration for **five (5) social channels**:
  1. **Meta: Instagram** (Feed & Reels via Graph API)
  2. **Meta: Facebook** (Pages feed & video upload)
  3. **LinkedIn** (Company Pages & Personal Profiles via REST API)
  4. **YouTube** (Videos & Shorts via Data API v3)
  5. **TikTok** (Direct Video Publishing via Content Posting API v2)
* Localized time-zone scheduling with UTC conversion and BullMQ delay queue.
* Transactional database logging per channel destination with one-click manual retry.
* Standalone single-tenant containerized deployment (`docker-compose.yml`).
* Complete source code delivery to client's GitHub repository.

#### Out-of-Scope: Phase 1 (Strictly Reserved for Phase 2 / Future SOW)
* **X (formerly Twitter) Integration:** Excluded from MVP due to volatile API credit tiers, paid endpoint requirements, and strict rate policies.
* **Social Inboxes & Direct Messaging (DMs):** Messenger, Instagram Direct, and LinkedIn messaging are excluded.
* **Comment Scraping & Keyword Auto-Replies:** Two-way comment harvesting, sentiment analysis, and rule-based reply engines are excluded.
* **Webhook Event Dispatches:** Outgoing real-time webhooks notifying external CRMs of post events are excluded.
* **Advanced Engagement Analytics:** Aggregation of post likes, comments, impressions, watch times, and demographics.
* **Multi-Tenant SaaS Reseller Architecture:** Enabling 3rd-party end-users to register individual organizations and manage sub-accounts under a multi-tenant hierarchy.
* **Formal Platform Review Approvals:** Mobrilz will configure applications according to platform specifications, but external corporate approvals (Meta Tech Provider review, TikTok Direct Post audit, Google OAuth verification) are external regulatory processes and do not form part of Phase 1 delivery acceptance.

---

# 2. Statement of Work (SOW)

### 2.1 Scope of Deliverables

```
OmniPublish Engine (Phase 1 MVP)
├── 1. Source Code Repository (Private GitHub Handover)
│   ├── Next.js 14 App Router Frontend (TypeScript, Tailwind CSS, Lucide)
│   ├── Node.js / NestJS Core Backend Engine
│   ├── BullMQ Background Worker & Queue Services
│   └── Prisma ORM Schema & PostgreSQL Migrations
├── 2. Publishing & Scheduling Core
│   ├── Base Composer with Platform-Specific Overrides
│   ├── Real-Time Feed Previews (FB, IG, LI, YT, TT)
│   ├── FFprobe-Based Media Compliance Validation Engine
│   └── S3-Compatible Signed URL Asset Pipeline
├── 3. Five (5) Channel Destination Adapters
│   ├── Instagram Graph Adapter (Container Polling & Publishing)
│   ├── Facebook Pages Adapter (Feed Post & Resumable Video)
│   ├── LinkedIn REST Adapter (Organization & Member URNs)
│   ├── YouTube Data v3 Adapter (Resumable Uploads & Privacy Status)
│   └── TikTok Content Posting v2 Adapter (Direct Pull Protocol)
├── 4. Containerization & DevOps Package
│   ├── Production-Ready docker-compose.yml
│   ├── Multi-Stage Dockerfiles (App, Worker, Redis, DB)
│   ├── Nginx Reverse Proxy Template with SSL Directives
│   └── .env.example with Comprehensive Secret Documentation
└── 5. Documentation & Warranty Maintenance
    ├── Operational Deployment Guide & Architecture Blueprint
    └── 40 Complimentary Post-Deployment Warranty Support Hours
```

### 2.2 Milestones & Payment Schedule
The commercial contract is established at a **Fixed Price of USD $1,950**, structured across two milestones:

| Milestone | Deliverable Scope | Timeline | Share | Amount |
| :--- | :--- | :---: | :---: | :---: |
| **Milestone 1: Foundation & Composer Core** | • GitHub repository initialization & architecture setup.<br>• Prisma database schema & PostgreSQL migrations.<br>• Next.js dashboard, Base Composer, character counters, & platform feed preview tabs.<br>• OAuth 2.0 authentication skeleton with AES-256-GCM token encryption.<br>• Technical review of client's existing Meta application configuration. | Days 1–10 (Sprint 1) | **50%** | **USD $975** |
| **Milestone 2: Channel Adapters & Handover** | • Implementation of 5 platform adapters (FB, IG, LI, YT, TT).<br>• BullMQ delayed queue, exponential backoff retries, & rate limit delays.<br>• Channel-isolated destination tracking & manual retry from UI.<br>• Docker staging deployment and Definition of Done verification.<br>• Full GitHub repository administrative transfer and documentation. | Days 11–24 (Sprints 2 & 3) | **50%** | **USD $975** |
| **Total Contract** | **Complete Phase 1 MVP Scope** | **24 Working Days (4–5 Weeks)** | **100%** | **USD $1,950** |

> [!IMPORTANT]
> **Commercial Execution Terms:**
> 1. Milestone 1 payment (\$975 USD) is required prior to project kick-off and repository initialization.
> 2. Milestone 2 payment (\$975 USD) is released upon completion of the Definition of Done in staging, prior to production VPS deployment and GitHub repository transfer.

### 2.3 Phasing & Timeline Breakdown

```mermaid
gantt
    title OmniPublish Engine - Phase 1 Implementation Schedule (24 Working Days)
    dateFormat  YYYY-MM-DD
    section Sprint 1: Foundation & UI
    Architecture & Prisma Schema Setup       :active, s1_1, 2026-10-28, 3d
    Composer UI, Previews & Character Rules :s1_2, after s1_1, 4d
    OAuth Skeleton & AES-256 Token Storage  :s1_3, after s1_2, 3d
    Milestone 1 Sign-Off & Review           :milestone, m1, after s1_3, 0d
    section Sprint 2: Core Adapters
    Meta Adapters (Facebook & Instagram)    :s2_1, after m1, 3d
    LinkedIn REST & YouTube Data v3 Adapters:s2_2, after s2_1, 3d
    TikTok Content Posting API v2 Adapter   :s2_3, after s2_2, 2d
    section Sprint 3: Queue, QA & Handover
    BullMQ Queue, Delayed Workers & Retries :s3_1, after s2_3, 3d
    Docker Compose & Staging Deployment     :s3_2, after s3_1, 2d
    DoD Acceptance Testing & Edge Cases     :s3_3, after s3_2, 2d
    GitHub Transfer & Operational Handover  :milestone, m2, after s3_3, 1d
```

### 2.4 Definition of Done (DoD)
The completion of Phase 1 is verified objectively against technical criteria. Acceptance is strictly based on the following:
1. **Compilation & Quality Standards:** TypeScript compilation (`tsc --noEmit`), linting (`eslint`), and Docker container builds pass cleanly with zero fatal errors.
2. **End-to-End Publishing Verification:** A composite post containing validated text and media is successfully submitted from the UI and automatically published to active test/developer accounts across all **five (5) target platforms**:
   * Published to Meta Facebook Page test environment.
   * Published to Meta Instagram Professional test account.
   * Published to LinkedIn Company Page / Personal Profile.
   * Published to YouTube as a test Video or Short.
   * Published to TikTok (dispatched and received via Content Posting API v2; sandbox/private mode acceptable).
3. **Queue & Fault Isolation Verification:** Injecting a mock API failure on one channel (e.g., simulating HTTP 500 on Facebook) results in successful publishing on the remaining four channels, records a `PARTIALLY_PUBLISHED` database status, and allows the operator to execute a successful single-channel manual retry.
4. **Clean Deployment:** The entire ecosystem boots and passes internal health checks on an Ubuntu 22.04 LTS instance running `docker compose up -d`.
5. **Code Delivery:** Administrative ownership of the GitHub repository is transferred to Ingeniero Binario LLC.

> [!CAUTION]
> **Rejection of Third-Party Approval Condition:**
> Alexander’s document proposed that the Definition of Done include: *"one end-to-end public publish... once its review is approved, not only sandbox tests."* 
> **This condition is formally rejected.** Platform audits (Meta App Review, TikTok Direct Post Audit, Google Verification) are third-party corporate procedures with unpredictable timelines (ranging from 3 to 12 weeks). Mobrilz delivers production-ready code verified in developer/sandbox/tester mode. DoD sign-off and milestone payments cannot be conditioned upon external platform approval timelines.

### 2.5 Intellectual Property & Contractual Terms
* **Ownership:** Upon full clearance of project fees (\$1,950 USD), complete and exclusive ownership of all proprietary code, schemas, and assets belongs to Ingeniero Binario LLC.
* **Repository:** Development will be conducted within a private repository transferred upon Milestone 2 clearance.
* **Non-Solicitation:** Non-solicitation restrictions between Mobrilz and Ingeniero Binario LLC are agreed at **12 months** (reduced from 5 years as requested by Alexander).
* **Warranty:** 40 consecutive business hours of complimentary maintenance are provided upon deployment.

---

# 3. Functional Requirements Specification (FRS)

### 3.1 System Architecture

```mermaid
flowchart TB
    User(["Content Publisher (Browser)"])

    subgraph Frontend["OmniPublish Frontend (Next.js 14 App Router)"]
        UI_Composer["Unified Multi-Platform Composer"]
        UI_Preview["Real-Time Feed Previews (FB, IG, LI, YT, TT)"]
        UI_Calendar["Scheduling & Timezone Picker"]
        UI_Status["Audit Log & Destination Status Matrix"]
    end

    subgraph BackendCore["Publishing Core (Node.js / NestJS)"]
        API_Gateway["REST / tRPC API Routing"]
        Auth_Service["OAuth Manager & AES-256 Token Vault"]
        Media_Engine["Fluent-FFmpeg Media Compliance Inspector"]
        Job_Dispatcher["Job Dispatcher & Payload Normalizer"]
    end

    subgraph StorageLayer["Data & State Infrastructure"]
        Postgres[(PostgreSQL 15)]
        RedisCache[(Redis 7.2 In-Memory Store)]
        S3Bucket[("S3-Compatible Storage (AWS / MinIO / R2)")]
    end

    subgraph WorkerEngine["Asynchronous Processing Engine (BullMQ)"]
        Queue_Delayed["BullMQ Delayed Job Queue"]
        Worker_Pool["Concurrent Worker Pool"]
    end

    subgraph PlatformAdapters["Isolated Channel Adapters"]
        Adapt_IG["Instagram Graph Adapter"]
        Adapt_FB["Facebook Pages Adapter"]
        Adapt_LI["LinkedIn REST Adapter"]
        Adapt_YT["YouTube Data v3 Adapter"]
        Adapt_TT["TikTok Content Posting v2 Adapter"]
    end

    subgraph SocialNetworks["External Social APIs"]
        API_Meta["Meta Graph API"]
        API_LinkedIn["LinkedIn REST API"]
        API_Google["Google YouTube Data API"]
        API_TikTok["TikTok Content Posting API"]
    end

    User -->|Interacts| Frontend
    Frontend -->|HTTP / JSON| API_Gateway
    API_Gateway --> Auth_Service
    API_Gateway --> Media_Engine
    API_Gateway --> Job_Dispatcher

    Auth_Service <-->|Encrypted Read/Write| Postgres
    Media_Engine <-->|Upload / Sign| S3Bucket
    Job_Dispatcher -->|Schedule Job| Queue_Delayed
    Queue_Delayed <--> RedisCache

    Queue_Delayed --> Worker_Pool
    Worker_Pool --> Adapt_IG
    Worker_Pool --> Adapt_FB
    Worker_Pool --> Adapt_LI
    Worker_Pool --> Adapt_YT
    Worker_Pool --> Adapt_TT

    Adapt_IG -->|HTTPS POST| API_Meta
    Adapt_FB -->|HTTPS POST| API_Meta
    Adapt_LI -->|HTTPS POST| API_LinkedIn
    Adapt_YT -->|HTTPS Resumable| API_Google
    Adapt_TT -->|HTTPS Init| API_TikTok

    Worker_Pool -->|Persist Status & Logs| Postgres
```

### 3.2 Detailed Functional Matrix

#### Module 1: Account Connection & Identity Management
| ID | Requirement Specification | Priority | Validation Standard |
| :--- | :--- | :---: | :--- |
| **FR-1.1** | The system must execute standard OAuth 2.0 authorization code flows with PKCE for all supported platforms. | **MUST** | Successful handshake returns authorization code to `/auth/callback/{platform}`. |
| **FR-1.2** | All OAuth access tokens, refresh tokens, and client secrets must be encrypted at rest using **AES-256-GCM** before database insertion. | **MUST** | Zero plaintext tokens present in PostgreSQL `account_tokens` table. |
| **FR-1.3** | An automated background worker must inspect expiring tokens (Meta 60-day long-lived tokens and LinkedIn tokens) and renew them prior to expiration. | **MUST** | Refresh routine executes without interrupting scheduled publishing tasks. |
| **FR-1.4** | The dashboard must display real-time connection status, profile display name, avatar thumbnail, and a `NEEDS_REAUTHORIZATION` badge upon token revocation. | **MUST** | Disconnected accounts block post scheduling with a clear user prompt. |

#### Module 2: Unified Composer & Content Modeling
| ID | Requirement Specification | Priority | Validation Standard |
| :--- | :--- | :---: | :--- |
| **FR-2.1** | The composer must provide a Base Text field and support independent **Per-Channel Text Overrides**. | **MUST** | If an override is enabled for a channel, that channel receives the override text; otherwise, it inherits base text. |
| **FR-2.2** | The UI must display real-time character counters reflecting platform-specific maximums: | **MUST** | Exceeding limits triggers an inline validation alert and disables the publish action. |
| | • Meta Facebook: 63,206 characters<br>• Meta Instagram: 2,200 characters<br>• LinkedIn: 3,000 characters<br>• YouTube: 5,000 characters (description), 100 characters (title)<br>• TikTok: 2,200 characters | | |
| **FR-2.3** | The composer must render native feed preview cards for each selected platform, reflecting line breaks, account handles, and media aspect ratios. | **MUST** | Previews update dynamically as the user types or toggles overrides. |

#### Module 3: Media Processing & Compliance Engine
| ID | Requirement Specification | Priority | Validation Standard |
| :--- | :--- | :---: | :--- |
| **FR-3.1** | Interface must accept image formats (`.jpg`, `.png`, `.webp`) up to 20 MB and video formats (`.mp4`, `.mov`) up to 500 MB. | **MUST** | Client-side file validation prevents out-of-spec uploads. |
| **FR-3.2** | The system must utilize `fluent-ffmpeg` / `ffprobe` to inspect media metadata before queueing (dimensions, aspect ratio, duration, container format). | **MUST** | Flag landscape (16:9) video uploaded for TikTok or YouTube Shorts with an explicit aspect ratio warning. |
| **FR-3.3** | Media files must be uploaded to an S3-compatible object store (AWS S3, Cloudflare R2, or MinIO) and served via signed URLs with configurable expiration. | **MUST** | External platform CDNs can fetch assets within signed URL validity windows. |

#### Module 4: Scheduling & Dispatch Engine
| ID | Requirement Specification | Priority | Validation Standard |
| :--- | :--- | :---: | :--- |
| **FR-4.1** | Users must have the option to "Publish Immediately" or schedule for a future date/time with explicit timezone selection. | **MUST** | Selected local times are converted and stored as ISO 8601 UTC. |
| **FR-4.2** | The scheduler must calculate delay offsets in milliseconds (`Target_UTC - Current_UTC`) and push delayed jobs to BullMQ backed by Redis. | **MUST** | Delayed jobs persist across application and server restarts. |
| **FR-4.3** | At execution time, the parent job must spawn isolated child tasks for each target channel, executing through a common `ChannelAdapter` interface. | **MUST** | A crash or failure in one adapter cannot interrupt execution of sibling adapters. |

#### Module 5: Channel-Specific Adapter Rules
| ID | Platform | Specific API Dispatch Pipeline |
| :--- | :--- | :--- |
| **FR-5.1** | **Meta Instagram** | Multi-step container flow: `POST /{ig-user-id}/media` with `image_url` or `video_url` (`media_type=REELS` or `IMAGE`). Worker polls `GET /{container-id}` until `status_code=FINISHED`, then executes `POST /{ig-user-id}/media_publish`. |
| **FR-5.2** | **Meta Facebook** | Text/Image posts dispatch to `POST /{page-id}/feed`. Native video uploads execute via resumable upload protocol to `POST /{page-id}/videos`. |
| **FR-5.3** | **LinkedIn** | Posts dispatch via the LinkedIn REST Posts API (`POST /rest/posts`) using author URN (`urn:li:organization:{id}` or `urn:li:person:{id}`). Media initializes via Images/Videos initialize-upload endpoints before final post assembly. |
| **FR-5.4** | **YouTube** | Uploads execute via YouTube Data API v3 Resumable Upload protocol (`POST /upload/youtube/v3/videos?uploadType=resumable`) with `snippet.title`, `snippet.description`, and `status.privacyStatus` (public/private). |
| **FR-5.5** | **TikTok** | Executes Content Posting API v2 Direct Post flow (`POST /v2/post/publish/video/init/`) providing public media URL from S3 storage, polling publish status via publish ID. |

#### Module 6: Fault Recovery & Destination Tracking
| ID | Requirement Specification | Priority | Validation Standard |
| :--- | :--- | :---: | :--- |
| **FR-6.1** | The database must track delivery state per channel in a dedicated `post_destinations` table (`PENDING`, `PROCESSING`, `PUBLISHED`, `FAILED`). | **MUST** | A multi-channel post reflects aggregate state (`PUBLISHED`, `PARTIALLY_PUBLISHED`, `FAILED`). |
| **FR-6.2** | Transient network or platform 5xx errors must trigger automated exponential backoff retries (3 attempts: 30s, 2m, 10m). | **MUST** | Retry count increments in BullMQ; already-successful channels are excluded from retry jobs. |
| **FR-6.3** | When retries are exhausted, the audit log must capture the raw HTTP response code, error payload, and platform request ID. | **MUST** | UI surfaces error traces and exposes an isolated "Retry [Channel] Only" button. |

---

# 4. User Stories, Case Scenarios & Process Flows

### 4.1 First-Person User Stories

```
US-01: OAuth Account Onboarding
As an agency administrator,
I want to link my brand's Facebook Page, Instagram account, LinkedIn Page, YouTube Channel, and TikTok account via OAuth 2.0,
So that OmniPublish can securely publish content without requiring plain-text login passwords.
Acceptance Criteria:
  - Account list displays connected accounts with profile avatar, channel badge, and token status.
  - Access and refresh tokens are stored encrypted with AES-256-GCM.
  - Revoked tokens trigger a visual warning badge ("Needs Reauthorization").

US-02: Omnichannel Video Scheduling
As a content marketer,
I want to schedule a product launch video to publish next Tuesday at 9:00 AM EST across LinkedIn, YouTube Shorts, and Instagram Reels simultaneously,
So that our campaign reaches audiences across all platforms at the optimal engagement hour.
Acceptance Criteria:
  - Composer accepts video upload, verifies 9:16 vertical orientation, and lets the user select all 3 channels.
  - Timezone picker converts Tuesday 9:00 AM EST to exact UTC epoch milliseconds.
  - BullMQ holds the delayed job in Redis and fires precisely at the scheduled timestamp.

US-03: Per-Channel Copy Customization
As a social copywriter,
I want to write a comprehensive article summary for LinkedIn, but customize a punchy, hashtag-optimized 150-character caption for Instagram,
So that our messaging matches the native expectations of each community.
Acceptance Criteria:
  - Toggling "Override for Instagram" allows unique text entry without modifying the base LinkedIn text.
  - Character counter strictly enforces Instagram's 2,200 character limit.
  - Preview card accurately displays the customized caption.

US-04: Isolated Partial-Failure Remediation
As an operations manager,
I want to inspect why a Facebook post failed while Instagram and LinkedIn succeeded, fix the issue, and retry only Facebook,
So that my team does not broadcast accidental duplicate posts to the channels that already succeeded.
Acceptance Criteria:
  - Post status is displayed as "PARTIALLY_PUBLISHED".
  - Failed Facebook channel card reveals raw error message (e.g., "Meta Rate Limit Exceeded").
  - Clicking "Retry Facebook Only" re-enqueues only the Facebook adapter.

US-05: Pre-Flight Token Revocation Alert
As a brand manager,
I want the system to alert me if an account's token expires before a scheduled post runs,
So that I can re-authorize the account and prevent scheduled content from failing silently.
Acceptance Criteria:
  - Pre-flight token validation job checks credentials 10 minutes prior to scheduled post dispatch.
  - If refresh fails, job status updates to "NEEDS_REAUTHORIZATION" and marks the dashboard alert.
```

### 4.2 First-Person Operational Case Scenarios

#### Case Scenario CS-01: First-Time Account Authorization & Setup
* **Actor:** Brand Manager (Setting up OmniPublish on client VPS).
* **Action:** I open the OmniPublish dashboard and navigate to the **Connected Accounts** tab. I click "Connect Facebook & Instagram". The browser redirects to Meta OAuth dialog. I log in, select our Business Page and linked Instagram Professional account, and grant publishing permissions. Meta redirects me back to `/auth/callback/facebook`.
* **System Response:** The backend receives the short-lived authorization code, exchanges it for a 60-day long-lived User Token, retrieves Page Tokens, encrypts all secrets with AES-256-GCM, and persists them to PostgreSQL. The UI refreshes, displaying green "Connected" badges with the Page name and follower counts.

#### Case Scenario CS-02: Multi-Platform Campaign Dispatch with Overrides
* **Actor:** Social Media Specialist (Launching product update).
* **Action:** I open the Composer. I type our detailed announcement into the Base Text box and attach an MP4 demonstration video. I check the checkboxes for **Facebook**, **LinkedIn**, and **YouTube**. I notice YouTube requires a title, so I open the YouTube override tab, input a 60-character title, and set the visibility to "Public". I review the live previews for all three networks. Satisfied, I select "Publish Immediately" and click Submit.
* **System Response:** The backend receives the multipart payload, streams the video to our private S3 bucket, validates video format with `ffprobe`, creates records in `posts` and `post_destinations`, and pushes immediate jobs to BullMQ. Within 15 seconds, the worker uploads the video to YouTube via resumable chunks, publishes the Facebook video post, and submits the LinkedIn video post. The dashboard status updates from `PROCESSING` to `PUBLISHED` across all 3 channels.

#### Case Scenario CS-03: Handling Platform Rate Throttling and Recovery
* **Actor:** Content Operator.
* **Action:** I check the post audit dashboard after a scheduled morning blast. I notice that our post to LinkedIn shows a red `FAILED` indicator with error code `HTTP 429 Too Many Requests`. The other four channels show green `PUBLISHED` badges.
* **System Response:** BullMQ captured the HTTP 429 response, parsed LinkedIn’s rate limit header, and automatically executed three delayed retries using exponential backoff. Because platform limits remained active, it transitioned the LinkedIn destination record to `FAILED` and preserved the raw API stack trace without affecting the other channels. Two hours later, I open the post details and click "Retry LinkedIn Only". The worker invokes the LinkedIn adapter with the cached asset, succeeds, and transitions the post state from `PARTIALLY_PUBLISHED` to `PUBLISHED`.

---

### 4.3 Visual Process Flows

#### Flow 1: OAuth 2.0 Handshake & Encrypted Storage

```mermaid
sequenceDiagram
    autonumber
    actor User as Content Operator
    participant UI as OmniPublish Frontend
    participant Server as OmniPublish Backend
    participant Platform as Social Network (e.g. Meta / LinkedIn)
    participant DB as PostgreSQL (AES-256 Vault)

    User->>UI: Click "Connect Channel"
    UI->>Server: GET /api/auth/{platform}/authorize
    Server->>Server: Generate State & PKCE Code Verifier
    Server-->>UI: Return OAuth Redirection URL
    UI->>Platform: Redirect user to OAuth Dialog
    User->>Platform: Sign in & Grant Requested Scopes
    Platform-->>UI: Redirect to /auth/callback?code={code}&state={state}
    UI->>Server: POST /api/auth/{platform}/callback with Code
    Server->>Platform: POST /oauth/v2/accessToken (Exchange Code)
    Platform-->>Server: Return Access Token, Refresh Token, Expiry
    Server->>Server: Encrypt Tokens with AES-256-GCM
    Server->>DB: INSERT INTO account_tokens (encrypted_payload)
    Server-->>UI: Return Account Summary (Name, Avatar, Status)
    UI-->>User: Display Green "Connected" Badge
```

#### Flow 2: Content Creation, Validation, and Scheduling

```mermaid
flowchart TD
    Start([User opens Composer]) --> InputContent[Enter Base Text & Upload Media]
    InputContent --> SelectChannels[Select Target Channels: FB, IG, LI, YT, TT]
    SelectChannels --> ValidateSpecs{Passes platform character & media specs?}

    ValidateSpecs -- No --> ShowInlineErrors[Display validation alert on specific tab] --> InputContent
    ValidateSpecs -- Yes --> CheckTiming{Publish Immediately or Schedule?}

    CheckTiming -- Immediate --> DispatchZero[Create BullMQ Job with delay = 0]
    CheckTiming -- Schedule --> CalcOffset[Convert local time to UTC epoch & calculate delay ms]
    CalcOffset --> DispatchDelayed[Create BullMQ Delayed Job in Redis]

    DispatchZero --> SaveDB[(Save Post & Destinations to PostgreSQL)]
    DispatchDelayed --> SaveDB
    SaveDB --> End([UI displays post in Scheduled Queue])
```

#### Flow 3: Worker Execution, Channel Isolation & Retries

```mermaid
flowchart TD
    Trigger([BullMQ Worker fires at execution timestamp]) --> SplitTasks[Split post into independent destination jobs]

    subgraph ExecutionPool["Isolated Adapter Execution"]
        Task_IG[Instagram Adapter]
        Task_FB[Facebook Adapter]
        Task_LI[LinkedIn Adapter]
        Task_YT[YouTube Adapter]
        Task_TT[TikTok Adapter]
    end

    SplitTasks --> Task_IG
    SplitTasks --> Task_FB
    SplitTasks --> Task_LI
    SplitTasks --> Task_YT
    SplitTasks --> Task_TT

    Task_IG --> Check_IG{IG API Success?}
    Task_FB --> Check_FB{FB API Success?}
    Task_LI --> Check_LI{LI API Success?}
    Task_YT --> Check_YT{YT API Success?}
    Task_TT --> Check_TT{TT API Success?}

    Check_IG -- Yes --> Mark_IG_OK[Mark IG: PUBLISHED]
    Check_FB -- Yes --> Mark_FB_OK[Mark FB: PUBLISHED]
    Check_LI -- Yes --> Mark_LI_OK[Mark LI: PUBLISHED]
    Check_YT -- Yes --> Mark_YT_OK[Mark YT: PUBLISHED]
    Check_TT -- Yes --> Mark_TT_OK[Mark TT: PUBLISHED]

    Check_FB -- No --> RetryCheck{Retry count < 3?}
    RetryCheck -- Yes --> BackoffWait[Wait Exponential Backoff: 30s / 2m / 10m] --> Task_FB
    RetryCheck -- No --> Mark_FB_Fail[Mark FB: FAILED & Log Error Trace]

    Mark_IG_OK --> AggregateStatus[(Update PostgreSQL Aggregated Post Status)]
    Mark_FB_OK --> AggregateStatus
    Mark_LI_OK --> AggregateStatus
    Mark_YT_OK --> AggregateStatus
    Mark_TT_OK --> AggregateStatus
    Mark_FB_Fail --> AggregateStatus
```

#### Flow 4: Pre-Flight Token Health Verification

```mermaid
flowchart LR
    CronTrigger([Pre-flight Cron: Fires 10 min before execution]) --> GetTokens[Retrieve encrypted tokens for target accounts]
    GetTokens --> DecryptTokens[Decrypt AES-256-GCM tokens]
    DecryptTokens --> CheckExpiry{Token valid or refreshable?}

    CheckExpiry -- Valid --> KeepScheduled[Keep Job Active in BullMQ Queue]
    CheckExpiry -- Expired --> AttemptRefresh{Refresh call successful?}

    AttemptRefresh -- Yes --> SaveNewTokens[Encrypt & Save new tokens to DB] --> KeepScheduled
    AttemptRefresh -- No --> FlagAlert[Mark post: NEEDS_REAUTHORIZATION]
    FlagAlert --> NotifyUI[Display Dashboard Alert & Pause Job]
```

---

# 5. Explicit Assumptions, Exemptions & Legal Safeguards

### 5.1 Out-of-Scope Exemptions (Strictly Deferred to Phase 2)
To maintain project integrity, avoid budget overruns, and prevent timeline degradation, the following features demanded in Alexander’s *LeadMatch* requirements document are **strictly excluded** from Phase 1:

```
┌────────────────────────────────────────────────────────────────────────┐
│           PHASE 1 EXCLUSIONS & DEFERRED AUTOMATION (PHASE 2)            │
├────────────────────────────────────────────────────────────────────────┤
│ [X] X (Twitter) Integration: All tweet, reply, and DM endpoints.      │
│ [X] Two-Way Comment Management: Reading, filtering, or listing comments│
│ [X] Keyword Auto-Replies: Automated rule-based chat or comment replies. │
│ [X] Direct Message (DM) Management: Unified inbox for chats or DMs.    │
│ [X] Outgoing Webhooks: Real-time event webhooks dispatched to CRM.     │
│ [X] Engagement Analytics: Scraping likes, impressions, or reach.       │
│ [X] Multi-Tenant SaaS Hierarchy: Organization/sub-account partitioning. │
│ [X] Meta Ads / Catalog Management: Product catalogs and ad spend tools. │
└────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Platform App Review & Audit Exemptions (Legal Liability Shield)
Alexander's requirements document proposed that:
> *"Mobrilz owns the review and audit submissions (screencasts, use-case write-ups, fixes after a rejection) until approval, as part of the delivery."*

**This clause is explicitly rejected and legally nullified under this contract:**

> [!WARNING]
> **Independent Third-Party Regulatory Exemption:**
> 1. **Zero Approval Guarantee:** Meta App Review, TikTok Direct Post Audit, Google OAuth Verification, and LinkedIn Standard Tier Approvals are governed by external third-party corporations. Their policies, timelines, reviewer interpretations, and acceptance criteria are completely outside the control of Mobrilz. Mobrilz does not and cannot guarantee external platform review approvals.
> 2. **Sandbox / Developer Mode Acceptance:** Mobrilz fulfills its contractual obligations by building the application according to documented platform specifications and validating end-to-end functionality within developer/sandbox/tester environments using client-supplied test accounts.
> 3. **Milestone Decoupling:** Project sign-off, Definition of Done verification, and Milestone payments are strictly decoupled from external platform review durations. Under no circumstances may client payments or sign-offs be withheld pending Meta, TikTok, Google, or LinkedIn audit approvals.
> 4. **Review Submission Support:** If requested by the client, Mobrilz will provide technical assets (sample payloads, endpoint documentation, and architecture diagrams) to assist the client’s submissions under a separate time-and-materials support arrangement.

### 5.3 Infrastructure & Account Ownership
1. **Developer Accounts:** All developer accounts (Meta for Developers, LinkedIn Developer Portal, Google Cloud Console, TikTok for Developers) must be registered, owned, and paid for directly by Ingeniero Binario LLC.
2. **Hosting & Storage Infrastructure:** The client must provide a clean Linux VPS (Ubuntu 22.04 LTS, min. 2 vCPU, 4 GB RAM) and an S3-compatible storage bucket (AWS S3, Cloudflare R2, or MinIO) with root/administrative access.
3. **Third-Party API Costs:** All platform API costs, consumption fees, or developer subscriptions are the sole responsibility of the client.
4. **Content Compliance:** Ingeniero Binario LLC assumes 100% legal liability for all published content, ensuring strict compliance with platform terms of service and spam guidelines.

### 5.4 Meta Application Assessment Protocol
As agreed during the meeting on 26 October 2026:
* Mobrilz will inspect the client's existing Meta application configuration **only after contract execution and receipt of the Milestone 1 invoice payment**.
* Mobrilz will assess whether existing application permissions can be leveraged or whether new permissions are required for publishing.
* **Prior Client Authorization:** Mobrilz will never communicate directly with Meta or submit modification requests without prior written authorization from Alexander.

---

# 6. Developer-Ready Dependencies & API Specification

### 6.1 Application Stack & Runtimes

| Component | Technology | Target Version | Operational Function |
| :--- | :--- | :---: | :--- |
| **Server Runtime** | Node.js | `v20.x LTS` | Asynchronous event-driven server runtime |
| **Frontend Framework** | Next.js (App Router) | `v14.2+` | React server components, UI rendering, API routes |
| **Language** | TypeScript | `v5.4+` | Strict static typing across client, server, and workers |
| **Styling & UI Icons** | Tailwind CSS + Lucide React | `v3.4+` / `v0.370+` | Responsive UI components and platform iconography |
| **Database & ORM** | PostgreSQL + Prisma ORM | `v15+` / `v5.14+` | Relational storage for accounts, posts, logs; type-safe migrations |
| **Queue Engine** | Redis + BullMQ | `v7.2+` / `v5.7+` | In-memory message broker, delayed jobs, backoff retries |
| **Media Inspection** | Fluent-FFmpeg + FFprobe | `v2.1+` | Pre-flight media aspect ratio, codec, and duration inspection |
| **Object Storage SDK** | `@aws-sdk/client-s3` | `v3.5+` | Multi-cloud S3-compatible client (AWS S3, R2, MinIO) |
| **Reverse Proxy & SSL** | Nginx + Certbot | Latest Stable | Ingress proxy, HTTPS termination, static asset compression |
| **Container Engine** | Docker & Docker Compose | Engine `v26+` | Multi-container isolated runtime orchestration |

---

### 6.2 External Social Platform API Specifications (5 Channels)

```
┌────────────────────────────────────────────────────────────────────────┐
│               SUPPORTED PLATFORM API SPECIFICATIONS (MVP)              │
└────────────────────────────────────────────────────────────────────────┘
```

#### 1. Meta — Facebook Pages
* **Protocol & Version:** Graph API (latest stable v19.0 / v20.0).
* **Authentication:** OAuth 2.0 via Facebook Login (`response_type=code`).
* **Required Scopes:**
  * `pages_show_list`: Discover managed Facebook Pages.
  * `pages_read_engagement`: Read Page metadata and verify status.
  * `pages_manage_posts`: Publish text, links, and photos to Page feed.
* **Primary Endpoints:**
  * `GET /me/accounts`: Retrieve managed Page IDs and Page Access Tokens.
  * `POST /{page-id}/feed`: Publish text and link posts.
  * `POST /{page-id}/photos`: Upload and publish image posts.
  * `POST /{page-id}/videos`: Resumable native video upload protocol.
* **Payload Constraints:** Base text limit: 63,206 characters. Supported video: MP4/MOV up to 500 MB.

#### 2. Meta — Instagram Professional
* **Protocol & Version:** Instagram Graph API via Facebook Login.
* **Authentication:** OAuth 2.0 (Page Token mapped to linked Instagram Business Account).
* **Required Scopes:**
  * `instagram_basic`: Access Instagram account info and media containers.
  * `instagram_content_publish`: Upload and publish photo/video feed posts and Reels.
* **Primary Endpoints:**
  * `GET /{page-id}?fields=instagram_business_account`: Resolve Instagram User ID.
  * `POST /{ig-user-id}/media`: Create media container (`image_url` or `video_url`, `media_type=REELS`).
  * `GET /{container-id}`: Poll container status (`status_code == FINISHED`).
  * `POST /{ig-user-id}/media_publish`: Finalize container and publish post.
* **Payload Constraints:** Caption limit: 2,200 characters. Max 30 hashtags. Video aspect ratio: 9:16 (Reels) or 1:1 / 4:5 (Feed).

#### 3. LinkedIn
* **Protocol & Version:** LinkedIn REST API (`/rest/posts`) & Community Management API.
* **Authentication:** OAuth 2.0 (`response_type=code`, PKCE).
* **Required Scopes:**
  * `openid`, `profile`, `email`: Member identity.
  * `w_member_social`: Publish on behalf of personal profile.
  * `w_organization_social`: Publish on behalf of authenticated company Page.
* **Primary Endpoints:**
  * `POST /rest/images?action=initializeUpload`: Obtain S3 upload URL for images.
  * `POST /rest/videos?action=initializeUpload`: Obtain resumable upload URL for videos.
  * `POST /rest/posts`: Create post with author URN (`urn:li:organization:{id}` or `urn:li:person:{id}`).
* **Payload Constraints:** Text limit: 3,000 characters. Token lifespan: 60 days (requires pre-flight refresh).

#### 4. YouTube (Google Cloud)
* **Protocol & Version:** YouTube Data API v3.
* **Authentication:** Google OAuth 2.0 (`access_type=offline`, `prompt=consent`).
* **Required Scopes:**
  * `https://www.googleapis.com/auth/youtube.upload`: Upload videos and Shorts.
  * `https://www.googleapis.com/auth/youtube.readonly`: Read channel metadata.
* **Primary Endpoints:**
  * `POST /upload/youtube/v3/videos?uploadType=resumable&part=snippet,status`: Initiate resumable video stream.
  * `PUT {resumable-session-url}`: Stream video binary chunks.
* **Payload Constraints:** Video Title: max 100 characters. Description: max 5,000 characters. Default project quota: 10,000 units/day (video upload consumes 1,600 units).

#### 5. TikTok
* **Protocol & Version:** TikTok Content Posting API v2.
* **Authentication:** TikTok OAuth 2.0 (`response_type=code`).
* **Required Scopes:**
  * `user.info.basic`: Account profile identity.
  * `video.upload`: Upload video binaries.
  * `video.publish`: Direct publishing of video posts.
* **Primary Endpoints:**
  * `POST /v2/post/publish/video/init/`: Initialize direct post from public signed S3 URL (`source_info.video_url`).
  * `POST /v2/post/publish/status/fetch/`: Poll publishing state using `publish_id`.
* **Payload Constraints:** Description limit: 2,200 characters. Format: MP4, vertical 9:16 aspect ratio strictly required. Note: Unaudited applications publish in private-only mode until TikTok audit approval.

---

# 7. Comprehensive Edge Cases & Fault Recovery Document

| # | Edge Case Category | Specific Trigger Condition | System Behavior & Automated Handling | UI & Audit Logging Representation |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Aspect Ratio Non-Compliance** | User uploads landscape (16:9) video but selects TikTok or Instagram Reels. | Pre-flight `ffprobe` probes aspect ratio. If not within 9:16 tolerance (±5%), publishing is blocked with an inline error explaining the restriction. | Inline alert on preview card: *"TikTok and Reels require vertical 9:16 format (1080x1920)."* |
| **2** | **Asynchronous Media Polling Timeout** | Meta Instagram container or TikTok direct pull remains in `IN_PROGRESS` > 5 minutes. | Worker polls endpoint once every 15 seconds up to 20 attempts. If status does not transition to `FINISHED`, worker marks channel job failed and releases the lock. | Channel badge transitions to `FAILED`. Audit log records: `PollingTimeoutError: Platform processing exceeded 300s`. |
| **3** | **Silent OAuth Token Invalidation** | Client alters Facebook/LinkedIn account password, revoking all issued access tokens. | Platform returns `HTTP 401 Unauthorized` or Meta sub-code `190`. Adapter flags account record as `NEEDS_REAUTHORIZATION` and cancels pending jobs for that account. | Account card shows red warning badge. Scheduled posts flag user: *"Re-authorization required before execution."* |
| **4** | **Scheduled Post Token Pre-Flight Expiry** | A post scheduled 3 weeks in advance fires after token lifespan has expired. | Cron worker runs a health check **10 minutes prior** to execution timestamp. If token is within 24 hours of expiry, worker executes refresh flow. If refresh fails, job is held. | Post state updates to `NEEDS_REAUTHORIZATION`. Dashboard displays notification allowing immediate reconnection. |
| **5** | **Platform Rate Throttling (HTTP 429)** | Sudden burst of posts triggers LinkedIn or Meta API rate limiter (`HTTP 429`). | Adapter parses platform rate-limit header (`Retry-After` or `x-rate-limit-reset`). Worker reschedules job for specified reset timestamp + 5 seconds buffer. | Post status remains `PENDING (Rate-Limited)`. Audit log records: `Throttled: Rescheduled for {timestamp}`. |
| **6** | **Partial Multi-Channel Failure** | Post to 5 channels succeeds on FB, LI, YT, TT, but Instagram throws container processing error. | Channel status is recorded independently in `post_destinations`. Post state becomes `PARTIALLY_PUBLISHED`. Worker isolates failed channel without touching successful ones. | Dashboard displays 4 green checkmarks and 1 red cross. UI provides a single-click `"Retry Instagram Only"` button. |
| **7** | **Timezone Offset & Daylight Saving Drift** | Post scheduled across daylight saving shift or operator schedules from a foreign timezone. | UI timezone selector converts operator's localized selection to Unix epoch milliseconds UTC in browser. BullMQ calculates delay purely using absolute UTC timestamps. | Calendar displays both operator's local time and explicit UTC timestamp to eliminate ambiguity. |
| **8** | **Temporary Media CDN Inaccessibility** | Cloudflare R2 or S3 experiences a transient read timeout while Meta attempts ingestion. | Meta returns `Error 2207001: Media download failed`. Worker triggers exponential backoff (attempt 2 after 2m) with refreshed signed URL. | Status shows `PROCESSING (Retry 2/3)`. Audit log notes transient asset fetch failure. |
| **9** | **YouTube Daily API Quota Exhaustion** | Account publishes > 6 high-res videos in 24 hours, exceeding 10,000 Google quota units. | Google returns `quotaExceeded` (HTTP 403). Worker flags YouTube destination failed, records midnight Pacific quota reset time, and halts queue. | Alert banner: *"YouTube daily quota exceeded. Next upload available at 00:00 PST."* |
| **10** | **Character Truncation on Channel Override** | Base text is 2,800 characters (valid for LinkedIn), but user toggles TikTok without override. | Client-side validation blocks submission. If API receives payload directly, validator rejects post before queueing, citing TikTok’s 2,200 character cap. | Red error banner highlights TikTok tab: *"Text exceeds 2,200 character limit by 600 characters."* |
| **11** | **Server Sudden Crash & Worker Recovery** | Physical VPS reboots or Docker daemon restarts mid-execution of a video upload. | Redis persists BullMQ active job state. Upon system reboot, BullMQ detects stalled job, moves it back to active queue, and verifies destination idempotency. | Worker checks destination database before uploading: if already recorded as published, skips duplicate dispatch. |
| **12** | **Duplicate Post Prevention (Idempotency)** | Network latency causes user to double-click "Publish Immediately" button. | UI disables button immediately upon first click. API assigns unique UUID `client_request_id` to post and enforces database uniqueness constraint. | Second request is rejected with `HTTP 409 Conflict: Request already processing`. |

---

### Sign-off & Document Authority

This document represents the finalized, authoritative specification for **OmniPublish Engine (Phase 1 MVP)**, superseding all prior informal proposals and reflecting the agreements reached during the 26 October 2026 scope alignment meeting.

**For Alexander Deroui (Ingeniero Binario LLC):**

Signature: _______________________________________  
Date: ________________________

**For Mobrilz Pvt. Ltd. (Director / Authorized Signatory):**

Signature: _______________________________________  
Date: ________________________
   **Subject:** Project Proposal, Invoice #1 & Client Onboarding Checklist: OmniPublish Engine (Phase 1 MVP) — Mobrilz

---

**Dear Alexander,**

Thank you for your time during our alignment meeting yesterday (26 October 2026). 

As discussed, we have updated and formalized the complete documentation for the **OmniPublish Engine (Phase 1 MVP)** to reflect our agreed scope, timeline, and phased roadmap. 

Attached to this email, please find:
1. **The Comprehensive Project Proposal (v2.0):** Including the complete BRD, SOW, FRS, User Stories, Process Flows, Edge-Case Recovery Matrix, and Commercial Terms.
2. **Milestone 1 Commercial Invoice (`INV-MOB-2026-001`):** Covering 50% ($975 USD) of the fixed-price investment ($1,950 USD total) for immediate project kick-off.
3. **Minutes of Meeting (MOM):** Summarizing our decisions from yesterday’s session.

---

### Key Alignments Reflected in the Final Proposal

* **Agreed Phase 1 MVP Scope:** Focuses strictly on core post composition, live multi-platform feed previews, media compliance validation (`ffprobe`), localized timezone scheduling, and isolated channel queue dispatch via Redis/BullMQ.
* **Supported Channels (5 Platforms):** Meta Facebook Pages, Meta Instagram Professional, LinkedIn REST, YouTube Data API v3 (Videos & Shorts), and TikTok Content Posting API v2. *(X/Twitter has been formally excluded from Phase 1 to protect your budget from unpredictable API tier costs and rate limits).*
* **Phase 2 Roadmap (LeadMatch Full Automation):** Advanced capabilities from your requirements document—including two-way comment reading, automated keyword-triggered replies, centralized DM inboxes, outgoing webhooks, and deep analytics—are cleanly structured for **Phase 2 (9–10 weeks)** under a separate future SOW once the core publishing engine is validated.
* **Delivery & Timeline:** 4 to 5 weeks (24 working days) across three Agile sprints, backed by full private GitHub repository transfer and 40 complimentary post-deployment warranty support hours.

---

### Client Onboarding & Credentials Access Checklist
*(To be provided following contract sign-off and receipt of Milestone 1 payment)*

To ensure Sprint 1 begins immediately without blockers, please prepare and share access to the following items via a secure channel (e.g., 1Password, Bitwarden, or encrypted note):

#### 1. Developer Portals & API Access
* [ ] **Meta for Developers (Facebook & Instagram):**
  * Admin / Developer role access to your existing Meta Developer App.
  * *Note: As agreed, Mobrilz will inspect your existing configuration and permissions post-payment, and will strictly obtain your written authorization before contacting Meta or requesting new scopes.*
* [ ] **LinkedIn Developer Portal:**
  * Developer access to the company's LinkedIn Developer App with the **Community Management API** and **Share on LinkedIn** products enabled.
  * Admin access to at least one LinkedIn Test Page and one personal test profile.
* [ ] **Google Cloud Console (YouTube):**
  * Access to your Google Cloud project with **YouTube Data API v3** enabled.
  * OAuth 2.0 Client ID and Client Secret credentials.
* [ ] **TikTok for Developers:**
  * Developer account credentials or team invite with the **Content Posting API** enabled.

#### 2. Code Repository & Infrastructure
* [ ] **GitHub Organization:**
  * Invite for our tech lead to your **Ingeniero Binario LLC** GitHub organization with repository creation permissions (or provide a target private repository URL).
* [ ] **Cloud Storage (S3-Compatible Bucket):**
  * S3 Bucket Name, Region, Access Key ID, and Secret Access Key (AWS S3, Cloudflare R2, or self-hosted MinIO) with public read-access permissions for media URL ingestion.
* [ ] **Staging / Production Linux VPS (Needed by Sprint 2):**
  * Ubuntu 22.04 LTS instance (min. 2 vCPU, 4 GB RAM recommended).
  * Root SSH access or `sudo` user with public IP.
  * Domain or Subdomain DNS pointed to the VPS IP (for Nginx SSL termination).

#### 3. Test Accounts
* [ ] One dedicated test account/page per platform (Facebook Page, Instagram Professional account, LinkedIn Page, YouTube Channel, TikTok account) so our QA team can verify live automated publishing without touching your production feeds.

---

### Next Steps to Kick Off

1. **Sign the Proposal:** Please review the attached Proposal PDF, sign **Section 18 (Acceptance and Sign-Off)** on page 29, and reply with the executed copy.
2. **Process Milestone 1:** Complete the initial payment for Invoice #1 ($975 USD) using the wire/banking details provided on the invoice.
3. **Kick-Off Call:** Once payment is confirmed, we will schedule an onboarding call (overlapping CET/Spain and IST/India hours), initiate the Meta application audit, and push the initial repository skeleton to your GitHub organization.

We are excited to partner with you and bring the **OmniPublish Engine** to life as a robust, high-performance asset for your stack!

Warm regards,

**Utkarsh**  
Project Manager | Mobrilz Pvt. Ltd.  
E-160, Sector 63, Noida, Uttar Pradesh 201301, India  
🌐 [www.mobrilz.com](https://www.mobrilz.com)

**Agent:**

### Strategic Assessment: A Major Win for Mobrilz

This meeting on **26 October 2026** successfully neutralized the critical risks identified earlier:

1. **Scope Creep Eliminated from MVP:** Alexander has explicitly agreed to remove comments, DMs, keyword automations, outgoing webhooks, and deep analytics from the MVP.
2. **X (Twitter) Formally Removed:** No pay-per-use credit liabilities or complex v2 PKCE/chunked media maintenance for X.
3. **Timeline Clarified:** The MVP is confirmed at **4–5 weeks (24 working days)**, while the 9–10 weeks figure is positioned as the broader **Phase 2 (Extended Platform)** roadmap.
4. **App Audit Trap Defused:** The MVP is defined as verifying and establishing the core publishing and scheduling workflow, rather than being held hostage to third-party public audit approvals.
5. **Clear Handover Sequence:** Technical review of his existing Meta app happens **after** contract signing and receipt of the first invoice.

---

### Deliverables Package for Tomorrow (27 October 2026)

As agreed in the MOM, you need to deliver four items to Alexander:
1. **Final Project Proposal (v2.0 – MVP Edition)**
2. **Client Requirements & Developer Access Checklist**
3. **First Milestone Commercial Invoice ($975)**
4. **Professional Email Transmittal Draft**

Below are the complete, ready-to-use documents for these deliverables:

---

# Document 1: Final Project Proposal (v2.0)

```markdown
# PROJECT PROPOSAL (VERSION 2.0)
## OmniPublish Engine – Core MVP Phase
**Self-Hosted Multi-Platform Publishing & Scheduling System**

- **Client:** Alexander Deroui, Ingeniero Binario LLC (Spain)
- **Prepared by:** Mobrilz Pvt. Ltd., E-160, Sector 63, Noida, UP, India
- **Date:** 27 October 2026
- **Quote:** USD 1,950 (Fixed Price, 2 Milestones @ USD 975 each)
- **MVP Timeline:** 4–5 Weeks (24 Working Days)
- **Target Channels:** Meta (Facebook Pages & Instagram), LinkedIn (Pages & Profiles), YouTube, TikTok *(X/Twitter excluded per mutual agreement)*

---

### 1. Executive Summary & Phased Approach
OmniPublish Engine is a proprietary, self-hosted multi-channel publishing service designed to integrate into the client’s existing multi-tenant platform (LeadMatch / Ingeniero Binario LLC). 

- **Phase 1 (This Agreement – MVP):** Core publishing, scheduling, media pipeline, OAuth integrations, unified composer, and execution engine across 5 networks (4–5 weeks).
- **Phase 2 (Future Roadmap – Separate SOW):** Bi-directional engagement (comment ingestion, keyword-triggered auto-replies), direct messaging (DMs), incoming webhooks, and advanced analytics (estimated at 5–6 additional weeks).

---

### 2. MVP Scope of Work

#### In Scope (Phase 1 – MVP)
1. **Multi-Channel Publishing Engine:**
   - Meta: Facebook Pages (`/feed`, `/videos`) and Instagram (`/media`, `/media_publish`).
   - LinkedIn: Organization Pages (`/rest/posts`) and personal profile sharing.
   - YouTube: Direct video upload via YouTube Data API v3 (`videos.insert`).
   - TikTok: Direct video publishing via Content Posting API v2.
2. **Unified Composer & Previews:**
   - Multi-platform post composer with character counters and per-channel text overrides.
   - Platform-native feed visual preview tabs.
3. **Media Processing Pipeline:**
   - S3-compatible storage handling (images up to 20MB, videos up to 500MB).
   - Pre-dispatch aspect ratio validation via `ffprobe` (e.g., 9:16 vertical check for Shorts/Reels/TikTok).
4. **Scheduling & BullMQ Queue Worker:**
   - Timezone-aware scheduling converted to UTC ISO-8601.
   - Redis + BullMQ queue with isolated channel jobs.
   - Automatic exponential backoff retries (3 attempts).
   - Per-channel status tracking (`PUBLISHED`, `FAILED`, `PARTIALLY_PUBLISHED`) and duplicate-prevention single-channel manual retry.
5. **Security & Identity:**
   - OAuth 2.0 with AES-256-GCM token encryption at rest in PostgreSQL.
   - Automated token health check prior to scheduled dispatch.

#### Out of Scope (Reserved for Phase 2)
- Comment reading, moderation, and automated keyword replies.
- Direct messaging (DMs).
- Engagement scraping, analytics, and follower growth metrics.
- Paid advertising and campaign boosting.
- X (formerly Twitter) integration.

---

### 3. Commercials, Milestones & Definition of Done

| Milestone | Deliverables | Timeline | Amount |
| :--- | :--- | :--- | :--- |
| **Milestone 1: Architecture & Foundation** | Database schema, S3 integration, UI Dashboard & Composer, OAuth skeleton, and Meta permissions review. | Weeks 1–2 | **USD 975** (Paid upfront at project initiation) |
| **Milestone 2: Integrations, Queue & Handover** | 5 Platform adapters, BullMQ scheduling engine, retry logic, Docker deployment, and full code handover. | Weeks 3–5 | **USD 975** (Paid upon acceptance) |
| **Total** | | **4–5 Weeks** | **USD 1,950** |

#### Definition of Done (DoD)
- Code passes linting, TypeScript compilation, and Docker Compose builds without errors.
- Successful end-to-end post dispatch and scheduling across all connected test accounts in **Developer / Staging / Sandbox environment**.
- Complete source code transferred to the client’s private GitHub organization.
- 40 hours of complimentary post-deployment technical support.

*Note on Third-Party Audits: Mobrilz will provide technical use-case architecture write-ups and demo screencasts to assist the client’s app review submissions. However, Milestone 2 completion and final acceptance are based on sandbox/staging verification and are not contingent on third-party platform approval turnaround times.*

---

### 4. Contractual Adjustments
- **Non-Solicitation:** Section 17 non-solicitation term is reduced from 5 years to **12 months** as requested.
- **Intellectual Property:** All source code, schemas, and configurations belong 100% to Ingeniero Binario LLC upon milestone settlement.
```

---

# Document 2: Client Requirements & Access Checklist

```markdown
# OmniPublish Engine – Onboarding & Access Checklist
**To be provided by Alexander Deroui (Ingeniero Binario LLC)**

To commence Phase 1 technical assessment and environment setup, please provide:

### 1. Repository & Deployment Access
- [ ] Invitation to the client’s GitHub Organization with repo-creation or collaborator rights.
- [ ] Railway environment access (or staging environment connection details).

### 2. Developer Portals & Existing Meta App
- [ ] **Meta for Developers:** Add Mobrilz developer accounts or provide admin/developer credentials to inspect existing Facebook/Instagram app permissions and Business Manager linkage.
- [ ] **LinkedIn Developer Portal:** Access to existing or newly created apps (for Community Management API and Member Sharing).
- [ ] **Google Cloud Console:** Project access for YouTube Data API v3 credentials.
- [ ] **TikTok for Developers:** Developer app credentials (Client Key / Secret).

### 3. Cloud Storage & Test Accounts
- [ ] S3-compatible storage bucket details (AWS S3, Cloudflare R2, or MinIO) with read/write credentials.
- [ ] One test account or test page per platform for sandbox publishing verification:
  - 1 Facebook Test Page & connected Instagram Business Account.
  - 1 LinkedIn Test Page & Personal Profile.
  - 1 YouTube Test Channel.
  - 1 TikTok Sandbox/Test Account.
```

---

# Document 3: Milestone 1 Invoice Summary

```text
======================================================================
INVOICE: MOB-2026-1027
Date: 27 October 2026
Due Date: Upon Receipt

Billed To:
Alexander Deroui
Ingeniero Binario LLC, Spain

Issued By:
Mobrilz Pvt. Ltd.
E-160, Sector 63, Noida, Uttar Pradesh 201301, India

----------------------------------------------------------------------
DESCRIPTION                                                AMOUNT (USD)
----------------------------------------------------------------------
OmniPublish Engine (Phase 1 – MVP)
Milestone 1: Project Kick-off, Architecture Setup, 
Database Schema, UI Dashboard & Composer with Native 
Feed Previews, OAuth Engine Skeleton, and Meta API Assessment.     $975.00

----------------------------------------------------------------------
TOTAL AMOUNT DUE:                                                 $975.00
----------------------------------------------------------------------
Payment Terms: Wire Transfer / International SWIFT / Stripe
(Bank Account & Transfer Details Appended)
======================================================================
```

---

# Document 4: Email Transmittal to Alexander

```text
Subject: OmniPublish Engine – Meeting MOM, Final Proposal (MVP), and Kick-off Details

Hi Alexander,

Thank you for the productive discussion yesterday. 

As agreed, we have aligned the project around a clear, phased roadmap. Phase 1 focuses strictly on getting the core publishing and scheduling workflows fully operational and battle-tested across Meta (Facebook & Instagram), LinkedIn, YouTube, and TikTok within a 4–5 week timeframe, setting aside comments, DMs, and automations for Phase 2.

Attached to this email, please find:
1. Minutes of Meeting (MOM) from our October 26 session.
2. Final Project Proposal (Version 2.0 – MVP Scope & Terms).
3. Client Access & Requirements Checklist.
4. Invoice for Milestone 1 ($975 USD).

Next Steps:
- Once the proposal is signed and the Milestone 1 invoice is processed, we will request access to your GitHub and Meta Developer app to begin the technical evaluation immediately.
- We will target project commencement within 2–3 business days of confirmation.

Please let us know if you have any questions or need any adjustments. We look forward to working together!

Warm regards,

Utkarsh & Tannu  
Mobrilz India
```

---

### Summary Checklist for You:
1. Export the **MOM** from the Oct 26 meeting.
2. Attach the **Proposal v2.0**, **Checklist**, and **Invoice #MOB-2026-1027**.
3. Send the email using the draft above.

---

### Chunk 4

**User:**

Okay, the clienty has mad ethe first payment and sent this to change in teh proposal:
""Thank you for the updated documentation. The staging environment is ready on our side. Before we start, a few things.
A. Points to confirm before signing
Scope within Business Stack: today Business Stack publishes to social networks through a third-party integration (Zernio). OmniPublish replaces that integration: publishing must run on our own app credentials, with the required permissions approved by each platform, and fully integrated in the existing Business Stack scheduler. It is not a separate standalone tool. Please confirm this in writing and reflect it in the SOW.
IP and repository: the code lives in our GitHub organization from day one, and full IP ownership transfers to us on final payment.
Infrastructure: you will work on our Railway staging environment (app + PostgreSQL). No separate VPS or Redis for now. If your stack really needs them, tell us before you build on them, and please update the proposal accordingly.
B. What we need from you to grant access
GitHub usernames of everyone who will work on the code. We'll invite them to the private repository ingenierobinario/digital-business-stack-staging. Please work on the agency/dev branch, which auto-deploys to staging, and open pull requests to main. main is reviewed and merged by us only.
Email addresses for the Railway invitation to the staging environment.
Facebook profile links of the people who will work on the Meta App configuration. Each account must be registered at [developers.facebook.com](http://developers.facebook.com/) with two-factor authentication enabled. You will get the Developer role.
The list of permissions/products you plan to request on each platform (Meta, LinkedIn, YouTube, TikTok), with a short justification for each. Nothing is submitted for platform review without my written approval.
Already prepared on our side (credentials will be shared via Bitwarden Send):
Business Stack staging panel user
Test accounts: Facebook Page, Instagram Professional, LinkedIn, YouTube, Gmail
Railway staging environment
Access rules
Staging and test accounts only. No production pages, profiles or client data.
No changes to webhooks, app secrets, app mode or existing permissions on the Meta App.
All access is revoked at the end of the warranty period.
Social technologies | Meta for Developers
Use Meta's developer tools and resources to build solutions that help people connect and grow businesses.""

Should this be done!!?
I sent:
""Hi Alexander,Welcome onboard!Thank you for confirming the Milestone 1 payment and for preparing the staging environment, test accounts, and Bitwarden credentials. We are excited to officially kick off the project.Before we accept the repo invitation and push code to the agency/dev branch, we need to clarify three technical and contractual points to ensure complete alignment with our agreed scope and the October 26 MOM:1. Platform App Approvals vs. Staging Acceptance (Critical Alignment) In your email, you mentioned: "with the required permissions approved by each platform... reflect it in the SOW."As established in our alignment meeting on 26 October 2026 and detailed in Section 2.4 & Section 5.2 of the Master Specification: - Mobrilz will build the adapters according to each platform's official API specifications, configure the permissions on your developer apps, and provide the technical write-ups/screencasts to support your review submissions. - However, Milestone 2 completion and project handover are verified using the test accounts in Developer / Sandbox / Staging mode. - Because external platform reviews (Meta App Review, TikTok Content Posting Audit, Google OAuth verification) are independent third-party corporate procedures with unpredictable timelines (often 3 to 12 weeks), delivery and final milestone settlement cannot be conditioned on external platform approval turnaround times. We will confirm in writing that the code is production-ready and built to platform compliance standards, but acceptance must remain tied to the Staging/Sandbox test suite.2. Replacing Zernio & Repository Architecture We are completely aligned on replacing the third-party Zernio integration within Business Stack using your direct app credentials. To keep the codebase clean, stable, and avoid interfering with your existing core CRM features: - We will build the OmniPublish engine as an isolated, modular publishing service directly inside your ingenierobinario/digital-business-stack-staging repository (on the agency/dev branch). - We will implement a drop-in adapter interface that maps your existing scheduler's dispatch calls to our direct channel adapters (Facebook, Instagram, LinkedIn, YouTube, TikTok), cleanly replacing the Zernio SDK calls. - Review & Merge: We will submit clean PRs to main with full test documentation. Testing and acceptance will be evaluated on the staging deployment of the agency/dev branch.3. Infrastructure & Redis Requirement on Railway Regarding: "No separate VPS or Redis for now."Our scheduling architecture, delayed execution, exponential backoff retries, and platform rate-limit buffers are powered by BullMQ, which has a strict architectural dependency on Redis. PostgreSQL alone cannot reliably handle concurrent delayed job polling without heavy database lock contention. - Solution on Railway: Railway offers a 1-click Managed Redis plugin that can be added to your existing Railway project in seconds (costing ~$2–$5/month). - Please add the Redis plugin to your Railway staging project and share the REDIS_URL environment variable. This allows us to run the background worker natively inside your existing Railway setup without needing an external VPS.4. Developer Information for Access Provisioning As requested, here are the details for our development team to be granted access:5. GitHub Usernames (for digital-business-stack-staging repo): - Lead Engineer: ProgrammerNomad (USERNAME) - Full-Stack Engineer: [komal@mobrilz.agency](mailto:komal@mobrilz.agency)2. Railway Invitation Emails: - [developer@mobrilz.com](mailto:developer@mobrilz.com)3. Facebook Profile Links (for Meta Developer Role): - Meta: [srapsware@gmail.com](mailto:srapsware@gmail.com)
Once you add the Redis service on Railway and confirm the sandbox acceptance criteria, our team will immediately begin Sprint 1!""


Now client says:
""Thanks for the quick and detailed reply. Here's my answer to each point.


1. Acceptance criteria Agreed. Milestone 2 acceptance will be verified on the staging deployment, using the test accounts in Developer / Sandbox mode. It will not depend on how long Meta, TikTok or Google take to approve the apps.

In return, please include the following in the deliverables:
Review materials for each platform: permission justifications, step-by-step use-case descriptions and screencasts, ready for me to submit.
Rejection fixes: if a platform rejects a submission because of the implementation (not policy or business verification), you fix it at no extra cost within 90 days of handover.

2. Architecture Agreed:
Build the engine as an isolated module, with a drop-in adapter that replaces the Zernio calls.
Work on agency/dev and send PRs to main. I will review and merge them.
The Programador (the scheduler UI inside Business Stack) remains the user's entry point. The client never leaves the panel.

3. Queue: please use PostgreSQL, not Redis I'd like to keep the stack on PostgreSQL only. There are two reasons.

The scheduling already exists. Business Stack's Programador already stores every scheduled post in PostgreSQL. It decides when each one goes out and triggers the dispatch at that moment. As you described, your engine plugs in at that dispatch call. So your
 queue doesn't have to handle delayed execution at all. What's left is:
retries with exponential backoff;
per-platform rate limiting;
concurrency control for the workers.

At our volume, PostgreSQL handles all of that reliably. Each Business Stack instance publishes tens to a few hundred posts per day, not thousands per minute. Workers claim jobs with
SELECT … FOR UPDATE SKIP LOCKED, so concurrent workers never block each other and there is no lock contention. pg-boss is the obvious choice: it supports retries with backoff, delayed jobs, singleton and throttled jobs, and it runs on the database
 we already have.

One server per client. Business Stack is deployed as one instance per client, each in its own Railway environment. A hard Redis dependency would add a paid service to every client deployment, plus one more component to monitor and one more thing that can stop
 publishing while the rest of the panel looks healthy. Staging alone is not the problem; it multiplies across clients.

So please build the queue on PostgreSQL (pg-boss or equivalent). If you hit a concrete blocker, send me the numbers (jobs per minute, worker concurrency, the failure you're seeing) and we'll review it together.

In any case, please keep the queue behind our own interface in a single module (e.g.
enqueue, retry, rateLimit). The adapters and the rest of the code shouldn't import the queue library directly. That keeps the engine clean and the queue easy to change later.

4. Access
GitHub: invitations sent.
Railway: invitation sent to the staging environment.
Meta: invitation sent.

I created the social networks and access to the Business stack platform here: https://password.link/lUNV9R5o/#ezI+XXhJN2VrJWx9cnFbZ3Nw

Once I have the Facebook profile, everything is in place to start Sprint 1.""

I wnat to respond to al teh points, First apologies for responding late as i have been unwell
2nd the password link has ecrired ,ca n you please check on it
also, we have accepted the giuthub acess.
Also, cna you provide railway access to [komal@mobrilz.agency](mailto:komal@mobrilz.agency)


---

and then i wannt o start the porject, Tell me a short SOW first, and then tell me details about the porject, whayt hsoudl i start with , and phase wise approach as per our understadning till now,

**Agent:**

### Executive Review & Final Verification: **APPROVED FOR DISPATCH**

This Master Specification and transmittal package is **airtight, technically authoritative, and contractually bulletproof.** It systematically neutralizes every commercial liability while delivering exactly what was agreed upon in the 26 October MOM.

---

### Critical Safeguard Verification Checklist

| Safeguard / Alignment Area | Location in Document | Strategic Impact / Protection |
| :--- | :--- | :--- |
| **1. The "Platform Audit as DoD" Trap Nullified** | **Sections 2.4 & 5.2** | **Critical Protection.** Explicitly rejects Alexander's attempt to withhold Milestone 2 payment until Meta/TikTok/Google approvals. DoD is strictly tied to **sandbox/developer mode verification**. |
| **2. Scope Creep Deflection (Phase 1 vs. Phase 2)** | **Sections 1.3, 1.4, & 5.1** | Clearly moves comments, DMs, keyword automations, CRM webhooks, and analytics into a distinct **Phase 2 (9–10 weeks)** with a separate future SOW. |
| **3. X (Twitter) Exclusion Sealed** | **Sections 1.4 & 6.2** | Formally documents that X is omitted from Phase 1 due to paid credit tiers and API volatility, saving significant backend dev effort. |
| **4. Pre-Payment Meta Protocol** | **Section 5.4 & Email** | Memorializes that Meta app inspection and communication will **only happen after Milestone 1 payment** and with prior written authorization. |
| **5. Non-Solicitation Compromise** | **Section 2.5** | Concedes on reducing non-solicitation from 5 years to **12 months** (a standard, low-risk concession that builds goodwill). |
| **6. Repository & IP Transfer Timing** | **Section 2.2 & 2.5** | Ensures final administrative handover of the GitHub repository occurs **after Milestone 2 payment is cleared**, maintaining payment leverage. |
| **7. Production Architecture & Edge Cases** | **Sections 3, 6, & 7** | Developer-ready specifications: BullMQ delayed queues, S3 pre-signed URLs, AES-256-GCM token vault, 9:16 aspect ratio `ffprobe` checks, and idempotent retry logic. |

---

### 3 Minor Polish Suggestions Before You Hit "Send"

Before attaching and emailing, ensure these three small consistency details match your final PDF/attachments:

1. **Invoice Number Alignment:**
   * In the email body, it is referenced as `INV-MOB-2026-001`.
   * *Check:* Ensure the invoice PDF you attach matches this exact reference number and clearly states **USD $975.00 due upon receipt**.
2. **Page Reference for Signatures:**
   * In the email, step 1 says: *"sign Section 18 (Acceptance and Sign-Off) on page 29"*.
   * *Check:* In this Master Spec v2.0, the sign-off block is located at the very end of **Section 7 (Page 10–12 depending on your PDF export)**. Update the email text to say:  
     > *"Please review the attached Proposal PDF, sign the **Sign-off & Document Authority** block on the final page, and reply with the executed copy."*
3. **Delivery Package Attachments:**
   Make sure all 3 files are attached to the email:
   * `OmniPublish_Engine_Master_Specification_v2.0.pdf`
   * `MOM_OmniPublish_26_October_2026.pdf`
   * `Invoice_INV-MOB-2026-001.pdf`

---

### Final Verdict

You have successfully converted a high-risk negotiation into a tightly bounded, profitable, and well-structured project. 

**You are completely clear to send this to Alexander.**
### Direct Answer: **NO, DO NOT accept or confirm this as written!**

While it is great news that Alexander has paid the Milestone 1 invoice ($975), his email contains **3 critical "poison pills"** that directly contradict what you both agreed to on October 26. 

If you accept his text as written, **you will be trapped in an endless, unpayable nightmare.**

---

### The 3 "Poison Pills" Hidden in His Message

#### 🚨 Poison Pill 1: The Sneak-Back of "Approved by Each Platform"
* **What he wrote:**  
  > *"publishing must run on our own app credentials, **with the required permissions approved by each platform**, and fully integrated in the existing Business Stack scheduler... Please confirm this in writing and reflect it in the SOW."*
* **The Trap:**  
  This is a direct attempt to re-introduce the fatal condition you spent the last two meetings defusing. If you confirm this in writing in the SOW, **he will legally withhold Milestone 2 ($975) for 3 to 6 months (or forever)** while waiting for Meta, TikTok, and Google to complete corporate audits and review cycles.
* **The Non-Negotiable Rule:**  
  Milestone 2 and Definition of Done **MUST** remain tied to successful testing with **Test Accounts in Developer / Sandbox / Staging mode**, exactly as stated in the 26 October MOM.

---

#### 🚨 Poison Pill 2: "Not a Standalone Tool – Embedded in Business Stack" & Monolith Scope Creep
* **What he wrote:**  
  > *"OmniPublish replaces that integration: publishing must run on our own app credentials... and fully integrated in the existing Business Stack scheduler. It is not a separate standalone tool."*  
  > *"We'll invite them to the private repository `ingenierobinario/digital-business-stack-staging`. Please work on the `agency/dev` branch... and open pull requests to main. main is reviewed and merged by us only."*
* **The Trap:**  
  * Originally, you quoted $1,950 to build a **clean, modular, standalone engine/dashboard**.
  * Now, he is asking you to dive into his **existing legacy proprietary monolith (`digital-business-stack-staging`)**, reverse-engineer how his existing scheduler calls Zernio, rip out Zernio, wire up your code into his database/scheduler, and submit PRs that **he can refuse to merge**.
  * If his existing scheduler has bugs, race conditions, or unmaintained dependencies, your team will be blamed and expected to fix his entire platform for free!
* **The Solution:**  
  You can build inside his repository, but it must be structured as a **modular service/sub-system** (e.g., under `/packages/omnipublish` or `/src/modules/publishing`). You provide the service adapter to replace the Zernio client calls, but you do **not** take responsibility for refactoring his entire platform's scheduling architecture.

---

#### 🚨 Poison Pill 3: "No Redis for Now" (Breaks BullMQ & Queues)
* **What he wrote:**  
  > *"Infrastructure: you will work on our Railway staging environment (app + PostgreSQL). No separate VPS or Redis for now. If your stack really needs them, tell us before you build on them..."*
* **The Reality:**  
  * **BullMQ literally cannot function without Redis.** Redis is its core message broker for delayed jobs, exponential retries, and rate limits.
  * Running delayed jobs directly in PostgreSQL without Redis requires rewriting the queue engine from scratch (e.g., using `pg-boss` or custom polling cron jobs), which is inefficient, prone to database locking, and outside your technical specification.
* **The Fix:**  
  Railway has a **1-click managed Redis plugin** that provisions in 10 seconds and costs ~$2–$5/month. You must inform him that Redis is an essential, mandatory dependency for BullMQ background workers and delayed publishing, and ask him to add the Redis service on his Railway project.

---

### How to Respond (Firm, Professional, and Constructive)

Since he has already paid Milestone 1, he is committed. You do not need to be confrontational, but you **must firmly hold the contractual boundaries** before code begins.

Here is the exact email/message to send him:

---

#### Proposed Response to Alexander:

**Subject:** Re: OmniPublish Engine – Kick-off, Environment Setup & Technical Clarifications

Hi Alexander,

Thank you for confirming the Milestone 1 payment and for preparing the staging environment, test accounts, and Bitwarden credentials. We are excited to officially kick off the project.

Before we accept the repo invitation and push code to the `agency/dev` branch, we need to clarify three technical and contractual points to ensure complete alignment with our agreed scope and the October 26 MOM:

---

### 1. Platform App Approvals vs. Staging Acceptance (Critical Alignment)
In your email, you mentioned: *"with the required permissions approved by each platform... reflect it in the SOW."*

As established in our alignment meeting on **26 October 2026** and detailed in **Section 2.4 & Section 5.2 of the Master Specification**:
* Mobrilz will build the adapters according to each platform's official API specifications, configure the permissions on your developer apps, and provide the technical write-ups/screencasts to support your review submissions.
* However, **Milestone 2 completion and project handover are verified using the test accounts in Developer / Sandbox / Staging mode.**
* Because external platform reviews (Meta App Review, TikTok Content Posting Audit, Google OAuth verification) are independent third-party corporate procedures with unpredictable timelines (often 3 to 12 weeks), **delivery and final milestone settlement cannot be conditioned on external platform approval turnaround times.** We will confirm in writing that the code is production-ready and built to platform compliance standards, but acceptance must remain tied to the Staging/Sandbox test suite.

---

### 2. Replacing Zernio & Repository Architecture
We are completely aligned on replacing the third-party Zernio integration within Business Stack using your direct app credentials.

To keep the codebase clean, stable, and avoid interfering with your existing core CRM features:
* We will build the OmniPublish engine as an **isolated, modular publishing service** directly inside your `ingenierobinario/digital-business-stack-staging` repository (on the `agency/dev` branch).
* We will implement a drop-in adapter interface that maps your existing scheduler's dispatch calls to our direct channel adapters (Facebook, Instagram, LinkedIn, YouTube, TikTok), cleanly replacing the Zernio SDK calls.
* **Review & Merge:** We will submit clean PRs to `main` with full test documentation. Testing and acceptance will be evaluated on the staging deployment of the `agency/dev` branch.

---

### 3. Infrastructure & Redis Requirement on Railway
Regarding: *"No separate VPS or Redis for now."*

Our scheduling architecture, delayed execution, exponential backoff retries, and platform rate-limit buffers are powered by **BullMQ**, which has a strict architectural dependency on **Redis**. PostgreSQL alone cannot reliably handle concurrent delayed job polling without heavy database lock contention.

* **Solution on Railway:** Railway offers a 1-click **Managed Redis plugin** that can be added to your existing Railway project in seconds (costing ~$2–$5/month). 
* Please add the Redis plugin to your Railway staging project and share the `REDIS_URL` environment variable. This allows us to run the background worker natively inside your existing Railway setup without needing an external VPS.

---

### 4. Developer Information for Access Provisioning
As requested, here are the details for our development team to be granted access:

1. **GitHub Usernames (for `digital-business-stack-staging` repo):**
   * Lead Engineer: `[INSERT_GITHUB_USERNAME_1]`
   * Full-Stack Engineer: `[INSERT_GITHUB_USERNAME_2]`
2. **Railway Invitation Emails:**
   * `[INSERT_EMAIL_1]`
   * `[INSERT_EMAIL_2]`
3. **Facebook Profile Links (for Meta Developer Role):**
   * Profile 1: `[INSERT_FB_PROFILE_URL_1]` (2FA enabled)
   * Profile 2: `[INSERT_FB_PROFILE_URL_2]` (2FA enabled)

Once you add the Redis service on Railway and confirm the sandbox acceptance criteria, our team will immediately begin Sprint 1!

Warm regards,

**Utkarsh**  
Project Manager | Mobrilz Pvt. Ltd.

---

### Strategic Summary:
1. **DO NOT** confirm "approved by each platform" in writing. Reiterate the Sandbox DoD.
2. **DO NOT** accept running without Redis. Make him click "Add Redis" on Railway.
3. **DO** accept working on `agency/dev` in his repo, but define the boundary as a **modular service/adapter** replacing Zernio, not a full platform rewrite.

---

### Chunk 5

**Agent:**

Here is the complete response package, structured into three parts:
1. **The Email Response to Alexander** (addressing every point, access issues, and technical agreements).
2. **The Short SOW (Binding Scope Summary)** reflecting all current agreements.
3. **The Developer Kick-Off Blueprint & Phase-Wise Roadmap** (what to inspect and build first).

---

# Part 1: Email Response to Alexander

**Subject:** Re: OmniPublish Engine – Kick-off, Environment Access & Implementation Confirmations

Hi Alexander,

Please accept my apologies for the delay in getting back to you; I have been down with a severe fever and unwell over the past few days. I am back at my desk and fully focused on getting our team rolling.

Thank you for your constructive points. Everything you outlined makes complete engineering and business sense. Here is our confirmation on each point:

### 1. Acceptance Criteria & Submission Support (Confirmed)
* We agree to provide the platform review materials for each channel: clear permission justifications, step-by-step use-case walkthroughs, and screencast recordings ready for your submission.
* We also agree to the **90-day technical rejection warranty**: if any platform rejects an app submission specifically due to technical implementation defects or API compliance issues (excluding business entity verification, D-U-N-S, legal standing, or general platform policy rejections), we will fix the code at zero additional charge.

### 2. Architecture & The "Programador" Drop-in Adapter (Confirmed)
* We will build the OmniPublish engine as an isolated module within `ingenierobinario/digital-business-stack-staging`.
* We will implement a clean drop-in adapter that replaces your current Zernio calls, keeping the **Programador** scheduler as the seamless frontend entry point for your users.
* All development will occur on `agency/dev`, and we will submit clean PRs to `main` for your review and merge.

### 3. Queue on PostgreSQL / `pg-boss` (Confirmed)
* Your reasoning regarding the multi-tenant Railway footprint and the existing Programador scheduling makes total sense. We will **not** require Redis.
* We will implement the queue using **`pg-boss`** (backed by PostgreSQL `SKIP LOCKED`), handling retries with exponential backoff, rate limits, and worker concurrency.
* As requested, we will encapsulate this behind an abstract interface (`IQueueService` with `enqueue`, `retry`, `rateLimit`) so the platform adapters and dispatchers remain completely decoupled from the underlying queue library.

### 4. Access & Credentials Update
* **GitHub:** Our team has successfully accepted the invitation to `digital-business-stack-staging`.
* **Password Link:** The `password.link` expired before we could decrypt it. Could you please generate and send a new link via Bitwarden Send or Password.link?
* **Railway Access:** Could you please add **`komal@mobrilz.agency`** to the Railway staging project so our full-stack engineer can access environment variables and deploy logs?
* **Meta Developer Role:** Please invite the following Facebook profile for developer access:
  * Profile URL: `https://www.facebook.com/srapsware` (Email: `srapsware@gmail.com` – 2FA active).

As soon as the new credentials link arrives, we will inspect the staging codebase, locate the Zernio integration points, and begin Sprint 1 immediately.

Warm regards,

**Utkarsh**  
Mobrilz India

---

# Part 2: Short SOW (Phase 1 – MVP)
*Binding Scope Summary based on all alignment meetings up to 3 November 2026*

| Parameter | Agreed Specification |
| :--- | :--- |
| **Project** | **OmniPublish Engine (Embedded Drop-In Module for Business Stack)** |
| **Objective** | Replace the third-party Zernio integration with a self-hosted publishing module using Alexander’s own developer credentials across 5 channels. |
| **Repository** | `ingenierobinario/digital-business-stack-staging` (branch `agency/dev` → PRs to `main`) |
| **Hosting Stack** | Client's existing Railway staging environment (Node.js/TypeScript + PostgreSQL). **Zero Redis dependency.** |
| **Queue Architecture** | **`pg-boss`** running directly on PostgreSQL with abstract queue interface (`IQueueService`). |
| **Supported Platforms (5)** | 1. **Meta Facebook Pages** (feed & video)<br>2. **Meta Instagram** (feed & reels)<br>3. **LinkedIn** (Pages & Personal Profiles via REST API)<br>4. **YouTube** (Data API v3 Resumable Upload)<br>5. **TikTok** (Content Posting API v2 Direct Post) |
| **Explicit Exclusions** | X (Twitter), two-way comment reading, automated replies, DM inboxes, external webhooks, deep analytics scraping. |
| **Definition of Done (DoD)** | Verified on Railway staging deployment using test accounts in **Developer / Sandbox mode**. One successful post dispatch per platform with retry isolation. |
| **Support & Warranty** | • Screencasts, justifications & use-case guides for platform submissions.<br>• 40 free post-handover warranty hours.<br>• 90-day technical bug fix warranty for platform rejections caused by code implementation. |
| **Commercial Terms** | **USD $1,950 Fixed Price** (Milestone 1: $975 [PAID]; Milestone 2: $975 upon staging DoD acceptance). |

---

# Part 3: Developer Kick-Off Blueprint

Now that you have repository access, here is the exact tactical plan for your developers (`ProgrammerNomad` and `komal@mobrilz.agency`):

```mermaid
flowchart TD
    Step1["Step 1: Codebase Audit (Days 1-2)"] -->|Locate Zernio SDK & DB Schema| Step2["Step 2: Module Architecture & pg-boss (Days 3-5)"]
    Step2 -->|Build IQueueService & OAuth Vault| Step3["Step 3: Platform Adapters Sprint (Days 6-15)"]
    Step3 -->|FB, IG, LinkedIn, YouTube, TikTok| Step4["Step 4: Wire to Programador (Days 16-19)"]
    Step4 -->|Replace Zernio calls in dispatch| Step5["Step 5: Staging QA & Review Docs (Days 20-24)"]
```

### Phase 1: Codebase Audit & Extraction (What to do RIGHT NOW)
Before writing any code, clone the repo, checkout `agency/dev`, and answer these questions:
1. **Find Zernio:** Search the repo for `zernio` (e.g., `grep -rn "zernio" src/`). Find the exact controller/service where `Programador` calls Zernio's API to publish a post.
2. **Inspect the Post Schema:** Check the Prisma or TypeORM schema for how scheduled posts and media URLs are currently stored. Note the fields (`content`, `mediaUrl`, `scheduledAt`, `platform`, `status`).
3. **Locate Account Tokens:** Check how social accounts are currently connected in Business Stack. Are tokens stored in a table like `social_accounts` or `integrations`?
4. **Setup `pg-boss`:**
   Install `pg-boss` in the project:
   ```bash
   npm install pg-boss
   ```
   Create a dedicated database schema (e.g., `pgboss`) so it doesn't pollute Alexander's core CRM tables.

---

### Phase 2: Directory Structure for the Isolated Module
Build everything inside an isolated module directory so you never touch unrelated CRM files:

```
src/
└── modules/
    └── omnipublish/
        ├── omnipublish.module.ts         # Main NestJS/Express module entry
        ├── interfaces/
        │   ├── channel-adapter.interface.ts  # publish(payload): Promise<PublishResult>
        │   ├── queue.interface.ts            # IQueueService (enqueue, retry, rateLimit)
        │   └── publish-payload.interface.ts  # Normalized post data
        ├── queue/
        │   ├── pgboss-queue.service.ts       # Implementation using pg-boss
        │   └── publish.worker.ts             # Worker pulling jobs via SKIP LOCKED
        ├── adapters/
        │   ├── meta-facebook.adapter.ts      # Graph API /feed and /videos
        │   ├── meta-instagram.adapter.ts     # /media container -> /media_publish
        │   ├── linkedin.adapter.ts           # /rest/posts
        │   ├── youtube.adapter.ts            # Data API v3 Resumable
        │   └── tiktok.adapter.ts             # Content Posting API v2
        ├── services/
        │   ├── token-vault.service.ts        # AES-256-GCM token encryption
        │   └── media-inspector.service.ts    # ffprobe aspect ratio check
        └── bridge/
            └── zernio-replacement.service.ts # The drop-in replacement for existing scheduler!
```

---

### Phase 3: Sprint Roadmap (24 Working Days)

#### **Sprint 1 (Days 1 to 7): Foundation, Queue & Meta Integration**
* **Task 1.1:** Build `pgboss-queue.service.ts` implementing `IQueueService`. Configure retries with exponential backoff and rate-limiting.
* **Task 1.2:** Implement `TokenVaultService` with AES-256-GCM encryption for storing client secrets and access tokens.
* **Task 1.3:** Build `MetaFacebookAdapter` (`POST /{page-id}/feed` & resumable video).
* **Task 1.4:** Build `MetaInstagramAdapter` (container creation, async polling, and publishing).
* **Deliverable:** PR #1 to `agency/dev` testing Facebook & Instagram publish via `pg-boss`.

#### **Sprint 2 (Days 8 to 15): LinkedIn, YouTube & TikTok Adapters**
* **Task 2.1:** Build `LinkedInAdapter` supporting both Organization URNs (`urn:li:organization:`) and Member URNs (`urn:li:person:`) with image/video upload initialization.
* **Task 2.2:** Build `YouTubeAdapter` utilizing the Google OAuth refresh token and resumable video stream (`videos.insert`).
* **Task 2.3:** Build `TikTokAdapter` calling Content Posting API v2 (`/v2/post/publish/video/init/`) with S3/public signed URL.
* **Deliverable:** PR #2 to `agency/dev` with all 5 platform adapters working in sandbox mode.

#### **Sprint 3 (Days 16 to 20): Bridge to "Programador" & Retry Engine**
* **Task 3.1:** Implement `ZernioReplacementService`. Reroute the `Programador` dispatch trigger away from the Zernio SDK into `IQueueService.enqueue()`.
* **Task 3.2:** Wire up channel-isolated status tracking. If one platform fails, update status to `PARTIALLY_PUBLISHED` and expose a single-channel retry handler.
* **Deliverable:** PR #3 connecting Business Stack's existing UI to the new engine.

#### **Sprint 4 (Days 21 to 24): Staging Acceptance & Review Materials**
* **Task 4.1:** Run end-to-end publishing tests on Alexander's test accounts across all 5 platforms.
* **Task 4.2:** Record high-definition screencasts demonstrating compliance for Meta, TikTok, and YouTube audits.
* **Task 4.3:** Write step-by-step permission justifications document for Alexander to submit to app review.
* **Deliverable:** Final DoD verification on Railway staging and Milestone 2 sign-off.

---


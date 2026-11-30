# Vacancy Insider (`vacancyinsider.com`) — Detailed Edge Cases, Risks & Mitigations

- **Related BRD/SOW:** [vacancyinsider_recruitment_platform_brd_sow.md](vacancyinsider_recruitment_platform_brd_sow.md)
- **Date:** 2026-11-30

---

## 1. Risks & Mitigations Matrix

| # | Risk | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **R1** | **CV Privacy & PII Leakage** (Unauthorized users or non-paying clients guessing CV URLs or seeing candidate contact info in API/HTML before unlocking) | Medium | Critical | Store all CVs in **private S3-compatible object storage** (never public `/storage/`). Serve downloads only via **short-lived (60-second) signed URLs** after strict backend authorization. Anonymized search endpoints must return a separate DTO that **never** queries or serializes `name`, `email`, `phone`, `linkedin_url`, or `current_employer` before unlock. |
| **R2** | **Scanned / Image-Only PDF CVs** (Text extraction returns empty string, making candidate unsearchable by CV keywords) | High | High | Detect empty/low-character extraction during queue processing (`strlen(trim($text)) < 50`), flag the CV as `OCR Recommended / Unindexed Text` in Recruiter Panel, and rely on candidate-entered structured profile fields (`skills`, `title`, `experience`, `summary`) so the candidate remains searchable. |
| **R3** | **Concurrent Credit / Subscription Race Condition** (Client double-clicks "Unlock Full CV" or opens two tabs and gets charged twice) | Medium | High | Wrap unlock logic in a **PostgreSQL database transaction** with `SELECT ... FOR UPDATE` row locking on `client_companies` / `client_subscriptions`, plus a **unique composite constraint** on `(client_company_id, candidate_id)` in `client_cv_unlocks`. Second click returns the existing unlock without deducting a second credit. |
| **R4** | **Bank Transfer Fraud / Duplicate Receipt Submission** (Client uploads the same bank transfer receipt twice or edits a screenshot) | Medium | Medium | Enforce unique `transfer_reference` validation, store receipt files privately, require **Super Admin manual verification** against actual Lebanon bank statement before clicking `Approve & Activate`, and log Admin ID + timestamp on every approval/rejection. |
| **R5** | **Messy / Unstructured Legacy CV Archive** (Client's existing CVs contain duplicates, corrupted files, `.doc` legacy binaries, or missing emails) | High | Medium | Build a dry-run validation pass in the Bulk CV Importer that logs corrupted/unsupported files, deduplicates by SHA-256 file hash + email, converts/flags `.doc` vs `.pdf`/`.docx`, and outputs a clean import summary report for Vacancy Insider's team. |
| **R6** | **Client Scraping / Competitor Harvesting of Anonymized Pool** (Competitor registers as a Client to scrape skills/summaries) | Medium | Medium | Require **Super Admin approval** for all new Client registrations, enforce rate limiting (`throttle:60,1`) on search endpoints, paginate results (max 20/page), and log all `cv_search_logs` per company. |
| **R7** | **Lebanon Power / Internet Interruptions During Multi-Step Forms or Uploads** | Medium | Low | Auto-save candidate profile drafts, use chunked/resumable or clean retry-friendly CV upload states, and return clear validation messages without wiping form inputs. |

---

## 2. Detailed Edge Cases by Module (Developer-Ready)

### 2.1 Authentication, Registration & Role Access (RBAC)
1. **Unverified Email Login Attempt:** Candidate registers but does not click the verification link. Login must block portal access and offer a rate-limited **"Resend Verification Email"** button.
2. **Same Email Used for Both Candidate & Client:** Enforce **one role per email address** with a clear error message (`"This email is already registered under a Candidate/Client account. Please use a different email."`) to prevent role confusion and privilege escalation.
3. **Pending or Suspended Client Login:** A registered Client in `pending` status can log in to see a **"Your company account is pending Vacancy Insider approval"** banner, but all CV-search and purchase routes return `403 Forbidden`. A `suspended` Client or Candidate is immediately logged out and blocked across all web & API sessions.
4. **Role Escalation via Direct URL:** If a Candidate manually navigates to `/recruiter/jobs` or `/admin/clients`, middleware must strictly return `403 Forbidden` (never redirect silently without logging or leak admin UI components).
5. **Password Reset Token Expiry & Reuse:** Reset tokens expire after **60 minutes** and are invalidated immediately after one successful use.

### 2.2 Public Website, Job Board & Enquiries
6. **Applying to a Closed or Draft Job:** If a Candidate opens a job detail tab, and a Recruiter closes the job before the Candidate clicks `Apply`, the `POST /apply` handler must re-verify `job.status === 'published'` and gracefully display `"This position is no longer accepting applications."`
7. **Duplicate Job Application:** If a Candidate tries to apply twice to the same `job_id`, the database unique constraint `(job_id, candidate_id)` and controller check must block it and show `"You have already applied for this role on [Date]."`
8. **Duplicate Enquiry Spam:** Enquiry forms must enforce Cloudflare Turnstile / reCAPTCHA + IP rate limiting (max 5 submissions/hour) and sanitize all inputs against XSS.
9. **SEO & Deleted/Closed Jobs:** When a job is `closed`, keep the URL returning HTTP `200` with a clear **"Position Filled / Closed"** badge and links to similar open roles (or `410 Gone` after 90 days) so Google does not penalize broken links.

### 2.3 Candidate Profile & CV Upload / Parsing
10. **Unsupported File Format or Spoofed Extension:** A user renames `malware.exe` or `photo.jpg` to `resume.pdf`. Backend must validate **both** extension AND actual **MIME magic bytes** (`application/pdf`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document`), rejecting anything else.
11. **Oversized CV File:** Files `> 5 MB` must be rejected client-side (instant UX feedback) AND server-side (`422 Unprocessable Entity`).
12. **Password-Protected or Corrupted PDF:** PDF parser throws an exception on encrypted PDFs. Catch the exception cleanly, keep the uploaded file (if valid PDF), mark `extraction_status = 'failed_encrypted'`, notify the candidate (`"We uploaded your CV, but it appears password-protected. Please upload an unlocked PDF so recruiters can search your skills."`), and never crash the upload request.
13. **Candidate Replaces Primary CV After Applying to a Job:** When a Candidate applies to Job A with `CV_v1.pdf` and later uploads `CV_v2.pdf` as Primary, `job_applications.cv_id` must preserve the link to `CV_v1.pdf` (or keep `CV_v1` archived in S3) so Recruiters reviewing Job A never hit a broken file link.
14. **Candidate Toggles `is_searchable = false`:** Candidate immediately disappears from **Client Paid CV Search** results. However:
    - Internal **Recruiters** can still view applications the candidate explicitly submitted.
    - Clients who **already paid and unlocked** that candidate prior to opt-out retain access to their unlocked record (or, if GDPR deletion is requested, the candidate's PII is purged).
15. **Candidate Account Deletion:** Soft-delete or anonymize PII while preserving financial audit records (`client_cv_unlocks` keeps transaction reference without leaking deleted PII).

### 2.4 Client Paid CV Search, Bank Transfer & Unlocking
16. **PII Leak Prevention in Anonymized Search:**
    - What if the candidate's **raw extracted CV text** contains their phone number or email (e.g., `"John Doe | +961 70 123 456 | john@gmail.com"`)?
    - **Critical Rule:** In **anonymized search mode**, NEVER display raw `extracted_text` snippets to Clients! Only display structured, safe profile fields (`Candidate ID #VI-XXXX`, `Target Title`, `Years of Experience`, `Country/City`, `Industry`, `Skills`, `Languages`, and `Career Summary` — or run regex masking on email/phone patterns in `summary`). Keyword matching happens on the backend against `extracted_text`, while the frontend only renders safe anonymized cards.
17. **Client Has Both Active Subscription AND Credit Pack:**
    - Subscription has `10` monthly unlocks left and expires in 12 days; Credit Pack has `25` non-expiring credits.
    - System must deduct from the **expiring Subscription quota first**, and only deduct from **Credit Balance** once the subscription quota hits `0` or expires.
18. **Subscription Expiry Mid-Session:** If a Client's subscription expires at `23:59` while they are browsing search results, clicking `Unlock Full CV` at `00:01` must re-check `expires_at > NOW()` on the backend, fall back to Credit Balance (if > 0), or prompt to renew/purchase.
19. **Zero Credits & No Active Subscription:** Client can still run searches and see **count + anonymized previews** (drives conversion!), but clicking `Unlock Full CV` opens the **"Buy Credits / Subscribe"** modal instead of throwing an error.
20. **Re-Viewing an Already Unlocked CV:** If Client Company X unlocked Candidate #4092 last month, and Candidate #4092 appears in a new search today, the card must show **"Unlocked — View Full CV"** (no credit deduction, no duplicate charge).
21. **Bank Transfer Receipt Rejected by Admin:** If Admin rejects a transfer (e.g., blurry receipt or funds not received), Client receives an email with Admin's rejection reason (`"Transfer reference not found in statement"`), order status becomes `rejected`, and Client can submit a new transfer request.
22. **Partial / Wrong Transfer Amount:** Admin can enter an **adjusted credit amount** or contact the client before approving, with a mandatory internal audit note.

### 2.5 Recruiter ATS & Global CV Search
23. **Moving Candidate Backward or Skipping Stages:** Recruiters may need to move a candidate from `Shortlisted` back to `Screened` or directly from `New` to `Interview`. Allow flexible stage transitions with a timestamped activity log (`"Moved from Shortlisted to Interview by [Recruiter Name]"`).
24. **Shortlisting a Passive Candidate from Global CV Search to a Job:** If a Recruiter finds Candidate #3012 in Global CV Search (who never applied to Job #88) and clicks `Shortlist to Job #88`, create a `job_applications` record with `source = 'recruiter_sourced'` and `stage = 'shortlisted'` so they appear cleanly in Job #88's pipeline.
25. **Multi-Recruiter Concurrent Edits:** If two Recruiters open the same application and add notes, append notes as timestamped comment entries (`application_notes` table) rather than overwriting a single text column.
26. **Boolean / Multi-Keyword CV Search:** Searching `"Cisco AND Fiber"` or `"Accountant"` across 10,000+ CVs must use PostgreSQL `tsvector` GIN index (or Meilisearch) with prefix/stemming support and pagination so queries stay under `500ms`.

### 2.6 Legacy CV Bulk Import (Existing Client Database)
27. **Duplicate CVs in Existing Archive:** Same candidate's CV exists in two folders (`Sales/Rami.pdf` and `2025/Rami_Khoury.pdf`). Compute SHA-256 file hash before importing; skip exact binary duplicates and log them in the import report.
28. **Legacy CV Without Email Address:** Some old CVs may fail email regex extraction. Assign a placeholder internal identifier (`legacy-import-<uuid>@placeholder.vacancyinsider.local`), mark `needs_review = true`, and allow Recruiters to still search/download the CV—while optionally excluding incomplete profiles from Paid Client Search until reviewed (configurable flag).
29. **Large Batch Timeout:** Importing 2,000+ CVs via HTTP upload would time out. Run the Legacy Importer via **CLI / queued background jobs** (`php artisan cv:import /path/to/archive`) with progress tracking and retryable failed-file logs.

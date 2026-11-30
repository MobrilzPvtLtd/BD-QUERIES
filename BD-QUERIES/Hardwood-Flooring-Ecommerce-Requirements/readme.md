# DirectWoodFlooring.com - Comprehensive Business Requirements & Architecture Plan
**Version:** 1.2.0  
**Date:** November 24, 2026  
**Project:** Hurst Hardwoods Functional Equivalent + Multi-Site Satellite Architecture  
**Primary Brand:** DirectWoodFlooring.com  
**Target Replication:** 3–5 Satellite / Local Landing & Product Sites  

---

## 1. Executive Summary & Client Intent Analysis
- **Core Mission:** Deliver a high-conversion, specialized flooring eCommerce platform matching the UX and operational capabilities of HurstHardwoods.com, optimized for competitive quotation against 5 market bids ("make quote as cheap as possible").
- **Flagship Domain:** `DirectWoodFlooring.com` (full eCommerce, freight logistics, flooring calculator, sample ordering, B2B contractor portal).
- **Secondary Rollout:** 3–5 low-overhead satellite sites sharing the product catalog/core data but localized for geo-targeted SEO and local market capture without redundant backend complexity.

---

## 2. Methodology Framework (I-M-E-T)
- **Input (I):** Detailed extraction of client requirements, edge cases, freight/payment gateways (Clover, GlobalTranz), 2000+ SKUs with multi-attribute variations.
- **Mission (M):** Design the architecture, platform recommendation, user journeys, data contracts, and delivery roadmap ensuring minimum total cost of ownership (TCO) and rapid time-to-market.
- **Execute (E):** Phased rollout: Foundation & Catalog Engine -> Flooring Calculator & B2B/Sample Engine -> Freight & Payment Integration -> Multi-site Clones.
- **Testing (T):** End-to-end user scenario validation, freight quoting stress tests, Clover sandbox checkout, mobile responsive auditing, and load verification across 2000+ SKUs.

---

## 3. Version Log

### v1.0.0 (Baseline Architecture & Discovery)
- Initial SOW/BRD breakdown, complete user flow mapping, platform trade-off analysis (WooCommerce Multisite selected as winning cost leader over Shopify), timeline estimations (38–42 days main site, 5–7 days per satellite), dependency matrix, and initial client discovery framing.

### v1.1.0 (Client Response Analysis & Risk Mitigation)
- **Input Received:**
  1. *Clover & GlobalTranz API Credentials:* Client does not have them yet; expects to obtain them during development.
  2. *Product Data (2,000+ SKUs):* No consolidated Excel/CSV. Data resides in multiple manufacturer B2B portals and disparate price/spec sheets.
- **Mission:**
  1. Decouple development progress from third-party API delays using mock/sandbox harnesses so Sprint 1–4 are never blocked.
  2. Protect project margin and maintain the "cheapest quote" position by establishing a clear Data Normalization & Ingestion strategy (Automated ETL Scripting vs. Manual Entry scope boundary).
- **Execution Strategy:**
  - *Payment/Freight Sandbox Decoupling:* Build staging environment with standard Clover sandbox tokenization and a fallback freight table rate matrix while client applies for GlobalTranz API credentials.
  - *Master Catalog Ingestion Pipeline:* Provide a standardized Excel/CSV import template. Offer automated programmatic script ingestion for manufacturer spreadsheets while preventing un-scoped manual portal scraping traps.
- **Testing Validation:**
  - Verify sandbox Clover card capture.
  - Verify GlobalTranz simulated pallet freight rating.
  - Test batch ingestion of pilot 100 SKUs from sample manufacturer sheet before running 2,000+ SKU import.

### v1.2.0 (Commercial Lock & Milestone Schedule)
- **Commercial Pricing Structure:**
  - **Flagship Site (`DirectWoodFlooring.com`):** **$1,600 USD** (Turnkey)
  - **Satellite Sites (3 to 5 Sites):** **$400 USD per site** (Timeline: 7 to 10 business days per site)
- **Total Commercial Value:**
  - Main Site + 3 Satellites: **$2,800 USD**
  - Main Site + 5 Satellites: **$3,600 USD**
- **Milestone Breakdown for Flagship ($1,600 USD):**
  - *M1: Kickoff & Core Architecture (30% - $480 USD):* WP Multisite setup, mobile-first responsive theme scaffolding, custom flooring calculator engine (box rounding + waste factor).
  - *M2: Catalog & Pricing Logic (30% - $480 USD):* Automated batch import script pipeline for 2,000+ SKUs, MSRP strikethrough, Direct Price, "Call for Direct Price" / RFQ modal, sample order workflow, and B2B contractor portal.
  - *M3: Freight & Payment Integrations (25% - $400 USD):* Clover payment gateway (sandbox/live tokenization) + GlobalTranz LTL freight calculator integration (with residential & liftgate logic).
  - *M4: Final QA, Verification & Go-Live (15% - $240 USD):* End-to-end checkout testing, speed optimization, and live DNS launch.
- **Satellite Site Terms:**
  - $200 USD deposit upon site kickoff, $200 USD upon domain setup and local branding launch (7–10 business days per site).

---

# BD-QUERIES Migration Record (Appended)

## Query Metadata
- **Query Name:** Hardwood Flooring Ecommerce Requirements
- **Folder:** `queries/Hardwood-Flooring-Ecommerce-Requirements/`
- **Antigravity Conversation ID:** `9256cb98-ad45-4101-85e1-57eb09cc4811`
- **Original Title:** Hardwood Flooring ECommerce Requirements Analysis
- **Last Modified:** 2026-11-24 07:17:06.302664+00:00
- **Step Count:** 24
- **Workspace URIs:** `[]`
- **Transcript Exported:** Yes (`transcript.jsonl`, `transcript.md`)

## Summary / Preview
Hardwood Flooring ECommerce Requirements Analysis

## External References
- None

## Migrated Artifacts
- None

## Version History

### Version 1.0 (2026-11-27) — Migrated from Antigravity
- **I (Input):** Antigravity conversation `9256cb98-ad45-4101-85e1-57eb09cc4811` (`Hardwood Flooring Ecommerce Requirements`).
- **M (Mission):** Preserve all query artifacts, transcript, metadata, and references in a dedicated repository folder.
- **E (Execute):** Migrated brain artifacts and transcript into `queries/Hardwood-Flooring-Ecommerce-Requirements/` and recorded metadata in `readme.md`.
- **T (Testing):** Verified folder creation, artifact copy, transcript export, and `readme.md` integrity.

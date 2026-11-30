# AI-Powered E-Commerce Shopping Assistant (Saudi Market)
## Project Evolution & Version Changelog

**Project Name:** AI-Powered E-Commerce Shopping Assistant (Alnajah Tech Partnership)  
**Target Market:** Saudi Arabia (KSA)  
**Target Platforms:** Salla (سلة), Shopify, WooCommerce  
**Last Updated:** November 10, 2026  

---

## 1. Version Comparison Matrix

| Dimension | Version 1.0 (Initial Assessment & Plan) | Transmitted Client Quote | Version 2.0 (Agreed Commercial Baseline) |
| :--- | :--- | :--- | :--- |
| **Document File** | `AI_Ecommerce_Shopping_Assistant_Plan_v1.docx` | Sent Email to Client | `AI_Ecommerce_Shopping_Assistant_Plan_v2.docx` |
| **Pricing** | $22,000 – $26,000 USD (~82.5k – 97.5k SAR) | **$11,200 USD** (~42,000 SAR) | **$11,200 USD** (Turnkey Fixed-Price) |
| **Total Timeline** | 8 to 10 Weeks | **12 to 14 Weeks** | **12 to 14 Weeks** (5 Sprints) |
| **Key Early Milestone** | Prototype around Week 5 | **Working Prototype by Week 5** | **Working Prototype by Week 5** (Salla + RAG Demo) |
| **Payment Structure** | 4 Tranches (25% each) | Milestone-based billing | **5 Milestone Tranches** ($2,800 / $2,800 / $2,240 / $1,680 / $1,680) |
| **Closing CTA** | Discovery Call Invitation | Case Study vs. Direct Contract | Dual-track playbook (Case Study vs. Fast-track SOW) |
| **Monthly OPEX** | ~$15 – $35 / store / month | ~$15 – $25 / store / month | ~$15 – $25 / store / month (~90% SaaS gross margin) |
| **IP / Ownership** | 100% Transfer upon completion | 100% Transfer upon completion | 100% Transfer upon final milestone sign-off |

---

## 2. Detailed Change History

### Version 1.0 — Initial Feasibility & Solution Architecture
*Generated: November 10, 2026*
* **Core Problem Identified:** Deconstructed client emails (Alnajah Tech); identified that client wants a multi-tenant B2B SaaS product for Saudi Arabia, with Salla as the dominant local e-commerce platform (50,000+ stores).
* **Technical Verdict:** 100% doable; cautioned against pure vector search and established the need for **Hybrid Search (pgvector + relational SQL filtering)** to avoid inventory/price hallucinations.
* **Architecture:** 
  - Frontend: Preact / Shadow DOM embeddable script (<45KB gzipped), native RTL/Arabic.
  - Backend: Python FastAPI with Server-Sent Events (SSE) streaming.
  - Database: PostgreSQL + `pgvector` for unified relational and dense vector storage.
  - Caching & Memory: Redis for multi-turn conversational context and real-time inventory checking.
  - LLM: OpenAI GPT-4o-mini & Claude 3.5 Haiku.
* **Pricing & Timeline:** Benchmarked at $22,000 – $26,000 USD over 8–10 weeks.

---

### Transmitted Client Quote — Formal Email Transmission
*Sent: November 10, 2026*
* **Commercial Strategy Shift:** Quoted an aggressive, entry-friendly price of **$11,200 USD** to maximize win probability in the Saudi market.
* **Extended Delivery Buffer:** Quoted **12 to 14 weeks** to de-risk platform integrations (Salla Partner OAuth, Shopify GraphQL, WooCommerce REST).
* **Client Engagement Anchor:** Committed to a functional **Working Prototype by Week 5**.
* **Call to Action:** Gave the client two clear closing paths: *"prepare a CASE STUDY or jump direct to proposal/contract."*

---

### Version 2.0 — Post-Quote Alignment & Execution Roadmap
*Generated: November 10, 2026*
* **Preservation Rule:** Kept Version 1.0 Word file completely intact; generated `AI_Ecommerce_Shopping_Assistant_Plan_v2.docx`.
* **Milestone Payment Schedule Recalibrated:**
  - **Milestone 1 (Kickoff - Weeks 1-3):** 25% ($2,800 USD) — Architecture, multi-tenant DB schema, pgvector setup.
  - **Milestone 2 (Working Prototype - Weeks 4-5):** 25% ($2,800 USD) — Salla Partner connector + functional catalog search playground.
  - **Milestone 3 (Connectors - Weeks 6-8):** 20% ($2,240 USD) — Shopify GraphQL bulk sync + WooCommerce REST API & webhooks.
  - **Milestone 4 (Widget & RTL UI - Weeks 9-11):** 15% ($1,680 USD) — Shadow DOM widget, Arabic RTL polish, SAR product cards.
  - **Milestone 5 (Launch & IP - Weeks 12-14):** 15% ($1,680 USD) — Admin portal, token monitoring, production deploy, 100% IP transfer.
* **Strategic Client Playbook Added:**
  - *Scenario A:* If client asks for Case Study $\rightarrow$ Deploy 1-page conversational e-commerce RAG brief (+28% discovery, +18% conversion lift, sub-700ms latency).
  - *Scenario B:* If client asks for Contract $\rightarrow$ Deploy standard 5-milestone SOW with 30-day warranty & IP assignment.
  - *Scenario C:* If client asks to prioritize Salla $\rightarrow$ Fast-track Salla rollout matching the Week 5 prototype.
* **Immediate Pre-Kickoff Checklist:** Salla Partner developer account, Shopify Partner dev store, WooCommerce testbed, and Monorepo setup.

---

## 3. Persistent Memory Reference
* **Client:** Alnajah Tech (Saudi Arabia)
* **Contract Value:** $11,200 USD (5 milestones)
* **Delivery Window:** 12–14 Weeks (Working prototype at Week 5)
* **Primary Platform Hook:** Salla (سلة) + Shopify + WooCommerce
* **File Paths:**
  - V1 Plan Word Doc: `/Users/kumarutkarsh/Downloads/AI_Ecommerce_Shopping_Assistant_Plan_v1.docx`
  - V2 Plan Word Doc: `/Users/kumarutkarsh/Downloads/AI_Ecommerce_Shopping_Assistant_Plan_v2.docx`
  - Changelog Artifact: `/Users/kumarutkarsh/.gemini/antigravity/brain/32acf5d6-7669-4068-b613-1951173ed9e1/AI_Ecommerce_Shopping_Assistant_Version_Changelog.md`

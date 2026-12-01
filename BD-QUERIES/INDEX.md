# BD Queries Index & Map

Total tracked queries: **57** *(last synced: `2026-12-01` — see root [readme.md](../readme.md))*

## Domain Map (Graphify Topology)

```mermaid
flowchart LR
    MASTER["../readme.md (Master Map)"] --> ROOT["BD-QUERIES (57)"]
    ROOT --> ECOM["E-Commerce & Retail (9)"]
    ROOT --> MOBILE["Mobile & Consumer Apps (19)"]
    ROOT --> ENTERPRISE["CRM / LIMS / Internal OS (11)"]
    ROOT --> WEB["Websites & Redesigns (12)"]
    ROOT --> AI_FIN["AI / Accounting / Audio / Automation (6)"]
    ECOM --> E1["AI E-Commerce Assistant"]
    ECOM --> E2["Hardwood Flooring Ecommerce"]
    ECOM --> E3["Prestashop Mobile App"]
    ECOM --> E4["DASKO JDM Direct"]
    ECOM --> E5["Apple Reseller: Shokan"]
    ECOM --> E6["fairyland-fashion.com"]
    ECOM --> E7["wordsoflovegifts.com"]
    ECOM --> E8["ao.com Clone"]
    ECOM --> E9["Shopware Relaunch & Cleanup"]
    MOBILE --> M1["Mobile Dental App"]
    MOBILE --> M2["Smart Locker App"]
    MOBILE --> M3["Soil Infiltration App"]
    MOBILE --> M4["MEP Maintenance App [Email Sent 2026-12-01]"]
    MOBILE --> M5["Daily Memo App"]
    MOBILE --> M6["Bird Quiz App"]
    MOBILE --> M7["Super-App"]
    MOBILE --> M8["Resident App"]
    MOBILE --> M9["Dealer Network Mobile App"]
    MOBILE --> M10["Elissian Wellness Booking"]
    MOBILE --> M11["Hurricane Preparedness"]
    MOBILE --> M12["Varnika India Mobile App [Updated 2026-12-01]"]
    MOBILE --> M13["ImageNation Festival App"]
    MOBILE --> M14["A Mobile App For Business (David)"]
    MOBILE --> M15["Android Receipt Generation App"]
    MOBILE --> M16["Moto-Vlogging Subscription App"]
    MOBILE --> M17["Cajun Classic Cars App"]
    MOBILE --> M18["Employment Application App"]
    MOBILE --> M19["WestwoodWay Food Delivery App [Email Sent 2026-12-01]"]
    ENTERPRISE --> C1["Tratara Ltd Internal OS & CRM"]
    ENTERPRISE --> C2["Custom CRM Development"]
    ENTERPRISE --> C3["Custom LIMS Proposal"]
    ENTERPRISE --> C4["PortalREU Redesign"]
    ENTERPRISE --> C5["Website Upgrade & CRM Strategy"]
    ENTERPRISE --> C6["QMASystems"]
    ENTERPRISE --> C7["nxg-enterprise"]
    ENTERPRISE --> C8["vacancyinsider.com"]
    ENTERPRISE --> C9["aurea-plan.com"]
    ENTERPRISE --> C10["Training Administration App"]
    ENTERPRISE --> C11["Mobrilz Project Proposal Gen"]
    WEB --> W1["VCG Printing Redesign"]
    WEB --> W2["LiveForeverLab.com"]
    WEB --> W3["iblc.com"]
    WEB --> W4["leslierouder.com"]
    WEB --> W5["Viscodiesel.com"]
    WEB --> W6["gesultrasonik.com"]
    WEB --> W7["lyfeconcierge.com"]
    WEB --> W8["Aotearoa Ethnic Communities Trust"]
    WEB --> W9["Kiran Raja Website & Automation"]
    WEB --> W10["aaviza.com"]
    WEB --> W11["Website Redesign Meeting Prep"]
    WEB --> W12["paulhamilton.com (WP Dev->Hostinger) [Updated 2026-12-01]"]
    AI_FIN --> A1["Accounting Software Email Summary"]
    AI_FIN --> A2["Private AI Accounting App"]
    AI_FIN --> A3["Ask Chef Brian AI"]
    AI_FIN --> A4["Digital Audio Course Production"]
    AI_FIN --> A5["OmniPublish Engine Proposal"]
    AI_FIN --> A6["AutoCAD Impression Replacement"]
    M12 -.->|"Multi-Branch Booking & POS Pattern"| M10
    M12 -.->|"INR Static-to-Live Booking & Alerts"| W9
    M12 -.->|"Phase 2 Catalog & Store Commerce"| E1
    M4 -.->|"Property Maintenance & Flutter+Laravel"| M8
    M4 -.->|"Arabic RTL & GCC Turnkey Structure"| E1
    M4 -.->|"Two-Stage Booking & Payment Pattern"| M10
    M4 -.->|"Laravel 13+Livewire & Mobrilz Docs"| C8
    W12 -.->|"Advisory Lead & Automation Pattern"| W9
    W12 -.->|"Real Estate Portal & Calculators"| C4
    W12 -.->|"US Personal Brand Site Pattern"| W4
    M19 -.->|"Multi-Sided Delivery Marketplace"| M7
    M19 -.->|"Restaurant Menu & Ordering Flow"| C9
    M19 -.->|"Live GPS Dispatch & Stripe Connect"| M4
    M19 -.->|"Flutter + Laravel 13 Phased Build"| M12
    M19 -.->|"Multi-Tenant Merchant Catalog"| E1
```

## Query Directory

| # | Query Name | Folder | Conversation ID | Last Modified | Total Files |
|---:|---|---|---|---|---:|
| 1 | Smart Locker App Development | [Smart-Locker-App-Development/readme.md](Smart-Locker-App-Development/readme.md) | `be41d16e` | 2026-11-27 | 3 |
| 2 | Soil Infiltration App Development Plan | [Soil-Infiltration-App-Development-Plan/readme.md](Soil-Infiltration-App-Development-Plan/readme.md) | `cce9e2af` | 2026-11-27 | 14 |
| 3 | gesultrasonik.com | [gesultrasonik.com/readme.md](gesultrasonik.com/readme.md) | `5cd9eb8b` | 2026-11-26 | 9 |
| 4 | lyfeconcierge.com | [lyfeconcierge.com/readme.md](lyfeconcierge.com/readme.md) | `7d6e26cf` | 2026-11-26 | 8 |
| 5 | Digital Audio Course Production Requirements | [Digital-Audio-Course-Production-Requirements/readme.md](Digital-Audio-Course-Production-Requirements/readme.md) | `63655506` | 2026-11-25 | 27 |
| 6 | Hardwood Flooring Ecommerce Requirements | [Hardwood-Flooring-Ecommerce-Requirements/readme.md](Hardwood-Flooring-Ecommerce-Requirements/readme.md) | `9256cb98` | 2026-11-24 | 3 |
| 7 | Apple Authorized Reseller: Shokan | [Apple-Authorized-Reseller-Shokan/readme.md](Apple-Authorized-Reseller-Shokan/readme.md) | `a32bb568` | 2026-11-23 | 3 |
| 8 | DASKO JDM Direct | [DASKO-JDM-Direct/readme.md](DASKO-JDM-Direct/readme.md) | `3bf023a3` | 2026-11-23 | 3 |
| 9 | Daily Memo App | [Daily-Memo-App/readme.md](Daily-Memo-App/readme.md) | `db5bcf30` | 2026-11-23 | 4 |
| 10 | Elissian Wellness Booking Platform Proposal | [Elissian-Wellness-Booking-Platform-Proposal/readme.md](Elissian-Wellness-Booking-Platform-Proposal/readme.md) | `dcab6cd2` | 2026-11-23 | 3 |
| 11 | Custom LIMS Development Proposal And Execution Plan | [Custom-LIMS-Development-Proposal-And-Execution-Plan/readme.md](Custom-LIMS-Development-Proposal-And-Execution-Plan/readme.md) | `8243ac4a` | 2026-11-21 | 19 |
| 12 | Hurricane | [Hurricane/readme.md](Hurricane/readme.md) | `4481fdf9` | 2026-11-20 | 5 |
| 13 | MEP Maintenance App Analysis | [MEP-Maintenance-App-Analysis/readme.md](MEP-Maintenance-App-Analysis/readme.md) | `09e8c190` | 2026-12-01 | 6 |
| 14 | Aotearoa Ethnic Communities Trust | [Aotearoa-Ethnic-Communities-Trust/readme.md](Aotearoa-Ethnic-Communities-Trust/readme.md) | `d7147f26` | 2026-11-19 | 4 |
| 15 | Custom CRM Development | [Custom-CRM-Development/readme.md](Custom-CRM-Development/readme.md) | `c39aa23a` | 2026-11-18 | 3 |
| 16 | PortalREU App Redesign And Features | [PortalREU-App-Redesign-And-Features/readme.md](PortalREU-App-Redesign-And-Features/readme.md) | `ddc40c34` | 2026-11-18 | 3 |
| 17 | Prestashop Mobile App Analysis | [Prestashop-Mobile-App-Analysis/readme.md](Prestashop-Mobile-App-Analysis/readme.md) | `133f5260` | 2026-11-18 | 3 |
| 18 | Viscodiesel.com | [Viscodiesel.com/readme.md](Viscodiesel.com/readme.md) | `a068a385` | 2026-11-16 | 3 |
| 19 | Website Upgrade And CRM Strategy | [Website-Upgrade-And-CRM-Strategy/readme.md](Website-Upgrade-And-CRM-Strategy/readme.md) | `d31287c1` | 2026-11-16 | 6 |
| 20 | QMASystems | [QMASystems/readme.md](QMASystems/readme.md) | `8fd117c9` | 2026-11-13 | 4 |
| 21 | Private AI accounting App development | [Private-AI-accounting-App-development/readme.md](Private-AI-accounting-App-development/readme.md) | `1f82488e` | 2026-11-12 | 7 |
| 22 | iblc.com | [iblc.com/readme.md](iblc.com/readme.md) | `0494ab2c` | 2026-11-12 | 4 |
| 23 | Resident App Development Proposal | [Resident-App-Development-Proposal/readme.md](Resident-App-Development-Proposal/readme.md) | `5721ec22` | 2026-11-11 | 4 |
| 24 | AI E-Commerce Assistant Proposal Planning | [AI-E-Commerce-Assistant-Proposal-Planning/readme.md](AI-E-Commerce-Assistant-Proposal-Planning/readme.md) | `32acf5d6` | 2026-11-10 | 5 |
| 25 | leslierouder.com | [leslierouder.com/readme.md](leslierouder.com/readme.md) | `e55fafe6` | 2026-11-10 | 3 |
| 26 | nxg-enterprise | [nxg-enterprise/readme.md](nxg-enterprise/readme.md) | `54b7a476` | 2026-11-10 | 3 |
| 27 | Tratara Ltd - Internal OS $ CRM | [Tratara-Ltd-Internal-OS-CRM/readme.md](Tratara-Ltd-Internal-OS-CRM/readme.md) | `6a4ba463` | 2026-11-09 | 8 |
| 28 | Dealer Network Mobile App Plan | [Dealer-Network-Mobile-App-Plan/readme.md](Dealer-Network-Mobile-App-Plan/readme.md) | `aa09b448` | 2026-11-06 | 6 |
| 29 | MOBILE DENTAL APP DISCUSSION | [MOBILE-DENTAL-APP-DISCUSSION/readme.md](MOBILE-DENTAL-APP-DISCUSSION/readme.md) | `9afabdcd` | 2026-11-04 | 8 |
| 30 | Bird Quiz App Development | [Bird-Quiz-App-Development/readme.md](Bird-Quiz-App-Development/readme.md) | `e5f013b7` | 2026-11-03 | 3 |
| 31 | Super-App | [Super-App/readme.md](Super-App/readme.md) | `e5b80354` | 2026-11-03 | 3 |
| 32 | ACCOUNTING SOFTWARE EMAIL SUMMARY | [ACCOUNTING-SOFTWARE-EMAIL-SUMMARY/readme.md](ACCOUNTING-SOFTWARE-EMAIL-SUMMARY/readme.md) | `6b8ae58f` | 2026-11-02 | 3 |
| 33 | ASK CHEF BRIAN AI DEVELOPMENT | [ASK-CHEF-BRIAN-AI-DEVELOPMENT/readme.md](ASK-CHEF-BRIAN-AI-DEVELOPMENT/readme.md) | `97cd897a` | 2026-11-02 | 3 |
| 34 | LiveForeverLab.com | [LiveForeverLab.com/readme.md](LiveForeverLab.com/readme.md) | `5467b4a0` | 2026-10-30 | 3 |
| 35 | VCG Printing website Redesign | [VCG-Printing-website-Redesign/readme.md](VCG-Printing-website-Redesign/readme.md) | `6e2236cb` | 2026-10-29 | 3 |
| 36 | Kiran Raja Website & Automation | [Kiran-Raja-Website-Automation/readme.md](Kiran-Raja-Website-Automation/readme.md) | `9e38557c` | 2026-11-27 | 2 |
| 37 | Varnika India Mobile App (`varnikaindia.com`) | [varnikaindia.com/readme.md](varnikaindia.com/readme.md) | `857e26c4` | 2026-12-01 | 2 |
| 38 | fairyland-fashion.com | [fairyland-fashion.com/readme.md](fairyland-fashion.com/readme.md) | `331d65de` | 2026-11-30 | 5 |
| 39 | vacancyinsider.com | [vacancyinsider.com/readme.md](vacancyinsider.com/readme.md) | `85751983` | 2026-11-30 | 4 |
| 40 | wordsoflovegifts.com | [wordsoflovegifts.com/readme.md](wordsoflovegifts.com/readme.md) | `0f90ed43` | 2026-11-30 | 4 |
| 41 | ImageNation Festival App Requirements | [ImageNation-Festival-App/readme.md](ImageNation-Festival-App/readme.md) | `86a90342` | 2026-11-30 | 3 |
| 42 | Aaviza Website Revamp Proposal (`aaviza.com`) | [aaviza.com/readme.md](aaviza.com/readme.md) | `217c5336` | 2026-11-30 | 3 |
| 43 | aurea-plan.com Smart Restaurant Platform | [aurea-plan.com/readme.md](aurea-plan.com/readme.md) | `4948e2dd` | 2026-11-30 | 2 |
| 44 | A Mobile App For Business - David | [A-Mobile-App-For-Business-David/readme.md](A-Mobile-App-For-Business-David/readme.md) | `18c9add7` | 2026-11-30 | 2 |
| 45 | Building An AO.com Clone | [ao.com-Clone/readme.md](ao.com-Clone/readme.md) | `749a3c72` | 2026-11-30 | 2 |
| 46 | Shopware Relaunch And Data Cleanup | [Shopware-Relaunch-And-Data-Cleanup/readme.md](Shopware-Relaunch-And-Data-Cleanup/readme.md) | `3c6219fc` | 2026-11-30 | 2 |
| 47 | OmniPublish Engine Proposal (Alexander, Spain) | [OmniPublish-Engine-Proposal/readme.md](OmniPublish-Engine-Proposal/readme.md) | `180d4ef7` | 2026-11-30 | 2 |
| 48 | Mobrilz Project Proposal Generation | [Mobrilz-Project-Proposal-Generation/readme.md](Mobrilz-Project-Proposal-Generation/readme.md) | `417d7b03` | 2026-11-30 | 2 |
| 49 | AutoCAD Impression Replacement Planning | [AutoCAD-Impression-Replacement/readme.md](AutoCAD-Impression-Replacement/readme.md) | `be0aa607` | 2026-11-30 | 2 |
| 50 | Android Receipt Generation App | [Android-Receipt-Generation-App/readme.md](Android-Receipt-Generation-App/readme.md) | `4d833bbd` | 2026-11-30 | 2 |
| 51 | Moto-Vlogging Subscription App Requirements | [Moto-Vlogging-Subscription-App/readme.md](Moto-Vlogging-Subscription-App/readme.md) | `cbd9850c` | 2026-11-30 | 2 |
| 52 | Cajun Classic Cars App Proposal | [Cajun-Classic-Cars-App-Proposal/readme.md](Cajun-Classic-Cars-App-Proposal/readme.md) | `3549332e` | 2026-11-30 | 2 |
| 53 | Website Redesign Meeting Preparation | [Website-Redesign-Meeting-Prep/readme.md](Website-Redesign-Meeting-Prep/readme.md) | `2b2bbffe` | 2026-11-30 | 2 |
| 54 | Training Administration App Proposal | [Training-Administration-App-Proposal/readme.md](Training-Administration-App-Proposal/readme.md) | `196ba81b` | 2026-11-30 | 2 |
| 55 | Employment Application App Development | [Employment-Application-App/readme.md](Employment-Application-App/readme.md) | `336341f7` | 2026-11-30 | 2 |
| 56 | Paul Hamilton (`paulhamilton.com`) | [paulhamilton.com/readme.md](paulhamilton.com/readme.md) | `5eb16fec` | 2026-12-01 | 3 |
| 57 | WestwoodWay Food Delivery App | [WestwoodWay-Food-Delivery-App/readme.md](WestwoodWay-Food-Delivery-App/readme.md) | `a8e6199c` | 2026-12-01 | 2 |

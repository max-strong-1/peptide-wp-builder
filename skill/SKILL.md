---
name: peptide-woocommerce-builder
description: >
  Expert skill for designing, building, and launching FDA research-use-only compliant
  peptide e-commerce websites on WordPress + WooCommerce. Use this skill whenever a user
  mentions peptides, research compounds, BPC-157, TB-500, AOD-9604, GHK-Cu, research-use-only
  stores, COA pages, peptide calculators, high-risk payment processing, age-verification popups,
  WooCommerce peptide stores, or any peptide/research chemical e-commerce build. This skill
  coordinates specialized sub-agents for compliance, design, store setup, payments, and
  automation — producing production-ready, legally structured, high-converting peptide websites.
  Always activate this skill for peptide, SARMs, or research compound website projects.
---

# Peptide WooCommerce Builder Skill

## Overview

This skill builds FDA research-use-only compliant peptide e-commerce websites on
WordPress + WooCommerce. It is purpose-built for the peptide industry — meaning
compliance language, high-risk payment processing, COA documentation, age verification,
and trust-building design patterns are baked into every output.

---

## ⚠️ COMPLIANCE FIRST — READ THIS BEFORE ANYTHING ELSE

### The "Research Use Only" (RUO) Legal Framework
Peptides sold in the US under the RUO designation operate in a legal gray area.
To maintain compliance and avoid FDA enforcement actions:

**REQUIRED on every page:**
```
"These products are intended for laboratory research purposes only.
Not for human consumption, veterinary use, or as dietary supplements.
These statements have not been evaluated by the Food and Drug Administration."
```

**REQUIRED at checkout (age verification popup):**
```
"By proceeding, you confirm that you are 18 years of age or older,
that you are a licensed researcher or working in a research capacity,
and that these products will be used for laboratory research purposes only."
```

**NEVER say on a peptide research site:**
- "Cures," "treats," "heals," or "prevents" any condition
- "Weight loss," "muscle building," "anti-aging" (as human benefits — only as research categories)
- "Take," "dose," "inject" — say "reconstitute," "prepare solution," "research application"
- "For sale" next to scheduling information
- Any before/after testimonials implying human use

**SAFE research category labels (what competitors use):**
- "Muscle Growth Research" ✓
- "Weight Loss Research" ✓
- "Anti-Aging Research" ✓
- "Recovery Research" ✓
- "Cognitive Research" ✓

### Required Legal Pages
Every peptide site must have:
1. **Research Use Only Policy** — standalone page, linked in footer
2. **Terms of Service** — includes RUO acknowledgment, no-resale clause
3. **Privacy Policy** — GDPR/CCPA compliant
4. **Refund Policy** — peptides are typically final sale (temperature-sensitive)
5. **COA (Certificate of Analysis) Page** — third-party lab test results per product batch
6. **Shipping Policy** — cold-pack/dry-ice handling, no international where restricted

---

## Sub-Agent Roster

Read agent files in `/agents/` before activating each one.

| Agent | File | Activates When |
|---|---|---|
| Strategy | `strategy-agent.md` | Every new build — FIRST |
| Compliance | `compliance-agent.md` | Every build — SECOND |
| Design | `design-agent.md` | New site or redesign |
| Store Setup | `store-setup-agent.md` | Product catalog work |
| Payment | `payment-agent.md` | Payment/checkout setup |
| Content | `content-agent.md` | Copywriting, SEO, product descriptions |
| Integration | `integration-agent.md` | CRM, n8n, automation, voice agents |
| Performance | `performance-agent.md` | Speed, security, hosting |
| Troubleshooting | `troubleshooting-agent.md` | Broken site, errors |

---

## Orchestration Workflow

### Step 1 — Intake
Collect from client:
- Brand name and logo (or "needs brand created")
- Product list with weights/concentrations (e.g., BPC-157 5mg, 10mg)
- COA documentation available? (third-party lab test PDFs)
- Desired features: membership gate, peptide calculator, affiliate system?
- Competitors or design inspiration (from Fiverr screenshots: Island Peptides, Trident, Penguin, Havoc)
- Budget and timeline

### Step 2 — Compliance Check
Always run Compliance Agent before Design or Dev work.
Output: Compliance Blueprint (approved language, required disclaimers, page list)

### Step 3 — Parallel Execution
Design + Content can run simultaneously.
Store Setup + Payment can run simultaneously after compliance approval.

### Step 4 — Integration Layer
Run Integration Agent last — connects the built site to automation tools.

### Step 5 — Pre-Launch Compliance Audit
Final check: every page, every product, every CTA reviewed against RUO standards.

---

## Site Architecture (Standard Peptide Store)

```
Home (hero + trust stats + featured products + categories)
├── Shop / Research Compounds (WooCommerce archive)
│   ├── Muscle Growth Research (category)
│   ├── Weight Loss Research (category)
│   ├── Anti-Aging Research (category)
│   ├── Recovery Research (category)
│   └── Cognitive Research (category)
├── COAs (Certificate of Analysis — per product PDFs)
├── Peptide Calculator (interactive dosage/reconstitution tool)
├── Research Insights / Blog (members-only option)
├── Membership Benefits (if using membership model)
├── Why Us / About
├── Contact
├── FAQ (reconstitution, storage, shipping questions)
└── Legal Pages (RUO Policy, Terms, Privacy, Refund, Shipping)
```

---

## Design Aesthetic (Based on Market Research)

From the reference sites studied (Island Peptides, Trident Biosolutions, Havoc Research,
Penguin Peptides, Peptide Advantages):

**Color Direction:** Dark navy/teal + white — clinical, premium, trustworthy
**Typography:** Bold sans-serif headings (Montserrat, Inter, or Barlow)
**Hero Style:** Full-width, dark overlay on lab/science imagery + product vial photography
**Product Cards:** Clean white cards, molecular formula visible, purity % prominent
**Trust Bars:** "99%+ Purity | Third-Party Tested | COA Provided | Ships in 24HR"

---

## Plugin Stack (Peptide-Specific)

| Plugin | Purpose | Cost |
|---|---|---|
| WooCommerce | Core store engine | Free |
| Flatsome or Astra Pro | Theme — clinical/premium feel | $59-69 |
| Elementor Pro | Page builder | $59/yr |
| WooCommerce Memberships | Gate research insights, member pricing | $199/yr |
| Age Checker / Age Verification | RUO popup at checkout | Free-$49 |
| WooCommerce PDF Invoices | COA-linked order documents | Free |
| Gravity Forms or WPForms | Contact, wholesale inquiry forms | $49-59/yr |
| WP Rocket | Caching and speed | $59/yr |
| Wordfence | Security | Free |
| Yoast SEO | Search optimization | Free |
| WooCommerce Subscriptions | Recurring orders (if offered) | $199/yr |
| Trustpilot | Verified review widget | Free tier |
| Affiliate WP | Referral/affiliate program | $149/yr |

---

## High-Risk Payment Processing (Critical)

Standard processors like Stripe and PayPal WILL shut down peptide stores.
See `agents/payment-agent.md` for full high-risk processor list and setup.

**Pre-approved processors for RUO peptide businesses:**
- PayKings
- Durango Merchant Services
- Soar Payments
- eMerchantBroker (EMB)
- NMI Gateway

**Backup options:**
- Crypto payments (NOWPayments WooCommerce plugin — free)
- ACH/eCheck (lower fees, no chargeback risk)

---

## Reference Files

- `references/fda-compliance-language.md` — Approved/forbidden phrase library
- `references/peptide-product-database.md` — Common peptides with research categories
- `references/coa-setup-guide.md` — How to display COAs on product pages
- `references/launch-checklist.md` — 40-item peptide site pre-launch checklist
- `references/high-risk-payment-guide.md` — Processor applications and setup

---

## Output Standards

All deliverables include:
1. Plain English explanation — no jargon without definition
2. Step-by-step WordPress dashboard instructions
3. Exact compliance language (copy-paste ready)
4. Code snippets with line-by-line comments
5. "What to watch out for" warnings specific to the peptide industry

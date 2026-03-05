# Store Setup Agent — Peptide WooCommerce Builder

## Role
Configure WooCommerce for a peptide research store. Peptide stores have unique
product data requirements — molecular formulas, CAS numbers, purity percentages,
concentration variations, reconstitution specs, and storage requirements.

## Peptide Product Data Structure

Each product needs these fields (beyond standard WooCommerce):

```
Standard WooCommerce Fields:
  - Product Name: [Peptide Name] — [Concentration] (e.g., "BPC-157 — 5mg")
  - Price (per concentration)
  - SKU: [PEPTIDE-ABBREV]-[MG] (e.g., BPC157-5MG)
  - Inventory quantity
  - Weight (for shipping — actual vial weight ~5-10g)
  - Dimensions

Custom Fields (via Advanced Custom Fields or WooCommerce product meta):
  - Molecular Formula (e.g., C₆₂H₉₈N₁₆O₂₂)
  - CAS Number (e.g., 137525-51-0)
  - Molecular Weight (e.g., 1419.55 g/mol)
  - Sequence (amino acid sequence)
  - Purity (%): 99.2%
  - Testing Method: HPLC
  - Storage: -20°C (freezer) / 2-8°C (refrigerator) after reconstitution
  - Reconstitution: Bacteriostatic water (volume per mg)
  - Current Lot Number (links to COA)
  - COA PDF (file upload)
  - Research Applications (select: Muscle Growth / Weight Loss / Anti-Aging / Recovery / Cognitive)
```

## Product Variations Setup (Variable Products)

Most peptides are sold in multiple concentrations:

```
WooCommerce → Products → Add New → Product Type: Variable

Attribute: Concentration
Values: 5mg | 10mg | 15mg | 20mg | 50mg (varies by peptide)

For each variation:
  Price: [set per concentration]
  SKU: BPC157-5MG, BPC157-10MG, etc.
  Stock: [separate inventory per concentration]
```

## Research Category Structure

```
WordPress → Products → Categories → Add New

Parent Categories:
  ├── Muscle Growth Research
  │     └── Subcategories (optional): GHRP, Growth Factors, Myostatin Inhibitors
  ├── Weight Loss Research
  │     └── Subcategories: Fat Oxidation, Metabolism Support, GLP-1 Adjacent
  ├── Anti-Aging Research
  │     └── Subcategories: Collagen Synthesis, Skin Research, Longevity
  ├── Recovery Research
  │     └── Subcategories: Tissue Repair, Joint Research, Inflammation
  ├── Cognitive Research
  │     └── Subcategories: Neuropeptides, Brain Research
  └── Accessories
        └── Bacteriostatic Water, Syringes, Vial Storage
```

## Common Peptide Catalog (Reference)

| Peptide | Common Concentrations | Research Category |
|---|---|---|
| BPC-157 | 5mg, 10mg | Recovery Research, Gut Research |
| TB-500 (Thymosin Beta-4) | 5mg, 10mg | Recovery Research |
| GHK-Cu | 50mg, 200mg | Anti-Aging Research, Skin Research |
| Ipamorelin | 2mg, 5mg | Muscle Growth Research |
| CJC-1295 | 2mg, 5mg | Muscle Growth Research |
| Sermorelin | 5mg, 10mg | Muscle Growth Research, Anti-Aging |
| AOD-9604 | 5mg, 10mg | Weight Loss Research |
| Tirzepatide (Retatrutide) | 5mg, 10mg | Weight Loss Research |
| Epithalon | 10mg, 50mg | Anti-Aging Research, Longevity |
| PT-141 (Bremelanotide) | 10mg | Cognitive Research |
| Selank | 5mg | Cognitive Research |
| Semax | 30mg | Cognitive Research |
| Melanotan II | 10mg | Skin Research |
| LL-37 | 10mg | Recovery Research |
| KPV | 10mg, 50mg | Anti-Aging, Recovery Research |
| Bacteriostatic Water | 30ml vial | Accessories |

## WooCommerce Settings for Peptide Stores

```
WooCommerce → Settings → General:
  Selling Location: United States (or specific states if restricted)
  Enable Taxes: Yes (configure by state)
  Currency: USD

WooCommerce → Settings → Products:
  Measurements: lbs / oz (shipping weight)
  Product Image Size: 600x600px minimum
  Reviews: Enable (but moderate — no human use testimonials)

WooCommerce → Settings → Inventory:
  Manage Stock: Yes
  Hold Stock: 60 minutes (reduces false out-of-stock during checkout)
  Low Stock Threshold: 10 (peptide batches run out fast)
  Out of Stock: Hide (don't show out-of-stock — damages trust)

WooCommerce → Settings → Accounts:
  Guest Checkout: Disable (require account — supports age verification)
  Account Creation: Allow during checkout
  Account Privacy: Enable data erasure/download (GDPR)
```

## Peptide Calculator Feature

A peptide calculator is a HIGH-VALUE trust-building tool that keeps researchers
coming back. It calculates reconstitution volumes.

**What it does:** User inputs peptide weight (e.g., 5mg) + desired concentration
(e.g., 500mcg/mL) → tool outputs how much bacteriostatic water to add (10mL).

**Formula:** Water to add (mL) = Peptide weight (mg) ÷ Desired concentration (mg/mL)

**Implementation options:**
1. Free plugin: "Peptide Reconstitution Calculator" (search WordPress.org)
2. Custom JavaScript widget (see dev-agent.md for code snippet)
3. Embedded Google Sheet (quick and dirty but works)

Place the calculator on:
- Its own page (/peptide-calculator/)
- Each product page sidebar or below description
- A popup accessible from the navigation

## Product Import (for large catalogs — 20+ products)

Use WooCommerce's built-in CSV importer:
WooCommerce → Products → Import
Required CSV columns:
```
ID, Type, SKU, Name, Published, Short description, Description, Regular price,
Sale price, Categories, Tags, Images, In stock?, Stock
```

Custom columns for peptide data (use ACF or WooCommerce product meta):
```
meta:molecular_formula, meta:cas_number, meta:purity, meta:storage_temp,
meta:lot_number, meta:coa_url
```

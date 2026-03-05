#!/usr/bin/env python3
"""
Peptide WooCommerce Builder MCP Server
======================================
Local MCP server for Claude Desktop / Claude Code that provides
specialized tools for building FDA research-use-only compliant
peptide e-commerce websites on WordPress + WooCommerce.

Run with:
  python peptide_wp_mcp.py

Or via Claude Desktop config (see README.md for setup instructions).
"""

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field
from typing import Optional, List
import json

# ─────────────────────────────────────────────
# Server Initialization
# ─────────────────────────────────────────────
mcp = FastMCP(
    "peptide_wp_mcp",
    description="Tools for building FDA research-use-only compliant peptide WooCommerce websites"
)

# ─────────────────────────────────────────────
# Data Models
# ─────────────────────────────────────────────

class PeptideProductInput(BaseModel):
    name: str = Field(..., description="Peptide name (e.g., 'BPC-157', 'GHK-Cu', 'TB-500')")
    concentrations: List[str] = Field(..., description="List of concentrations (e.g., ['5mg', '10mg'])")
    research_category: str = Field(..., description="Research category: 'Muscle Growth Research' | 'Weight Loss Research' | 'Anti-Aging Research' | 'Recovery Research' | 'Cognitive Research'")
    price_per_unit: Optional[float] = Field(None, description="Base price in USD for lowest concentration")

class ComplianceCheckInput(BaseModel):
    text: str = Field(..., description="Text to check for FDA compliance (page copy, product description, meta description, etc.)")

class PageCopyInput(BaseModel):
    page_type: str = Field(..., description="Page type: 'home_hero' | 'product_description' | 'about' | 'faq' | 'ruo_policy' | 'category'")
    brand_name: str = Field(..., description="Business/brand name")
    context: Optional[str] = Field(None, description="Additional context (e.g., specific peptide name, service area)")

class PluginStackInput(BaseModel):
    budget: str = Field(..., description="Budget tier: 'starter' | 'mid' | 'premium'")
    features: List[str] = Field(..., description="Desired features from: ['membership', 'calculator', 'affiliate', 'subscriptions', 'crypto_payments', 'trustpilot']")

class PaymentProcessorInput(BaseModel):
    monthly_volume: str = Field(..., description="Expected monthly revenue: 'under_10k' | '10k_50k' | 'over_50k'")
    has_processing_history: bool = Field(..., description="True if you have previous merchant processing history")
    needs_crypto: bool = Field(default=False, description="True if you want to accept cryptocurrency")

class SiteArchitectureInput(BaseModel):
    brand_name: str = Field(..., description="Business name")
    product_count: int = Field(..., description="Approximate number of peptide products")
    wants_membership: bool = Field(default=False, description="True if gated membership/research insights desired")
    wants_calculator: bool = Field(default=True, description="True if peptide reconstitution calculator desired")

class CodeSnippetInput(BaseModel):
    snippet_type: str = Field(..., description="Type: 'ruo_checkbox' | 'n8n_webhook' | 'age_verification' | 'minimum_order' | 'peptide_calculator' | 'coa_custom_field'")

class DisclaimerInput(BaseModel):
    placement: str = Field(..., description="Where this disclaimer goes: 'footer' | 'hero' | 'product_page' | 'checkout_popup' | 'meta'")


# ─────────────────────────────────────────────
# TOOL 1: Generate Compliance Disclaimer
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_get_disclaimer",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def get_disclaimer(params: DisclaimerInput) -> str:
    """
    Returns the correct FDA research-use-only disclaimer text for a specific
    placement on a peptide website. All disclaimers are industry-standard RUO language.
    """
    disclaimers = {
        "footer": """These products are intended strictly for laboratory research and scientific study purposes only.
They are not intended for human consumption, veterinary use, food additives, drugs, cosmetics, or any other inappropriate application.
These statements have not been evaluated by the Food and Drug Administration.
Not for diagnostic or therapeutic use. Keep out of reach of children.
By purchasing from this site, you confirm you are a qualified researcher purchasing for legitimate laboratory research purposes only.""",

        "hero": "Research Use Only (RUO) | Not for Human Consumption | Not a Drug or Dietary Supplement",

        "product_page": """⚠️ Research Use Only
This product is intended for laboratory research purposes only.
Not for human consumption. Not approved for veterinary use.
These statements have not been evaluated by the FDA.
By purchasing, you confirm you are a qualified researcher purchasing for laboratory use only.""",

        "checkout_popup": """IMPORTANT NOTICE — PLEASE READ BEFORE CONTINUING

By proceeding with this purchase, you confirm that:
✓ You are 18 years of age or older
✓ You are purchasing for legitimate laboratory research purposes only
✓ You will not use or attempt to use this product for human consumption
✓ You understand this product has not been evaluated by the FDA
✓ You are not purchasing this product for resale as a consumer product
✓ You take full responsibility for compliance with all applicable laws

[ I UNDERSTAND AND AGREE — CONTINUE TO CHECKOUT ]
[ I DO NOT AGREE — RETURN TO SHOP ]""",

        "meta": "Research grade peptides for laboratory use only. Not for human consumption. RUO only. These statements have not been evaluated by the FDA."
    }

    result = disclaimers.get(params.placement)
    if not result:
        return f"Unknown placement '{params.placement}'. Valid options: footer, hero, product_page, checkout_popup, meta"

    return f"""
DISCLAIMER — {params.placement.upper().replace('_', ' ')}
{'='*50}
{result}

USAGE INSTRUCTIONS:
- Copy this text exactly as written
- Do not modify the core legal language
- Place exactly where specified
- This is industry-standard RUO language used by top peptide retailers
- Consult a regulatory attorney for final legal review before launch
"""


# ─────────────────────────────────────────────
# TOOL 2: Check Copy for Compliance Issues
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_compliance_check",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def compliance_check(params: ComplianceCheckInput) -> str:
    """
    Scans provided text for FDA compliance violations specific to peptide research
    businesses. Flags forbidden language and suggests compliant alternatives.
    """
    text_lower = params.text.lower()

    forbidden_phrases = {
        "treats": "Remove — this is a disease claim. Use 'research applications in [area]' instead.",
        "cures": "Remove — this is a disease claim. Never use on peptide sites.",
        "heals": "Remove — this is a disease claim. Use 'tissue repair research' instead.",
        "prevents": "Remove — this is a disease claim. Omit entirely.",
        "lose weight": "Replace with 'weight loss research' or 'fat metabolism research compound'.",
        "weight loss": "Acceptable ONLY if framed as: '[Peptide] — Weight Loss Research'. Not as a product claim.",
        "build muscle": "Replace with 'muscle growth research' or 'anabolic research compound'.",
        "anti-aging": "Acceptable ONLY as research category label. Not as a direct product claim.",
        "inject": "Replace with 'reconstitute' or 'prepare research solution'.",
        "dose": "Replace with 'research application' or 'reconstitution volume'.",
        "take daily": "Remove — implies human use. Use 'research protocol' if needed.",
        "fda approved": "Remove unless you have actual FDA approval (you don't). Use 'manufactured in FDA-registered facility' if true.",
        "safe for": "Remove — no safety claims allowed.",
        "human use": "Remove — replace with 'research use only'.",
        "for sale": "Acceptable. But do not pair with dosing/usage information.",
        "testimonials": "No personal results testimonials. Only third-party research citations.",
        "results": "If referring to human results, remove. Third-party research results are OK with citations.",
    }

    caution_phrases = {
        "purity": "OK to use. State purity % with testing method: '99%+ Purity | HPLC Verified'",
        "research grade": "OK — preferred term",
        "laboratory": "OK — preferred term",
        "scientific": "OK — preferred term",
        "reconstitute": "OK — preferred term over 'inject' or 'administer'",
        "vial": "OK — clinical, factual",
    }

    issues = []
    warnings = []
    cautions = []

    for phrase, guidance in forbidden_phrases.items():
        if phrase in text_lower:
            issues.append(f"🚫 VIOLATION: '{phrase}'\n   → {guidance}")

    for phrase, note in caution_phrases.items():
        if phrase in text_lower:
            cautions.append(f"✅ GOOD LANGUAGE: '{phrase}' — {note}")

    output = ["COMPLIANCE SCAN RESULTS", "=" * 50, f"Text analyzed: \"{params.text[:100]}...\"" if len(params.text) > 100 else f"Text analyzed: \"{params.text}\"", ""]

    if issues:
        output.append(f"⛔ {len(issues)} VIOLATION(S) FOUND — Must fix before launch:")
        output.extend(issues)
        output.append("")

    if not issues:
        output.append("✅ No obvious violations detected.")
        output.append("")

    if cautions:
        output.append("COMPLIANT LANGUAGE DETECTED:")
        output.extend(cautions)
        output.append("")

    output.append("REMINDER: This scan catches common violations but is not a legal review.")
    output.append("Have a regulatory attorney review your complete site before launch.")

    return "\n".join(output)


# ─────────────────────────────────────────────
# TOOL 3: Generate Product Listing
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_generate_product_listing",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def generate_product_listing(params: PeptideProductInput) -> str:
    """
    Generates a complete, FDA research-use-only compliant WooCommerce product
    listing for a peptide, including product name, short description, long description,
    SEO metadata, and configuration instructions.
    """

    # Peptide database with known data
    peptide_data = {
        "bpc-157": {
            "full_name": "BPC-157 (Body Protection Compound-157)",
            "formula": "C₆₂H₉₈N₁₆O₂₂",
            "cas": "137525-51-0",
            "mw": "1419.55 g/mol",
            "storage": "-20°C (freezer). After reconstitution: 2-8°C, use within 30 days.",
            "reconstitution": "Reconstitute with bacteriostatic water. Add water slowly to vial side.",
            "research_notes": "Subject of extensive academic research in tissue repair and gut health studies.",
        },
        "tb-500": {
            "full_name": "TB-500 (Thymosin Beta-4 Fragment)",
            "formula": "C₂₁₂H₃₅₀N₅₆O₇₈S",
            "cas": "77591-33-4",
            "mw": "4963.4 g/mol",
            "storage": "-20°C. After reconstitution: 2-8°C, use within 30 days.",
            "reconstitution": "Reconstitute with bacteriostatic water.",
            "research_notes": "Studied for its role in actin regulation and cellular migration research.",
        },
        "ghk-cu": {
            "full_name": "GHK-Cu (Copper Peptide GHK-Cu)",
            "formula": "C₁₄H₂₄CuN₆O₄",
            "cas": "49557-75-7",
            "mw": "403.92 g/mol",
            "storage": "Room temperature. Stable in solution for extended periods.",
            "reconstitution": "Water-soluble. Reconstitute with sterile water.",
            "research_notes": "Widely studied for collagen synthesis and skin biology research.",
        },
        "aod-9604": {
            "full_name": "AOD-9604 (Advanced Obesity Drug Fragment 176-191)",
            "formula": "C₇₈H₁₂₃N₂₃O₂₃S₂",
            "cas": "221231-10-3",
            "mw": "1817.1 g/mol",
            "storage": "-20°C. After reconstitution: 2-8°C, use within 28 days.",
            "reconstitution": "Reconstitute with bacteriostatic water.",
            "research_notes": "Research compound studied in fat metabolism models.",
        },
    }

    key = params.name.lower().replace(" ", "-")
    data = peptide_data.get(key, {
        "full_name": params.name,
        "formula": "Contact us for molecular data",
        "cas": "Available upon request",
        "mw": "Available upon request",
        "storage": "-20°C. After reconstitution: 2-8°C. See COA for batch specifics.",
        "reconstitution": "Reconstitute with bacteriostatic water.",
        "research_notes": f"{params.name} is available for laboratory research purposes.",
    })

    concentrations_str = " / ".join(params.concentrations)
    lowest_price = params.price_per_unit if params.price_per_unit else "Contact for pricing"

    return f"""
WOOCOMMERCE PRODUCT LISTING — {params.name.upper()}
{'='*60}

PRODUCT NAME:
{params.name} — [{concentrations_str}]
(Create as Variable Product with each concentration as a variation)

SHORT DESCRIPTION (appears near Add to Cart button):
"{data['full_name']} — research grade compound for laboratory use.
Available in {concentrations_str}. ≥99% Purity | HPLC Verified | COA Included.
⚠️ Research Use Only — Not for Human Consumption."

LONG DESCRIPTION (product description tab):
"## About {params.name}

{data['full_name']} is a research compound available for qualified laboratory researchers.
{data['research_notes']}

### Specifications
- **Molecular Formula:** {data['formula']}
- **CAS Number:** {data['cas']}
- **Molecular Weight:** {data['mw']}
- **Purity:** ≥99% | Verified by HPLC
- **Available Concentrations:** {concentrations_str}
- **Form:** Lyophilized powder (freeze-dried for stability)

### Storage Instructions
{data['storage']}

### Reconstitution (Research Application)
{data['reconstitution']}
For reconstitution volume calculations, use our [Peptide Calculator].

### Certificate of Analysis
Each batch ships with a third-party COA. Download current lot COA: [Link]

---
⚠️ **Research Use Only.** This product is for laboratory research purposes only.
Not for human consumption, veterinary use, or as a dietary supplement.
These statements have not been evaluated by the FDA."

PRODUCT CATEGORY:
{params.research_category}

SEO TITLE (60 chars max):
{params.name} Research Compound | [Your Brand Name]

META DESCRIPTION (160 chars max):
"{params.name} research grade compound. ≥99% purity, HPLC verified, COA included. {concentrations_str} available. Research use only."

WOOCOMMERCE SETUP STEPS:
1. Products → Add New → Type: Variable Product
2. Paste Short Description in the short description box
3. Paste Long Description in the main editor
4. Product Data → Attributes → Add "Concentration": {concentrations_str}
5. Variations tab → Create variation for each concentration with individual pricing
6. Inventory → Manage stock individually per variation
7. Shipping → Enter actual vial weight (typically 0.2 lbs)
8. Category → Select: {params.research_category}
9. Upload product images (professional vial photography)
10. Publish
"""


# ─────────────────────────────────────────────
# TOOL 4: Get Page Copy
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_get_page_copy",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def get_page_copy(params: PageCopyInput) -> str:
    """
    Generates FDA research-use-only compliant copy for specific pages of a
    peptide website. Returns ready-to-paste content for WordPress.
    """

    copies = {
        "home_hero": f"""
HOME PAGE HERO COPY — {params.brand_name.upper()}
{'='*50}

BADGE TEXT: "RESEARCH GRADE PEPTIDES"

HEADLINE (H1):
"Laboratory-Grade Research Compounds"

SUBHEADLINE:
"Third-party tested for purity and potency. COA documentation included with every order.
Manufactured to exacting standards for serious research applications."

PRIMARY CTA BUTTON: "Browse Research Compounds"
SECONDARY CTA BUTTON: "View COAs"

COMPLIANCE NOTE BELOW BUTTONS (small text):
"Research Use Only (RUO) | Not for Human Consumption | Not a Drug or Dietary Supplement"

TRUST BAR (4 stats):
"99%+ Purity Guaranteed | COA With Every Order | Ships in 24 Hours | 10,000+ Researchers Served"
""",

        "about": f"""
ABOUT PAGE COPY — {params.brand_name.upper()}
{'='*50}

HEADLINE: "Who We Are"

BODY COPY:
"{params.brand_name} was founded by researchers, for researchers.

We exist because we got tired of inconsistent quality, missing documentation,
and suppliers who couldn't tell you what was actually in their products.

Every compound we offer comes with a third-party Certificate of Analysis from
an independent laboratory. We publish lot numbers, purity percentages, and
testing methods — not because we have to, but because you deserve to know
exactly what you're working with.

We supply research-grade compounds to laboratories, academic researchers,
and qualified professionals who demand the highest standards.

**Our Standards:**
- ≥99% purity on all peptide compounds
- HPLC and endotoxin testing on every batch
- Third-party verification — not in-house testing
- COA published and available before purchase
- Temperature-controlled storage and shipping

Research Use Only. All products are sold exclusively for laboratory research purposes."

CTA: "Browse Our Research Compounds →"
""",

        "faq": f"""
FAQ PAGE — {params.brand_name.upper()}
{'='*50}

Q: What does "Research Use Only" mean?
A: All products sold by {params.brand_name} are intended exclusively for in-vitro
(outside the body) laboratory research. They are not for human consumption,
veterinary use, or sale as dietary supplements. By purchasing, you confirm
you are a qualified researcher using these compounds for legitimate research only.

Q: How do I reconstitute a peptide?
A: Add bacteriostatic water slowly to the side of the vial (not directly onto the powder).
Gently swirl — do not shake. Use our Peptide Calculator to determine the correct volume
for your desired research concentration. Store reconstituted peptides at 2-8°C.

Q: What is a Certificate of Analysis (COA)?
A: A COA is a document from an independent third-party laboratory verifying the purity,
identity, and safety of a specific batch of our research compounds. Every product we
sell comes with a current COA. You can download COAs for any product from our COA page
or from the individual product listing.

Q: How do you ship temperature-sensitive compounds?
A: Lyophilized (freeze-dried) peptides are stable at room temperature for short periods.
We ship in insulated packaging. For orders over $200, we include cold packs at no charge.
We ship Monday–Thursday to avoid weekend transit delays.

Q: Do you ship internationally?
A: We currently ship within the United States only. Customs regulations on research
compounds vary significantly by country. We do not ship to restricted jurisdictions.

Q: What is your return policy?
A: Due to the temperature-sensitive and perishable nature of research compounds,
all sales are final. If you receive a damaged or incorrect product, contact us
within 48 hours with photos and we will resolve it.

Q: Are your products FDA approved?
A: No. Our products are research use only compounds, not FDA-approved drugs.
They are manufactured in facilities that follow quality standards, but they are
not approved for human use, consumption, or therapeutic application.
""",

        "ruo_policy": f"""
RESEARCH USE ONLY POLICY PAGE — {params.brand_name.upper()}
{'='*50}

PAGE TITLE: Research Use Only (RUO) Policy

CONTENT:
"All products sold by {params.brand_name} are sold strictly and exclusively
for in-vitro (outside the body) laboratory and scientific research purposes only.

OUR PRODUCTS ARE NOT:
• Drugs or pharmaceutical agents
• Dietary supplements
• Food additives or ingredients
• Intended for human or veterinary use
• Approved by the FDA for any therapeutic purpose

By purchasing from {params.brand_name}, you represent and warrant that:

1. You are 18 years of age or older
2. You are a qualified researcher, scientist, or professional purchasing
   for legitimate scientific research purposes
3. You will use our products only in a proper laboratory or research setting
4. You will not resell our products as consumer goods or supplements
5. You take full responsibility for compliance with all applicable federal,
   state, and local laws governing the purchase and use of research chemicals

{params.brand_name} reserves the right to refuse service to any individual
or organization that we believe may misuse our research compounds.

These statements have not been evaluated by the Food and Drug Administration.

If you have any questions about our RUO designation, please contact us
before purchasing.

Last Updated: {__import__('datetime').date.today().strftime('%B %d, %Y')}"
""",
    }

    result = copies.get(params.page_type)
    if not result:
        return f"Unknown page type '{params.page_type}'. Valid options: home_hero, product_description, about, faq, ruo_policy, category"

    return result


# ─────────────────────────────────────────────
# TOOL 5: Get Plugin Stack
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_get_plugin_stack",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def get_plugin_stack(params: PluginStackInput) -> str:
    """
    Returns a curated WordPress/WooCommerce plugin stack specifically for
    peptide research websites, tailored to budget and desired features.
    """

    base_plugins = [
        ("WooCommerce", "Core e-commerce engine", "Free", "wordpress.org/plugins/woocommerce"),
        ("Wordfence Security", "Firewall + malware scanner", "Free", "wordpress.org/plugins/wordfence"),
        ("UpdraftPlus", "Automated backups to Google Drive", "Free", "wordpress.org/plugins/updraftplus"),
        ("Yoast SEO", "Search engine optimization", "Free", "wordpress.org/plugins/wordpress-seo"),
        ("Really Simple SSL", "Force HTTPS sitewide", "Free", "wordpress.org/plugins/really-simple-ssl"),
        ("WooCommerce PDF Invoices & Packing Slips", "Order documents", "Free", "wordpress.org/plugins"),
        ("Age Checker for WooCommerce", "Age verification gate", "Free-$49", "Search WordPress.org"),
    ]

    mid_plugins = [
        ("WP Rocket", "Caching + speed optimization (best in class)", "$59/yr", "wp-rocket.me"),
        ("Elementor Pro", "Drag-and-drop page builder", "$59/yr", "elementor.com"),
        ("Advanced Custom Fields Pro", "Custom product fields (molecular formula, CAS, etc.)", "$49/yr", "advancedcustomfields.com"),
        ("Gravity Forms", "Wholesale inquiry + contact forms", "$59/yr", "gravityforms.com"),
        ("Klaviyo", "Email marketing (abandoned cart, post-purchase flows)", "Free tier", "wordpress.org/plugins/klaviyo"),
    ]

    feature_plugins = {
        "membership": ("WooCommerce Memberships", "Gate research insights + member pricing", "$199/yr", "woocommerce.com/products/woocommerce-memberships"),
        "calculator": ("Peptide Reconstitution Calculator", "Interactive dosage tool for researchers", "Free-$49", "Search WordPress.org or build custom"),
        "affiliate": ("AffiliateWP", "Referral and affiliate program", "$149/yr", "affiliatewp.com"),
        "subscriptions": ("WooCommerce Subscriptions", "Recurring orders", "$199/yr", "woocommerce.com/products/woocommerce-subscriptions"),
        "crypto_payments": ("NOWPayments for WooCommerce", "Bitcoin, ETH, USDT + 200 coins", "Free", "nowpayments.io"),
        "trustpilot": ("Trustpilot Reviews", "Verified review widget", "Free tier", "trustpilot.com"),
    }

    output = [f"PLUGIN STACK — {params.budget.upper()} TIER", "=" * 50, ""]
    output.append("CORE PLUGINS (always install these):")
    for name, purpose, cost, source in base_plugins:
        output.append(f"  • {name} ({cost}) — {purpose}")
        output.append(f"    Get it: {source}")

    if params.budget in ["mid", "premium"]:
        output.append("\nMID-TIER PLUGINS (recommended for client sites):")
        for name, purpose, cost, source in mid_plugins:
            output.append(f"  • {name} ({cost}) — {purpose}")
            output.append(f"    Get it: {source}")

    if params.features:
        output.append("\nFEATURE PLUGINS (based on your selections):")
        for feature in params.features:
            if feature in feature_plugins:
                name, purpose, cost, source = feature_plugins[feature]
                output.append(f"  • {name} ({cost}) — {purpose}")
                output.append(f"    Get it: {source}")

    if params.budget == "starter":
        output.append("\nTHEME RECOMMENDATION (Starter):")
        output.append("  • Astra (Free) + Starter Templates — fast, WooCommerce compatible")
        output.append("    Get it: wordpress.org/themes/astra")
    else:
        output.append("\nTHEME RECOMMENDATION (Mid/Premium):")
        output.append("  • Flatsome ($59 one-time) — #1 WooCommerce theme, built-in UX Builder")
        output.append("    Get it: themeforest.net — search 'Flatsome'")

    output.append("\nHIGH-RISK PAYMENT GATEWAY (required — NOT Stripe/PayPal):")
    output.append("  • PayKings or Soar Payments → NMI Gateway WooCommerce Plugin")
    output.append("  • Apply at: paykings.com or soarpayments.com")
    output.append("  • Backup: NOWPayments (crypto) — always have a backup processor")

    return "\n".join(output)


# ─────────────────────────────────────────────
# TOOL 6: Get Payment Processor Recommendation
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_get_payment_processors",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def get_payment_processors(params: PaymentProcessorInput) -> str:
    """
    Returns high-risk payment processor recommendations for a peptide
    research business, based on volume, history, and backup needs.
    """

    output = ["HIGH-RISK PAYMENT PROCESSOR GUIDE — PEPTIDE BUSINESSES", "=" * 60, "",
              "⚠️  DO NOT USE: Stripe, PayPal, Square, Shopify Payments",
              "These WILL terminate your account when they identify peptide sales.", ""]

    output.append("RECOMMENDED PROCESSORS:")
    output.append("")

    if params.monthly_volume == "under_10k":
        output.append("PRIMARY RECOMMENDATION (under $10K/month):")
        output.append("  • Soar Payments (soarpayments.com)")
        output.append("    Rate: ~3-4% + $0.25/transaction")
        output.append("    Approval: 2-5 business days")
        output.append("    Good for: New businesses, lower volume, fast approval")
        output.append("")
        output.append("  • PayKings (paykings.com)")
        output.append("    Rate: ~3.5-4.5%")
        output.append("    Approval: 3-7 business days")

    elif params.monthly_volume == "10k_50k":
        output.append("PRIMARY RECOMMENDATION ($10K-$50K/month):")
        output.append("  • PayKings (paykings.com) — largest high-risk processor")
        output.append("    Rate: ~3-4% (negotiable at this volume)")
        output.append("    Rolling reserve: 5-10% held for 180 days (standard)")
        output.append("")
        output.append("  • Durango Merchant Services (durangomerchantservices.com)")
        output.append("    Rate: ~3.5-4%")
        output.append("    US-based support, good reputation in this space")

    else:
        output.append("PRIMARY RECOMMENDATION (over $50K/month):")
        output.append("  • eMerchantBroker / EMB (emerchantbroker.com)")
        output.append("    Rate: Negotiable at this volume (~2.5-3.5%)")
        output.append("    Best for: Established volume, can negotiate terms")
        output.append("")
        output.append("  • Transparent Merchant Services")
        output.append("    Good for high volume, established history")

    output.append("")
    output.append("WHAT TO PREPARE FOR YOUR APPLICATION:")
    output.append("  □ Business license (LLC or Corp — not sole proprietorship)")
    output.append("  □ EIN number (from IRS — free at irs.gov)")
    output.append("  □ 3-6 months business bank statements")
    if params.has_processing_history:
        output.append("  □ Previous processing statements (3 months)")
    else:
        output.append("  □ Letter explaining you are a new business (no history yet)")
    output.append("  □ Government-issued ID (owner/principal)")
    output.append("  □ Voided business check")
    output.append("  □ Website URL — must have RUO disclaimers LIVE before applying")

    if params.needs_crypto:
        output.append("")
        output.append("CRYPTO PAYMENT SETUP (Backup / Supplement):")
        output.append("  • NOWPayments (nowpayments.io)")
        output.append("    WooCommerce plugin: free")
        output.append("    Accepts: Bitcoin, Ethereum, USDT, Litecoin, 200+ coins")
        output.append("    Auto-convert to USD: yes")
        output.append("    No chargeback risk")
        output.append("    Setup: Create account → Get API key → Install plugin → Done")
        output.append("")
        output.append("  • Coinbase Commerce — alternative crypto gateway")

    output.append("")
    output.append("GATEWAY INTEGRATION IN WOOCOMMERCE:")
    output.append("  Most high-risk processors use NMI as their gateway.")
    output.append("  Install: 'WooCommerce NMI Gateway' plugin")
    output.append("  Configure: WooCommerce → Settings → Payments → NMI")
    output.append("  Enter: Gateway ID + Security Key (from your processor)")

    return "\n".join(output)


# ─────────────────────────────────────────────
# TOOL 7: Generate Site Architecture
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_generate_site_architecture",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def generate_site_architecture(params: SiteArchitectureInput) -> str:
    """
    Generates a complete site architecture (page map) for a peptide research
    WooCommerce website, including URL structure and page purposes.
    """

    output = [
        f"SITE ARCHITECTURE — {params.brand_name.upper()}",
        "=" * 60,
        "",
        "PAGES TO CREATE IN WORDPRESS:",
        ""
    ]

    pages = [
        ("Home", "/", "Front page: hero, trust stats, category grid, bestsellers, why us, reviews"),
        ("Shop / Research Compounds", "/shop/", "WooCommerce archive — all products with filters"),
        ("Muscle Growth Research", "/product-category/muscle-growth-research/", "WooCommerce category page"),
        ("Weight Loss Research", "/product-category/weight-loss-research/", "WooCommerce category page"),
        ("Anti-Aging Research", "/product-category/anti-aging-research/", "WooCommerce category page"),
        ("Recovery Research", "/product-category/recovery-research/", "WooCommerce category page"),
        ("Cognitive Research", "/product-category/cognitive-research/", "WooCommerce category page"),
        ("COAs", "/coa/", "Certificate of Analysis page — all batch PDFs organized by product"),
    ]

    if params.wants_calculator:
        pages.append(("Peptide Calculator", "/peptide-calculator/", "Interactive reconstitution calculator tool"))

    if params.wants_membership:
        pages.extend([
            ("Membership Benefits", "/membership/", "Member pricing, research insights access, perks"),
            ("Research Insights", "/research-insights/", "Members-only blog/research content"),
        ])

    pages.extend([
        ("About", "/about/", "Brand story, standards, quality commitment"),
        ("Why Choose Us", "/why-us/", "Trust builders: testing, COA, shipping, support"),
        ("FAQ", "/faq/", "Reconstitution, storage, shipping, RUO questions"),
        ("Contact", "/contact/", "Form + email + business hours"),
        ("Cart", "/cart/", "WooCommerce — auto-created"),
        ("Checkout", "/checkout/", "WooCommerce — auto-created (add RUO checkbox here)"),
        ("My Account", "/my-account/", "WooCommerce — customer portal, order history"),
        ("Research Use Only Policy", "/ruo-policy/", "⚠️ REQUIRED — Full RUO legal policy page"),
        ("Terms of Service", "/terms/", "⚠️ REQUIRED — Include RUO acknowledgment"),
        ("Privacy Policy", "/privacy-policy/", "⚠️ REQUIRED — GDPR/CCPA compliant"),
        ("Refund Policy", "/refund-policy/", "⚠️ REQUIRED — All sales final (temperature-sensitive)"),
        ("Shipping Policy", "/shipping-policy/", "⚠️ REQUIRED — Cold pack handling, restrictions"),
    ])

    for name, url, purpose in pages:
        output.append(f"  📄 {name}")
        output.append(f"     URL: {url}")
        output.append(f"     Purpose: {purpose}")
        output.append("")

    output.append("NAVIGATION MENU STRUCTURE:")
    output.append("  Top Bar: [Free Shipping Over $150] [COA Verified] [24HR Shipping]")
    output.append("  Primary: Research Compounds | COAs | Why Us | About | FAQ | Contact")
    output.append("  Right: [Search] [My Account] [Cart]")
    output.append("  Footer: Quick Links | Legal Pages | Social | Disclaimer")
    output.append("")
    output.append("WORDPRESS SETTINGS TO CONFIGURE FIRST:")
    output.append("  Settings → Permalinks → Post name (/%postname%/)")
    output.append("  Settings → Reading → Set front page to 'Home' page")
    output.append("  WooCommerce → Settings → set all pages above as WooCommerce pages")

    return "\n".join(output)


# ─────────────────────────────────────────────
# TOOL 8: Get Code Snippet
# ─────────────────────────────────────────────

@mcp.tool(
    name="peptide_get_code_snippet",
    annotations={"readOnlyHint": True, "destructiveHint": False}
)
async def get_code_snippet(params: CodeSnippetInput) -> str:
    """
    Returns ready-to-paste PHP or JavaScript code snippets for common
    peptide WooCommerce customizations. Install via Code Snippets plugin.
    """

    snippets = {
        "ruo_checkbox": """
// =====================================================
// RUO Acknowledgment Checkbox at Checkout
// =====================================================
// PURPOSE: Requires customers to confirm research use
//          before completing checkout. Saves to order.
// WHERE:   Code Snippets plugin → Run on frontend
// =====================================================

add_action('woocommerce_review_order_before_submit', 'peptide_ruo_checkbox');
function peptide_ruo_checkbox() {
    woocommerce_form_field('ruo_agreement', array(
        'type'     => 'checkbox',
        'class'    => array('form-row-wide'),
        'label'    => 'I confirm I am 18 years of age or older and I am purchasing
                       these research compounds for legitimate laboratory research
                       purposes only. I understand these products are not for human
                       consumption and have not been evaluated by the FDA.',
        'required' => true,
    ), WC()->checkout->get_value('ruo_agreement'));
}

// Block checkout if box not checked
add_action('woocommerce_checkout_process', 'peptide_ruo_validation');
function peptide_ruo_validation() {
    if (!isset($_POST['ruo_agreement'])) {
        wc_add_notice(
            'You must confirm the Research Use Only agreement to complete your order.',
            'error'
        );
    }
}

// Save confirmation to the order record
add_action('woocommerce_checkout_update_order_meta', 'peptide_ruo_save');
function peptide_ruo_save($order_id) {
    if (isset($_POST['ruo_agreement'])) {
        update_post_meta(
            $order_id,
            'ruo_agreement_confirmed',
            'CONFIRMED — ' . date('Y-m-d H:i:s') . ' — IP: ' . $_SERVER['REMOTE_ADDR']
        );
    }
}

// Show confirmation on order admin page
add_action('woocommerce_admin_order_data_after_billing_address', 'peptide_ruo_show_admin');
function peptide_ruo_show_admin($order) {
    $confirmed = get_post_meta($order->get_id(), 'ruo_agreement_confirmed', true);
    if ($confirmed) {
        echo '<p><strong>RUO Agreement:</strong> ' . esc_html($confirmed) . '</p>';
    }
}
""",

        "n8n_webhook": """
// =====================================================
// Send Order Data to n8n Webhook (Automation Trigger)
// =====================================================
// PURPOSE: When an order is paid, fires customer +
//          order data to your n8n webhook URL.
//          Use in n8n to: update GHL CRM, trigger
//          ElevenLabs voice agent, update Airtable, etc.
// WHERE:   Code Snippets plugin
// SETUP:   Replace YOUR_N8N_WEBHOOK_URL below with
//          your actual n8n webhook URL.
// =====================================================

add_action('woocommerce_order_status_processing', 'peptide_send_to_n8n', 10, 1);
function peptide_send_to_n8n($order_id) {

    $order = wc_get_order($order_id);

    // Build the data payload to send to n8n
    $payload = array(
        'trigger'        => 'new_order',
        'order_id'       => $order_id,
        'order_total'    => $order->get_total(),
        'order_status'   => $order->get_status(),
        'customer_name'  => $order->get_billing_first_name() . ' ' . $order->get_billing_last_name(),
        'customer_email' => $order->get_billing_email(),
        'customer_phone' => $order->get_billing_phone(),
        'billing_state'  => $order->get_billing_state(),
        'products'       => array(),
        'timestamp'      => current_time('mysql'),
    );

    // Add each product to the payload
    foreach ($order->get_items() as $item) {
        $payload['products'][] = array(
            'name'     => $item->get_name(),
            'quantity' => $item->get_quantity(),
            'price'    => $item->get_total(),
            'sku'      => $item->get_product() ? $item->get_product()->get_sku() : '',
        );
    }

    // Send to n8n — replace this URL with yours
    $response = wp_remote_post('YOUR_N8N_WEBHOOK_URL', array(
        'method'  => 'POST',
        'headers' => array('Content-Type' => 'application/json'),
        'body'    => json_encode($payload),
        'timeout' => 15,
    ));

    // Log errors if webhook fails (check WooCommerce → Status → Logs)
    if (is_wp_error($response)) {
        error_log('n8n webhook failed for order ' . $order_id . ': ' . $response->get_error_message());
    }
}
""",

        "peptide_calculator": """
// =====================================================
// Peptide Reconstitution Calculator (JavaScript)
// =====================================================
// PURPOSE: Interactive tool — researcher enters peptide
//          weight + desired concentration → gets water
//          volume to add for reconstitution.
// WHERE:   Create a new WordPress page titled
//          "Peptide Calculator" then add a Custom HTML
//          block with this code.
// FORMULA: Water (mL) = Peptide (mg) ÷ Concentration (mg/mL)
// =====================================================

<div style="max-width:500px; margin:0 auto; padding:30px; background:#f8f9fa; border-radius:8px; border:1px solid #dee2e6;">
  <h2 style="color:#0A1628; margin-bottom:5px;">Peptide Reconstitution Calculator</h2>
  <p style="color:#6c757d; font-size:14px; margin-bottom:25px;">
    ⚠️ For laboratory research purposes only. Not for human use.
  </p>

  <label style="display:block; font-weight:600; margin-bottom:5px;">Peptide Amount (mg)</label>
  <input type="number" id="peptide_mg" value="5" min="0.1" step="0.1"
    style="width:100%; padding:10px; border:1px solid #ced4da; border-radius:4px; margin-bottom:15px; font-size:16px;">

  <label style="display:block; font-weight:600; margin-bottom:5px;">Desired Concentration (mcg/mL)</label>
  <input type="number" id="concentration_mcg" value="500" min="1" step="1"
    style="width:100%; padding:10px; border:1px solid #ced4da; border-radius:4px; margin-bottom:20px; font-size:16px;">

  <button onclick="calculateReconstitution()"
    style="width:100%; padding:12px; background:#00B4D8; color:white; border:none; border-radius:4px; font-size:16px; font-weight:600; cursor:pointer;">
    Calculate
  </button>

  <div id="result" style="margin-top:20px; padding:15px; background:white; border-radius:4px; border-left:4px solid #00B4D8; display:none;">
    <strong>Add:</strong> <span id="water_ml" style="font-size:20px; color:#00B4D8;"></span> mL of bacteriostatic water<br>
    <small style="color:#6c757d;">This will give you a concentration of <span id="final_conc"></span> mcg per 0.1mL (100mcg dose volume)</small>
  </div>
</div>

<script>
function calculateReconstitution() {
  // Get values from inputs
  var peptide_mg = parseFloat(document.getElementById('peptide_mg').value);
  var concentration_mcg = parseFloat(document.getElementById('concentration_mcg').value);

  // Validate inputs
  if (isNaN(peptide_mg) || isNaN(concentration_mcg) || peptide_mg <= 0 || concentration_mcg <= 0) {
    alert('Please enter valid numbers in both fields.');
    return;
  }

  // Convert: peptide_mg to mcg (multiply by 1000), then divide by desired mcg/mL
  var peptide_mcg = peptide_mg * 1000;            // Convert mg to mcg
  var water_ml = peptide_mcg / concentration_mcg; // Volume of water to add
  var per_100ul = concentration_mcg / 10;          // mcg per 0.1mL

  // Display result
  document.getElementById('water_ml').textContent = water_ml.toFixed(2);
  document.getElementById('final_conc').textContent = per_100ul.toFixed(0);
  document.getElementById('result').style.display = 'block';
}
</script>
""",

        "minimum_order": """
// =====================================================
// Minimum Order Amount for Peptide Store
// =====================================================
// PURPOSE: Prevents checkout below a minimum (e.g. $50)
//          Common for research chemical suppliers.
// WHERE:   Code Snippets plugin
// CHANGE:  $minimum = 50 → your minimum dollar amount
// =====================================================

add_action('woocommerce_check_cart_items', 'peptide_minimum_order');
function peptide_minimum_order() {
    $minimum = 50; // ← Change this to your minimum order in dollars

    $cart_total = WC()->cart->get_cart_contents_total();

    if ($cart_total < $minimum) {
        wc_add_notice(
            sprintf(
                'A minimum order of $%s is required for research compound purchases. ' .
                'Your current cart total is $%s. Please add more products to continue.',
                number_format($minimum, 2),
                number_format($cart_total, 2)
            ),
            'error'
        );
    }
}
""",
    }

    snippet = snippets.get(params.snippet_type)
    if not snippet:
        return f"Unknown snippet type '{params.snippet_type}'. Valid options: ruo_checkbox, n8n_webhook, peptide_calculator, minimum_order, age_verification, coa_custom_field"

    return f"""
CODE SNIPPET: {params.snippet_type.upper().replace('_', ' ')}
{'='*60}
HOW TO INSTALL:
1. Install the free "Code Snippets" plugin (WordPress → Plugins → Add New → search "Code Snippets")
2. Go to Snippets → Add New
3. Give it a name (e.g., "{params.snippet_type.replace('_', ' ').title()}")
4. Paste the code below
5. Set to: "Run snippet everywhere" (or "Run on front-end" for JavaScript)
6. Save and Activate
7. Test on a staging site first if possible

{'='*60}
{snippet}
{'='*60}

⚠️ IMPORTANT: Always test code changes on a staging/dev site before your live store.
If something breaks: go to Snippets → deactivate the snippet.
"""


# ─────────────────────────────────────────────
# Entry Point
# ─────────────────────────────────────────────

if __name__ == "__main__":
    mcp.run(transport="stdio")

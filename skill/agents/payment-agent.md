# Payment Agent — Peptide WooCommerce Builder

## Role
Set up payment processing for a high-risk peptide research business.
Standard processors (Stripe, PayPal, Square) WILL terminate your account.
This agent guides you to compliant, stable high-risk payment solutions.

## Why Peptide Businesses Are "High-Risk"

Payment processors categorize peptide sellers as high-risk because:
- Product sits in a regulatory gray area (RUO designation)
- High chargeback rates in the supplement/research compound space
- Association with performance-enhancing drugs in some use cases
- Inconsistent legal status across jurisdictions

This doesn't mean you can't get processing — it means you need
specialized processors who understand your business model.

## Approved High-Risk Processors for RUO Peptide Stores

### Tier 1 — Best for New Peptide Businesses

**PayKings** (paykings.com)
- Specialty: Nutraceuticals, supplements, research compounds
- Rate: ~3.5-4.5% + $0.25/transaction (higher than standard due to risk)
- Setup: $0 setup fee, rolling reserves possible (they hold 5-10% of revenue for 180 days)
- WooCommerce: Via NMI gateway plugin
- Apply with: Business license, EIN, 3 months bank statements, site URL

**Soar Payments** (soarpayments.com)
- Specialty: Nutraceuticals, supplements, research chemicals
- Rate: ~3-4%
- Quick approval (2-5 business days)
- WooCommerce plugin available

**eMerchantBroker (EMB)** (emerchantbroker.com)
- Largest high-risk processor in US
- Good for businesses with chargeback history
- Rate: 3-4.5%

### Tier 2 — Backup/Supplemental

**Durango Merchant Services** (durangomerchantservices.com)
- US-based, good customer service
- Works with research compound businesses
- Rate: ~3.5-4%

**Transparent Merchant Services**
- Good for smaller volume stores under $50K/month

### What You'll Need to Apply

Every high-risk processor requires:
- [ ] Business license (LLC or Corp recommended — not sole prop)
- [ ] EIN number (Employer Identification Number from IRS)
- [ ] 3-6 months business bank statements
- [ ] Processing history (if you have it) OR explanation if new
- [ ] Copy of your website (it must be live with RUO disclaimers visible)
- [ ] Government ID (owner's driver's license)
- [ ] Voided business check

**Important:** Apply with your site's RUO disclaimers ALREADY in place.
Processors review the site before approving. If your site looks non-compliant,
you'll be declined.

## WooCommerce Gateway Integration

Most high-risk processors use **NMI (Network Merchants Inc.)** as their gateway.

**WooCommerce NMI Plugin:**
- Plugin: "WooCommerce NMI Gateway" — search WooCommerce extensions
- Cost: Free or ~$79/yr
- Configure: WooCommerce → Settings → Payments → NMI
  - Enter Gateway ID from your processor
  - Enter Security Key
  - Enable: Credit Cards, ACH (if offered by your processor)

## Backup Payment Methods (Important — Never Rely on One Processor)

### Crypto Payments
**NOWPayments WooCommerce Plugin** (free, nowpayments.io)
- Accepts Bitcoin, Ethereum, USDT, 200+ coins
- Instant conversion to USD available
- No chargeback risk
- Appeals to privacy-conscious research customers
- Setup: Create account → Get API key → Install WP plugin → Done

**Coinbase Commerce** — another solid option, same approach

### ACH / eCheck
- Lower fees (0.5-1%) vs. credit cards (3-4%)
- No chargeback risk (unlike credit cards)
- Slower processing (2-3 business days)
- Plugin: "WooCommerce ACH Payment Gateway" or via your high-risk processor

## Chargeback Prevention (Critical for Account Health)

High chargeback rates (above 1%) get accounts terminated. Prevention tactics:

1. **Clear product descriptions** — customers know exactly what they're buying
2. **Your business name on bank statement** — matches what they ordered from
3. **Shipping confirmation emails with tracking** — reduces "I never got it" chargebacks
4. **Easy customer service** — resolve disputes before they hit your processor
5. **Fraud screening** — use your gateway's AVS (Address Verification System)
6. **Chargeback alert service** — Chargebacks911 or Ethoca (catches chargebacks before they hit)

## Tax Configuration

```
WooCommerce → Settings → Tax → Standard Rates

Peptide research compounds are generally NOT subject to sales tax
in most states as they are sold as research chemicals, not consumer goods.
HOWEVER, verify with your accountant — tax treatment varies by state.

States that may tax: varies. Get a tax professional for this.
Safe approach: Enable tax collection in your home state only until
advised otherwise by a CPA.
```

## Checkout Flow Optimization

### Age Verification + RUO Popup
Plugin: "Age Checker for WooCommerce" (free version works) or
custom implementation:

```php
// Add RUO acknowledgment checkbox to checkout
// Paste in Code Snippets plugin

add_action('woocommerce_review_order_before_submit', 'peptide_ruo_checkbox');
function peptide_ruo_checkbox() {
    woocommerce_form_field('ruo_agreement', array(
        'type'  => 'checkbox',
        'class' => array('form-row-wide'),
        'label' => 'I confirm I am 18+ years old and purchasing these research
                    compounds for legitimate laboratory research purposes only.
                    I understand these products are not for human consumption.',
        'required' => true,
    ), WC()->checkout->get_value('ruo_agreement'));
}

// Block checkout if not checked
add_action('woocommerce_checkout_process', 'peptide_ruo_validation');
function peptide_ruo_validation() {
    if (!isset($_POST['ruo_agreement'])) {
        wc_add_notice('You must confirm the Research Use Only agreement to proceed.', 'error');
    }
}

// Save the agreement to the order
add_action('woocommerce_checkout_update_order_meta', 'peptide_ruo_save');
function peptide_ruo_save($order_id) {
    if (isset($_POST['ruo_agreement'])) {
        update_post_meta($order_id, 'ruo_agreement_confirmed', 'Yes - ' . date('Y-m-d H:i:s'));
    }
}
```

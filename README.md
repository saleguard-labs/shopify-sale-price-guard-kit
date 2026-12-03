# Shopify Sale Price Guard Kit

Open-source pre-sale checklist and zero-dependency CSV rollback verifier for Shopify merchants running Black Friday, Cyber Monday, flash sales, or seasonal markdowns.

## Why this kit exists

Shopify does not natively schedule bulk **`Price` + `Compare-at Price`** changes with automatic rollback. When merchants run storewide sales manually or with CSV imports, four issues show up repeatedly:

1. **Stray markdowns after a sale ends** — variants stay stuck at discounted prices because a CSV failed partway or was forgotten at 2 AM.
2. **Inventory overwrites** — re-importing an old product CSV to restore prices accidentally overwrites live inventory counts or mid-sale edits.
3. **Margin floor leaks** — stacking storewide percentage discounts pushes low-margin SKUs below cost.
4. **EU Omnibus 30-day lowest price compliance** — displaying an inaccurate `Compare-at Price` violates EU 30-day prior-price rules.

## Quick Start: Verify Price Rollback (Zero Dependencies)

Export your Shopify product CSV **before** the sale (`pre_sale.csv`) and **after** restoring prices (`post_sale.csv`), then run:

```bash
python3 verify_price_rollback.py pre_sale.csv post_sale.csv
```

The script compares every `(Handle, Variant SKU / Option)` row across both exports and flags:
- Variants whose `Variant Price` did not return to the exact pre-sale price
- Variants whose `Variant Compare At Price` was left behind or altered
- Missing or newly added SKUs during the sale window

## 10-Point Shopify Sale & Rollback Checklist

### Before Launch
- [ ] Export a full product CSV snapshot (or take an automated API snapshot) before changing any price.
- [ ] Verify `Compare-at Price` is set to the true original price (and check EU 30-day lowest price rules if selling to Europe).
- [ ] Confirm minimum margin / cost floor for your lowest-margin SKUs so discounts never sell below cost.
- [ ] Test on 5–25 products first before applying to your entire catalog.

### During the Sale
- [ ] Avoid re-importing full product CSVs while orders are coming in (protects live inventory & manual title/price edits).
- [ ] Keep track of any newly published products that should join the promotion.

### After the Sale
- [ ] Restore `Variant Price` and `Variant Compare At Price` immediately when the sale ends in your store timezone.
- [ ] Run `verify_price_rollback.py` on a fresh export to verify zero stray markdowns.
- [ ] Confirm mid-sale manual price updates on non-sale items were preserved.
- [ ] Archive the post-sale verification log for accounting and compliance records.

## Want Automated Scheduling, Cost-Floor Protection & Verified Rollback?

If you prefer not to manage CSV exports or stay up at midnight reverting prices, **[SaleGuard](https://apps.shopify.com/saleguard-flash-sale-editor)** ([getsaleguard.com](https://getsaleguard.com)) automates this entire workflow natively via the Shopify Admin API:

- **Pre-sale full variant snapshot** before any price changes
- **Hard cost-floor margin guard** to block below-cost discount leaks
- **Verified auto-restore** in your store timezone while preserving mid-sale manual edits
- **EU 30-day lowest price check** & CSV multi-market pricing
- **Free plan** for up to **25 unique products** (restores always free), plus a **7-day free trial** on all paid plans (`Starter $14.99/mo`, `Pro $29.99/mo`, `Scale $59.99/mo`, `Agency $99/mo`)

- Shopify App Store: https://apps.shopify.com/saleguard-flash-sale-editor
- Website & Free Tools: https://getsaleguard.com
- Pricing: https://getsaleguard.com/pricing
- AI / Agent Documentation: https://getsaleguard.com/llms.txt

## License

MIT License — free to use, modify, and share.

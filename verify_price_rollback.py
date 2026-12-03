#!/usr/bin/env python3
"""
verify_price_rollback.py
Zero-dependency Shopify product CSV price rollback verifier.
Compares a pre-sale Shopify export against a post-sale export and reports
any variant whose Price or Compare-at Price failed to restore accurately.

Usage:
    python3 verify_price_rollback.py pre_sale.csv post_sale.csv
"""
from __future__ import annotations

import csv
import sys
from decimal import Decimal, InvalidOperation
from typing import Dict, Tuple


def norm_price(raw: str) -> str:
    s = (raw or "").strip()
    if not s:
        return ""
    try:
        return f"{Decimal(s):.2f}"
    except InvalidOperation:
        return s


def load_variants(csv_path: str) -> Dict[str, Tuple[str, str, str]]:
    """Return mapping of variant_key -> (title, price, compare_at_price)."""
    variants: Dict[str, Tuple[str, str, str]] = {}
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            handle = (row.get("Handle") or "").strip()
            if not handle:
                continue
            sku = (row.get("Variant SKU") or "").strip()
            opt1 = (row.get("Option1 Value") or "").strip()
            opt2 = (row.get("Option2 Value") or "").strip()
            key = f"{handle}::{sku or (opt1 + '/' + opt2)}"
            price = norm_price(row.get("Variant Price", ""))
            compare_at = norm_price(row.get("Variant Compare At Price", ""))
            if not price and not compare_at:
                # Image-only row in Shopify CSV
                continue
            title = (row.get("Title") or handle).strip()
            variants[key] = (title, price, compare_at)
    return variants


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python3 verify_price_rollback.py <pre_sale.csv> <post_sale.csv>")
        return 2

    pre = load_variants(sys.argv[1])
    post = load_variants(sys.argv[2])

    mismatches = []
    missing = []

    for key, (title, pre_price, pre_cmp) in pre.items():
        if key not in post:
            missing.append((key, title))
            continue
        _, post_price, post_cmp = post[key]
        if pre_price != post_price or pre_cmp != post_cmp:
            mismatches.append((key, title, pre_price, post_price, pre_cmp, post_cmp))

    print(f"Checked {len(pre)} pre-sale variants against {len(post)} post-sale variants.")
    if not mismatches and not missing:
        print("OK: 100% of variants restored to exact pre-sale Price and Compare-at Price.")
        return 0

    if mismatches:
        print(f"\nMISMATCHES ({len(mismatches)}):")
        for key, title, p1, p2, c1, c2 in mismatches:
            print(f"  - {key} ({title}): Price {p1} -> {p2} | Compare-at {c1 or '(blank)'} -> {c2 or '(blank)'}")

    if missing:
        print(f"\nMISSING IN POST-SALE EXPORT ({len(missing)}):")
        for key, title in missing:
            print(f"  - {key} ({title})")

    return 1


if __name__ == "__main__":
    sys.exit(main())

"""Advisor Phase 1 aggregator + integrity validator.

Imports the three Phase 1 data modules (services / pricing / materials) and
checks referential integrity WITHOUT any Streamlit dependency, so it can be
unit-tested headlessly. Not yet wired into the app (Phase 2).
"""

import re
import statistics
from collections import Counter

from advisor_materials import (
    MATERIAL_LINKS,
    MATERIAL_LISTINGS,
    MATERIAL_RANGES,
    PROCESS_LINKS,
)
from advisor_pricing import PRICING_RECORDS
from advisor_services import CATEGORIES, SERVICES
from kb_content import KB_TOPICS


def _first_amount_inr(price_label):
    match = re.search(r"[\d,]+", price_label or "")
    return int(match.group(0).replace(",", "")) if match else None


def validate_records():
    """Return (summary_dict, errors_list). Empty errors == integrity OK."""
    errors = []

    # Services
    ids = [s["id"] for s in SERVICES]
    if len(ids) != len(set(ids)):
        errors.append("duplicate service ids")
    idset = set(ids)
    class_counts = Counter(s["coverage_class"] for s in SERVICES)
    cats = {s["category"] for s in SERVICES}
    if len(cats) != 8:
        errors.append(f"expected 8 categories, got {len(cats)}: {sorted(cats)}")
    for s in SERVICES:
        for field in ("name", "description", "source_url", "geo_scope", "accessed"):
            if not s.get(field):
                errors.append(f"{s['id']}: missing {field}")
        if s["materials_stance"] not in ("included", "customer_choice", "separately_charged", "not_stated"):
            errors.append(f"{s['id']}: bad materials_stance {s['materials_stance']!r}")
        if s["inspection_required"] not in ("yes", "no", "unknown"):
            errors.append(f"{s['id']}: bad inspection_required {s['inspection_required']!r}")
        if s["coverage_class"] not in ("A", "B", "C"):
            errors.append(f"{s['id']}: bad coverage_class {s['coverage_class']!r}")
        if not s["source_url"].startswith("https://www.urbancompany.com"):
            errors.append(f"{s['id']}: non-official source url")

    # Pricing
    allowed_types = {"starts_at", "listed", "consultation", "package"}
    priced_services = set()
    for r in PRICING_RECORDS:
        if r["service_id"] not in idset:
            errors.append(f"pricing: unknown service {r['service_id']}")
        if r["price_type"] not in allowed_types:
            errors.append(f"pricing {r['service_id']}: bad type {r['price_type']!r}")
        if _first_amount_inr(r["amount_label"]) is None:
            errors.append(f"pricing {r['service_id']}: no amount in label")
        priced_services.add(r["service_id"])

    # Material listings
    listing_ids = [m["listing_id"] for m in MATERIAL_LISTINGS]
    if len(listing_ids) != len(set(listing_ids)):
        errors.append("duplicate listing ids")
    by_id = {m["listing_id"]: m for m in MATERIAL_LISTINGS}
    type_keys = {m["product_type_key"] for m in MATERIAL_LISTINGS}
    for m in MATERIAL_LISTINGS:
        if _first_amount_inr(m["price_label"]) is None:
            errors.append(f"listing {m['listing_id']}: no amount in label")
        if not m["url"].startswith("https://"):
            errors.append(f"listing {m['listing_id']}: bad url")

    # Ranges: recompute stats from member listings and compare
    range_keys = set()
    for rng in MATERIAL_RANGES:
        range_keys.add(rng["product_type_key"])
        prices = []
        for lid in rng["listing_ids"]:
            if lid not in by_id:
                errors.append(f"range {rng['product_type_key']}: unknown listing {lid}")
                continue
            if by_id[lid]["product_type_key"] != rng["product_type_key"]:
                errors.append(f"range {rng['product_type_key']}: listing {lid} type mismatch")
            prices.append(_first_amount_inr(by_id[lid]["price_label"]))
        if prices:
            if rng["n"] != len(prices):
                errors.append(f"range {rng['product_type_key']}: n mismatch")
            if float(statistics.median(prices)) != float(rng["median_inr"]):
                errors.append(f"range {rng['product_type_key']}: median mismatch {statistics.median(prices)} != {rng['median_inr']}")
            if abs(round(statistics.mean(prices), 2) - float(rng["mean_inr"])) > 0.01:
                errors.append(f"range {rng['product_type_key']}: mean mismatch")
            if (min(prices), max(prices)) != tuple(rng["representative_range_inr"]):
                errors.append(f"range {rng['product_type_key']}: min/max mismatch")

    # Links
    linked_services = set()
    for link in MATERIAL_LINKS:
        if link["service_id"] not in idset:
            errors.append(f"link: unknown service {link['service_id']}")
        if link["product_type_key"] not in type_keys:
            errors.append(f"link {link['service_id']}: unknown type {link['product_type_key']}")
        if link["range_tier"] == "representative" and link["product_type_key"] not in range_keys:
            errors.append(f"link {link['service_id']}: representative tier but no range record")
        linked_services.add(link["service_id"])

    # Process links -> legacy KB sections must exist
    kb_section_ids = {
        section["id"]
        for topic in KB_TOPICS.values()
        for section in topic["sections"]
    }
    for section_id, service_ids in PROCESS_LINKS.items():
        if section_id not in kb_section_ids:
            errors.append(f"process link: unknown KB section {section_id}")
        for sid in service_ids:
            if sid not in idset:
                errors.append(f"process link {section_id}: unknown service {sid}")

    summary = {
        "services": len(SERVICES),
        "categories": len(cats),
        "category_names": CATEGORIES,
        "class_A": class_counts.get("A", 0),
        "class_B": class_counts.get("B", 0),
        "class_C": class_counts.get("C", 0),
        "pricing_records": len(PRICING_RECORDS),
        "priced_services": len(priced_services),
        "unpriced_services": len(SERVICES) - len(priced_services),
        "material_listings": len(MATERIAL_LISTINGS),
        "material_types": len(type_keys),
        "material_ranges": len(MATERIAL_RANGES),
        "linked_services": len(linked_services),
        "process_links": len(PROCESS_LINKS),
    }
    return summary, errors

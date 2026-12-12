"""Advisor Phase 1: external material listings, ranges, links, process links.

Transcribed from research/EXTERNAL_MATERIAL_PRICE_REGISTER.md (checked
2026-12-12). External prices are MARKET REFERENCES, never UC prices.
Range statistics were computed once from these listings (statistics module,
2026-12-12) and are stored as aggregates — the LLM never averages listings
live. Types without a clean comparable set have listings but NO range record.
"""

ACCESSED = "2026-12-12"


def _m(listing_id, type_key, spec, brand_model, retailer, price_label, note, url):
    return {
        "listing_id": listing_id,
        "product_type_key": type_key,
        "specification": spec,
        "brand_model": brand_model,
        "retailer": retailer,
        "price_label": price_label,
        "note": note,
        "url": url,
        "accessed": ACCESSED,
    }


MATERIAL_LISTINGS = [
    # Basin mixer: deck-mount single-lever, no pop-up waste, 1 pc (range set)
    _m("BM1", "basin_mixer_deck_single_lever_no_popup", "Single-lever basin mixer without pop-up waste, brass, chrome, 1 faucet", "Hindware Flora F280010CP", "Amazon.in", "₹3,550", "Availability not stated in accessed snippet", "https://www.amazon.in/Hindware-F280010CP-Single-Without-Chrome/dp/B00T9LKPY2"),
    _m("BM2", "basin_mixer_deck_single_lever_no_popup", "Single-lever deck-mount basin mixer, brass, chrome, 1 faucet", "Hindware Element F360011CP", "Amazon.in", "₹3,999", "Availability not stated", "https://www.amazon.in/Hindware-Collection-F360011CP-Bathroom-Mirror-Like/dp/B017KLJ3JU"),
    _m("BM3", "basin_mixer_deck_single_lever_no_popup", "Single-lever basin mixer, no pop-up waste, 450mm braided hoses, chrome", "Jaquar FLP-CHR-5001BPM", "Amazon.in", "₹4,851", "Availability not stated", "https://www.amazon.in/Jaquar-Single-Lever-Basin-Mixer/dp/B0DYV1ZRLN"),
    _m("BM4", "basin_mixer_deck_single_lever_no_popup", "Single-lever basin mixer tap, hot & cold, 1 pc", "Parryware Uno (pic 380)", "Flipkart", "₹5,000", "Availability not stated (location not set in snippet)", "https://www.flipkart.com/parryware-uno-single-lever-basin-mixer-tap-wash-set-1-pic-380-hot-cold-water-faucet/p/itm4e298c9324184"),
    # Angle valve: Jaquar 1/2 inch brass angular stop tap/cock, single (range set)
    _m("AV1", "angle_valve_half_inch_brass_single", "Brass angle valve cock 15mm, silver/chrome, single", "Jaquar AQT-CHR-3057", "Amazon.in", "₹500", "Search-listing price; availability not stated", "https://www.amazon.in/Jaquar-AQT-CHR-3057-Brass-Angle-Silver/dp/B08DLV9NSP"),
    _m("AV2", "angle_valve_half_inch_brass_single", "Angular stop cock regulating valve, solid brass chrome, wall flange, 15mm", "Jaquar AQT-CHR-3057(P)", "HomeRun", "₹585", "Listed for purchase on accessed page", "https://home-run.co/products/jaquar-angular-stop-cock-regulating-valve"),
    _m("AV3", "angle_valve_half_inch_brass_single", "1/2 inch chrome angular stop tap, brass, wall-mounted", "Jaquar Clarion CQT-23053", "Moglix", "₹900", "MRP incl. taxes; Available on Request", "https://www.moglix.com/jaquar-clarion-1-2-inch-chrome-finish-angular-stop-tap-cqt-23053/mp/msnekpq0qopy52"),
    _m("AV4", "angle_valve_half_inch_brass_single", "1/2 inch chrome angular stop tap", "Jaquar Fonte FON-40053", "Moglix", "₹1,175", "Available on Request", "https://www.moglix.com/jaquar-fonte-1-2-inch-chrome-finish-angular-stop-tap-fon-40053/mp/msnz526e6xyw9x"),
    _m("AV5", "angle_valve_half_inch_brass_single", "1/2 inch chrome angular stop tap", "Jaquar Solo SOL-6053", "Moglix", "₹1,600", "Available on Request", "https://www.moglix.com/jaquar-solo-1-2-inch-chrome-finish-angular-stop-tap-sol-6053/mp/msnekpq0qoow52"),
    _m("AV6", "angle_valve_half_inch_brass_single", "1/2 inch chrome angular stop tap", "Jaquar Queen's QQT-7053", "Moglix", "₹1,800", "Available on Request", "https://www.moglix.com/jaquar-queens-1-2-inch-chrome-finish-angular-stop-tap-qqt-7053/mp/msnv5oojogdv56"),
    # Mortise lock set: keyed, >=175mm handle, 3 keys (range set)
    _m("ML1", "mortise_lock_set_175mm_3keys", "6-lever mortise handle set, satin steel, 175mm, 25-45mm doors, 3 keys", "Godrej ELC 06 175mm", "Amazon.in", "₹1,361", "Availability not stated", "https://www.amazon.in/Godrej-Locking-Solutions-and-Systems/dp/B078JLN9LB"),
    _m("ML2", "mortise_lock_set_175mm_3keys", "Mortise lock set antique brass finish, 8-inch handle, 3 keys", "Harrison 95603", "Amazon.in", "₹1,433", "Availability not stated", "https://www.amazon.in/dp/B0DT3VVTK1"),
    _m("ML3", "mortise_lock_set_175mm_3keys", "6-lever mortise handle set, satin steel, 180mm, reversible latchbolt", "Godrej Stella 180mm", "Amazon.in", "₹1,489", "In stock (listing)", "https://www.amazon.in/Mortise-Mechanism-Reversible-Latchbolt-Suitable/dp/B0D83FVBH1"),
    _m("ML4", "mortise_lock_set_175mm_3keys", "Mortise handle set antique brass, euro-profile cylinder, 200mm, 3 keys", "Godrej NEH 19-1 CK", "Amazon.in", "₹2,304", "Availability not stated", "https://www.amazon.in/Godrej-Mortise-Lock-NEH-19/dp/B0CHFQCD76"),
    _m("ML5", "mortise_lock_set_175mm_3keys", "Mortise handle set satin steel, 3 keys (NEH 16)", "Godrej NEH 16 2C", "Amazon.in", "₹2,320", "Availability not stated", "https://www.amazon.in/Godrej-Locking-Solutions-and-Systems/dp/B08F2WCG2Q"),
    _m("ML6", "mortise_lock_set_175mm_3keys", "Mortise entrance set antique brass, 200mm, 3 keys", "Godrej NEH 20-1 CK", "Amazon.in", "₹2,586", "Availability not stated", "https://www.amazon.in/Godrej-Home-Décor-Handle-Mortise/dp/B0CHFSR53J"),
    # Modular switch: 16A 1-way 1-module white, no indicator (range set, manufacturer stores)
    _m("SW1", "modular_switch_16a_1way_1module", "16AX one-way switch, 1 module, white, no indicator", "Havells YU ACYSXXW161", "Havells (manufacturer)", "₹77 special price incl. taxes (MRP ₹196)", "In stock", "https://havells.com/switches/modular-range/yu-series/yu-16-ax-one-way-switch-white-acysxxw161.html"),
    _m("SW2", "modular_switch_16a_1way_1module", "16AX one-way switch, white, no indicator", "Havells Adiva AHASXXW161", "Havells (manufacturer)", "₹111 special price incl. taxes (MRP ₹175)", "In stock", "https://havells.com/switches/modular-range/adiva-16-ax-one-way-switch-white-ahasxxw161.html"),
    _m("SW3", "modular_switch_16a_1way_1module", "16A switch 1-way 1-module white, no indicator", "Legrand Lyncus 677209", "Legrand shop (manufacturer)", "₹131 special price (regular ₹246)", "IN STOCK (Mumbai seller shown)", "https://shop.legrand.co.in/legrand-lyncus-16a-switch-1-way-1-module-white-677209"),
    _m("SW4", "modular_switch_16a_1way_1module", "16AX one-way switch, white, no indicator", "Havells Magnus ACGSPXW161", "Havells (manufacturer)", "₹140 special price incl. taxes (MRP ₹220)", "In stock", "https://havells.com/switches/modular-range/magnus-16-ax-one-way-switch-white-acgspxw161.html"),
    _m("SW5", "modular_switch_16a_1way_1module", "16AX 1-way switch, white, no indicator", "Havells Signia ACWSXXW161", "Havells (manufacturer)", "₹163 special price incl. taxes (MRP ₹255)", "In stock", "https://havells.com/switches/modular-range/signia-16-ax-1-way-switch-acwsxxw161.html"),
    # Cabinet hinges: listings only, NO range (series/crank/pack units differ)
    _m("HG1", "cabinet_hinge_soft_close", "Concealed soft-close hinge, 1 set = 2 hinges + 2 plates/caps, 0-crank shown; screws not included", "Hettich Onsys 4447i (2 nos)", "HomeRun", "₹220 per set (0-crank); ₹270 (16-crank), ₹246 (8/9.5) on same page", "Listed for purchase", "https://home-run.co/products/hettich-0-crank-soft-close-hinges-25mm-9281432"),
    _m("HG2", "cabinet_hinge_soft_close", "Slide-on soft-close hinge with mounting plate, 95°, pack of 5, 14-25mm panel", "Hettich Slide-On 16K (pack of 5)", "Amazon.in", "₹354 per pack of 5", "Availability not stated in snippet", "https://amazon.in/Hettich-Mounting-Cabinet-Application-Opening/dp/B0F9PM1N8N"),
    _m("HG3", "cabinet_hinge_soft_close", "Sensys soft-close hinge 8645i, quantity per listed price not stated in snippet", "Hettich Sensys 8645i", "Amazon.in", "₹664", "Availability/unit quantity not stated", "https://amazon.in/Hettich-Sensys-Hinges-Thickness-Silver/dp/B07KMCTYLX"),
    _m("HG4", "cabinet_hinge_soft_close", "Dealer range: Onsys pack of 2 pairs / Sensys pack of 2 pairs (guide ranges, not single listings)", "Hettich Onsys/Sensys ranges", "That Hardware Store (dealer)", "₹475–₹570 per 2 pairs (Onsys); ₹925–₹1,230 per 2 pairs (Sensys)", "Dealer price-list page", "https://thathardwarestore.com/hettich-hydraulic-hinge-price-list"),
    # PVC/CPVC elbows: listings only, NO range (class/material/tax differ)
    _m("PV1", "pvc_elbow_25mm_90deg", "PVC elbow 90°, 25mm (3/4in), 10kg agriculture fitting, single", "Supreme 25mm elbow 10kg", "Storeferry", "₹12", "Add-to-cart listing", "https://storeferry.com/products/Elbow-PVC-25-mm-34-Inch-10-Kg-Agriculture-PVC-Fittings/976748000001035595"),
    _m("PV2", "pvc_elbow_25mm_90deg", "PVC elbow 10kg agriculture, 25mm variant", "Supreme PVC elbow 10kg", "AR Trading (dealer)", "₹10.60 per piece + GST", "Dealer counter price checked 6 Dec 2026 per article; in stock Bengaluru", "https://artradingcompany.com/products/supreme-pvc-elbow-10kg-agriculture-20mm"),
    _m("PV3", "pvc_elbow_25mm_90deg", "PVC elbow 90°, 25mm, 16kg class (SEPARATE class from PV1/PV2)", "Supreme 25mm elbow 16kg", "Storeferry", "₹18", "Add-to-cart listing", "https://storeferry.com/products/Elbow-PVC-25-mm-34-Inch-16-Kg-Agriculture-PVC-Fittings/976748000001035875"),
    _m("PV4", "cpvc_elbow_20mm_sdr11", "CPVC SDR11 elbow, 19.05mm (3/4in) — different material/size system", "Ashirvad CPVC elbow 3/4in", "IndustryBuying", "₹74", "Listed (page data updated 10/12/2026)", "https://industrybuying.com/cpvc-fittings-ashirvad-PLU.3WA.23186081"),
    # Cleaning chemical: Taski R2 5L listings only, NO range (seller/tax/snapshot variance)
    _m("CL1", "cleaning_chemical_taski_r2_5l", "Hygienic hard-surface cleaner concentrate, 5L", "Diversey Taski R2 B0913GMRPT", "Amazon.in", "₹1,296", "Availability not stated", "https://www.amazon.in/taski-R2-Hygienic-Surface-Cleaner/dp/B0913GMRPT"),
    _m("CL2", "cleaning_chemical_taski_r2_5l", "Hygienic hard-surface cleaner concentrate, 5L", "Diversey Taski R2 B07WWLX145", "Amazon.in", "₹1,744 in accessed snapshot (MRP ₹2,500)", "Other snapshots of same ASIN showed ₹1,571–₹1,699 — seller/snapshot variance", "https://www.amazon.in/Diversey-Hygienic-Surface-Cleaner-Concentrate/dp/B07WWLX145"),
    _m("CL3", "cleaning_chemical_taski_r2_5l", "Hard-surface cleaner, 5L", "Diversey Taski R2", "Offikart", "₹1,210 incl. taxes", "In Stock (page)", "https://offikart.com/p/taski-r2-hygienic-hard-surface-cleaner-5-litre"),
    _m("CL4", "cleaning_chemical_taski_r2_5l", "Hard-surface cleaner, 5L", "Diversey Taski R2", "KitchenRama Store", "₹1,101 excluding taxes", "Listed for purchase; tax-exclusive basis", "https://www.kitchenramastore.com/product-page/diversey-taski-r2-hard-surface-cleaner-5-litre"),
    _m("CL5", "cleaning_chemical_taski_r2_5l", "Hard-surface cleaner-cum-sanitiser concentrate, 5L can", "Diversey Taski R2 DV1002", "Zarnik", "₹2,050 + GST (₹2,419 incl. GST for 1 can)", "In Stock (page)", "https://zarnik.com/product/taski-r2-hard-surface-cleaner-sanitiser-concentrate-5l-dv1002"),
    # Cabinet handle 96mm: insufficient comparable Indian listings, NO range
    _m("HD1", "cabinet_handle_96mm", "Aluminium pull handle, centre-to-centre range 96-320mm stated (96mm-specific price not stated)", "Häfele 110.71.931", "IndustryBuying", "₹471 (range product listing)", "Ships within 24 hrs per snippet; size-specific price not stated", "https://industrybuying.com/door-pull-handle-hafele-FAM213417"),
    # AC filter sheets: aftermarket add-ons only, NO range, NOT OEM spares
    _m("ACF1", "ac_filter_sheet_aftermarket", "Electrostatic AC filter, pack of 2, 38x22cm, trim-to-fit (packs of 4/6/8 also on page)", "Prana Air electrostatic filter", "Prana Air (manufacturer)", "₹249 per pack of 2", "In Stock, free shipping (page)", "https://www.pranaair.com/in/product/ac-filter"),
    _m("ACF2", "ac_filter_sheet_aftermarket", "Non-woven filter sheets 20x80cm, pack of 10, cut-to-fit", "Jubobu AC filter sheets", "Amazon.in", "₹258 per pack of 10", "Availability not stated", "https://amazon.in/Jubobu-Filter-Split-Non-Woven-Sheets/dp/B0HB46BJ6G"),
    _m("ACF3", "ac_filter_sheet_aftermarket", "Electrostatic non-woven filter, pack of 2 pieces", "Hyderon electrostatic filter", "Amazon.in", "₹206 per pack of 2", "Availability not stated", "https://amazon.in/Hyderon-Non-Woven-Electrostatic-Purifying-Conditioner/dp/B08ZKW38ZB"),
]

# Precomputed aggregates for clean comparable sets only (statistics module, 2026-12-12).
MATERIAL_RANGES = [
    {
        "product_type_key": "basin_mixer_deck_single_lever_no_popup",
        "specification": "Deck-mount single-lever basin mixer, without pop-up waste, 1 pc",
        "listing_ids": ["BM1", "BM2", "BM3", "BM4"],
        "n": 4, "median_inr": 4425.0, "mean_inr": 4350.0,
        "min_inr": 3550, "max_inr": 5000,
        "representative_range_inr": (3550, 5000),
        "accessed": ACCESSED,
    },
    {
        "product_type_key": "angle_valve_half_inch_brass_single",
        "specification": "Jaquar 1/2in (15mm) brass angular stop tap/cock, single unit",
        "listing_ids": ["AV1", "AV2", "AV3", "AV4", "AV5", "AV6"],
        "n": 6, "median_inr": 1037.5, "mean_inr": 1093.33,
        "min_inr": 500, "max_inr": 1800,
        "representative_range_inr": (500, 1800),
        "accessed": ACCESSED,
    },
    {
        "product_type_key": "mortise_lock_set_175mm_3keys",
        "specification": "Keyed mortise lock handle set, handle >=175mm, 3 keys, complete set",
        "listing_ids": ["ML1", "ML2", "ML3", "ML4", "ML5", "ML6"],
        "n": 6, "median_inr": 1896.5, "mean_inr": 1915.5,
        "min_inr": 1361, "max_inr": 2586,
        "representative_range_inr": (1361, 2586),
        "accessed": ACCESSED,
    },
    {
        "product_type_key": "modular_switch_16a_1way_1module",
        "specification": "Modular switch 16A, 1-way, 1 module, white, without indicator",
        "listing_ids": ["SW1", "SW2", "SW3", "SW4", "SW5"],
        "n": 5, "median_inr": 131.0, "mean_inr": 124.4,
        "min_inr": 77, "max_inr": 163,
        "representative_range_inr": (77, 163),
        "accessed": ACCESSED,
    },
]

# Service <-> material links. role prevents double-counting:
# - consumable_included_in_uc_service: external price is context only, NEVER added.
# - required_part: customer-supplied/procurable part; shown as separate market line.
MATERIAL_LINKS = [
    *[
        {"service_id": sid, "product_type_key": "cleaning_chemical_taski_r2_5l",
         "role": "consumable_included_in_uc_service", "range_tier": "listings_only"}
        for sid in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11"]
    ],
    {"service_id": "P2", "product_type_key": "basin_mixer_deck_single_lever_no_popup", "role": "required_part", "range_tier": "representative"},
    {"service_id": "P2", "product_type_key": "angle_valve_half_inch_brass_single", "role": "required_part", "range_tier": "representative"},
    {"service_id": "P3", "product_type_key": "basin_mixer_deck_single_lever_no_popup", "role": "required_part", "range_tier": "representative"},
    {"service_id": "P3", "product_type_key": "angle_valve_half_inch_brass_single", "role": "required_part", "range_tier": "representative"},
    {"service_id": "P9", "product_type_key": "basin_mixer_deck_single_lever_no_popup", "role": "required_part", "range_tier": "representative"},
    {"service_id": "P8", "product_type_key": "angle_valve_half_inch_brass_single", "role": "required_part", "range_tier": "representative"},
    {"service_id": "K3", "product_type_key": "mortise_lock_set_175mm_3keys", "role": "required_part", "range_tier": "representative"},
    {"service_id": "K4", "product_type_key": "cabinet_hinge_soft_close", "role": "required_part", "range_tier": "listings_only"},
    {"service_id": "E2", "product_type_key": "modular_switch_16a_1way_1module", "role": "required_part", "range_tier": "representative"},
]

# Legacy kb_content.py section -> service IDs (process migration mapping).
# Text remains in kb_content.py in Phase 1; Phase 2 retrieval joins via this map.
PROCESS_LINKS = {
    "ac-process": ["A1"],
    "ac-materials": ["A1"],
    "ac-included-vs-repairs": ["A1", "A4"],
    "ac-price-factors": ["A1"],
    "dc-home-process": ["C1", "C2", "C3", "C4"],
    "dc-exclusions": ["C1", "C2", "C3", "C4"],
    "dc-materials": ["C1", "C2", "C3", "C4"],
    "dc-bathroom": ["C7", "C8", "C9", "C10", "C11"],
    "dc-price-factors": ["C1", "C2", "C3", "C4", "C7", "C8", "C9"],
    "pl-scope": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11", "P12"],
    "pl-quote-and-materials": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11", "P12"],
    "pl-price-factors": ["P1"],
    "salon-overview": ["W6", "W9"],
    "salon-process-materials": ["W3", "W4", "W9"],
    "salon-prep-and-exclusions": ["W2", "W3", "W7"],
    "salon-price-factors": ["W9"],
}

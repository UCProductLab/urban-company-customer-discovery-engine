"""Advisor Phase 1: service catalogue records (134 services, 8 categories).

Transcribed from research/SERVICE_COVERAGE_INVENTORY.md (checked 2026-12-12).
Data only — not yet wired into the app (Phase 2). Fields per record:
id, category, name, aliases, description, inclusions, exclusions,
materials_stance (included / customer_choice / separately_charged / not_stated),
inspection_required (yes/no/unknown), coverage_class (A/B/C),
source_url, geo_scope (internal), accessed.
"""

ACCESSED = "2026-12-12"

SOURCES = {
    "clean_home": ("https://www.urbancompany.com/delhi-ncr-professional-home-cleaning", "Delhi NCR listing"),
    "clean_bath": ("https://www.urbancompany.com/delhi-ncr-professional-bathroom-cleaning", "Delhi NCR listing"),
    "clean_pest": ("https://www.urbancompany.com/delhi-ncr-pest-control", "Delhi NCR listing"),
    "clean_homepage": ("https://www.urbancompany.com/delhi-ncr", "Delhi NCR homepage"),
    "cockroach": ("https://www.urbancompany.com/delhi-ncr-pest-control-nehru-nagar-ghaziabad", "Nehru Nagar, Ghaziabad (Delhi NCR locality page)"),
    "ac_delhi": ("https://www.urbancompany.com/delhi-ncr-ac-service-repair", "Delhi NCR listing"),
    "ac_nearme": ("https://www.urbancompany.com/near-me/ac-service-near-me", "Generic near-me page (city not stated)"),
    "ac_article": ("https://www.urbancompany.com/articles/understanding-ac-service-charges-in-india", "India charges guide"),
    "salon_delhi": ("https://www.urbancompany.com/delhi-ncr-salon-at-home", "Delhi NCR listing"),
    "salon_nearme": ("https://www.urbancompany.com/near-me/salons-near-me", "Generic near-me page (city not stated)"),
    "salon_homepage": ("https://www.urbancompany.com/delhi-ncr", "Delhi NCR homepage"),
    "men_massage": ("https://www.urbancompany.com/delhi-ncr-massage-for-men", "Delhi NCR listing"),
    "men_groom": ("https://www.urbancompany.com/delhi-ncr-mens-grooming-gurgaon", "Gurgaon, Delhi NCR locality page"),
    "elec": ("https://www.urbancompany.com/delhi-ncr-electricians", "Delhi NCR listing"),
    "elec_home": ("https://www.urbancompany.com/delhi-ncr", "Delhi NCR homepage"),
    "plumb": ("https://www.urbancompany.com/delhi-ncr-plumbers", "Delhi NCR listing"),
    "carp": ("https://www.urbancompany.com/delhi-ncr-carpenters", "Delhi NCR listing"),
    "paint": ("https://www.urbancompany.com/delhi-ncr-painting-shp-sku", "Delhi NCR listing"),
    "paint_survey": ("https://www.urbancompany.com/delhi-ncr-painting-shp-sku-survey", "Delhi NCR listing"),
    "wall": ("https://www.urbancompany.com/delhi-ncr-wall-makeover", "Delhi NCR listing"),
    "wall_vc": ("https://www.urbancompany.com/delhi-ncr-wallpapers-vc", "Delhi NCR listing"),
    "home": ("https://www.urbancompany.com/delhi-ncr", "Delhi NCR homepage"),
}

CLEAN = "Cleaning & Pest Control"
ACAPP = "AC & Appliance Repair"
WSALON = "Women's Salon & Spa"
MSALON = "Men's Salon & Massage"
EPC = "Electrician, Plumber & Carpenter"
PAINT = "Painting & Upgrade"
WALL = "Wall Panels"
INSTA = "InstaHelp by UC"


def _s(sid, cat, name, desc, incl, excl, mats, insp, cls, src, aliases=()):
    url, geo = SOURCES[src]
    return {
        "id": sid, "category": cat, "name": name, "aliases": list(aliases),
        "description": desc, "inclusions": incl, "exclusions": excl,
        "materials_stance": mats, "inspection_required": insp,
        "coverage_class": cls, "source_url": url, "geo_scope": geo,
        "accessed": ACCESSED,
    }


SERVICES = [
    # --- Cleaning & Pest Control (C1-C22) ---
    _s("C1", CLEAN, "Unfurnished apartment – home deep cleaning", "Full-apartment deep clean for vacant homes", "Cleaning & stain removal from rooms, kitchen, bathroom & balcony; machine floor scrubbing; dusting of walls & ceilings", "Utensils, walls & ceiling cleaning, floor polishing, wet shampooing of blinds/chairs/sofa/carpets, wooden-furniture polishing (listing FAQ)", "included", "no", "A", "clean_home"),
    _s("C2", CLEAN, "Furnished apartment – home deep cleaning", "Full-apartment deep clean for occupied homes", "As C1 plus sofa/furnishing vacuuming/shampoo, dry vacuum of carpets/curtains, kitchen/bathroom/balcony deep cleaning per inclusions list", "As C1 FAQ exclusions (package-dependent)", "included", "no", "A", "clean_home"),
    _s("C3", CLEAN, "Unfurnished bungalow – home deep cleaning", "Bungalow/duplex deep clean, vacant homes", "Cleaning of rooms, floor, bathroom, kitchen & balcony; machine scrubbing; dusting walls & ceilings", "As C1 FAQ exclusions", "included", "no", "A", "clean_home"),
    _s("C4", CLEAN, "Furnished bungalow – home deep cleaning", "Bungalow/duplex deep clean, occupied homes", "As C2 scope for bungalow", "As C1 FAQ exclusions", "included", "no", "A", "clean_home"),
    _s("C5", CLEAN, "Partial home cleaning", "Choose bathroom/bedroom/kitchen/living room/balcony", "Chosen rooms only; package details at booking", "Not stated beyond package scope", "included", "no", "B", "clean_home"),
    _s("C6", CLEAN, "Customise living/bedroom/bathroom/kitchen combo", "Tailored partial package, regular upkeep or deep clean", "Chosen combo areas", "Not stated beyond package scope", "included", "no", "B", "clean_home"),
    _s("C7", CLEAN, "Intense bathroom cleaning (1 bathroom)", "Floor & tile cleaning with scrubbing machine", "Floor, WC seat & washbasin with agents/disinfectants; mirrors, windows, doors, exhaust fan, geyser, fittings", "Stubborn/hard-core tile stains and rust on fittings/taps may not be removed; Italian marble & commercial bathrooms not covered; repairs not covered", "included", "no", "A", "clean_bath"),
    _s("C8", CLEAN, "Intense cleaning (2 bathroom)", "Two-bathroom intense cleaning", "As C7 per bathroom", "As C7", "included", "no", "A", "clean_bath"),
    _s("C9", CLEAN, "Intense cleaning (3 bathroom)", "Three-bathroom intense cleaning", "As C7 per bathroom", "As C7", "included", "no", "A", "clean_bath"),
    _s("C10", CLEAN, "Move-in bathroom cleaning", "Before moving into a new/unused bathroom; extra machine scrubbing", "Bathroom scope as C7 (listing detail thinner)", "As C7", "included", "no", "B", "clean_bath"),
    _s("C11", CLEAN, "Anti-microbial intense bathroom cleaning", "Intense clean plus disinfection of high-touch surfaces", "As C7 plus disinfection", "As C7", "included", "no", "B", "clean_bath"),
    _s("C12", CLEAN, "Fabric sofa cleaning", "Sofa cleaning (homepage curation)", "Not captured beyond name", "Not stated", "not_stated", "no", "B", "clean_homepage", ("sofa clean", "couch cleaning")),
    _s("C13", CLEAN, "Ceiling fan cleaning", "Ceiling-fan cleaning (homepage)", "Not captured", "Not stated", "not_stated", "no", "B", "clean_homepage"),
    _s("C14", CLEAN, "Kitchen cleaning (standalone)", "Named in homepage spotlight", "Not captured", "Not stated", "not_stated", "unknown", "C", "clean_homepage"),
    _s("C15", CLEAN, "Living & bedroom cleaning", "Named in homepage spotlight", "Not captured", "Not stated", "not_stated", "unknown", "C", "home"),
    _s("C16", CLEAN, "Kitchen/Bathroom pest control (includes utensil removal)", "Pest treatment with utensil removal by partner", "Utensil removal included", "Not stated", "included", "unknown", "B", "clean_pest"),
    _s("C17", CLEAN, "Kitchen/Bathroom pest control (excludes utensil removal)", "Pest treatment without utensil removal", "Pest treatment; utensils not removed", "Utensil removal excluded", "included", "unknown", "B", "clean_pest"),
    _s("C18", CLEAN, "Apartment pest control (includes utensil removal)", "Whole-apartment pest treatment", "Utensil removal included", "Not stated", "included", "unknown", "B", "clean_pest"),
    _s("C19", CLEAN, "Apartment pest control (excludes utensil removal)", "Whole-apartment treatment without utensil removal", "Pest treatment; utensils not removed", "Utensil removal excluded", "included", "unknown", "B", "clean_pest"),
    _s("C20", CLEAN, "Bungalow pest control (includes utensil removal)", "Bungalow pest treatment", "Utensil removal included", "Not stated", "included", "unknown", "B", "clean_pest"),
    _s("C21", CLEAN, "Bungalow pest control (excludes utensil removal)", "Bungalow treatment without utensil removal", "Pest treatment; utensils not removed", "Utensil removal excluded", "included", "unknown", "B", "clean_pest"),
    _s("C22", CLEAN, "Cockroach control (2-visit)", "Two-visit cockroach treatment (spray then gel, ~2 weeks apart)", "Visit 1 spray diluted chemical in infested areas; visit 2 semi-solid gel; thorough inspection described", "Customer empties kitchen before visit 1 and replaces utensils after drying (1-2 hrs)", "included", "yes", "B", "cockroach", ("cockroach", "pest control", "ants control")),
    # --- AC & Appliance Repair (A1-A17) ---
    _s("A1", ACAPP, "Foam-jet AC service", "Foam & power-jet cleaning for split/window ACs, packages by AC count", "Pre-service checks incl. gas check; AC jacket; indoor foam-jet clean of filters/coils/fins/drain tray; outdoor power-jet where accessible; final blockage/leakage checks; cleanup", "Repairs/gas refill are separate extra-charge items (charges article)", "included", "yes", "A", "ac_delhi", ("ac service", "split ac", "window ac", "foam jet")),
    _s("A2", ACAPP, "Power-jet AC service", "Power-jet variant (near-me listing)", "Intense indoor cleaning, basic outdoor cleaning (near-me listing)", "Variant scope differs from foam-jet", "included", "yes", "B", "ac_nearme"),
    _s("A3", ACAPP, "Anti-rust deep clean AC service", "Anti-rust deep-clean variant", "Deep cleaning with anti-rust treatment (near-me listing)", "Not captured in detail", "included", "yes", "B", "ac_nearme"),
    _s("A4", ACAPP, "AC repair", "Complete check-up to identify issues before repair", "Inspection followed by repair quotation (near-me listing)", "Repair work/pricing quoted after inspection", "separately_charged", "yes", "B", "ac_delhi", ("ac repair", "ac not cooling", "ac breakdown")),
    _s("A5", ACAPP, "Gas refill & check-up", "Gas leak fix & refill service", "Leak testing (nitrogen/compressed air/soap), brazing/leak fix, refill; final pressure/airflow/temp/noise checks (near-me text)", "Other repairs separate", "included", "yes", "B", "ac_nearme", ("gas refill", "ac gas", "refrigerant")),
    _s("A6", ACAPP, "AC installation", "Indoor & outdoor unit installation with free gas check", "Installation of both units", "Not stated", "not_stated", "yes", "B", "ac_delhi"),
    _s("A7", ACAPP, "AC uninstallation", "Indoor & outdoor unit uninstallation", "Uninstallation of both units", "Not stated", "not_stated", "yes", "B", "ac_delhi"),
    _s("A8", ACAPP, "Washing machine check-up", "Washing-machine check-up (homepage, 4 options)", "Check-up; repair pricing not captured", "Not stated", "not_stated", "yes", "B", "home", ("washing machine",)),
    _s("A9", ACAPP, "Water purifier service & installation", "Purifier service and installation (homepage)", "Not captured", "Not stated", "not_stated", "unknown", "B", "home", ("water purifier", "ro service")),
    _s("A10", ACAPP, "Deep chimney service", "Deep chimney service (homepage, 4 options)", "Not captured", "Not stated", "not_stated", "unknown", "B", "home", ("chimney", "kitchen chimney")),
    _s("A11", ACAPP, "TV check-up", "TV check-up (homepage)", "Not captured", "Not stated", "not_stated", "yes", "B", "home"),
    _s("A12", ACAPP, "Geyser service", "Geyser service (homepage)", "Not captured", "Not stated", "not_stated", "unknown", "B", "home", ("geyser", "water heater")),
    _s("A13", ACAPP, "Stove service & repair", "Named in homepage spotlight", "Not captured", "Not stated", "not_stated", "unknown", "C", "home", ("stove", "gas stove")),
    _s("A14", ACAPP, "Laptop repair", "Named in homepage spotlight / near-me explore", "Not captured", "Not stated", "not_stated", "unknown", "C", "home", ("laptop",)),
    _s("A15", ACAPP, "Air purifier service", "Named in homepage spotlight", "Not captured", "Not stated", "not_stated", "unknown", "C", "home", ("air purifier",)),
    _s("A16", ACAPP, "Refrigerator repair", "Named on near-me explore page", "Not captured", "Not stated", "not_stated", "unknown", "C", "ac_nearme", ("refrigerator", "fridge")),
    _s("A17", ACAPP, "Air cooler service & repair", "Named on near-me explore page", "Not captured", "Not stated", "not_stated", "unknown", "C", "ac_nearme", ("air cooler", "cooler")),
    # --- Women's Salon & Spa (W1-W15) ---
    _s("W1", WSALON, "Threading", "Brow/upper-lip threading by area options", "Threading for chosen areas", "Not stated per option", "included", "no", "B", "salon_delhi", ("threading", "brow threading", "eyebrow")),
    _s("W2", WSALON, "Face waxing", "Peel-off face wax variants (Prime/Luxe tiers)", "Face wax service", "Does not include eyebrow shaping/threading (listing)", "included", "no", "B", "salon_homepage", ("face wax",)),
    _s("W3", WSALON, "Spatula waxing", "Full arms/legs/underarms/full-body variants", "Waxing for chosen coverage", "Bikini/bikini-line/butt excluded from full-legs variant (listing)", "included", "no", "B", "salon_delhi", ("waxing", "wax")),
    _s("W4", WSALON, "Roll-on waxing", "Roll-on wax variants", "Waxing for chosen coverage", "Variant-dependent", "included", "no", "B", "salon_nearme", ("roll on waxing", "waxing")),
    _s("W5", WSALON, "Brazilian stripless bikini waxing", "Stripless bikini waxing (near-me listing)", "Intimate-area stripless wax service", "Specific-service scope", "included", "no", "B", "salon_nearme"),
    _s("W6", WSALON, "Signature facials", "Named treatments: Aroma Magic, O3+, Kumkumadi, Firming Wine", "Treatment-specific steps", "Varies by treatment", "included", "no", "B", "salon_nearme", ("facial",)),
    _s("W7", WSALON, "Derma facials", "Niacinamide / Ceramides / Salicylic / Retinol variants (Delhi listing)", "Treatment-specific; post-care kit included (listing badge)", "Avoid bleach, de-tan, face hair removal 48h before & after (listing)", "included", "no", "B", "salon_delhi", ("derma facial", "facial")),
    _s("W8", WSALON, "Japanese/Korean ritual facials", "Yuzu, Rice Water, Cherry Blossom, Korean Glass rituals", "Ritual-specific steps", "Varies by ritual", "included", "no", "B", "salon_nearme", ("korean facial", "japanese facial", "facial")),
    _s("W9", WSALON, "Face cleanups", "Named variants: Power Glow, Anti-tan, Sara", "Cleanup (fewer steps/products than facial, listing)", "Varies by variant", "included", "no", "B", "salon_delhi", ("cleanup", "clean up", "facial")),
    _s("W10", WSALON, "Manicure & pedicure", "Mani-pedi combos in packages", "Package-dependent", "Not itemised", "included", "no", "B", "salon_delhi", ("manicure", "pedicure", "mani pedi")),
    _s("W11", WSALON, "Bleach, detan & massages (salon)", "Sub-category heading on Delhi Salon Prime page", "Not captured", "Not stated", "not_stated", "unknown", "C", "salon_delhi", ("bleach", "detan")),
    _s("W12", WSALON, "Hair Studio for women", "Homepage tile only", "Not captured", "Not stated", "not_stated", "unknown", "C", "home", ("hair studio", "haircut women")),
    _s("W13", WSALON, "Spa Ayurveda / Abhyangam massage", "Full-body & neck-to-toe Abhyangam variants", "Variant scope as listed", "Not stated", "included", "no", "B", "salon_homepage", ("ayurvedic massage", "abhyangam", "spa")),
    _s("W14", WSALON, "Swedish stress-relief massage (women)", "60-min full-body massage", "Full-body massage as listed", "Not stated", "included", "no", "B", "salon_homepage", ("swedish massage", "spa massage")),
    _s("W15", WSALON, "Deep-tissue massage (women)", "60-min deep-tissue massage", "As listed", "Not stated", "included", "no", "B", "salon_homepage", ("deep tissue", "massage")),
    # --- Men's Salon & Massage (M1-M16) ---
    _s("M1", MSALON, "Haircut for men", "Men's haircut", "Haircut service", "Not stated", "included", "no", "B", "men_groom", ("haircut men", "mens haircut")),
    _s("M2", MSALON, "Haircut for boys", "Boys' haircut, ages 2+", "Haircut service", "Not stated", "included", "no", "B", "men_groom"),
    _s("M3", MSALON, "Clean shave", "Shave with single-use blade (listing)", "Shave service", "Not stated", "included", "no", "B", "men_groom", ("shave", "clean shave")),
    _s("M4", MSALON, "Beard trimming & styling", "Beard shaping/styling", "Trimming/styling service", "Not stated", "included", "no", "B", "men_groom", ("beard trim", "beard styling")),
    _s("M5", MSALON, "Beard colour (with product)", "Beard colour application", "Colour application (product by service name)", "Not stated", "included", "no", "B", "men_groom", ("beard colour", "beard color")),
    _s("M6", MSALON, "Detan (men)", "Category heading on men's pages", "Not captured", "Not stated", "not_stated", "unknown", "C", "men_groom", ("detan",)),
    _s("M7", MSALON, "Facial & cleanup (men)", "e.g. Charcoal De-toxifying Cleanup in packages", "Package-dependent; standalone not captured", "Not stated", "included", "no", "B", "men_groom", ("mens facial", "cleanup men")),
    _s("M8", MSALON, "Manicure & pedicure (men)", "e.g. Brightening lemon express pedicure in packages", "Package-dependent", "Not stated", "included", "no", "B", "men_groom", ("pedicure men", "manicure men")),
    _s("M9", MSALON, "Hair colour (men)", "Garnier shade option in packages", "Colour service in package", "Not stated", "included", "no", "B", "men_groom", ("hair colour men", "hair color")),
    _s("M10", MSALON, "Head massage", "Head-massage variants by duration/type", "Head massage as listed", "Not stated", "included", "no", "B", "men_groom", ("head massage",)),
    _s("M11", MSALON, "Head, neck & shoulder massage", "Focused head/neck/shoulder massage", "As listed (duration differs by listing context)", "Not stated", "included", "no", "B", "men_groom", ("head neck shoulder massage",)),
    _s("M12", MSALON, "Hydrating face massage", "10-min face massage", "As listed", "Not stated", "included", "no", "B", "men_groom", ("face massage",)),
    _s("M13", MSALON, "Neck & shoulder massage", "20-min focused massage", "As listed", "Not stated", "included", "no", "B", "men_groom", ("neck massage",)),
    _s("M14", MSALON, "Full-body massage for men", "Abhyangam/Vedic/Swedish/deep-tissue/sports-recovery variants", "Variant scope as listed on massage page", "Not stated", "included", "no", "B", "men_massage", ("full body massage", "massage men")),
    _s("M15", MSALON, "Quick comfort therapy", "45-min targeted therapy (bestseller)", "Shoulders/back/legs focus (listing)", "Not stated", "included", "no", "B", "men_massage"),
    _s("M16", MSALON, "Back / leg relief massages", "40-min focused back and leg massages", "As listed", "Not stated", "included", "no", "B", "men_massage", ("back massage", "leg massage")),
    # --- Electrician (E1-E12) ---
    _s("E1", EPC, "Electrician consultation", "At-home consultation (homepage listing)", "Consultation visit", "Assessment basis not captured", "not_stated", "yes", "B", "elec_home", ("electrician consultation", "electrician visit")),
    _s("E2", EPC, "Switch replace/install", "Switches & sockets group", "Switch replacement/installation options", "Not stated per listing", "not_stated", "no", "B", "elec", ("switch replace", "switchboard switch", "change switch")),
    _s("E3", EPC, "Socket replace/install", "Switches & sockets group", "Socket replacement/installation options", "Not stated per listing", "not_stated", "no", "B", "elec", ("socket",)),
    _s("E4", EPC, "Fan repair", "Fans group, 3 options", "Fan repair per option", "Not stated", "not_stated", "yes", "B", "elec", ("fan repair", "ceiling fan repair")),
    _s("E5", EPC, "Ceiling fan replace/install", "Regular / smart-BLDC / decorative fan variants", "Fan replacement/installation per variant", "Fan/parts stance not stated", "not_stated", "no", "B", "elec", ("ceiling fan install", "fan installation")),
    _s("E6", EPC, "Exhaust fan replace/install", "Fans group", "Exhaust fan replacement/installation", "Not stated", "not_stated", "no", "B", "elec", ("exhaust fan",)),
    _s("E7", EPC, "Lights replace/install", "Tube/ceiling/bulb variants and combos", "Light fitting replacement/installation per variant", "Bulbs/fixtures stance not stated", "not_stated", "no", "B", "elec", ("light install", "bulb", "tube light", "ceiling light")),
    _s("E8", EPC, "Wiring work", "External wiring (per 5m listing group)", "Wiring work per listing basis", "Price figure not captured; cable stance not stated", "not_stated", "yes", "B", "elec", ("wiring", "rewiring")),
    _s("E9", EPC, "MCB, fuse & inverter work", "Category tile only", "Not captured", "Not stated", "not_stated", "unknown", "C", "elec", ("mcb", "inverter", "fuse")),
    _s("E10", EPC, "Doorbell & security", "Category tile only", "Not captured", "Not stated", "not_stated", "unknown", "C", "elec", ("doorbell",)),
    _s("E11", EPC, "TV & speaker installation", "Category heading only", "Not captured", "Not stated", "not_stated", "unknown", "C", "elec", ("tv installation", "speaker installation")),
    _s("E12", EPC, "EV plug installation", "Category tile only", "Not captured", "Not stated", "not_stated", "unknown", "C", "elec", ("ev plug", "ev charger")),
    # --- Plumber (P1-P12) ---
    _s("P1", EPC, "Plumber consultation", "Assess on arrival; quote provided before service begins", "Assessment and quote before work", "Visiting charge applies if no service availed (FAQ)", "customer_choice", "yes", "A", "plumb", ("plumber consultation", "plumber visit", "plumber check")),
    _s("P2", EPC, "Tap repair", "Tap & mixer group", "Tap repair per option", "Not stated per listing", "customer_choice", "yes", "B", "plumb", ("tap repair", "fix tap", "leaking tap")),
    _s("P3", EPC, "Tap installation/replacement", "Tap & mixer group", "Tap installation/replacement per option", "Not stated per listing", "customer_choice", "yes", "B", "plumb", ("tap replacement", "change tap", "new tap", "faucet", "mixer")),
    _s("P4", EPC, "Jet-spray repair/replacement", "Toilet group", "Jet-spray repair/replacement per option", "Not stated", "customer_choice", "yes", "B", "plumb", ("jet spray",)),
    _s("P5", EPC, "Flush-tank work", "Flush-tank repair / external flush-tank replacement", "Variant scope", "Not stated", "customer_choice", "yes", "B", "plumb", ("flush tank",)),
    _s("P6", EPC, "Toilet repair", "Toilet group", "Toilet repair per option", "Not stated", "customer_choice", "yes", "B", "plumb", ("toilet repair",)),
    _s("P7", EPC, "Toilet replacement", "Toilet group", "Toilet replacement job", "Fixture stance per category FAQ pattern", "customer_choice", "yes", "B", "plumb", ("toilet replacement", "new toilet")),
    _s("P8", EPC, "Shower repair", "Bath & shower group incl. diverter/mixer variants", "Shower repair per option", "Not stated", "customer_choice", "yes", "B", "plumb", ("shower repair", "shower diverter")),
    _s("P9", EPC, "Basin & sink work", "Leakage repair, blockage removal, basin installation", "Variant scope", "Not stated", "customer_choice", "yes", "B", "plumb", ("basin leakage", "sink blockage", "wash basin")),
    _s("P10", EPC, "Drainage & blockage", "Drain cover installation, drain blockage", "Variant scope", "Not stated", "customer_choice", "yes", "B", "plumb", ("drain blockage", "clogged drain")),
    _s("P11", EPC, "Appliance connections", "Hose, washing-machine inlet, purifier tap point, geyser inlet/outlet, shut-off & PVC-pipeline leakage repair", "Connection/repair per variant", "Not stated", "customer_choice", "yes", "B", "plumb", ("connection hose", "inlet connection")),
    _s("P12", EPC, "Water tank & motor work", "Tank installation/repair, motor installation, air-cavity removal", "Variant scope", "Not stated", "customer_choice", "yes", "B", "plumb", ("water tank", "motor installation")),
    # --- Carpenter (K1-K12) ---
    _s("K1", EPC, "Door repair", "Wooden-door group, 7 options", "Door repair per option", "Not stated", "not_stated", "yes", "B", "carp", ("door repair",)),
    _s("K2", EPC, "Door locks & latches repair", "Lock & hinge group", "Lock/latch repair per option", "Not stated", "not_stated", "no", "B", "carp", ("lock repair", "latch repair")),
    _s("K3", EPC, "Door lock replace/install", "Lock & hinge group", "Lock replacement/installation per option", "Not stated", "not_stated", "no", "B", "carp", ("door lock replacement", "change lock", "new lock", "lock install")),
    _s("K4", EPC, "Door hinges repair/replacement", "Lock & hinge group", "Hinge repair/replacement per option", "Not stated", "not_stated", "no", "B", "carp", ("hinge", "hinges")),
    _s("K5", EPC, "Cupboard repair & installation", "Cupboard & drawer group", "Cupboard repair/installation per option", "Not stated", "not_stated", "no", "B", "carp", ("cupboard repair", "wardrobe repair")),
    _s("K6", EPC, "Cupboard & drawer locks", "Cupboard group", "Lock work per option", "Not stated", "not_stated", "no", "B", "carp", ("cupboard lock", "drawer lock")),
    _s("K7", EPC, "Drawer repair & installation", "Cupboard & drawer group", "Drawer repair/installation per option", "Not stated", "not_stated", "no", "B", "carp", ("drawer repair",)),
    _s("K8", EPC, "Shelf installation", "Shelf & cabinet group", "Shelf installation", "Porcelain tiles may require additional material cost (special drilling bits)", "separately_charged", "no", "B", "carp", ("shelf installation", "wall shelf")),
    _s("K9", EPC, "Mirror installation", "Décor group", "Mirror installation", "Porcelain tiles may require additional material cost (drilling)", "separately_charged", "no", "B", "carp", ("mirror installation",)),
    _s("K10", EPC, "Wall cabinet assembly & installation", "Shelf & cabinet group", "Cabinet assembly/installation per option", "Cabinet stance not stated", "not_stated", "no", "B", "carp", ("wall cabinet",)),
    _s("K11", EPC, "Bathroom mirror cabinet installation", "Shelf & cabinet group", "Mirror-cabinet installation per option", "Cabinet stance not stated", "not_stated", "no", "B", "carp", ("mirror cabinet", "bathroom cabinet")),
    _s("K12", EPC, "Furniture assembly", "Named on near-me explore / homepage upgrades", "Detail not captured in accessed Delhi extraction", "Not stated", "not_stated", "no", "B", "carp", ("furniture assembly", "assemble furniture")),
    # --- Painting & Upgrade (T1-T24) ---
    _s("T1", PAINT, "1 wall painting", "Few-walls group, single wall", "Painting of one wall as listed", "Brand paint inclusion in room price not explicitly captured", "not_stated", "unknown", "B", "paint", ("one wall painting",)),
    _s("T2", PAINT, "2 or more walls painting", "Few-walls group", "Painting of two or more walls as listed", "As T1", "not_stated", "unknown", "B", "paint"),
    _s("T3", PAINT, "Bedroom painting", "One-room group", "Bedroom painting as listed", "As T1", "not_stated", "unknown", "B", "paint", ("bedroom painting",)),
    _s("T4", PAINT, "Living room painting", "One-room group", "Living-room painting as listed", "As T1", "not_stated", "unknown", "B", "paint", ("living room painting",)),
    _s("T5", PAINT, "Living & dining room painting", "One-room group", "Living & dining painting as listed", "As T1", "not_stated", "unknown", "B", "paint"),
    _s("T6", PAINT, "Kitchen painting", "One-room group", "Kitchen painting as listed", "As T1", "not_stated", "unknown", "B", "paint", ("kitchen painting", "kitchen walls")),
    _s("T7", PAINT, "Bathroom painting", "One-room group", "Bathroom painting as listed", "As T1", "not_stated", "unknown", "B", "paint", ("bathroom painting",)),
    _s("T8", PAINT, "Balcony painting", "One-room group", "Balcony painting as listed", "As T1", "not_stated", "unknown", "B", "paint", ("balcony painting",)),
    _s("T9", PAINT, "Terrace / exterior painting", "Terrace/exterior group", "Exterior walls/terrace painting (listing text)", "As T1", "not_stated", "unknown", "B", "paint", ("terrace painting", "exterior painting")),
    _s("T10", PAINT, "Any 2 rooms painting", "Two-or-more-rooms group", "Painting of two rooms such as bedroom/living room (listing)", "As T1", "not_stated", "unknown", "B", "paint"),
    _s("T11", PAINT, "Any 3 rooms painting", "Two-or-more-rooms group", "Painting of three rooms (listing)", "As T1", "not_stated", "unknown", "B", "paint"),
    _s("T12", PAINT, "Door painting", "Doors/grills/cabinets group", "Door painting as listed", "Enamel/paint inclusion unclear", "not_stated", "unknown", "B", "paint", ("door painting", "door paint")),
    _s("T13", PAINT, "Grill painting", "Doors/grills/cabinets group", "Grill painting as listed", "As T12", "not_stated", "unknown", "B", "paint", ("grill painting",)),
    _s("T14", PAINT, "Cabinet painting", "Doors/grills/cabinets group", "Cabinet painting as listed", "As T12", "not_stated", "unknown", "B", "paint", ("cabinet painting",)),
    _s("T15", PAINT, "Metal gate/shutter painting", "Doors/grills/cabinets group", "Gate/shutter painting as listed", "As T12", "not_stated", "unknown", "B", "paint", ("gate painting",)),
    _s("T16", PAINT, "Unfurnished 1 BHK full-home painting", "Full-home group", "Bedroom, living room, kitchen & bathroom (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("1 bhk painting", "full home painting")),
    _s("T17", PAINT, "Unfurnished 2 BHK painting", "Full-home group", "2 bedrooms, living room, kitchen & 2 bathrooms (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("2 bhk painting",)),
    _s("T18", PAINT, "Unfurnished 3 BHK painting", "Full-home group", "3 bedrooms, living room, kitchen & 3 bathrooms (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("3 bhk painting",)),
    _s("T19", PAINT, "Furnished 1 BHK painting", "Full-home group", "As T16 scope (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("1 bhk painting furnished",)),
    _s("T20", PAINT, "Furnished 2 BHK painting", "Full-home group", "As T17 scope (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("2 bhk painting furnished",)),
    _s("T21", PAINT, "Furnished 3 BHK painting", "Full-home group", "As T18 scope (listing)", "As T1", "not_stated", "unknown", "B", "paint", ("3 bhk painting furnished",)),
    _s("T22", PAINT, "Wall waterproofing", "Waterproofing group", "Wall waterproofing as listed", "Not intended for active leakage conditions (listing)", "not_stated", "unknown", "B", "paint", ("wall waterproofing", "waterproofing walls")),
    _s("T23", PAINT, "Terrace waterproofing", "Waterproofing group", "Terrace waterproofing as listed", "Not stated", "not_stated", "unknown", "B", "paint", ("terrace waterproofing",)),
    _s("T24", PAINT, "Painting / waterproofing consultation", "At-home consultation (survey page variants)", "Consultation visit", "Not stated", "not_stated", "yes", "B", "paint_survey", ("painting consultation", "paint quote visit")),
    # --- Wall Panels (WP1-WP3) + InstaHelp (I1) ---
    _s("WP1", WALL, "Wall panels consultation (statement walls)", "60-min at-home expert advice (listing)", "Advice/measurements per page process text", "Not stated", "not_stated", "yes", "B", "wall", ("wall panels consultation",)),
    _s("WP2", WALL, "Wall panels free video consultation", "10-min video consultation (VC page)", "Remote consultation", "Not stated", "not_stated", "yes", "B", "wall_vc", ("video consultation wall panels",)),
    _s("WP3", WALL, "Waterproof wall panel installation", "Panels/sheets over tiles/plywood/drywall; ~3 hrs per 120 sq ft wall (FAQ)", "Panel installation; basic fixture unmount/mount only", "TVs/AC/shelves/lights not unmounted; warranty exclusions for outside-UC work/materials (FAQ)", "included", "yes", "B", "wall", ("wall panels", "wall panel installation", "waterproof wall panels")),
    _s("I1", INSTA, "InstaHelp by UC", "Homepage tile only", "Individual tasks not itemised on accessed homepage", "Not stated", "not_stated", "unknown", "C", "home", ("instahelp", "quick help")),
]

CATEGORIES = []
for _svc in SERVICES:
    if _svc["category"] not in CATEGORIES:
        CATEGORIES.append(_svc["category"])

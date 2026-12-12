# Urban Company Service Coverage Inventory — Delhi NCR

Research date checked for every row: **2026-12-12**. Sources are official
`urbancompany.com` pages only. Geographical scope is retained per source URL
(Delhi NCR pages, locality pages within Delhi NCR, or generic near-me pages
labelled as such) — see `RESEARCH_GAPS_AND_RECOMMENDATIONS.md` §5 for the
customer-facing location policy.

**Counting rule:** one row = one distinct named bookable service/listing on
an official category page. Packages, variants and option counts are listed
inside the row and are **not** counted as separate services.
**Classes:** A = fully supported (service + inclusions/materials stance +
price verified) · B = partially supported (important detail missing) ·
C = unsupported (named only / insufficient verified detail).

Top-level tiles on the Delhi NCR homepage (accessed 2026-12-12):
InstaHelp by UC · Women's Salon & Spa · Men's Salon & Massage ·
Cleaning & Pest Control · Wall Panels · Painting & Upgrade ·
AC & Appliance Repair · Electrician, Plumber & Carpenter ·
Native Smart Products (retail products — noted, not counted as services).

---

## 1. Cleaning & Pest Control (22 services)

Sources: Delhi home cleaning `https://www.urbancompany.com/delhi-ncr-professional-home-cleaning` ·
Delhi bathroom `https://www.urbancompany.com/delhi-ncr-professional-bathroom-cleaning` ·
Delhi pest `https://www.urbancompany.com/delhi-ncr-pest-control` ·
Delhi homepage `https://www.urbancompany.com/delhi-ncr` · cockroach locality page
`https://www.urbancompany.com/delhi-ncr-pest-control-nehru-nagar-ghaziabad`

| # | Service | Description (listing-based) | Inclusions / exclusions captured | Materials / parts | Inspection? | Class |
|---|---|---|---|---|---|---|
| C1 | Unfurnished apartment – home deep cleaning | Full-apartment deep clean | Rooms/kitchen/bathroom/balcony cleaning & stain removal; machine floor scrubbing, dusting walls & ceilings. Exclusions per listing FAQ (utensils, walls/ceiling wet work*) | Professional-grade solutions by Diversey + listed equipment; included in service listing | No (package by home type) | A |
| C2 | Furnished apartment – home deep cleaning | As C1 for occupied homes | As C1 plus sofa/furnishing vacuuming/shampoo, carpets/curtains per inclusions list* | As C1 | No | A |
| C3 | Unfurnished bungalow – home deep cleaning | Bungalow/duplex, vacant homes | As C1 scope for bungalow | As C1 | No | A |
| C4 | Furnished bungalow – home deep cleaning | Bungalow/duplex, occupied homes | As C2 scope for bungalow | As C1 | No | A |
| C5 | Partial home cleaning | Choose bathroom/bedroom/kitchen/living/balcony | Depends on rooms chosen; details at booking | Category equipment/chemicals as C1 | No | B |
| C6 | Customise living/bedroom/bathroom/kitchen combo | Tailored partial package | "Suitable for regular upkeep & deep cleaning" (listing) | As C1 | No | B |
| C7 | Intense bathroom cleaning (1 bathroom) | Floor & tile scrubbing-machine clean | WC seat, washbasin, mirrors/windows/doors/exhaust fan/geyser/fittings. Limits: stubborn stains & fitting rust may not be removed; Italian marble/commercial excluded | Taski professional-grade chemicals; hand scrubber, microfiber, wipers — listed | No | A |
| C8 | Intense cleaning (2 bathroom) | As C7 ×2 | As C7 | As C7 | No | A |
| C9 | Intense cleaning (3 bathroom) | As C7 ×3 | As C7 | As C7 | No | A |
| C10 | Move-in bathroom cleaning | Pre-move-in clean, extra machine scrubbing | Bathroom scope as C7 (listing detail thinner) | As C7 (listing) | No | B |
| C11 | Anti-microbial intense bathroom cleaning | Intense clean + disinfection of high-touch surfaces | As C7 + disinfection (listing) | As C7 (listing) | No | B |
| C12 | Fabric sofa cleaning | Sofa cleaning (homepage curation) | Not captured beyond name | Not stated | No | B |
| C13 | Ceiling fan cleaning | Ceiling-fan clean (homepage) | Not captured | Not stated | No | B |
| C14 | Kitchen cleaning (standalone) | Named in homepage spotlight only | Not captured | Not stated | Unknown | C |
| C15 | Living & bedroom cleaning | Named in homepage spotlight only | Not captured | Not stated | Unknown | C |
| C16 | Kitchen/Bathroom pest control (includes utensil removal) | Pest treatment, utensils removed by partner | Utensil removal **included** (listing) | Chemicals not named on category page | Site inspection implied by treatment; not stated as separate step | B |
| C17 | Kitchen/Bathroom pest control (excludes utensil removal) | As C16 without utensil removal | Utensil removal **excluded** (listing) | Not named | As C16 | B |
| C18 | Apartment pest control (includes utensil removal) | Whole-apartment pest treatment | Utensil removal included | Not named | As C16 | B |
| C19 | Apartment pest control (excludes utensil removal) | As C18 without utensil removal | Utensil removal excluded | Not named | As C16 | B |
| C20 | Bungalow pest control (includes utensil removal) | Bungalow pest treatment | Utensil removal included | Not named | As C16 | B |
| C21 | Bungalow pest control (excludes utensil removal) | As C20 without utensil removal | Utensil removal excluded | Not named | As C16 | B |
| C22 | Cockroach control (2-visit) | Spray visit 1 + gel visit 2 (~2 weeks apart), eggs/lifecycle targeting | Visit 1 spray diluted chemical in infested areas; visit 2 semi-solid gel; empty kitchen before visit 1; utensils replaced by customer after drying. 3-month warranty per locality page | Chemical/gel treatment applied by professional (products not brand-named) | Thorough inspection described in page text | B |

\* C1/C2 nuance from the same listing: inclusions list mentions sofa
vacuuming/shampooing, while the FAQ excludes wet shampooing of
sofas/blinds/chairs/carpets — exact scope is package-dependent (see gaps file).

## 2. AC & Appliance Repair (17 services)

Sources: Delhi AC page `https://www.urbancompany.com/delhi-ncr-ac-service-repair` ·
near-me AC page `https://www.urbancompany.com/near-me/ac-service-near-me` ·
Delhi homepage `https://www.urbancompany.com/delhi-ncr` ·
AC charges article `https://www.urbancompany.com/articles/understanding-ac-service-charges-in-india`

| # | Service | Description | Inclusions / exclusions | Materials / parts | Inspection? | Class |
|---|---|---|---|---|---|---|
| A1 | Foam-jet AC service | Pre-checks incl. gas check; AC jacket; indoor foam-jet clean (filters/coils/fins/drain tray); outdoor power-jet where accessible; final blockage/leakage checks; cleanup | Repairs/gas refill are separate, extra-charge items per charges article | Foam-jet tech + jacket listed; professional brings tools (Hyderabad FAQ scope) | Yes — pre-service checks incl. gas check | A |
| A2 | Power-jet AC service | Power-jet variant (near-me listing) | Variant scope differs from foam-jet; Delhi price not captured | Power-jet listed | Pre-checks (near-me listing) | B |
| A3 | Anti-rust deep clean AC service | Anti-rust variant (near-me listing) | Not captured in detail | Anti-rust formula named on near-me page | Pre-checks (near-me) | B |
| A4 | AC repair | Complete check-up to identify issues before repair (listing) | Inspection then repair quotation (near-me) | Spare parts charged separately per charges article pattern | Yes — check-up before quote | B |
| A5 | Gas refill & check-up / gas leak fix & refill | Leak testing (nitrogen/compressed air/soap), brazing fix, refill; final AMP/pressure/airflow/temp/noise checks (near-me) | Leak fix + refill are the service; other repairs separate | Refrigerant gas is the material (charged in listed price per near-me listing; scope as listed) | Yes — safety/pressure checks | B |
| A6 | AC installation | Indoor + outdoor unit installation, free gas check (listing) | Installation only; details per listing options | Not stated | Gas check included | B |
| A7 | AC uninstallation | Indoor + outdoor unit uninstallation (listing) | Uninstallation only | Not stated | Pre-checks (near-me pattern) | B |
| A8 | Washing machine check-up | Appliance check-up (homepage curation, 4 options) | Check-up; repair pricing not captured | Not stated | Yes — check-up | B |
| A9 | Water purifier service & installation | Service + installation (homepage) | Not captured | Not stated | Not stated | B |
| A10 | Deep chimney service | Chimney deep service (homepage, 4 options) | Not captured | Not stated | Not stated | B |
| A11 | TV check-up | TV service check-up (homepage) | Not captured | Not stated | Check-up | B |
| A12 | Geyser service | Geyser service (homepage) | Not captured | Not stated | Not stated | B |
| A13 | Stove service & repair | Named in homepage spotlight | Not captured | Not stated | Unknown | C |
| A14 | Laptop repair | Named in homepage spotlight / near-me explore | Not captured | Not stated | Unknown | C |
| A15 | Air purifier service | Named in homepage spotlight | Not captured | Not stated | Unknown | C |
| A16 | Refrigerator repair | Named on near-me explore page | Not captured | Not stated | Unknown | C |
| A17 | Air cooler service & repair | Named on near-me explore page | Not captured | Not stated | Unknown | C |

## 3. Women's Salon & Spa (15 services)

Sources: Delhi Salon Prime `https://www.urbancompany.com/delhi-ncr-salon-at-home` ·
near-me salon `https://www.urbancompany.com/near-me/salons-near-me` (generic scope, labelled in pricing register) ·
Delhi homepage spa curation.

| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| W1 | Threading | Brow/upper-lip etc. threading (options by area) | Areas vary by option | Professional products (listing: branded, disposable, hygiene-friendly products) | No | B |
| W2 | Face waxing | Peel-off face wax variants (Prime/Luxe tiers) | Face wax excludes eyebrow shaping/threading (listing) | Wax types named (e.g. Cirepil on Luxe listings) | No | B |
| W3 | Spatula waxing | Full arms/legs/underarms/full-body variants | Bikini areas excluded from full-legs variant (listing) | Wax options named (Ricca/honey etc. on listings) | No | B |
| W4 | Roll-on waxing | Roll-on variants | As listing options | Roll-on wax options named | No | B |
| W5 | Brazilian stripless bikini waxing | Intimate-area stripless wax (near-me listing) | Specific-service scope | Stripless wax named | No | B |
| W6 | Signature facials | Named treatments e.g. Aroma Magic, O3+, Kumkumadi, Firming Wine | Steps vary by treatment | Branded products (listing-level statement) | No | B |
| W7 | Derma facials | Niacinamide / Ceramides / Salicylic / Retinol variants (Delhi listing) | Avoid bleach, de-tan, face hair removal 48h before & after (listing) | Post-care kit included (listing badge) | No | B |
| W8 | Japanese/Korean ritual facials | Yuzu, Rice Water, Cherry Blossom, Korean Glass etc. (listing names) | Steps vary by ritual | Not itemised | No | B |
| W9 | Face cleanups | Lighter than facial: fewer steps/products (listing) | Named variants (Power Glow, Anti-tan, Sara) | Cleanup steps guide lists cleanser/exfoliator/steam or hot towel/mask/toner/moisturiser (UC blog) | No | B |
| W10 | Manicure & pedicure | Mani-pedi combos in packages (Delhi listing categories) | Package-dependent | Not itemised | No | B |
| W11 | Bleach, detan & massages (salon) | Sub-category heading on Delhi Salon Prime page only | Not captured | Not stated | Unknown | C |
| W12 | Hair Studio for women | Homepage tile only | Not captured | Not stated | Unknown | C |
| W13 | Spa Ayurveda / Abhyangam massage | Full-body & neck-to-toe variants (homepage) | Variant scope as listed | Oils not itemised in captured text | No | B |
| W14 | Swedish stress-relief massage (women) | 60-min full-body (homepage) | As listed | Not itemised | No | B |
| W15 | Deep-tissue massage (women) | 60-min deep tissue (homepage) | As listed | Not itemised | No | B |

## 4. Men's Salon & Massage (16 services)

Sources: Delhi massage-for-men page `https://www.urbancompany.com/delhi-ncr-massage-for-men` ·
Delhi NCR men's grooming pages (e.g. `https://www.urbancompany.com/delhi-ncr-mens-grooming-gurgaon`, locality-scoped) · Delhi homepage.

| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| M1 | Haircut for men | Professional haircut (listing) | Single service | Stylist tools/products implied, not itemised | No | B |
| M2 | Haircut for boys | Ages 2+ (listing) | Single service | As M1 | No | B |
| M3 | Clean shave | Single-use blade shave (listing, Ustraa named) | Single service | Consumable blade named as single-use | No | B |
| M4 | Beard trimming & styling | Customised beard shaping (listing) | Single service | Not itemised | No | B |
| M5 | Beard colour (with product) | Colour application (listing) | Product application included by service name | Colour product included ("with product") | No | B |
| M6 | Detan (men) | Category heading on men's pages only | Not captured | Not stated | Unknown | C |
| M7 | Facial & cleanup (men) | e.g. Charcoal De-toxifying Cleanup in packages | Standalone price/scope not captured | Not itemised | No | B |
| M8 | Manicure & pedicure (men) | e.g. Brightening lemon express pedicure in packages | Package-dependent | Not itemised | No | B |
| M9 | Hair colour (men) | Garnier shade option in packages (listing) | Package-dependent | Garnier product named in package | No | B |
| M10 | Head massage | 10-min+ variants (listing) | Duration variants | Oil/massage products not itemised per variant | No | B |
| M11 | Head, neck & shoulder massage | Focused massage (listing; price differs by listing context — see pricing register) | As listed | Not itemised | No | B |
| M12 | Hydrating face massage | 10-min face massage (listing) | As listed | Moisturiser named in listing text | No | B |
| M13 | Neck & shoulder massage | 20-min focused massage (listing) | As listed | Oil named in listing text | No | B |
| M14 | Full-body massage for men | Abhyangam / Vedic Signature / Swedish / Deep-tissue / Sports-recovery variants | Variant scope as listed on massage page | Oils/foam-roller/compress named for some variants | No | B |
| M15 | Quick comfort therapy | 45-min targeted therapy (massage page bestseller) | Shoulders/back/legs focus (listing) | Not itemised | No | B |
| M16 | Back / leg relief massages | 40-min focused massages (massage page) | As listed | Natural oils named for leg relief | No | B |

## 5. Electrician, Plumber & Carpenter (36 services)

Sources: Delhi electrician `https://www.urbancompany.com/delhi-ncr-electricians` ·
Delhi plumber `https://www.urbancompany.com/delhi-ncr-plumbers` ·
Delhi carpenter `https://www.urbancompany.com/delhi-ncr-carpenters` · Delhi homepage consultations.

### Electrician (12)
| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| E1 | Electrician consultation | At-home consultation (homepage listing) | Assessment basis not captured | Not stated | Yes (consultation) | B |
| E2 | Switch replace/install | Switches & sockets group | Options vary | Parts stance not stated per listing | No | B |
| E3 | Socket replace/install | Switches & sockets group | Options vary | Not stated | No | B |
| E4 | Fan repair | Fans group (3 options) | Options vary | Not stated | Diagnosis implied by repair | B |
| E5 | Ceiling fan replace/install | Regular / smart-BLDC / decorative variants | Variant scope | Fan/parts not stated as included | No | B |
| E6 | Exhaust fan replace/install | Fans group | As listed | Not stated | No | B |
| E7 | Lights replace/install | Tube/ceiling/bulb variants, combos | Variant scope | Bulbs/fixtures stance not stated | No | B |
| E8 | Wiring work | External wiring per-5m listing group | Price basis exists; figure not captured | Cable stance not stated | Site assessment implied | B |
| E9 | MCB, fuse & inverter work | Category tile only | Not captured | Not stated | Unknown | C |
| E10 | Doorbell & security | Category tile only | Not captured | Not stated | Unknown | C |
| E11 | TV & speaker installation | Category heading only | Not captured | Not stated | Unknown | C |
| E12 | EV plug installation | Category tile only (homepage tile) | Not captured | Not stated | Unknown | C |

### Plumber (12)
| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| P1 | Plumber consultation | Assess on arrival; quote before service begins | Visiting charge if no service availed (FAQ) | New materials/fixtures at customer's choice: self-buy or professional procures (time included in working hours) | **Yes — assessment first, quote before work** | A |
| P2 | Tap repair | Tap & mixer group | Options vary | Category FAQ stance as P1 (materials customer-choice/procurement); part cost separate | Assessment/quote pattern (P1) | B |
| P3 | Tap installation/replacement | Tap & mixer group | Options vary | As P2; tap itself not stated included | As P1 | B |
| P4 | Jet-spray repair/replacement | Toilet group | Options vary | As P2 | As P1 | B |
| P5 | Flush-tank work | Flush tank repair / external flush tank replacement | Variant scope | As P2; tank/parts stance per FAQ pattern | As P1 | B |
| P6 | Toilet repair | Toilet group | Options vary | As P1 pattern | As P1 | B |
| P7 | Toilet replacement | Toilet group | Replacement job | Fixture stance per FAQ pattern | As P1 | B |
| P8 | Shower repair | Bath & shower group (incl. diverter/mixer variants) | Options vary | As P1 pattern | As P1 | B |
| P9 | Basin & sink work | Leakage repair, blockage removal, installation | Variant scope | As P1 pattern | As P1 | B |
| P10 | Drainage & blockage | Drain cover installation, drain blockage | Variant scope | As P1 pattern | As P1 | B |
| P11 | Appliance connections | Hose, washing-machine inlet, purifier tap point, geyser inlet/outlet, shut-off/PVC-pipeline leakage repair | Variant scope | As P1 pattern | As P1 | B |
| P12 | Water tank & motor work | Tank installation/repair, motor installation, air-cavity removal | Variant scope | As P1 pattern | As P1 | B |

### Carpenter (12)
| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| K1 | Door repair | Wooden-door group (7 options) | Option-dependent | Parts stance not stated per listing | Assessment implied | B |
| K2 | Door locks & latches repair | Lock & hinge group | Options vary | Lock parts not stated included | No | B |
| K3 | Door lock replace/install | Lock & hinge group | Options vary | Lock set stance not stated (see external register for market prices) | No | B |
| K4 | Door hinges repair/replacement | Lock & hinge group | Options vary | Hinge stance not stated | No | B |
| K5 | Cupboard repair & installation | Cupboard & drawer group | Options vary | Not stated | No | B |
| K6 | Cupboard & drawer locks | Cupboard group | Options vary | Not stated | No | B |
| K7 | Drawer repair & installation | Cupboard & drawer group | Options vary | Not stated | No | B |
| K8 | Shelf installation | Shelf & cabinet group | Porcelain tiles may require **additional material cost (special drilling bits)** (listing) | Drilling-bit material extra where applicable; shelf itself not stated included | No | B |
| K9 | Mirror installation | Décor group | Porcelain tiles may require additional material cost (drilling) (listing) | As K8 note | No | B |
| K10 | Wall cabinet assembly & installation | Shelf & cabinet group | Options vary | Cabinet stance not stated | No | B |
| K11 | Bathroom mirror cabinet installation | Shelf & cabinet group | Options vary | Cabinet stance not stated | No | B |
| K12 | Furniture assembly | Named on near-me explore / homepage upgrades | Detail/price not captured in accessed Delhi extraction | Not stated | No | B |

## 6. Painting & Upgrade (24 services) + Wall Panels (3) + InstaHelp (1)

Sources: Delhi painting `https://www.urbancompany.com/delhi-ncr-painting-shp-sku` ·
consultation `https://www.urbancompany.com/delhi-ncr-painting-shp-sku-survey` ·
materials fulfilment `https://www.urbancompany.com/delhi-ncr-painting-shp-fulfilment` ·
wall makeover `https://www.urbancompany.com/delhi-ncr-wall-makeover` ·
wall video consultation `https://www.urbancompany.com/delhi-ncr-wallpapers-vc`.

| # | Service | Description | Inclusions / exclusions | Materials | Inspection? | Class |
|---|---|---|---|---|---|---|
| T1 | 1 wall painting | Few-walls group | Single wall scope as listed | Paint brands/rates exist on fulfilment page (per-unit figures, units unclear — see gaps); inclusion in room price not explicitly captured | Consultation available (T24) | B |
| T2 | 2 or more walls painting | Few-walls group | As listed | As T1 | Consultation avail. | B |
| T3 | Bedroom painting | One-room group | One bedroom as listed | As T1 | Consultation avail. | B |
| T4 | Living room painting | One-room group | As listed | As T1 | Consultation avail. | B |
| T5 | Living & dining room painting | One-room group | As listed | As T1 | Consultation avail. | B |
| T6 | Kitchen painting | One-room group | As listed | As T1 | Consultation avail. | B |
| T7 | Bathroom painting | One-room group | As listed | As T1 | Consultation avail. | B |
| T8 | Balcony painting | One-room group | As listed | As T1 | Consultation avail. | B |
| T9 | Terrace / exterior painting | Terrace/exterior group | "Ideal for exterior walls/terrace painting & waterproofing" (listing) | As T1 | Consultation avail. | B |
| T10 | Any 2 rooms painting | Two-or-more-rooms group | Two rooms (e.g. bedroom/living) per listing | As T1 | Consultation avail. | B |
| T11 | Any 3 rooms painting | Two-or-more-rooms group | Three rooms per listing | As T1 | Consultation avail. | B |
| T12 | Door painting | Doors/grills/cabinets group | As listed | Enamel options exist on fulfilment page; inclusion unclear | Consultation avail. | B |
| T13 | Grill painting | As T12 | As listed | As T12 | Consultation avail. | B |
| T14 | Cabinet painting | As T12 | As listed | As T12 | Consultation avail. | B |
| T15 | Metal gate/shutter painting | As T12 | As listed | As T12 | Consultation avail. | B |
| T16 | Unfurnished 1 BHK full-home painting | Full-home group | Bedroom, living, kitchen & bathroom (listing) | As T1 | Consultation avail. | B |
| T17 | Unfurnished 2 BHK painting | Full-home group | 2 bedrooms, living, kitchen & 2 bathrooms (listing) | As T1 | Consultation avail. | B |
| T18 | Unfurnished 3 BHK painting | Full-home group | 3 bedrooms, living, kitchen & 3 bathrooms (listing) | As T1 | Consultation avail. | B |
| T19 | Furnished 1 BHK painting | Full-home group | As T16 scope (listing) | As T1 | Consultation avail. | B |
| T20 | Furnished 2 BHK painting | Full-home group | As T17 scope (listing) | As T1 | Consultation avail. | B |
| T21 | Furnished 3 BHK painting | Full-home group | As T18 scope (listing) | As T1 | Consultation avail. | B |
| T22 | Wall waterproofing | Waterproofing group | **Not intended for active leakage conditions** (listing) | Waterproofing material stance not captured | Consultation avail. | B |
| T23 | Terrace waterproofing | Waterproofing group | As listed | Not captured | Consultation avail. | B |
| T24 | Painting / waterproofing consultation | At-home consultation (survey page) + home-painting & waterproofing variants | Consultation visit | N/A | **Yes — consultation is the service** | B |
| WP1 | Wall panels consultation (statement walls) | 60-min at-home expert advice (listing) | Advice/measurements per page process text | N/A (consultation) | Yes | B |
| WP2 | Wall panels free video consultation | 10-min video consultation (VC page) | Remote consult | N/A | Remote | B |
| WP3 | Waterproof wall panel installation | Panels/sheets installed over tiles/plywood/drywall; ~3 hrs per 120 sq ft wall (FAQ) | TVs/AC/shelves/lights **not** unmounted (basic fixtures only); warranty exclusions listed (outside-UC work/materials) | **All materials incl. panels, nails, clips, delivery & installation included in UC price (FAQ)**; 1-yr product + 1-yr installation warranty | Measurement/estimate step in page process | B |
| I1 | InstaHelp by UC | Homepage tile only (quick-assistance category) | Individual tasks not itemised on accessed homepage | Not stated | Unknown | C |

**Native Smart Products (not counted as services):** Native Water Purifier,
Native Smart Lock and Native Air Conditioner appear as product tiles on the
Delhi homepage. These are retail products, not bookable services; no service
rows or prices are recorded for them here (see gaps file).

**Inventory totals:** 134 individual services across 8 service categories
(+ Native product lines noted separately). Class tally is summarised and
cross-checked in `RESEARCH_GAPS_AND_RECOMMENDATIONS.md`.

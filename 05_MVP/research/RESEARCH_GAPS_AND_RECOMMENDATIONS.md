# Research Gaps, Classification Summary & Recommendations

Companion files: `SERVICE_COVERAGE_INVENTORY.md` (134 services) ·
`UC_SERVICE_PRICING_REGISTER.md` · `EXTERNAL_MATERIAL_PRICE_REGISTER.md`.
All research checked **2026-12-12** on official Urban Company pages (UC claims)
and named Indian retailers/manufacturers (external material claims).
**Research only — no application code was changed for this task.**

## 1. Summary counts

| Metric | Count | Basis |
|---|---:|---|
| Service categories discovered | **8** (+1 product line) | Delhi homepage tiles: InstaHelp, Women's Salon & Spa, Men's Salon & Massage, Cleaning & Pest Control, Wall Panels, Painting & Upgrade, AC & Appliance Repair, Electrician/Plumber/Carpenter. Native Smart Products (water purifier, smart lock, air conditioner) are retail products, noted but not counted as services |
| Individual services researched | **134** | Counting rule in inventory: one row per distinct named bookable service/listing; packages/variants/options inside a row do not add counts |
| Fully supported (A) | **9** | See §2 |
| Partially supported (B) | **110** | Service + some detail, but material/cost/inclusion gaps |
| Unsupported (C) | **15** | Named only / insufficient verified detail |
| Services with a captured UC price | **110** | “Starts at”/listed/consultation/package figures in the pricing register (110 of 134 rows). Remainder are deliberate gaps, never guessed |
| Services with verified external material price(s) | **18** | §3 methodology |
| …of which with representative-range (statistical) material support | **6** | Plumbing tap/basin/shower (mixer/angle-valve stats), door-lock replacement (mortise stats), switch replacement (switch stats) |
| Services with UC price but no verified material price | **92** | 110 priced minus the 18 above |
| Product types with enough comparable listings for a representative range | **4** | Basin mixer (n=4), mortise lock set (n=6), modular switch (n=5), Jaquar angle valve (n=6) — stats in external register |

Class tally was machine-checked against the inventory file (A=9, B=110, C=15;
total 134).

## 2. Fully supported (A) services — the only confident-answer set today

| IDs | Services | Why A |
|---|---|---|
| C1–C4 | Home deep cleaning (apartment/bungalow, furnished/unfurnished) | Inclusions + exclusions + equipment/Diversey materials + starting prices, all on one official Delhi page |
| C7–C9 | Intense bathroom cleaning (1/2/3) | Scope, Taski chemicals/equipment, stain/rust limits, prices, all on Delhi bathroom page |
| A1 | Foam-jet AC service | Process, tools/jacket, repair-separation rule, packages + starting price (Delhi/near-me pages + charges article) |
| P1 | Plumber consultation | Assessment → quote before work, materials customer-choice/procurement FAQ, ₹49 listing — the complete cost story |

Everything else is B or C, chiefly because individual listing cards rarely
state (a) whether parts/materials are included in the listed price, and
(b) job-specific inclusions beyond a short descriptor.

## 3. “Verified material price” methodology (used for the 18-count)

A service counts only if its **principal** replacement material/part appears
in `EXTERNAL_MATERIAL_PRICE_REGISTER.md` with at least one dated retailer/
manufacturer listing: deep-cleaning rows C1–C11 (Taski R2 concentrate
listings — note UC lists cleaning solutions as part of its service, so this
is cost-context, not an add-on charge); tap/basin/shower plumbing rows
P2/P3/P8/P9 (mixer + angle-valve listings); door-lock replacement K3
(mortise stats); hinge work K4 (hinge listings, no stats); switch
replacement E2 (switch stats). Incidental consumables (e.g. a screw) do not
count, and aftermarket AC filter sheets were **not** counted (not OEM spares
and not a service consumable).

## 4. Major research limitations

1. **Listing-card depth.** UC category pages expose name/price/duration/
   options plus a short descriptor; per-SKU inclusions and parts stance
   usually sit behind “View details” flows that differ by variant. Hence
   110 B ratings — honest, but the main Advisor constraint.
2. **Geography and locality variance.** Delhi NCR pages were used where
   available; some figures come from generic near-me pages or locality pages
   (e.g. men's grooming Gurgaon/Sector-46 variants differ). Every figure
   keeps its page scope in the registers; none was transferred across cities.
3. **Price dynamism.** Services show sale/strikethrough and “starts at”
   pricing; external listings vary by seller, snapshot date and tax basis
   (Taski R2 ASIN alone showed ₹1,571–₹1,744 across snapshots). All figures
   are 2026-12-12 captures, not durable truths.
4. **Painting fulfilment rates are unusable as customer prices.** Brand/
   polish per-unit figures exist on the fulfilment page, but their unit basis
   (per sq ft? per coat? per litre?) was not clear from captured text.
5. **Appliance depth.** Beyond AC, most appliances appear as check-up
   “starts at” homepage cards; repair part prices are model-specific and no
   comparable OEM spare-part sets were found (AC filters captured are
   aftermarket add-ons, not OEM spares).
6. **Hardware comparability.** Hinges (series/crank/pack/screws), PVC elbows
   (material system + pressure class + GST basis) and 96 mm handles (sparse
   Indian retail listings; one range-priced product) could not be averaged
   honestly — listed without statistics instead.
7. **Catalogue boundary.** App-only SKUs, InstaHelp’s individual tasks, Hair
   Studio for women, Native product SKUs and A/B-tested locality listings
   cannot be enumerated from public pages alone; “complete” here means
   complete as discoverable on public Delhi NCR pages on the check date.
8. **Availability** for external products was often not stated in accessed
   snippets (Moglix rows are “Available on Request” quote-priced) and is
   recorded as such, never assumed.

## 5. Customer-facing location policy (for the future Advisor build)

- Do **not** banner or headline “Delhi NCR only” in customer-facing copy.
- Retain source location/scope in internal records (KB metadata, registers)
  exactly as captured — never strip it internally.
- Never present a geographically restricted figure as universal: customer
  copy should carry the qualification (“indicative starting price on the
  provider’s listing; prices and availability may vary by location”) rather
  than a city headline. (Note: today’s demo footer shows full source scope;
  the Advisor design should reconcile this — scope in metadata + internal
  register, location-variation wording to the customer.)
- Keep the two money lines visibly separate: **UC service charge** (type
  preserved: starts-at / listed / consultation / package / quote-based) vs
  **external material market reference** (labelled “market reference, not a
  UC price”). Never merge them into a single guaranteed total.
- Unknowns stay unknown: if inspection determines the part/labour, say the
  cost is confirmed only after assessment/quote — mirroring the existing
  plumbing consultation pattern (P1), which is the model to generalise.

## 6. Recommendations (no code changes made in this research task)

1. **Answer confidently only for A services** (9). For B services, answer
   with what is verified (service existence, price *type* and figure with
   scope, generic process where captured) and explicitly mark material
   stance as “confirmed at inspection/quote” where unverified. For C, use
   the honest fallback (exists on UC, details not verified here).
2. **Best next KB expansions by evidence strength:** (i) plumbing job families
   P2–P12 — category FAQ (assessment → quote, customer-choice materials) plus
   mixer/angle-valve market ranges; (ii) carpenter lock/hinge rows K2–K4 —
   mortise stats + hinge listings with per-piece caution; (iii) electrical
   switch work E2/E3 — manufacturer switch ranges (socket-specific listings
   still needed); (iv) deep-cleaning chemical cost context C1–C11 — with a
   hard warning not to double-count, since UC lists solutions within the
   service.
3. **Never sum UC charge + material range into a final total.** Present
   “service charge (starts at/listed/quote)” and “typical part market range”
   as separate, labelled lines; total only as “potential total range” when
   both components are verified for that job, with the estimate disclaimer.
4. **Refresh discipline:** re-check UC prices and external listings before
   any demo/testing round (prices are volatile; sale/strikethrough pricing
   is common), update `accessed` dates, and drop any figure that can no
   longer be verified — same rule as the current KB.
5. **Next research sprint (if pursued):** individual appliance pages
   (washing machine/fridge/geyser/chimney/TV) for inclusions + parts stance;
   kitchen/sofa/carpet cleaning detail pages; furniture-assembly pricing;
   per-piece Ebco/Hettich hinge listings with crank specified; Indian-retail
   96 mm handle listings; brand/model-specific AC & appliance spare parts;
   paint pricing on a clear per-litre/per-sq-ft basis from manufacturer
   stores.
6. **Keep the current guardrails:** grounded answers only from verified KB
   sections, deterministic source footers from metadata, no fault diagnosis,
   no guaranteed final costs, API-down honesty — the Advisor upgrade widens
   topics; it must not loosen grounding.

*End of research pack. Awaiting approval before any implementation.*

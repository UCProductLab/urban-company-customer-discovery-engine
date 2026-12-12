"""Curated knowledge base (KB) for the AI Service Guide — Block A v1.

Data only. The live LLM may use ONLY the text in these sections as its
factual source (see system_prompt.py). Each section carries source
metadata used for the app-appended citation footer and SOURCE_REGISTER.md.
An indicative price is recorded only where the cited official listing
supports it, with its city/scope; otherwise indicative_price is None and
the Guide must say it has no reliable price for that section.
"""

KB_TOPICS = {
    "ac_service": {
        "title": "AC service",
        "keywords": ["ac", "air conditioner", "split ac", "window ac", "foam jet", "power jet"],
        "sections": [
            {
                "id": "ac-process",
                "title": "What a general foam-jet AC service involves",
                "body": (
                    "A general foam-jet AC service, as described on Urban Company's AC "
                    "service listings, typically involves: pre-service checks including a "
                    "gas check to identify possible repairs; covering the unit with an AC "
                    "jacket to prevent spills; deep cleaning of the indoor unit's filters, "
                    "coils, fins and drain tray using foam and jet spray; thorough cleaning "
                    "of the outdoor unit with a power jet where it is easily accessible; "
                    "final checks for pipe blockages and drain tray leakage; and cleanup of "
                    "the work area. Variants such as power-jet-only or anti-rust deep clean "
                    "differ, so the exact booked variant in the official booking details "
                    "is what applies."
                ),
                "indicative_price": None,
                "source_title": "AC Service & Repair — Urban Company",
                "source_url": "https://www.urbancompany.com/near-me/ac-service-near-me",
                "scope": "General AC service listing (process steps for foam & power jet service)",
                "accessed": "2026-12-12",
            },
            {
                "id": "ac-materials",
                "title": "AC service tools and materials",
                "body": (
                    "Listings describe foam-jet and power-jet cleaning technology and an "
                    "AC jacket used for spill prevention during indoor-unit cleaning. "
                    "The Hyderabad split AC listing FAQ says the professional brings all "
                    "the tools required for the service, but does not carry a ladder, so "
                    "the customer should arrange a ladder if the AC is at a height."
                ),
                "indicative_price": None,
                "source_title": "Book split AC Service near you in Hyderabad — Urban Company",
                "source_url": "https://www.urbancompany.com/hyderabad-ac-service-repair/split-ac-service-near-me",
                "scope": "Hyderabad listing FAQ (tools brought by professional; ladder not carried)",
                "accessed": "2026-12-12",
            },
            {
                "id": "ac-included-vs-repairs",
                "title": "What AC servicing does and does not cover",
                "body": (
                    "Routine servicing covers the checks and cleaning described for the "
                    "booked variant. It should not be assumed to include repairs or gas "
                    "refill: Urban Company's AC charges guide states that additional tasks "
                    "such as gas refilling or specific repairs may incur extra charges, to "
                    "be discussed before confirming. The Hyderabad listing FAQ says that if "
                    "the professional finds an issue during servicing, they will help book a "
                    "separate repair service or add it to the existing booking."
                ),
                "indicative_price": None,
                "source_title": "Understanding AC Service Charges in India — Urban Company",
                "source_url": "https://www.urbancompany.com/articles/understanding-ac-service-charges-in-india",
                "scope": "AC charges guide (gas refill/repairs as additional-cost items)",
                "accessed": "2026-12-12",
            },
            {
                "id": "ac-price-factors",
                "title": "AC service indicative price and price factors",
                "body": (
                    "AC service prices depend on the city, split vs window AC, the number "
                    "of ACs (multi-AC packages are priced per package), the service variant "
                    "chosen, and any separate repairs or gas refill found necessary. Always "
                    "treat any listed figure as an estimate for its stated scope; the "
                    "confirmed price is the one shown in the official booking flow."
                ),
                "indicative_price": (
                    "Starts at ₹625 for Foam-jet AC service (single AC) on Urban Company's "
                    "Mumbai AC page, accessed 12 Dec 2026. Scope: Mumbai listing, starting "
                    "price only — other city listings may differ. Indicative estimate only; "
                    "confirmed price comes from the official booking flow."
                ),
                "source_title": "Professional AC service & repair experts in Mumbai — Urban Company",
                "source_url": "https://www.urbancompany.com/mumbai-ac-service-repair",
                "scope": "Mumbai listing (Foam-jet AC service 'Starts at ₹625', 1 AC)",
                "accessed": "2026-12-12",
            },
        ],
    },
    "deep_cleaning": {
        "title": "Deep cleaning",
        "keywords": ["deep cleaning", "home cleaning", "bathroom cleaning", "full home", "bathroom"],
        "sections": [
            {
                "id": "dc-home-process",
                "title": "What full home deep cleaning typically includes",
                "body": (
                    "Urban Company's full home deep cleaning listing describes: sofa and "
                    "furnishing cleaning (sofa vacuuming/shampoo and dry vacuum cleaning of "
                    "carpets and curtains); deep cleaning of floors, windows, furniture and "
                    "light fittings in living room, dining room and bedrooms; kitchen deep "
                    "cleaning of external surfaces, cabinets and appliance exteriors "
                    "including grease and oil stain removal; balcony deep cleaning of "
                    "floor, grill work and windows; bathroom deep cleaning of floor, WC "
                    "seat, sink, fittings and walls; and cleaning of doors, cupboards, "
                    "handles, wardrobe exteriors, fans, lights, windows, railings, cabinets "
                    "and switchboards. Exact inclusions depend on the package booked."
                ),
                "indicative_price": None,
                "source_title": "Full Home/By Room Cleaning, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-professional-home-cleaning",
                "scope": "Delhi NCR home deep-cleaning listing (inclusions list)",
                "accessed": "2026-12-12",
            },
            {
                "id": "dc-exclusions",
                "title": "What home deep cleaning typically does not include",
                "body": (
                    "The Delhi NCR home deep-cleaning listing FAQ states the service does "
                    "not include: cleaning of utensils, walls and ceiling, floor polishing, "
                    "wet shampooing of blinds, chairs, sofas and carpets, and polishing of "
                    "wooden furniture. Because package details vary, the official booking "
                    "details for the chosen package are the final word on scope."
                ),
                "indicative_price": None,
                "source_title": "Full Home/By Room Cleaning, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-professional-home-cleaning",
                "scope": "Delhi NCR listing FAQ (exclusions list)",
                "accessed": "2026-12-12",
            },
            {
                "id": "dc-materials",
                "title": "Deep cleaning equipment and materials",
                "body": (
                    "The home deep-cleaning listing lists equipment used such as a bucket, "
                    "soft broom, toilet brush, vacuum cleaner, single disk machine, "
                    "microfiber and hard cloth dusters, scrubber, small wipers and mugs, "
                    "and professional-grade cleaning solutions by Diversey."
                ),
                "indicative_price": None,
                "source_title": "Full Home/By Room Cleaning, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-professional-home-cleaning",
                "scope": "Delhi NCR listing (equipment and chemicals list)",
                "accessed": "2026-12-12",
            },
            {
                "id": "dc-bathroom",
                "title": "Bathroom deep cleaning: scope, materials and limits",
                "body": (
                    "The bathroom cleaning listing describes cleaning of the floor, WC seat "
                    "and washbasin using cleaning agents and disinfecting chemicals, plus "
                    "cleaning of mirrors, windows, doors, exhaust fan, geyser and all "
                    "bathroom fittings using professional-grade chemicals. Equipment listed "
                    "includes a hand scrubber, microfiber duster and wipers, with "
                    "professional-grade chemicals by Taski. Limits stated on the listing: "
                    "deep cleaning may not remove stubborn, hard-core stains from tiles or "
                    "rust on bathroom fittings and taps, and repairs are not covered (a "
                    "separate plumbing service would be booked for repair work)."
                ),
                "indicative_price": (
                    "Intense bathroom cleaning 'Starts at ₹549' (1 bathroom, about 60 mins) "
                    "on Urban Company's Delhi NCR bathroom cleaning page, accessed "
                    "12 Dec 2026. Indicative estimate for that city listing only; confirmed "
                    "price comes from the official booking flow."
                ),
                "source_title": "Bathroom Cleaning, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-professional-bathroom-cleaning",
                "scope": "Delhi NCR bathroom listing (scope, Taski chemicals, stain/rust limits, 'Starts at ₹549')",
                "accessed": "2026-12-12",
            },
            {
                "id": "dc-price-factors",
                "title": "Home deep cleaning indicative price and factors",
                "body": (
                    "Home deep-cleaning prices depend on the city, apartment/bungalow size, "
                    "whether the home is furnished or unfurnished, and the package chosen; "
                    "listing pages also note prices may vary during sale time. Duration "
                    "depends on the package and home size shown at booking. Treat listed "
                    "figures as starting estimates for their stated scope; the confirmed "
                    "price is shown in the official booking flow."
                ),
                "indicative_price": (
                    "On Urban Company's Delhi NCR home cleaning page (accessed 12 Dec 2026): "
                    "unfurnished apartment home deep cleaning 'Starts at ₹3,599' and "
                    "furnished apartment 'Starts at ₹3,899'. Scope: Delhi NCR listings, "
                    "starting prices that vary by city and package. Indicative estimates "
                    "only; confirmed price comes from the official booking flow."
                ),
                "source_title": "Full Home/By Room Cleaning, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-professional-home-cleaning",
                "scope": "Delhi NCR listing (apartment deep-cleaning starting prices)",
                "accessed": "2026-12-12",
            },
        ],
    },
    "basic_plumbing": {
        "title": "Basic plumbing",
        "keywords": ["plumber", "plumbing", "tap", "leak", "blockage", "toilet", "flush", "drain"],
        "sections": [
            {
                "id": "pl-scope",
                "title": "Basic plumbing service categories (general information)",
                "body": (
                    "Urban Company's plumber listings group basic jobs into categories such "
                    "as tap and mixer work, toilet work (for example jet spray, flush tank "
                    "and toilet seat cover repair or replacement), bath and shower work, "
                    "bath accessories, basin and sink work, drainage and blockage, appliance "
                    "connections, and water tank and motor work, plus an at-home plumber "
                    "consultation. This Guide gives general information only: it cannot "
                    "diagnose the cause of a specific leak, blockage or fault in a home."
                ),
                "indicative_price": None,
                "source_title": "Plumber services — Urban Company",
                "source_url": "https://www.urbancompany.com/near-me/plumbers-near-me",
                "scope": "Near-me plumber listing (service categories)",
                "accessed": "2026-12-12",
            },
            {
                "id": "pl-quote-and-materials",
                "title": "How plumbing visits, quotes and materials typically work",
                "body": (
                    "The plumber consultation listing states that a plumber assesses the "
                    "need on arrival at the home and that a quote will be provided before "
                    "the service begins. The listing FAQ states that new materials or "
                    "fixtures are at the customer's discretion: the customer can buy the "
                    "material of their choice or ask the professional to procure it, and "
                    "the time taken to procure it is included in the working hours. If no "
                    "service is availed, the FAQ states a visiting charge applies."
                ),
                "indicative_price": None,
                "source_title": "Plumber services — Urban Company",
                "source_url": "https://www.urbancompany.com/near-me/plumbers-near-me",
                "scope": "Near-me plumber listing (consultation assessment, quote before work, materials FAQ, visiting charge)",
                "accessed": "2026-12-12",
            },
            {
                "id": "pl-price-factors",
                "title": "Plumbing indicative price and price factors",
                "body": (
                    "Plumbing cost depends on the job assessed on site, any consultation or "
                    "visiting charge, and the cost of materials or fixtures needed, which "
                    "is why listings show quoted prices after assessment rather than one "
                    "universal repair price. Treat any listed starting figure as an "
                    "estimate for its stated job and scope; the confirmed price is the "
                    "quote provided before work begins (see the quote-and-materials "
                    "section)."
                ),
                "indicative_price": (
                    "Plumber consultation listed at ₹49 (about 30 mins) on Urban Company's "
                    "near-me plumber page, accessed 12 Dec 2026; the listing states a quote "
                    "will be provided before the service begins. This ₹49 figure is the "
                    "consultation listing price, not a guaranteed repair cost."
                ),
                "source_title": "Plumber services — Urban Company",
                "source_url": "https://www.urbancompany.com/near-me/plumbers-near-me",
                "scope": "Near-me plumber listing (Plumber consultation ₹49; quote before service begins)",
                "accessed": "2026-12-12",
            },
        ],
    },
    "salon_at_home": {
        "title": "Salon-at-home",
        "keywords": ["salon", "facial", "cleanup", "waxing", "threading", "manicure", "pedicure", "hair removal"],
        "sections": [
            {
                "id": "salon-overview",
                "title": "Salon-at-home services and facial vs cleanup (general information)",
                "body": (
                    "Urban Company's salon-at-home listings cover services such as waxing "
                    "and threading, facials and face cleanups, and manicure/pedicure "
                    "packages. Face cleanup is described on the listings as similar to a "
                    "facial but with fewer steps and products than a regular facial, and "
                    "as more suitable for younger skin, while facials are the fuller "
                    "treatment. Exact services, steps and products depend on the specific "
                    "treatment booked."
                ),
                "indicative_price": None,
                "source_title": "Salon Prime services, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-salon-at-home",
                "scope": "Delhi NCR salon listing (cleanup vs facial description)",
                "accessed": "2026-12-12",
            },
            {
                "id": "salon-process-materials",
                "title": "Salon-at-home process steps and materials (general)",
                "body": (
                    "For waxing, Urban Company's salon listings describe pre-wax preparation "
                    "(sanitisation of products and body parts followed by pre-wax gel and "
                    "talcum powder application) and a post-wax gel clean-up to remove "
                    "stickiness, with disposable items such as wipes and towels used. For "
                    "face cleanup, an Urban Company guide lists typical steps including "
                    "cleanser, exfoliator, a steaming tool or hot towel, face mask, toner "
                    "and moisturiser. Specific wax types, products and steps vary by the "
                    "treatment booked."
                ),
                "indicative_price": None,
                "source_title": "Salon at Home services near me — Urban Company",
                "source_url": "https://www.urbancompany.com/near-me/salons-near-me",
                "scope": "Near-me salon listing (waxing prep/post steps, disposable items)",
                "accessed": "2026-12-12",
            },
            {
                "id": "salon-prep-and-exclusions",
                "title": "Salon service preparation notes and common exclusions",
                "body": (
                    "Some facial listings instruct customers to avoid bleach, de-tan and "
                    "face hair removal 48 hours before and after that service, so "
                    "preparation and aftercare depend on the specific treatment booked. "
                    "Listings also show bounded scope examples: full-legs waxing does not "
                    "include bikini, bikini-line or butt waxing, and face waxing does not "
                    "include eyebrow shaping/threading. Always follow the preparation "
                    "instructions shown for the exact treatment in the official booking flow."
                ),
                "indicative_price": None,
                "source_title": "Salon Prime services, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-salon-at-home",
                "scope": "Delhi NCR salon listing (48-hour avoid note for derma facials; waxing scope exclusions)",
                "accessed": "2026-12-12",
            },
            {
                "id": "salon-price-factors",
                "title": "Salon-at-home indicative price and factors",
                "body": (
                    "Salon-at-home prices depend on the exact treatment, city, package or "
                    "combo chosen and any add-ons; listings show different prices for the "
                    "same-named treatment in different cities, so a single figure should "
                    "never be treated as the price everywhere. Treat listed figures as "
                    "estimates for their stated treatment and city; the confirmed price is "
                    "shown in the official booking flow."
                ),
                "indicative_price": (
                    "Power glow cleanup listed at ₹699 on Urban Company's Delhi NCR salon "
                    "page, accessed 12 Dec 2026. Scope: that named cleanup treatment in "
                    "that city listing around that date; other treatments and cities "
                    "differ. Indicative estimate only; confirmed price comes from the "
                    "official booking flow."
                ),
                "source_title": "Salon Prime services, Delhi NCR — Urban Company",
                "source_url": "https://www.urbancompany.com/delhi-ncr-salon-at-home",
                "scope": "Delhi NCR salon listing (Power glow cleanup ₹699)",
                "accessed": "2026-12-12",
            },
        ],
    },
}

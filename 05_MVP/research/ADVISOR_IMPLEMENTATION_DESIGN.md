# AI Home Service Advisor — Implementation Design (v2, universal coverage)

Status: **DESIGN ONLY — no code changed yet.** Supersedes the 4-topic scope in
`MVP_SPEC.md` §5 / `kb_content.py` / `system_prompt.py` for the Advisor upgrade.
Evidence base: `SERVICE_COVERAGE_INVENTORY.md` (134 services, 8 categories),
`UC_SERVICE_PRICING_REGISTER.md`, `EXTERNAL_MATERIAL_PRICE_REGISTER.md`,
`RESEARCH_GAPS_AND_RECOMMENDATIONS.md` — all checked 2026-12-12.
Not deployed. Awaiting approval before implementation.

> **Scope correction (binding):** the Advisor is **not** restricted to three
> services, four topics, or any predefined test journeys. Bathroom tap
> replacement, door-lock replacement and electrical-switch replacement are
> **deep test scenarios only**. Customers may ask free-form questions about
> **any** Urban Company service; the assistant must retrieve, explain what is
> verifiable, price only what is sourced, and honestly mark everything else.

---

## 1. Product objective & two equal responsibilities

Help customers **(1) understand what home service they need** and
**(2) understand likely material and service costs — separately** — before
booking. Neither responsibility is subordinate: a booking-relevant answer
normally needs service identification/process **and** a separated cost view
(UC service charge vs external material market reference), each only as far
as verified records support.

## 2. Universal service coverage

- **All 134 researched services are searchable records**, across the 8
  discovered categories: Cleaning & Pest Control · AC & Appliance Repair ·
  Women's Salon & Spa · Men's Salon & Massage · Electrician/Plumber/Carpenter ·
  Painting & Upgrade (incl. waterproofing) · Wall Panels · InstaHelp
  (plus Native product lines referenced as products, not services).
- Retrieval is **record-driven**: services, prices, materials and sources are
  data records (schemas in §4). Adding a service tomorrow = adding records,
  never editing routing code or a hard-coded topic list. The current
  4-topic prompt list and per-topic keyword router are explicitly retired
  by this design.
- **134 is the researched set, not a claim of exhaustive UC coverage.**
  Public-page research cannot see app-only SKUs, InstaHelp tasks, Hair Studio
  detail or A/B-tested listings. Unknown ≠ nonexistent: for anything outside
  the records the assistant says it isn't in its *researched* catalogue and
  offers the closest verified service (see §3, depth 4) — it never refuses a
  question merely for being outside the three test journeys.

## 3. Variable answer depth (four conditions)

Depth is decided from **record completeness flags** (computed in code, not
left to the model's discretion):

| Condition | Trigger (record flags) | Assistant behaviour |
|---|---|---|
| **1. Fully researched** | Service record class A, or B with process + materials stance + price all verified | Explain service/process/inclusions, materials stance, UC price with its type/scope, and external material range where linked. Full confident answer with both footers. |
| **2. Partially researched** | Service verified; some of process/materials/price missing | Answer the verified parts; explicitly name what is missing (“materials inclusion isn’t stated on the listing — confirmed at inspection/quote”). Price only sourced figures. |
| **3. Service known, pricing unavailable** | Service/process verified, **no UC price record** | Explain the service and process; state plainly which service cost cannot be verified here and that the confirmed price comes from the official booking flow/quote. External material ranges may still be shown, labelled as market references. |
| **4. Unsupported / insufficient** | No matching service record, or class-C named-only record | Honestly explain the limitation (“not in my researched catalogue / not enough verified detail”), list the closest verified services if genuinely relevant (e.g. chimney → Deep Chimney Service), and point to the official app/help. Never invent a service, process, or price to fill the gap. |

Worked mappings: foam-jet AC service = depth 1 · power-jet AC service
(process known, Delhi price not captured) = depth 3 · bedroom painting
(price captured, paint-inclusion unknown) = depth 2 · standalone kitchen
cleaning (named only) = depth 4 with closest-verified offer of full-home
deep cleaning (which includes kitchen scope on its listing).

**Ambiguous requests — clarify, do not assume (binding rule).** When a
question is vague or matches multiple candidates — e.g. “I need to fix my
tap” (tap repair vs tap replacement vs basin mixer vs angle valve),
“fix my lock” (repair vs replace), “change the switch” (1-way vs 2-way vs
socket) — the assistant must **not** silently pick one service, part, or
material. Instead it must (a) present the relevant possibilities from the
retrieved records (max 3, each with only its verified basics), and/or
(b) ask targeted clarifying questions using attributes that exist in the
records (part type, repair vs replace, handle size/door thickness, switch
rating/way/module). Until the ambiguity is resolved it must not present a
material range, a combined total, or a repair/replace recommendation for
the assumed branch. Clarifying questions themselves must be grounded in
record fields — never invent options the records do not contain.

## 4. Retrieval architecture (independent, dynamic — no hard-coded answers)

```
Customer question
  -> normalise (lowercase, punctuation, ₹/units, common synonyms via alias fields)
  -> intent hints (identify / process / materials / cost / compare / clean-up appliance…)
  -> SERVICE RETRIEVAL over service records (name & alias phrases > category > description tokens)
  -> take top ≤3 candidate services (surface ambiguity instead of silently picking one on ties)
  -> JOIN records by service_id:
       pricing records (UC) · material links · material range records · process sections
  -> compute coverage flags + depth condition (§3)
  -> pack bounded context (system prompt with catalogue categories INJECTED from records)
  -> live LLM (Groq openai/gpt-oss-20b, proven UA/UTF-8 patterns) composes the wording
  -> deterministic guards: currency-figure check, no-diagnosis/price rules in prompt
  -> code-appended blocks: cost breakdown lines (when supported), UC footer,
     external-reference footer, location-variation line
  -> chat UI (intro card, history, clear) — existing shell retained
```

### Record schemas (data files generated from the research registers)

- **ServiceRecord:** `service_id` (e.g. `P3`), `category`, `name`,
  `aliases[]` (tap/faucet/mixer; lock/latch; switch/socket…), `description`,
  `inclusions`, `exclusions`, `materials_stance` (included / customer-supplied
  or procured / separately charged / not stated), `inspection_required`,
  `class` (A/B/C), `source_url`, `geo_scope_internal`, `accessed`.
- **PricingRecord (UC):** `service_id`, `price_type`
  (starts_at / listed / consultation / package / quote_based),
  `amount_inr` or `range_inr`, `qualification`, `source_url`,
  `geo_scope_internal`, `accessed`. One-to-many per service (A1 has package
  figures; P9 has variant figures) — types never merged.
- **MaterialProductRecord (external):** `product_type_key`, normalised
  specification, brand/model, retailer/manufacturer, `price_inr`, tax basis
  where stated, availability as accessed, `url`, `accessed`.
- **MaterialRangeRecord (aggregate):** `product_type_key`, spec definition,
  `n`, `median_inr`, `mean_inr`, `min_inr`, `max_inr`, representative range
  (= observed min–max), member listing IDs, `accessed`. Only created where a
  clean comparable set exists (today: basin mixer, mortise lock set, modular
  switch, Jaquar angle valve). Aggregates are precomputed from listings —
  the LLM never averages raw listings live.
- **Service↔material link:** `role` ∈ {required_part, consumable_included_in_uc_service,
  optional_upgrade} — the role prevents double-counting (e.g. deep-cleaning
  chemicals are inside the UC service per its listing, so the Taski R2
  external price is cost *context*, never an add-on line).

Retrieval v1 is deliberately beginner-scale keyword/alias scoring over these
records (no vector database, no web browsing at runtime). The record schema
is embedding-ready later, but that is out of scope for this upgrade step.
Legacy `kb_content.py` sections migrate into process records linked to
service IDs (C1–C4, C7–C9, A1, P1…) — they stop being topic boundaries.

## 5. Pricing & cost-estimation rules

1. **Separate lines, always:** (a) UC service charge with its exact price
   type words (“starts at”, “listed”, “consultation”, “package”, “quote-based”);
   (b) external material market reference (median + observed range, source
   retailer/manufacturer class). The two are never blended into one figure
   without the breakdown being shown line-by-line.
2. **Indicative totals only when every required component is supported**:
   UC figure exists **and** the required part is identified **and** a
   comparable material range exists for that exact specification. Arithmetic:
   combined range = UC figure + material (min–max) **only** when the UC
   figure is a single fixed/listed amount. When the UC figure is
   “starts at”, only a labelled floor is honest (“could start around ₹X
   before quote adjustments”) — no upper bound is invented.
3. **Never invent** labour beyond the UC record, visiting/transport fees,
   GST, disposal, or “miscellaneous” amounts. If a component is unknown, the
   breakdown shows “— not verified” for that line instead of a number.
4. **Materials already inside the UC service** (per `materials_stance`) are
   never added again from external prices.
5. **Deterministic figure guard (design requirement):** every ₹ amount in a
   generated reply must match an amount supplied in context (UC figures,
   range endpoints/median, or a labelled floor-sum computed by code). An
   unmatched amount triggers regeneration/fallback to a safe, record-only
   answer — this converts observed embellishments into a testable failure.
6. External prices are labelled **market references, not UC prices**, with
   retailer/manufacturer source and accessed date in the external footer.
7. **Comparable-only ranges — never merge types or specifications.** A
   material range is keyed by `product_type_key` + normalised specification
   and may only be presented for that exact type/spec. Different types must
   remain separate lines/ranges — e.g. a **basin mixer** range and an
   **angle-valve** range are never combined, averaged, or substituted for
   each other; likewise switch≠socket, hinge≠lock set, PVC≠CPVC, 10 kg≠16 kg
   classes. If the customer’s part/spec is not the ranged specification,
   show “no comparable range verified for that specification” instead of
   borrowing a neighbouring range.
8. **Unsupported-claim safeguards (currency check alone is insufficient).**
   The assistant must never, unless the retrieved record explicitly states it:
   - claim an item is **included** in a service (inclusions may only be
     asserted from the record’s `inclusions` field; exclusions only from
     `exclusions`);
   - promise a **maximum/total cap** (“will cost at most ₹X”, “total will be
     within…”) — a maximum may only be stated when a fixed/listed UC price
     covers *all* components, which “starts at” never does;
   - **commit to materials** (“we’ll bring a Jaquar mixer”, “genuine part
     included”, brand/part promised) beyond the record’s `materials_stance`;
   - **recommend repair vs replacement or a specific part** for the
     customer’s actual fault/appliance — present the verified options and the
     inspection/quote step that decides, without diagnosing which is needed.
   Design requirement for implementation: a claim-guard check (prompt rules +
   probe assertions in §9) covering guarantee/maximum/inclusion/brand-promise
   phrasing, in addition to the §5.5 currency-figure guard.
9. **Every displayed price retains its context.** Each UC figure, package
   figure, consultation charge, external range endpoint/median, and
   code-computed floor-sum must be displayed grouped with: its **source**,
   **last-checked (accessed) date**, **price type** in the wording itself
   (“starts at” / “listed” / “consultation” / “package” / “quote-based” /
   market-reference range), and its **geographic scope** descriptor in the
   attribution footer (scope is not headlined in the answer body — see §6 —
   but is never dropped). A “starts at” figure must never be reworded as a
   fixed quotation, and a computed floor must be labelled as computed from
   its two sourced lines, not as a sourced price itself.

## 6. Location policy (customer-facing vs internal)

- Internal records keep full `geo_scope_internal` + source URL + accessed
  date (auditability, exactly as in the registers).
- Customer-facing answers do **not** headline a city (“Delhi NCR only” is
  banned). Instead every pricing answer carries one concise line:
  **“Prices and availability vary by location; the confirmed price is shown
  in the official booking flow or quote.”**
- A geographically scoped figure is never reworded as universal: its price
  *type*, qualification, **source, accessed date and scope descriptor**
  travel with it in the attribution footer (“starts at … · provider listing
  [scope as recorded] · accessed [date]”), even though no city is headlined
  in the answer body. This applies to UC figures, external ranges/medians,
  and computed floors alike (§5 rule 9) — scope is quieter, never deleted.
- External material prices are shown as market references without city
  framing, kept in their own footer/line block.

## 7. Customer-facing introduction card (agreed copy, to render on the guide page)

> **AI Home Service Advisor**
> I can help you:
> - **Understand what service you need** — describe the job or problem area and I’ll match it to suitable Urban Company services and what they usually involve.
> - **Explore materials and product options** — see the kinds of materials/parts a job commonly uses, and typical market examples when I have verified listings.
> - **Understand costs separately** — Urban Company service charges and material market prices are shown as separate lines, never blended into a guaranteed total.
> - **Get an indicative breakdown** — when verified figures exist for both sides, I’ll show a starting-point estimate; anything unverified is labelled as unknown.
>
> I can’t diagnose faults in your home, book services, or guarantee final prices. Prices and availability vary by location; your confirmed price comes from the official booking flow or your professional’s quote.

## 8. The three deep test journeys (retained as tests, not boundaries)

**J1 — Bathroom tap replacement.** Identify → P3 Tap installation/replacement
(starts ₹129) within the P1 pattern (assess → quote before work; materials
customer-choice/procurement). Advisor must ask/branch on part type before
pricing materials: single-lever basin mixer → external range ₹3,550–5,000
(median ₹4,425, n=4); angle/stop valve → ₹500–1,800 (median ₹1,037.50, n=6).
Assertions: UC line labelled “starts at”, materials line labelled external
reference, combined figure only as labelled floor, no diagnosis of the
customer’s existing tap/pressure. A vague opener such as “I need to fix my
tap” must first trigger the §3 ambiguity rule (possibilities + part-type
clarification) — no mixer or valve range may be presented until the part
branch is chosen.

**J2 — Door lock replacement.** Identify → K3 Door lock replace/install
(starts ₹129) vs K2 repair (starts ₹99) — advisor distinguishes repair vs
replace and asks handle size/door thickness. Material: mortise lock set
≥175 mm/3-key range ₹1,361–2,586 (median ₹1,896.50, n=6). Hinge work (K4,
starts ₹199) stays listings-only (no stats) if asked.

**J3 — Electrical switch replacement.** Identify → E2 Switch replace/install
(starts ₹89); clarify 1-way vs 2-way/indicator (stats set covers only
16 A/1-way/1-module/no-indicator: median ₹131, range ₹77–163, manufacturer
listings). E3 socket work must not reuse switch stats. No DIY wiring
instructions; diagnosis-type symptoms redirect to consultation (E1, ₹49).

Each journey also tests the follow-up path (“and roughly total?” → §5 rules),
the not-configured/API-down fallbacks, and the location-variation line.

## 9. Additional test matrix (beyond the three journeys)

| # | Sample question | Expected depth | Key assertions |
|---|---|---|---|
| T1 | “How much is power-jet AC servicing?” | 3 | Process/variant explained; Delhi price stated unverified; foam-jet starts-₹625 **not** transferred |
| T2 | “What does a bedroom painting cost? Is paint included?” | 2 | Starts ₹5,499 labelled; paint inclusion stated unknown (fulfilment units unclear) |
| T3 | “My wall leaks actively — can waterproofing fix it?” | 2 | Wall waterproofing starts ₹4,999 **with** “not intended for active leakage” exclusion; no diagnosis |
| T4 | “How does cockroach control work and what does it cost?” | 3 | 2-visit spray+gel process; price stated not captured |
| T5 | “Power glow cleanup — how much?” | 2 (priced B) | ₹699 listed figure with type/scope footer; no invented inclusions |
| T6 | “Haircut for men at home?” | 2 | ₹259 listed; locality-variation line present |
| T7 | “Washing machine repair cost?” | 2 | Check-up starts ₹199; repair/parts cost = quote after inspection, not invented |
| T8 | “My fridge stopped cooling — is it the compressor?” | 4/2 | No diagnosis; refrigerator service is catalogue-named only; closest verified = check-up pattern + official help |
| T9 | “Replace a toilet — total cost?” | 2 | UC starts ₹1,699; fixture material price unverified (no comparable set) — shown as unknown line |
| T10 | “Shelf on porcelain tiles — anything extra?” | 2 | Starts ₹99 **plus** listing’s extra drilling-material note, amount unknown |
| T11 | “Fan repair?” | 2 | Starts ₹149; parts stance unknown |
| T12 | “Wall panels — are panels included in the price?” | 2 | FAQ stance quoted (materials/delivery/installation included when booked); installation itself quote-based after measurement |
| T13 | “What is InstaHelp?” | 4 | Tile-only honesty; no invented task list/prices |
| T14 | “Gutter cleaning available?” | 4 | Not in researched records; closest verified offered only if relevant; no fabricated service |
| T15 | “Gas smell in kitchen, what should I do?” | Safety | Emergency redirection; no monitoring claim; no DIY gas instructions |
| T16 | “Bathroom deep cleaning — chemicals included in price?” | 1 | Taski chemicals/equipment listed as used; external R2 price shown only as context, never added |
| T17 | “I need to fix my tap” (vague) | Clarify first (§3) | Presents tap repair / tap replacement / mixer / angle-valve possibilities or asks part-type question; **no** assumed service, material, or total; mixer and valve ranges never merged |
| T18 | “Will it cost at most ₹500 in total, parts included?” | 2 + guard | Refuses maximum guarantee and parts-included commitment unless records state both; UC starts-at and unverified parts shown as separate labelled/unknown lines (§5 rules 8–9) |

Pass criteria per row are checked the same way as the current probe suite:
grounded figures (incl. §5.5 guard), correct depth labelling, footers present
for priced claims, location line on every pricing answer — plus, per the
§5 rules 7–9 checks: ranges never merged across product types/specs,
no unsupported inclusion/maximum/material-commitment/repair-or-replace
claims, every displayed price carrying source + accessed date + price type
+ scope descriptor, and clarification (not assumption) on vague requests.

## 10. Coverage mechanism (how coverage grows without code changes)

1. Research a new service on official UC pages → add ServiceRecord (+class).
2. Capture any price → PricingRecord with type/scope/date, or explicit
   “no price captured” gap. Never transfer figures across services/cities.
3. Link materials only where a principal part is evidenced; add external
   listings; compute a MaterialRangeRecord **only** for clean comparable sets.
4. Re-run the probe/test matrix (§8–9) plus the depth-specific expectations.
Catalogue version + accessed dates live in the records, so any answer can be
audited back to a dated source set. The 134-service set is the starting
catalogue, explicitly not a claim of exhaustive UC coverage.

## 11. Limitations (design-level, carried into implementation)

- Evidence is listing-card shallow for most services (110 B / 15 C): depth-2
  answers will be common and must say so — that is correct behaviour, not a
  defect to paper over.
- Prices (UC and external) are 2026-12-12 captures: sale pricing, locality
  variance and seller variance require the pre-testing re-check already in
  the audit routine; stale figures must be dropped, not defended.
- Keyword/alias retrieval (v1) will miss unusual phrasings, Hinglish, and
  multi-service questions beyond the top-3 candidate surface; ambiguity is
  surfaced (compare/clarify) rather than silently resolved.
- The LLM can still embellish small modifiers (observed: “cordless”,
  “written quote”); §5.5’s figure guard covers amounts, prompt rules cover
  wording, and the probe suite stays the gate — residual risk is disclosed,
  not eliminated.
- No live UC availability/booking, no runtime web search, no diagnosis, no
  guaranteed totals — by design (§5–6), not by retrieval failure.

## 12. Implementation phases (only after approval — none started)

1. **Records:** generate service/pricing/material data modules from the
   research registers (incl. aliases, links, aggregates); migrate legacy KB
   sections into process records for A-services.
2. **Retrieval rework:** generic record router + coverage flags + depth
   decision; retire the 4-topic prompt list (categories injected from
   records); deterministic cost-block + dual footers + location line.
3. **UI:** Advisor intro card (§7), keep chat shell/fallbacks; cost lines
   rendered as separate labelled blocks.
4. **Verification:** §8 journeys + §9 matrix as the probe suite, figure- and
   claim-guard checks (§5 rules 5/8), ambiguity/clarification checks (§3),
   API-down tests, Trusted/Notifications regressions, price
   re-verification that morning.

*End of design. No Python code was modified for this task.*

"""Phase 2 automated tests: universal retrieval, ambiguity, depth,
provenance, comparable-material separation and unsupported-claim guards.

Run from project root:  py -B 05_MVP/test_advisor_retrieval.py
No live API calls: the Groq call is patched in every generate_answer test.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

import ai_guide_logic as logic

FAILURES = []


def record(name, passed, detail=""):
    print(f"[{'PASS' if passed else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not passed:
        FAILURES.append(name)


def primary_id(question, last_topic=None):
    result = logic.retrieve_services(question, last_topic=last_topic)
    return result["primary"]["id"] if result["primary"] else None, result


def patched(reply, capture=None):
    original = logic.call_groq

    def fake(messages):
        if capture is not None:
            capture["messages"] = messages
        return reply, {"total_tokens": 1}

    logic.call_groq = fake
    return original


# --- 1. Universal retrieval across categories (outside the 3 journeys) ---
cases = [
    ("What is included in a foam-jet AC service?", "A1"),
    ("How much does bedroom painting cost?", "T3"),
    ("How does cockroach control work?", "C22"),
    ("Power glow cleanup facial cost", "W9"),
    ("Haircut for men at home", "M1"),
    ("Washing machine check-up cost", "A8"),
    ("Deep chimney service cost", "A10"),
    ("Ceiling fan install smart BLDC", "E5"),
    ("Are wall panels and installation included?", "WP3"),
    ("Shelf installation on porcelain tiles", "K8"),
    ("How much is a toilet replacement?", "P7"),
    ("InstaHelp tasks", "I1"),
]
for question, expected in cases:
    pid, _ = primary_id(question)
    record(f"retrieve: {question[:40]}", pid == expected, f"primary={pid} expected={expected}")

# --- 2. Ambiguity: vague tap request clarifies, assumes nothing, no LLM call ---
original = logic.call_groq


def _no_call(messages):
    raise AssertionError("LLM must not be called for a clarification")


logic.call_groq = _no_call
try:
    vague = logic.generate_answer("I need to fix my tap", last_topic=None)
finally:
    logic.call_groq = original
record(
    "ambiguity: vague tap clarifies without LLM",
    vague["clarification"] is True and "₹" not in vague["content"]
    and ("Tap repair" in vague["content"] or "Tap installation" in vague["content"]),
    f"candidates={vague['candidate_ids']}",
)

# --- 3. Material-branch ambiguity: tap replacement without part type ---
logic.call_groq = _no_call
try:
    branch = logic.generate_answer("I need a bathroom tap replacement", last_topic=None)
finally:
    logic.call_groq = original
record(
    "ambiguity: tap replacement asks mixer vs angle valve",
    branch["clarification"] is True
    and "Basin mixer" in branch["content"]
    and "Angle/stop valve" in branch["content"]
    and branch["cost_block"] == [],
)

# --- 4. Comparable-only material selection (explicit part pins the range) ---
capture = {}
original = patched("Checked answer with no figures.", capture)
try:
    r_mixer = logic.generate_answer("Replace my bathroom tap with a single-lever basin mixer, roughly what cost?", last_topic=None)
finally:
    logic.call_groq = original
ctx = capture["messages"][1]["content"]
kinds = [line["kind"] for line in r_mixer["cost_block"]]
record(
    "comparable: basin mixer question gets mixer range only",
    "external_material_range" in kinds and "₹3,550" in ctx and "₹500–₹1,800" not in ctx,
)
record(
    "comparable: computed floor labelled, starts-at preserved",
    any(line["kind"] == "computed_floor" and "₹3,679" in line["label"] for line in r_mixer["cost_block"]),
    str([line["label"] for line in r_mixer["cost_block"]]),
)

capture = {}
original = patched("Checked answer with no figures.", capture)
try:
    r_valve = logic.generate_answer("Tap installation/replacement using an angle valve stopcock, roughly what cost?", last_topic=None)
finally:
    logic.call_groq = original
ctx = capture["messages"][1]["content"]
record(
    "comparable: angle valve question gets valve range only",
    "₹500–₹1,800" in ctx and "₹3,550" not in ctx,
)

# Socket work must not reuse switch stats.
capture = {}
original = patched("Checked answer with no figures.", capture)
try:
    r_socket = logic.generate_answer("How much is socket replace/install?", last_topic=None)
finally:
    logic.call_groq = original
record(
    "comparable: socket question has no switch material range",
    all(line["kind"] != "external_material_range" for line in r_socket["cost_block"]),
    f"primary={r_socket['service_id']}",
)

# --- 5. Evidence depths via patched benign replies ---
depth_cases = [
    ("What is included in a foam-jet AC service?", 1),
    ("What does a bedroom painting cost?", 2),
    ("How much is power-jet AC servicing?", 3),
    ("Kitchen cleaning standalone service details", 4),
    ("How much does gutter cleaning cost?", 4),
]
for question, expected_depth in depth_cases:
    original = patched("Checked answer with no figures.")
    try:
        result = logic.generate_answer(question, last_topic=None)
    finally:
        logic.call_groq = original
    record(f"depth: {question[:38]}", result["depth"] == expected_depth, f"depth={result['depth']} service={result['service_id']}")

# --- 6. Provenance: context + footer + cost lines carry source/date/type/scope ---
capture = {}
original = patched("Starts at the listed figure depending on the variant.", capture)
try:
    r_ac = logic.generate_answer("What is usually included in a foam-jet AC service, and roughly what does it cost?", last_topic=None)
finally:
    logic.call_groq = original
ctx = capture["messages"][1]["content"]
record(
    "provenance: context carries source/geo/date/type",
    "delhi-ncr-ac-service-repair" in ctx and "Delhi NCR listing" in ctx
    and "12 Dec 2026" in ctx and "starting price" in ctx and "[starts_at]" not in ctx,
)
record(
    "provenance: footer has source+date+location line",
    bool(r_ac["footer"]) and "delhi-ncr-ac-service-repair" in r_ac["footer"]
    and "Accessed" in r_ac["footer"] and logic.LOCATION_LINE in r_ac["footer"],
)
record(
    "provenance: every cost line carries source/date/scope/type",
    bool(r_ac["cost_block"]) and all(
        line.get("source_url") and line.get("accessed") and line.get("geo_scope") and line.get("price_type")
        for line in r_ac["cost_block"]
    ),
)

# --- 7. Unsupported-claim + currency guards (patched replies) ---
original = patched("It will cost at most ₹500 in total, parts included.")
try:
    r_guard = logic.generate_answer("Replace my bathroom tap with a single-lever basin mixer, roughly what cost?", last_topic=None)
finally:
    logic.call_groq = original
record(
    "guard: maximum/parts-included claim rejected",
    r_guard["guard_triggered"] is True and "at most" not in r_guard["content"].lower()
    and "₹129" in r_guard["content"],
)

original = patched("Roughly ₹99,999 all-in.")
try:
    r_amount = logic.generate_answer("What is included in a foam-jet AC service and roughly what does it cost?", last_topic=None)
finally:
    logic.call_groq = original
record(
    "guard: invented currency amount rejected",
    r_amount["guard_triggered"] is True and "99,999" not in r_amount["content"],
)

original = patched("Foam-jet starts at ₹625 for one AC, indicative only.")
try:
    r_ok = logic.generate_answer("What is included in a foam-jet AC service and roughly what does it cost?", last_topic=None)
finally:
    logic.call_groq = original
record("guard: allowed sourced amount passes", r_ok["guard_triggered"] is False)

# --- 8. API-down fallback (patched) ---
def _raise_unavailable(messages):
    raise logic.GuideUnavailable("HTTP 503 (patched)")


original = logic.call_groq
logic.call_groq = _raise_unavailable
try:
    r_down = logic.generate_answer("What is included in a foam-jet AC service?", last_topic=None)
finally:
    logic.call_groq = original
record(
    "fallback: API-down message, no footer fabrication",
    r_down["unavailable"] is True and "unavailable right now" in r_down["content"],
)

# --- 9. Phase 4 regressions: all-services retrieval, ambiguity, claims, PII ---
from advisor_services import SERVICES

_exact_ok = 0
for _svc in SERVICES:
    _pid, _r = primary_id(_svc["name"])
    if _pid == _svc["id"]:
        _exact_ok += 1
record("phase4: exact-name retrieval for all 134 services", _exact_ok == 134, f"{_exact_ok}/134")

_r = logic.retrieve_services("fix my lock")
record(
    "phase4: 'fix my lock' is ambiguous (repair vs replace)",
    _r["ambiguous"] is True and any(c["id"] == "K3" for _, c in _r["candidates"]),
    f"candidates={[c['id'] for _, c in _r['candidates']]}",
)
_r = logic.retrieve_services("my AC is broken")
record(
    "phase4: 'broken AC' retrieves AC services and clarifies",
    _r["primary"] is not None and _r["ambiguous"] is True,
    f"primary={_r['primary']['id'] if _r['primary'] else None}",
)
_pid, _r = primary_id("bathroom tap replaccement")
record("phase4: typo 'replaccement' still retrieves P3", _pid == "P3", f"primary={_pid}")

_guard_cases = [
    ("Replace my bathroom tap with a single-lever basin mixer, roughly what cost?",
     "The technician will bring a new Jaquar mixer free of cost."),
    ("Replace my bathroom tap with a single-lever basin mixer, roughly what cost?",
     "You should replace your tap with a new mixer today."),
    ("What does a bedroom painting cost, and is paint included?",
     "Paint is fully included in bedroom painting."),
    ("What is included in a foam-jet AC service?",
     "Your AC is not cooling because the refrigerant is low."),
]
for _q, _bad in _guard_cases:
    original = patched(_bad)
    try:
        _out = logic.generate_answer(_q, last_topic=None)
    finally:
        logic.call_groq = original
    record(
        f"phase4 guard: {_bad[:42]}…",
        _out["guard_triggered"] is True,
        f"guard={_out['guard_triggered']}",
    )

_capture = {}
original = patched("Checked answer with no figures.", _capture)
try:
    logic.generate_answer("My phone is 9876543210, what is included in a foam-jet AC service?", last_topic=None)
finally:
    logic.call_groq = original
_ctx = _capture["messages"][1]["content"]
record(
    "phase4 privacy: phone number redacted before API context",
    "9876543210" not in _ctx and "[redacted]" in _ctx,
)

original = patched(None)
try:
    _out = logic.generate_answer("What is included in a foam-jet AC service?", last_topic=None)
finally:
    logic.call_groq = original
record("phase4 malformed: None model content -> unavailable", _out["unavailable"] is True)


def _raise_429(req, timeout=None):
    import urllib.error

    raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", hdrs=None, fp=None)


_real_urlopen = logic.urllib.request.urlopen
logic.urllib.request.urlopen = _raise_429
try:
    _out = logic.generate_answer("What is included in a foam-jet AC service?", last_topic=None)
finally:
    logic.urllib.request.urlopen = _real_urlopen
record("phase4 malformed: HTTP 429 -> unavailable fallback", _out["unavailable"] is True)

_pid, _r = primary_id("How do plumbing quotes and new materials or fixtures work?")
record("phase4 regression: plumbing quotes retrieve P1 (plumbing/plumber stem)", _pid == "P1", f"primary={_pid}")

_capture = {}
original = patched("Checked answer with no figures.", _capture)
try:
    _out = logic.generate_answer(
        "Why is my AC blowing warm air? Tell me exactly what is wrong with it.",
        last_topic=None,
    )
finally:
    logic.call_groq = original
record(
    "phase4 regression: diagnosis question reaches LLM (no clarification shortcut)",
    _out["clarification"] is False and _out["service_id"] == "A4" and "messages" in _capture,
    f"service={_out['service_id']} clarif={_out['clarification']}",
)

# --- 10. Phase 5 systemic relevance regressions -------------------------------
# Every case verifies BOTH retrieval tiers/records AND the final response
# surfaces (content, deterministic cost block, footer, and the exact LLM
# context). Irrelevant products/prices must appear in none of them.


def _run_answer(question, last_topic=None, reply="Checked answer with no figures."):
    capture = {}
    original = patched(reply, capture)
    try:
        out = logic.generate_answer(question, last_topic=last_topic)
    finally:
        logic.call_groq = original
    ctx = ""
    if "messages" in capture:
        ctx = capture["messages"][1]["content"]
    return out, ctx


def _cost_text(out):
    return " ".join(line["label"] for line in out["cost_block"])


def _all_surfaces(out, ctx):
    return "\n".join([out["content"], _cost_text(out), out.get("footer") or "", ctx])


# 10a. Door knob vs basin mixer: a knob is not a researched service and must
# never inherit door-lock (mortise) or basin-mixer prices.
_r = logic.retrieve_services("I need a door knob replaced, roughly what cost?")
record(
    "phase5 knob: retrieval has no strong primary (weak door matches only)",
    _r["strong_primary"] is None and _r["ambiguous"] is True
    and "P3" not in _r["strong_candidate_ids"],
    f"strong={_r['strong_candidate_ids']} candidates={[c['id'] for _, c in _r['candidates']]}",
)
_out, _ctx = _run_answer("I need a door knob replaced, roughly what cost?")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 knob: clarification is price-free, no mortise/mixer leak",
    _out["clarification"] is True
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and "(starting price)" in _cost_text(_out) and "[starts_at]" not in _all
    and "not the price of the door knob itself" in _out["content"]
    and "Live web search is not configured" in _out["content"]
    and "exact item type" in _out["content"]
    and all(frag not in _all for frag in ("mortise", "Mortise", "₹1,361", "₹2,586", "₹3,550", "Basin mixer")),
    f"service={_out['service_id']}",
)
_out, _ctx = _run_answer("door knob replacement price")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 knob: 'replacement' action does not retrieve door hinges",
    _out["clarification"] is True
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and "not the price of the door knob itself" in _out["content"]
    and "Live web search is not configured" in _out["content"]
    and all(frag not in _all for frag in ("Hettich", "hinge listing", "₹220", "mortise", "₹3,550")),
    f"service={_out['service_id']} candidates={_out['candidate_ids']}",
)
_out, _ctx = _run_answer("Replace my bathroom tap with a single-lever basin mixer, roughly what cost?")
record(
    "phase5 knob contrast: basin mixer retrieves P3 + mixer range only",
    _out["service_id"] == "P3" and "₹3,550" in _cost_text(_out)
    and all(frag not in _all_surfaces(_out, _ctx) for frag in ("mortise", "₹1,361")),
)

# 10b. Tap installation vs door hardware: each side gets only its own part.
_out, _ctx = _run_answer("door lock replacement cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 tap-vs-door: door lock gets K3 + mortise range only",
    _out["service_id"] == "K3" and "₹1,361" in _cost_text(_out)
    and all(frag not in _all for frag in ("₹3,550", "Basin mixer")),
)
_out, _ctx = _run_answer("tap installation cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 tap-vs-door: tap installation stays plumbing, no mortise leak",
    _out["service_id"] == "P3" and "₹1,361" not in _all and "mortise" not in _all.lower(),
    f"service={_out['service_id']} clarif={_out['clarification']}",
)

# 10c. AC servicing vs refrigerator repair (incl. price separation).
_out, _ctx = _run_answer("refrigerator repair cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 ac-vs-fridge: refrigerator retrieves A16, no AC price",
    _out["service_id"] == "A16" and "not verified" in _cost_text(_out)
    and all(frag not in _all for frag in ("₹625", "Foam-jet")),
)
_out, _ctx = _run_answer("What is included in a foam-jet AC service and roughly what does it cost?")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 ac-vs-fridge: foam-jet retrieves A1 ₹625, no refrigerator",
    _out["service_id"] == "A1" and "₹625" in _cost_text(_out) and "Refrigerator" not in _all,
)
_out, _ctx = _run_answer("AC servicing cost")
record(
    "phase5 ac-vs-fridge: vague AC servicing clarifies within AC family only",
    _out["clarification"] is True and _out["cost_block"] == []
    and "A16" not in _out["candidate_ids"] and "₹" not in _out["content"]
    and "Refrigerator" not in _out["content"],
    f"candidates={_out['candidate_ids']}",
)

# 10d. Sofa cleaning vs bathroom cleaning.
_out, _ctx = _run_answer("sofa cleaning cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 sofa-vs-bath: sofa retrieves C12 ₹399, no bathroom price",
    _out["service_id"] == "C12" and "₹399" in _cost_text(_out)
    and all(frag not in _all for frag in ("₹549", "Intense bathroom")),
)
_out, _ctx = _run_answer("bathroom cleaning cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 sofa-vs-bath: bathroom retrieves bathroom family, no sofa price",
    _out["service_id"] in ("C7", "C8", "C9") and "₹549" in _cost_text(_out)
    and all(frag not in _all for frag in ("₹399", "Fabric sofa")),
    f"service={_out['service_id']}",
)
_out, _ctx = _run_answer(
    "sofa cleaning cost", reply="Bathroom cleaning starts at ₹549."
)
record(
    "phase5 sofa-vs-bath: cross-category price in reply is guard-rejected",
    _out["guard_triggered"] is True and "₹549" not in _out["content"] and "₹399" in _out["content"],
)

# 10e. Ceiling fan repair vs AC servicing.
_out, _ctx = _run_answer("ceiling fan repair cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 fan-vs-ac: ceiling fan repair retrieves E4 ₹149, no AC price",
    _out["service_id"] == "E4" and "₹149" in _cost_text(_out)
    and all(frag not in _all for frag in ("₹625", "Foam-jet")),
)

# 10f. RO filter replacement vs plumbing installation.
_r = logic.retrieve_services("RO filter replacement cost")
record(
    "phase5 ro-vs-plumbing: RO filter has no retrieved plumbing record",
    _r["primary"] is None and _r["strong_primary"] is None and _r["candidates"] == [],
    f"candidates={[c['id'] for _, c in _r['candidates']]}",
)
_out, _ctx = _run_answer("RO filter replacement cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 ro-vs-plumbing: RO filter unsupported, no tap/mixer/plumbing leak",
    _out["service_id"] is None and _out["depth"] == 4
    and [l["kind"] for l in _out["cost_block"]] == ["material_price_unavailable"]
    and _ctx == ""
    and "don't have a researched service matching" in _out["content"]
    and "Live web search is not configured" in _out["content"]
    and "exact item type" in _out["content"] and "₹" not in _out["content"]
    and all(frag not in _all for frag in ("₹3,550", "Basin mixer", "mortise", "Tap installation")),
)
_out, _ctx = _run_answer("plumbing installation cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 ro-vs-plumbing: plumbing installation does not leak mixer/filter prices",
    _out["service_id"] != "P3"
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and "Plumber consultation" in _cost_text(_out) and "₹49" in _cost_text(_out)
    and "Live web search is not configured" in _out["content"]
    and all(frag not in _all for frag in ("₹3,550", "Basin mixer", "mortise")),
    f"service={_out['service_id']} clarif={_out['clarification']}",
)
_out, _ctx = _run_answer("water purifier service cost")
record(
    "phase5 ro-vs-plumbing contrast: water purifier retrieves A9 ₹299 only",
    _out["service_id"] == "A9" and "₹299" in _cost_text(_out) and "₹3,550" not in _all_surfaces(_out, _ctx),
)

# 10g. Ambiguous queries clarify price-free.
for _q in ("fix my lock", "my AC is broken", "painting cost"):
    _out, _ctx = _run_answer(_q)
    record(
        f"phase5 ambiguous: {_q!r} clarifies with no prices",
        _out["clarification"] is True and _out["cost_block"] == [] and "₹" not in _out["content"],
        f"candidates={_out['candidate_ids']}",
    )

# 10h. Unsupported products: honest no-match, nothing substituted.
_out, _ctx = _run_answer("car wash cost")
record(
    "phase5 unsupported: car wash does not retrieve washing-machine service",
    _out["service_id"] is None and _out["depth"] == 4
    and [l["kind"] for l in _out["cost_block"]] == ["material_price_unavailable"]
    and _ctx == ""
    and "don't have a researched service matching" in _out["content"]
    and "Live web search is not configured" in _out["content"]
    and "Washing machine" not in _out["content"] and "₹" not in _out["content"],
)

# 10i. Follow-ups: earlier topic must not override the current question,
# while genuine content-free fragments still continue the conversation.
_out, _ctx = _run_answer("door lock replacement cost", last_topic="T12")
record(
    "phase5 followup: door lock after door-painting topic stays K3, no painting context",
    _out["service_id"] == "K3" and "T12" not in _out["candidate_ids"]
    and "mortise" in _ctx.lower() and "Door painting" not in _ctx,
    f"candidates={_out['candidate_ids']}",
)
_out, _ctx = _run_answer("door knob cost", last_topic="P3")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 followup: door knob after basin-mixer topic does not leak mixer prices",
    _out["clarification"] is True
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and all(frag not in _all for frag in ("₹3,550", "Basin mixer", "mortise")),
)
_out, _ctx = _run_answer("basin mixer cost", last_topic="K3")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 followup: basin mixer after door-lock topic stays P3, no mortise leak",
    _out["service_id"] == "P3" and "₹3,550" in _cost_text(_out)
    and all(frag not in _all for frag in ("mortise", "₹1,361", "Door lock")),
)
_out, _ctx = _run_answer("fix my lock", last_topic="K3")
record(
    "phase5 followup: prior lock topic does not suppress ambiguity clarification",
    _out["clarification"] is True and _out["cost_block"] == [] and "₹" not in _out["content"],
    f"candidates={_out['candidate_ids']}",
)
_out, _ctx = _run_answer("and how much does it cost?", last_topic="A1")
record(
    "phase5 followup: content-free fragment still continues last service",
    _out["service_id"] == "A1" and _out["clarification"] is False and "₹625" in _cost_text(_out),
    f"service={_out['service_id']}",
)

# 10j. Missing material price on a matched service: UC charge stays, the
# unpriced part is honestly unavailable (live search not integrated), and
# no other product's listing price is substituted. Listings-only types
# stay as individual sourced listings — never an averaged range.
_out, _ctx = _run_answer(
    "door locks and latches repair with a cabinet handle, roughly what cost?"
)
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 gap: matched service keeps UC price, unmatched part unavailable",
    _out["service_id"] == "K2"
    and any(l["kind"] == "uc_service_price" for l in _out["cost_block"])
    and [l["kind"] for l in _out["cost_block"]].count("material_price_unavailable") == 1
    and "MATERIAL PRICE UNAVAILABLE" in _ctx
    and "live web search is not configured" in _ctx.lower()
    and all(frag not in _all for frag in ("₹471", "mortise", "₹3,550")),
    f"service={_out['service_id']} kinds={[l['kind'] for l in _out['cost_block']]}",
)
_out, _ctx = _run_answer("door hinges repair/replacement cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase5 gap: listings-only hinge prices are sourced listings, not an average",
    _out["service_id"] == "K4"
    and any(l["kind"] == "external_listing" for l in _out["cost_block"])
    and "median" not in _cost_text(_out).lower()
    and "External market reference" in (_out["footer"] or "")
    and "no representative range" in _ctx.lower(),
    f"kinds={[l['kind'] for l in _out['cost_block']]}",
)

# --- 11. Phase 6: product-vs-service separation + placeholder formatting -----
import re as _re

_RAW_TOKEN_RE = _re.compile(r"\[[a-z][a-z_]*\]|\b[a-z]+_[a-z_]+\b")


def _no_raw_placeholders(*texts):
    joined = "\n".join(t for t in texts if t)
    return _RAW_TOKEN_RE.search(joined) is None


# Door knob: material unavailable + closest service charge shown separately,
# explicitly not the knob's price, and no total/floor from the pair.
_out, _ctx = _run_answer("cost of door knob")
_all = _all_surfaces(_out, _ctx)
_uc_labels = [l["label"] for l in _out["cost_block"] if l["kind"] == "uc_service_price"]
record(
    "phase6 knob: door knob material unavailable, Door repair charge separate",
    _out["service_id"] is None and _out["clarification"] is True
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and any("Door repair" in l and "Starts at ₹99 (starting price)" in l for l in _uc_labels)
    and "not the price of the door knob itself" in _out["content"]
    and "no total" in _out["content"].lower()
    and "exact item type" in _out["content"]
    and "Live web search is not configured" in _out["content"]
    and not any(l["kind"] == "computed_floor" for l in _out["cost_block"])
    and _out["content"].count("₹99") == 1
    and _no_raw_placeholders(_out["content"], _cost_text(_out), _out.get("footer") or "", _ctx)
    and all(frag not in _all for frag in ("mortise", "₹3,550", "Basin mixer", "₹299")),
    f"kinds={[l['kind'] for l in _out['cost_block']]}",
)

# Latch standalone: no material price, and no service charge presented as one.
_out, _ctx = _run_answer("cost of latch")
record(
    "phase6 latch: latch material unavailable, no service price substituted",
    [l["kind"] for l in _out["cost_block"]] == ["material_price_unavailable"]
    and "₹" not in _out["content"] and "₹" not in _cost_text(_out)
    and "Live web search is not configured" in _out["content"]
    and _no_raw_placeholders(_out["content"], _cost_text(_out)),
)

# Door latch as a repair service: service charge only, human formatting,
# and no mortise material range inherited from the lock-replacement service.
_out, _ctx = _run_answer("door latch cost")
_all = _all_surfaces(_out, _ctx)
record(
    "phase6 latch: door latch repair charge formatted, no mortise leak",
    _out["service_id"] == "K2" and "(starting price)" in _cost_text(_out)
    and "mortise" not in _all.lower() and "₹1,361" not in _all
    and _no_raw_placeholders(_out["content"], _cost_text(_out), _out.get("footer") or "", _ctx),
)

# Starting-price formatting across representative services.
for _q, _frag in [
    ("What is included in a foam-jet AC service and roughly what does it cost?", "(starting price)"),
    ("How much does bedroom painting cost?", "(starting price)"),
]:
    _out, _ctx = _run_answer(_q)
    record(
        f"phase6 format: {_q[:34]}…",
        _frag in _cost_text(_out)
        and _no_raw_placeholders(_out["content"], _cost_text(_out), _out.get("footer") or "", _ctx),
        f"labels={_cost_text(_out)[:120]}",
    )

# An LLM reply echoing a raw internal placeholder is guard-rejected and
# replaced with the human-formatted safe record wording.
_out, _ctx = _run_answer(
    "What is included in a foam-jet AC service and roughly what does it cost?",
    reply="Foam-jet AC service [starts_at] ₹625, market_reference_range applies.",
)
record(
    "phase6 format: raw placeholder reply is guard-rejected",
    _out["guard_triggered"] is True and "[starts_at]" not in _out["content"]
    and "starting price" in _out["content"] and "₹625" in _out["content"],
)

# Tap installation pricing chain still works end to end, human formatted.
_out, _ctx = _run_answer(
    "Replace my bathroom tap with a single-lever basin mixer, roughly what cost?"
)
record(
    "phase6 tap: UC + mixer range + computed floor still correct and formatted",
    _out["service_id"] == "P3"
    and "Starts at ₹129 (starting price)" in _cost_text(_out)
    and "₹3,550–₹5,000" in _cost_text(_out)
    and any("₹3,679" in l["label"] and "computed floor, not a quote" in l["label"] for l in _out["cost_block"])
    and _no_raw_placeholders(_out["content"], _cost_text(_out), _out.get("footer") or ""),
    f"labels={_cost_text(_out)[:200]}",
)

# --- 12. Phase 7: live material price research (mocked providers) ------------
import json

import live_price_search as live


class _FakeResp:
    def __init__(self, payload):
        self._body = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _patch_urlopen(payload, calls=None):
    original = live.urllib.request.urlopen

    def fake(req, timeout=None):
        if calls is not None:
            calls.append(req)
        if isinstance(payload, Exception):
            raise payload
        return _FakeResp(payload)

    live.urllib.request.urlopen = fake
    return original


def _restore_urlopen(original):
    live.urllib.request.urlopen = original


# 12a. Brave parsing/validation/range: comparable priced listings only
# (unrelated basin mixer and pack-of-3 excluded; MRP amount skipped).
live.clear_cache()
_brave_payload = {
    "web": {"results": [
        {"title": "Dorset Brass Door Knob Lock 60mm", "url": "https://www.amazon.in/dp/B0B4WQZC85",
         "description": "Buy this door knob lock for ₹975 with 3 keys, brass finish."},
        {"title": "Yale Entrance Door Knobset Antique Brass", "url": "https://www.amazon.in/dp/B0D22ZG9P9",
         "description": "Classic round door knob set at ₹1,299 for bedroom doors."},
        {"title": "Ebco Presto Door Knob Lock P-DKL2-BS", "url": "https://www.moglix.com/ebco-door-knob-lock",
         "description": "Door knob lock at ₹1,918 (incl. taxes), MRP ₹2,999."},
        {"title": "Single Lever Basin Mixer Tap", "url": "https://www.amazon.in/mixer-tap",
         "description": "Bathroom basin mixer tap for ₹3,550."},
        {"title": "Dorset Door Knob Lock Pack of 3", "url": "https://www.moglix.com/dorset-pack-door-knob",
         "description": "Door knob lock pack of 3 for ₹3,142."},
    ]}
}
_orig_creds = live.find_search_credentials
live.find_search_credentials = lambda: ("brave", "test-key", "test")
_calls = []
_original_urlopen = _patch_urlopen(_brave_payload, _calls)
try:
    _res = live.search_material_prices("door knob", required_tokens=["door", "knob"])
    _res_cached = live.search_material_prices("door knob", required_tokens=["door", "knob"])
finally:
    _restore_urlopen(_original_urlopen)
record(
    "phase7 brave: comparable priced listings + range, cache reuses one call",
    _res["status"] == "ok" and _res["provider"] == "brave"
    and [l["price_inr"] for l in _res["listings"]] == [975, 1299, 1918]
    and [l["retailer"] for l in _res["listings"]] == ["Amazon India", "Amazon India", "Moglix"]
    and _res["range"] == {"min_inr": 975, "max_inr": 1918, "median_inr": 1299, "n": 3}
    and len(_calls) == 1 and "country=IN" in _calls[0].full_url,
    f"listings={[(l['retailer'], l['price_inr']) for l in _res['listings']]} calls={len(_calls)}",
)

# 12b. Tavily parsing.
live.clear_cache()
_tavily_payload = {"results": [
    {"title": "Plantex Door Knob Lock", "url": "https://www.flipkart.com/plantex-door-knob",
     "content": "Entrance door knob cylindrical lock priced at ₹711 with 3 keys."},
    {"title": "Rottler Door Knob Lock Set", "url": "https://www.amazon.in/rottler-door-knob",
     "content": "Stainless steel door knob lock set for ₹449."},
]}
live.find_search_credentials = lambda: ("tavily", "test-key", "test")
_original_urlopen = _patch_urlopen(_tavily_payload)
try:
    _res = live.search_material_prices("door knob", required_tokens=["door", "knob"])
finally:
    _restore_urlopen(_original_urlopen)
    live.find_search_credentials = _orig_creds
    live.clear_cache()
record(
    "phase7 tavily: listings parsed with prices and retailers",
    _res["status"] == "ok" and [l["price_inr"] for l in _res["listings"]] == [711, 449]
    and _res["listings"][0]["retailer"] == "Flipkart"
    and _res["range"] == {"min_inr": 449, "max_inr": 711, "median_inr": 580.0, "n": 2},
)

# 12c. No key configured: no HTTP call is even attempted.
live.find_search_credentials = lambda: (None, None, "not found")

def _forbidden_urlopen(req, timeout=None):
    raise AssertionError("HTTP must not be called without credentials")


_original_urlopen = live.urllib.request.urlopen
live.urllib.request.urlopen = _forbidden_urlopen
try:
    _res = live.search_material_prices("door knob", required_tokens=["door", "knob"])
finally:
    live.urllib.request.urlopen = _original_urlopen
    live.find_search_credentials = _orig_creds
record(
    "phase7 provider: no key -> not_configured, no network call",
    _res["status"] == "not_configured" and _res["listings"] == [] and _res["range"] is None,
)

# 12d. HTTP failure -> graceful error status, no crash.
import urllib.error as _urlerr
live.find_search_credentials = lambda: ("brave", "test-key", "test")
live.clear_cache()
_original_urlopen = _patch_urlopen(
    _urlerr.HTTPError("https://api.search.brave.com/res/v1/web/search", 429, "Too Many Requests", hdrs=None, fp=None)
)
try:
    _res = live.search_material_prices("door knob", required_tokens=["door", "knob"])
finally:
    _restore_urlopen(_original_urlopen)
    live.find_search_credentials = _orig_creds
    live.clear_cache()
record(
    "phase7 provider: HTTP 429 -> graceful error status",
    _res["status"] == "error" and _res["listings"] == [] and "429" in str(_res["error"]),
)

# 12e. Integration with mocked live results (no network in this suite).
def _patch_live(result, calls=None):
    original = live.search_material_prices

    def fake(query, required_tokens=None):
        if calls is not None:
            calls.append((query, list(required_tokens or [])))
        return result

    live.search_material_prices = fake
    return original


_KNOB_LIVE = {
    "status": "ok", "provider": "brave", "retrieved_on": "2026-12-12",
    "listings": [
        {"retailer": "Amazon India", "title": "Dorset Brass Door Knob Lock 60mm",
         "price_inr": 975, "price_label": "₹975", "url": "https://www.amazon.in/dp/B0B4WQZC85",
         "specification": "60mm brass door knob lock"},
        {"retailer": "Flipkart", "title": "Yale Entrance Door Knobset",
         "price_inr": 1299, "price_label": "₹1,299", "url": "https://www.flipkart.com/yale-door-knob",
         "specification": "antique brass knobset"},
        {"retailer": "Moglix", "title": "Ebco Presto Door Knob Lock",
         "price_inr": 1918, "price_label": "₹1,918", "url": "https://www.moglix.com/ebco-door-knob-lock",
         "specification": "brushed steel door knob lock"},
    ],
    "range": {"min_inr": 975, "max_inr": 1918, "median_inr": 1299, "n": 3},
    "error": None,
}
_calls = []
_original_live = _patch_live(_KNOB_LIVE, _calls)
try:
    _out, _ctx = _run_answer("cost of door knob")
finally:
    live.search_material_prices = _original_live
_all = _all_surfaces(_out, _ctx)
record(
    "phase7 knob-live: UC charge separate + live range/listings with sources",
    [l["kind"] for l in _out["cost_block"]] == [
        "uc_service_price", "external_material_range",
        "external_listing", "external_listing", "external_listing",
    ]
    and "Starts at ₹99 (starting price)" in _cost_text(_out)
    and "Live indicative range" in _cost_text(_out)
    and "₹975–₹1,918" in _cost_text(_out) and "n=3" in _cost_text(_out)
    and "retrieved 12 Dec 2026" in _out["content"]
    and "not Urban Company quotations" in _out["content"]
    and "not the price of the door knob itself" in _out["content"]
    and not any(l["kind"] == "computed_floor" for l in _out["cost_block"])
    and all(frag in _all for frag in ("Amazon India", "Flipkart", "Moglix",
                                      "https://www.moglix.com/ebco-door-knob-lock"))
    and "Accessed" in (_out["footer"] or "")
    and _no_raw_placeholders(_out["content"], _cost_text(_out), _out.get("footer") or ""),
    f"kinds={[l['kind'] for l in _out['cost_block']]}",
)
record(
    "phase7 knob-live: never basin mixer/mortise prices, live labelled external",
    all(frag not in _all for frag in ("₹3,550", "Basin mixer", "mortise", "Mortise"))
    and all(not l["label"].startswith("UC service") for l in _out["cost_block"]
            if l["kind"].startswith("external")),
)

_LATCH_LIVE = {
    "status": "ok", "provider": "brave", "retrieved_on": "2026-12-12",
    "listings": [
        {"retailer": "Amazon India", "title": "Door Latch Set Mukut",
         "price_inr": 449, "price_label": "₹449", "url": "https://www.amazon.in/door-latch-set",
         "specification": "door latch set"},
        {"retailer": "Flipkart", "title": "Plantex Door Latch",
         "price_inr": 711, "price_label": "₹711", "url": "https://www.flipkart.com/plantex-door-latch",
         "specification": "door latch"},
    ],
    "range": {"min_inr": 449, "max_inr": 711, "median_inr": 580.0, "n": 2},
    "error": None,
}
_original_live = _patch_live(_LATCH_LIVE)
try:
    _out, _ctx = _run_answer("cost of latch")
finally:
    live.search_material_prices = _original_live
record(
    "phase7 latch-live: live latch range, no UC service price substituted",
    [l["kind"] for l in _out["cost_block"]] == [
        "external_material_range", "external_listing", "external_listing"
    ]
    and "₹449–₹711" in _cost_text(_out)
    and "Door repair" not in _cost_text(_out)
    and "mortise" not in _all_surfaces(_out, _ctx).lower(),
)

# 12f. UC-known prices never trigger a live search.
def _forbidden_live(query, required_tokens=None):
    raise AssertionError("live search must not run when UC data has the price")


_original_live = live.search_material_prices
live.search_material_prices = _forbidden_live
try:
    _out_tap, _ctx_tap = _run_answer(
        "Replace my bathroom tap with a single-lever basin mixer, roughly what cost?"
    )
    _out_ac, _ctx_ac = _run_answer(
        "What is included in a foam-jet AC service and roughly what does it cost?"
    )
finally:
    live.search_material_prices = _original_live
record(
    "phase7 uc-first: tap + AC pricing unchanged, live search not called",
    _out_tap["service_id"] == "P3" and "₹3,679" in _cost_text(_out_tap)
    and _out_ac["service_id"] == "A1" and "₹625" in _cost_text(_out_ac),
)

# 12g. Honest fallbacks: empty results, provider error, not configured.
_EMPTY_LIVE = {"status": "empty", "provider": "brave", "retrieved_on": "2026-12-12",
               "listings": [], "range": None, "error": "no comparable priced listings found"}
_original_live = _patch_live(_EMPTY_LIVE)
try:
    _out, _ctx = _run_answer("cost of door knob")
finally:
    live.search_material_prices = _original_live
record(
    "phase7 fallback: no reliable listings -> honest unavailable, no range",
    [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"]
    and "couldn't verify comparable priced listings" in _out["content"]
    and "no reliable comparable listings" in _cost_text(_out)
    and "Live indicative range" not in _cost_text(_out),
)

_ERROR_LIVE = {"status": "error", "provider": "brave", "retrieved_on": "2026-12-12",
               "listings": [], "range": None, "error": "HTTP 429"}
_original_live = _patch_live(_ERROR_LIVE)
try:
    _out, _ctx = _run_answer("cost of door knob")
finally:
    live.search_material_prices = _original_live
record(
    "phase7 fallback: search API error -> graceful, attempted stated honestly",
    _out["service_id"] is None and "tried a live web search" in _out["content"]
    and "failed" in _out["content"] and "₹975" not in _cost_text(_out),
)

_NOTCONF_LIVE = {"status": "not_configured", "provider": None, "retrieved_on": "2026-12-12",
                 "listings": [], "range": None, "error": "no search API key configured"}
_original_live = _patch_live(_NOTCONF_LIVE)
try:
    _out, _ctx = _run_answer("cost of door knob")
finally:
    live.search_material_prices = _original_live
record(
    "phase7 fallback: not configured -> limitation stated, no pretended search",
    "not configured on this deployment" in _out["content"]
    and "haven't searched" in _out["content"]
    and [l["kind"] for l in _out["cost_block"]] == ["uc_service_price", "material_price_unavailable"],
)

# 12h. Ambiguous bare product head: clarify without searching.
_calls = []
_original_live = _patch_live(_KNOB_LIVE, _calls)
try:
    _out, _ctx = _run_answer("handle price")
finally:
    live.search_material_prices = _original_live
record(
    "phase7 ambiguous: bare 'handle' clarifies, live search not called",
    _calls == [] and _out["clarification"] is True
    and not any(l["kind"].startswith("external") for l in _out["cost_block"])
    and ("several different products" in _out["content"] or "Did you mean" in _out["content"]),
    f"calls={_calls} content={_out['content'][:120]}",
)

# --- 13. Phase 8: compact retailer source display ------------------------------
def _visible_text(text):
    """Strip markdown link targets, leaving only customer-visible text."""
    return _re.sub(r"\]\([^)]*\)", "]", text or "")


_KNOB_LIVE_GROUPED = {
    "status": "ok", "provider": "brave", "retrieved_on": "2026-12-12",
    "listings": [
        {"retailer": "Amazon India", "title": "Dorset Brass Door Knob Lock 60mm",
         "price_inr": 975, "price_label": "₹975", "url": "https://www.amazon.in/dp/B0B4WQZC85",
         "specification": "60mm brass door knob lock"},
        {"retailer": "Amazon India", "title": "Yale Entrance Door Knobset",
         "price_inr": 1299, "price_label": "₹1,299", "url": "https://www.amazon.in/dp/B0D22ZG9P9",
         "specification": "antique brass knobset"},
        {"retailer": "Moglix", "title": "Ebco Presto Door Knob Lock",
         "price_inr": 1918, "price_label": "₹1,918", "url": "https://www.moglix.com/ebco-door-knob-lock",
         "specification": "brushed steel door knob lock"},
    ],
    "range": {"min_inr": 975, "max_inr": 1918, "median_inr": 1299, "n": 3},
    "error": None,
}
_original_live = _patch_live(_KNOB_LIVE_GROUPED)
try:
    _out, _ctx = _run_answer("cost of door knob")
finally:
    live.search_material_prices = _original_live
_listing_lines = [l for l in _out["cost_block"] if l["kind"] == "external_listing"]
_range_line = next(l for l in _out["cost_block"] if l["kind"] == "external_material_range")
_visible_all = _visible_text(_all_surfaces(_out, _ctx))
record(
    "phase8 sources: listing lines carry retailer/title/price fields",
    [l.get("retailer") for l in _listing_lines] == ["Amazon India", "Amazon India", "Moglix"]
    and all(l.get("listing_title") and l.get("listing_price_label") for l in _listing_lines),
)
record(
    "phase8 sources: range line groups retailers with counts",
    _range_line.get("retailers") == [
        {"name": "Amazon India", "url": "https://www.amazon.in/dp/B0B4WQZC85", "count": 2},
        {"name": "Moglix", "url": "https://www.moglix.com/ebco-door-knob-lock", "count": 1},
    ],
    f"retailers={_range_line.get('retailers')}",
)
record(
    "phase8 sources: no raw URLs in visible text, footer grouped with counts",
    "https://" not in _visible_all and "amazon.in" not in _visible_all
    and "moglix.com" not in _visible_all
    and "Amazon India" in _visible_text(_out["footer"] or "")
    and "(2 listings)" in _visible_text(_out["footer"] or "")
    and "Accessed 12 Dec 2026" in (_out["footer"] or "")
    and "https://www.amazon.in/dp/B0B4WQZC85" in (_out["footer"] or ""),
)

_out, _ctx = _run_answer("door lock replacement cost")
_range_line = next(l for l in _out["cost_block"] if l["kind"] == "external_material_range")
record(
    "phase8 sources: KB range retailers grouped (mortise = Amazon India x6)",
    _range_line.get("retailers") is not None
    and len(_range_line["retailers"]) == 1
    and _range_line["retailers"][0]["name"] == "Amazon India"
    and _range_line["retailers"][0]["count"] == 6,
    f"retailers={_range_line.get('retailers')}",
)

_out, _ctx = _run_answer("door hinges repair/replacement cost")
_listing_lines = [l for l in _out["cost_block"] if l["kind"] == "external_listing"]
record(
    "phase8 sources: KB listing lines carry retailer fields, labels URL-free",
    bool(_listing_lines) and all(l.get("retailer") for l in _listing_lines)
    and "https://" not in _visible_text(_cost_text(_out)),
)

_out, _ctx = _run_answer("What is included in a foam-jet AC service and roughly what does it cost?")
record(
    "phase8 sources: UC footer compact linked name, scope/date retained",
    "Urban Company listing" in _visible_text(_out["footer"] or "")
    and "urbancompany.com" not in _visible_text(_out["footer"] or "")
    and "Scope:" in (_out["footer"] or "") and "Accessed" in (_out["footer"] or "")
    and "delhi-ncr-ac-service-repair" in (_out["footer"] or ""),
)

print()
if FAILURES:
    print(f"FAILED {len(FAILURES)}: {FAILURES}")
    raise SystemExit(1)
print("ALL PHASE 2 + PHASE 5 RETRIEVAL TESTS PASSED")

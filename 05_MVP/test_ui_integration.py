"""End-to-end UI integration tests for the Urban Company Consumer Prototype (05_MVP).

Uses Streamlit's headless AppTest framework against 05_MVP/app.py.
Run from the project root:
    py -B 05_MVP/test_ui_integration.py
"""

import sys
from pathlib import Path

MVP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(MVP_DIR))

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

from streamlit.testing.v1 import AppTest

import ai_guide_logic as logic
import live_price_search
from templates import CATEGORIES as DN_CATEGORIES, NOTIFICATION_TEMPLATES

APP_PATH = str(MVP_DIR / "app.py")
FAILURES = []


def record(name, passed, detail=""):
    print(f"[{'PASS' if passed else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not passed:
        FAILURES.append(name)


def all_text(at):
    """Collect visible text across common Streamlit element lists for assertions."""
    chunks = []
    for attr in (
        "markdown",
        "subheader",
        "caption",
        "info",
        "warning",
        "error",
        "success",
        "title",
        "header",
        "metric",
        "button",
    ):
        for el in getattr(at, attr, []):
            val = getattr(el, "value", None) or getattr(el, "label", None)
            if val:
                chunks.append(str(val))
    for msg in getattr(at, "chat_message", []):
        for sub_attr in ("markdown", "caption", "info", "warning", "error", "success"):
            for el in getattr(msg, sub_attr, []):
                val = getattr(el, "value", None)
                if val:
                    chunks.append(str(val))
    return "\n".join(chunks)


def new_app():
    return AppTest.from_file(APP_PATH, default_timeout=15).run()


# ---------------------------------------------------------------------------
# 1. Home screen, agreed copy, search & navigation
# ---------------------------------------------------------------------------
at = new_app()
home_text = all_text(at)
record("home: boots with no exceptions", not at.exception)
record(
    "home: UrbanEase brand identity & subtitle",
    "UrbanEase" in home_text
    and "A home services experience concept by Urban Company" in home_text,
)
record(
    "home: introduction heading and supporting text",
    "How can we help your home today?" in home_text
    and "Find trusted services for your everyday home needs." in home_text,
)
record(
    "home: section heading 'More ways to care for your home'",
    "More ways to care for your home" in home_text
    and "Discover smarter guidance, added peace of mind and useful services for your home." in home_text,
)
record(
    "home: exact Advisor card copy",
    "AI Home Service Advisor" in home_text
    and "AI-POWERED" in home_text
    and "Understand the problem before you book." in home_text
    and "Describe a home problem, explore possible solutions and required materials, and see an indicative service and material cost breakdown wherever reliable pricing is available." in home_text
    and "Explore AI Advisor" in home_text,
)
record(
    "home: exact Trusted Contacts card copy",
    "Trusted Contacts" in home_text
    and "VISIT SAFETY" in home_text
    and "Keep your loved ones in the loop during home visits." in home_text
    and "Set up visit check-ins and see how your chosen contacts would be kept informed while a service professional is working at your home." in home_text
    and "Set up Trusted Contacts" in home_text,
)
record(
    "home: exact Discover More card copy",
    "Discover More" in home_text
    and "PERSONALISED DISCOVERY" in home_text
    and "Don't miss a service that could make home care easier." in home_text
    and "Discover useful services you might not know Urban Company offers, from appliance care to bathroom repairs, and explore ideas relevant to your home." in home_text
    and "Discover Services" in home_text,
)
record(
    "home: search placeholder present",
    at.text_input(key="uc_home_search_input").placeholder == "Search for a service or describe a problem",
)
record(
    "home: no raw price-type placeholders in cards",
    "starts_at" not in home_text and "market_reference" not in home_text
    and "starting price" in home_text,
)

# Search on Home finds service and hands off to Services
at.text_input(key="uc_home_search_input").set_value("foam-jet").run()
record(
    "home: live search finds Foam-jet AC service",
    not at.exception and "Foam-jet AC service" in all_text(at),
)

# Navigation across all primary tabs & sub-pages
at = new_app()
at.button(key="uc_nav_services").click().run()
record("nav: Home -> Services works", not at.exception and "Home services catalogue" in all_text(at))

at_svc = new_app()
at_svc.switch_page("app_pages/services.py").run()
at_svc.selectbox(key="uc_services_category_select").select("AC & Appliance Repair").run()
record(
    "services: category filter works",
    not at_svc.exception and "Foam-jet AC service" in all_text(at_svc),
)
record(
    "services: no raw price-type placeholders in cards",
    "starts_at" not in all_text(at_svc) and "market_reference" not in all_text(at_svc),
)

at_svc.selectbox(key="uc_services_category_select").select("Electrician, Plumber & Carpenter").run()
svc_text = all_text(at_svc)
record(
    "services: preserves UC pricing provenance and separates external material ref",
    not at_svc.exception and "Market reference" in svc_text and "not an Urban Company quote" in svc_text,
)

at.button(key="uc_nav_profile").click().run()
record("nav: -> Profile works", not at.exception and "Profile & home care preferences" in all_text(at))

at.button(key="uc_header_bell").click().run()
record(
    "nav: header bell -> Discover More Services works",
    not at.exception and "Your home might need more than you think." in all_text(at),
)

at.button(key="uc_sub_back_home").click().run()
record("nav: breadcrumb Back to Home works", not at.exception and "More ways to care for your home" in all_text(at))

at.button(key="home_open_trusted").click().run()
record(
    "nav: Home card -> Trusted Contacts works",
    not at.exception and "A little more peace of mind, right at home." in all_text(at),
)

at.button(key="uc_nav_advisor").click().run()
record(
    "nav: -> AI Advisor works",
    not at.exception and "Understand your problem. Explore your options. Know the likely cost." in all_text(at),
)

# ---------------------------------------------------------------------------
# 2. AI Home Service Advisor: depths 1-4, ambiguity, materials, provenance, API down, no key leak
# ---------------------------------------------------------------------------
real_key, _ = logic.find_api_key()
original_call_groq = logic.call_groq


def _fake_groq(messages):
    ctx = messages[1]["content"]
    if "Foam-jet AC service" in ctx:
        return "Foam-jet AC service starts at ₹625 for one AC, indicative only.", {"total_tokens": 10}
    if "Bedroom painting" in ctx:
        return "Bedroom painting starts at ₹5,499; paint inclusion is not stated on the listing.", {"total_tokens": 10}
    if "Power-jet AC service" in ctx:
        return "Power-jet AC service cleans indoor and outdoor units; UC pricing is not verified here.", {"total_tokens": 10}
    if "Tap installation/replacement" in ctx:
        return "Tap installation/replacement starts at ₹129 for UC service; external basin mixer ranges ₹3,550–₹5,000.", {"total_tokens": 10}
    return "I don't have a researched service matching that in my checked records.", {"total_tokens": 10}


logic.call_groq = _fake_groq
try:
    # Depth 1: Fully researched
    at_adv = new_app()
    at_adv.switch_page("app_pages/ai_guide.py").run()
    at_adv.chat_input(key="ag_chat_input").set_value("What is included in a foam-jet AC service and what does it cost?").run()
    txt = all_text(at_adv)
    record(
        "advisor depth 1 (fully researched): cost breakdown + provenance",
        not at_adv.exception
        and "Urban Company service charge" in txt
        and "₹625" in txt
        and "delhi-ncr-ac-service-repair" in txt,
    )

    # Depth 2: Partially researched
    at_adv.chat_input(key="ag_chat_input").set_value("What does a bedroom painting cost?").run()
    txt2 = all_text(at_adv)
    record(
        "advisor depth 2 (partial): bedroom painting",
        not at_adv.exception and "Bedroom painting" in txt2 and "₹5,499" in txt2,
    )

    # Depth 3: Unpriced service
    at_adv.chat_input(key="ag_chat_input").set_value("How much is power-jet AC servicing?").run()
    txt3 = all_text(at_adv)
    record(
        "advisor depth 3 (unpriced): shows unknown/unverified section",
        not at_adv.exception and "Unknown or unverified costs" in txt3,
    )

    # Depth 4: Unsupported service
    at_adv.chat_input(key="ag_chat_input").set_value("How much does gutter cleaning cost?").run()
    txt4 = all_text(at_adv)
    record(
        "advisor depth 4 (unsupported): honest refusal without invented price",
        not at_adv.exception and "don't have a researched service matching" in txt4,
    )

    # Ambiguous request (no LLM call)
    at_adv.chat_input(key="ag_chat_input").set_value("I need to fix my tap").run()
    txt5 = all_text(at_adv)
    record(
        "advisor ambiguous: clarifies tap repair vs replacement",
        not at_adv.exception and "Tap repair" in txt5 and "Tap installation/replacement" in txt5,
    )

    # Material comparison + computed floor
    at_adv.chat_input(key="ag_chat_input").set_value(
        "Replace my bathroom tap with a single-lever basin mixer, roughly what cost?"
    ).run()
    txt6 = all_text(at_adv)
    record(
        "advisor material comparison: UC + external market ref + floor separated",
        not at_adv.exception
        and "External material price reference" in txt6
        and "Market reference only — not an Urban Company quotation." in txt6
        and "₹3,679" in txt6,
    )
finally:
    logic.call_groq = original_call_groq


# Live retailer sources render compactly: grouped retailer names with
# listing counts and an expandable details section, never raw URLs.
_KNOB_UI_LIVE = {
    "status": "ok", "provider": "brave", "retrieved_on": "2026-12-12",
    "listings": [
        {"retailer": "Amazon India", "title": "Dorset Brass Door Knob Lock 60mm",
         "price_inr": 975, "price_label": "₹975",
         "url": "https://www.amazon.in/dp/B0B4WQZC85", "specification": "60mm brass door knob lock"},
        {"retailer": "Amazon India", "title": "Yale Entrance Door Knobset",
         "price_inr": 1299, "price_label": "₹1,299",
         "url": "https://www.amazon.in/dp/B0D22ZG9P9", "specification": "antique brass knobset"},
        {"retailer": "Moglix", "title": "Ebco Presto Door Knob Lock",
         "price_inr": 1918, "price_label": "₹1,918",
         "url": "https://www.moglix.com/ebco-door-knob-lock", "specification": "brushed steel door knob lock"},
    ],
    "range": {"min_inr": 975, "max_inr": 1918, "median_inr": 1299, "n": 3},
    "error": None,
}
_original_live_search = live_price_search.search_material_prices
live_price_search.search_material_prices = lambda q, required_tokens=None: _KNOB_UI_LIVE
try:
    at_knob = new_app()
    at_knob.switch_page("app_pages/ai_guide.py").run()
    at_knob.chat_input(key="ag_chat_input").set_value("cost of door knob").run()
finally:
    live_price_search.search_material_prices = _original_live_search
_knob_visible = __import__("re").sub(r"\]\([^)]*\)", "]", all_text(at_knob))
record(
    "advisor live sources: retailer names grouped, no raw URLs visible",
    not at_knob.exception
    and "Amazon India" in _knob_visible and "(2 listings)" in _knob_visible
    and "Moglix" in _knob_visible
    and "https://" not in _knob_visible and "amazon.in" not in _knob_visible
    and "moglix.com" not in _knob_visible
    and "₹975–₹1,918" in _knob_visible,
    f"expanders={[e.label for e in at_knob.expander]}",
)
record(
    "advisor live sources: expandable individual listings per retailer",
    any("View individual listings — Amazon India (2)" in (e.label or "") for e in at_knob.expander),
)


# API failure fallback
def _down_groq(messages):
    raise logic.GuideUnavailable("simulated outage")


logic.call_groq = _down_groq
try:
    at_down = new_app()
    at_down.switch_page("app_pages/ai_guide.py").run()
    at_down.chat_input(key="ag_chat_input").set_value("What is included in a foam-jet AC service?").run()
    record(
        "advisor API failure: honest unavailable message",
        not at_down.exception and "unavailable right now" in all_text(at_down),
    )
finally:
    logic.call_groq = original_call_groq

# Ensure real API key never leaks anywhere in UI or session state
if real_key:
    joined_state = str(dict(at_adv.session_state)) + all_text(at_adv) + all_text(at_down)
    record("security: GROQ_API_KEY never leaked in UI or session state", real_key not in joined_state)

# ---------------------------------------------------------------------------
# 3. Trusted Contacts end-to-end flow
# ---------------------------------------------------------------------------
at_tc = new_app()
at_tc.switch_page("app_pages/trusted_contacts.py").run()
at_tc.text_input(key="tc_new_name").set_value("Priya Sharma").run()
at_tc.text_input(key="tc_new_relationship").set_value("Sister").run()
at_tc.text_input(key="tc_new_phone").set_value("9000000001").run()
at_tc.checkbox(key="tc_consent_add").check().run()
[b for b in at_tc.button if b.label == "Add trusted contact"][0].click().run()
record(
    "trusted contacts: add contact with consent & masked phone",
    not at_tc.exception
    and len(at_tc.session_state["tc_contacts"]) == 2
    and "••• ••• 0001" in all_text(at_tc),
)

# Start service
[b for b in at_tc.button if b.label == "Simulate: professional has arrived"][0].click().run()
record(
    "trusted contacts: start service -> in_progress",
    not at_tc.exception and at_tc.session_state["tc_service"]["state"] == "in_progress",
)

# Check-in ("I'm okay")
at_tc.button(key="tc_im_okay").click().run()
record(
    "trusted contacts: check-in -> checked_ok",
    not at_tc.exception and at_tc.session_state["tc_service"]["state"] == "checked_ok",
)

# Complete service
at_tc.button(key="tc_complete_checked").click().run()
record(
    "trusted contacts: complete service -> summary",
    not at_tc.exception
    and at_tc.session_state["tc_service"] is None
    and at_tc.session_state["tc_summary"]["kind"] == "completed",
)
at_tc.button(key="tc_dismiss_summary").click().run()

# Missed check-in + simulated alert + extend timer + check-in after missed
[b for b in at_tc.button if b.label == "Simulate: professional has arrived"][0].click().run()
at_tc.button(key="tc_jump").click().run()
# In AppTest, fragment doesn't auto-tick on sleep; call .run() after deadline passed
at_tc.run()
tc_missed_text = all_text(at_tc)
record(
    "trusted contacts: missed check-in -> SIMULATED ALERT — NOT SENT",
    not at_tc.exception
    and at_tc.session_state["tc_service"]["state"] == "missed"
    and "SIMULATED ALERT — NOT SENT" in tc_missed_text,
)

at_tc.button(key="tc_extend").click().run()
record(
    "trusted contacts: extend timer -> back to in_progress",
    not at_tc.exception and at_tc.session_state["tc_service"]["state"] == "in_progress",
)

at_tc.button(key="tc_jump").click().run()
at_tc.run()
at_tc.button(key="tc_checkin_after_missed").click().run()
record(
    "trusted contacts: check in after missed preserves activity log",
    not at_tc.exception
    and at_tc.session_state["tc_service"]["state"] == "checked_ok"
    and any("Missed check-in" in e["label"] for e in at_tc.session_state["tc_activity"]),
)

# ---------------------------------------------------------------------------
# 4. Discover More Services end-to-end flow
# ---------------------------------------------------------------------------
total_templates = sum(len(NOTIFICATION_TEMPLATES[c]) for c in DN_CATEGORIES)
record("discover: 15 pre-written templates across 5 categories", total_templates == 15 and len(DN_CATEGORIES) == 5)

at_dn = new_app()
at_dn.switch_page("app_pages/notifications.py").run()
record(
    "discover: notifications OFF by default",
    not at_dn.exception and at_dn.session_state["dn_optin"] is False,
)

# Enable + choose categories + preview + simulate + clear + opt out
at_dn.toggle(key="dn_optin").set_value(True).run()
at_dn.multiselect(key="dn_categories").select("Pest Control").run()
at_dn.button(key="dn_preview_btn").click().run()
record(
    "discover: preview generates simulated PREVIEW card",
    not at_dn.exception and at_dn.session_state["dn_preview"] is not None and "PREVIEW" in all_text(at_dn),
)

at_dn.button(key="dn_simulate_btn").click().run()
record(
    "discover: simulate adds to notifications centre & history",
    not at_dn.exception and len(at_dn.session_state["dn_history"]) == 1,
)

at_dn.button(key="dn_clear_history").click().run()
record(
    "discover: clear history empties dn_history",
    not at_dn.exception and len(at_dn.session_state["dn_history"]) == 0,
)

at_dn.button(key="dn_opt_out").click().run()
record(
    "discover: one-tap opt-out disables notifications",
    not at_dn.exception and at_dn.session_state["dn_optin"] is False,
)

print()
if FAILURES:
    print(f"FAILED {len(FAILURES)}: {FAILURES}")
    raise SystemExit(1)
print("ALL UI INTEGRATION TESTS PASSED")

"""UrbanEase — Consumer Home Screen."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from advisor_services import CATEGORIES, SERVICES
from ai_guide_logic import BY_ID, LINKS_BY_SERVICE
from trusted_contacts_logic import MAX_CONTACTS, clear_demo_data
from ui_shell import (
    ASSETS_DIR,
    CATEGORY_META,
    PAGE_PATHS,
    fmt_date,
    format_price_type,
    get_primary_pricing,
    open_advisor_with,
    open_services_category,
)

# ---------------------------------------------------------------------------
# 1. Home Introduction & Search
# ---------------------------------------------------------------------------
st.markdown("### How can we help your home today?")
st.caption("Find trusted services for your everyday home needs.")

search_query = st.text_input(
    "Search for a service or describe a problem",
    placeholder="Search for a service or describe a problem",
    label_visibility="collapsed",
    key="uc_home_search_input",
)

if (search_query or "").strip():
    q_low = search_query.strip().lower()
    matches = [
        svc
        for svc in SERVICES
        if q_low in svc["name"].lower()
        or q_low in svc["category"].lower()
        or any(q_low in alias.lower() for alias in svc.get("aliases", []))
    ][:4]

    with st.container(border=True):
        st.markdown(f"**Matches for \"{search_query.strip()}\"**")
        if matches:
            for svc in matches:
                rec = get_primary_pricing(svc["id"])
                price_note = (
                    f"{rec['amount_label']} ({format_price_type(rec['price_type'])})"
                    if rec
                    else "UC price not verified in records"
                )
                with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                    with st.container(gap=None):
                        st.markdown(f"**{svc['name']}**")
                        st.caption(f"{svc['category']} · {price_note}")
                    if st.button(
                        "Explore AI Advisor",
                        key=f"home_search_ask_{svc['id']}",
                        icon=":material/psychology:",
                        type="secondary",
                    ):
                        open_advisor_with(f"What is included in {svc['name']} and roughly what does it cost?")
        else:
            st.caption("No exact service title matched — describe your problem to the AI Advisor.")

        with st.container(horizontal=True, gap="small"):
            if st.button(
                f"Ask AI Advisor about \"{search_query.strip()[:28]}\"",
                key="home_search_ask_freeform",
                icon=":material/psychology:",
                type="primary",
            ):
                open_advisor_with(search_query.strip())
            if st.button(
                "Browse Services",
                key="home_search_browse_all",
                icon=":material/grid_view:",
            ):
                st.session_state["uc_service_search"] = search_query.strip()
                st.switch_page(PAGE_PATHS["services"])

# ---------------------------------------------------------------------------
# 2. Explore Services — 8 Compact Category Tiles
# ---------------------------------------------------------------------------
with st.container(key="uc_cat_grid"):
    cols = st.columns(4, gap="small")
    for idx, cat in enumerate(CATEGORIES):
        meta = CATEGORY_META.get(cat, {"short": cat, "icon": ":material/handyman:"})
        with cols[idx % 4]:
            if st.button(
                meta["short"],
                key=f"home_cat_{idx}",
                icon=meta["icon"],
                width="stretch",
            ):
                open_services_category(cat)

# ---------------------------------------------------------------------------
# 3. Visual Highlight: Three New Features — "More ways to care for your home"
# ---------------------------------------------------------------------------
st.space("small")
with st.container(horizontal=True, vertical_alignment="center", gap="small", key="uc_section_heading_row"):
    st.subheader("More ways to care for your home")
    st.markdown(":red-badge[NEW FEATURES]")
st.caption("Discover smarter guidance, added peace of mind and useful services for your home.")

# FEATURE 1 — Wide Flagship Card: AI Home Service Advisor
with st.container(border=True, key="uc_feature_advisor_hero"):
    ico_col, body_col = st.columns([1, 6], vertical_alignment="center", gap="small")
    with ico_col:
        st.image(str(ASSETS_DIR / "icon_advisor.svg"), width=48)
    with body_col:
        st.markdown(":red-badge[NEW] :orange-badge[AI-POWERED] **AI Home Service Advisor**")
        st.markdown("#### Understand the problem before you book.")
        st.write(
            "Describe a home problem, explore possible solutions and required materials, "
            "and see an indicative service and material cost breakdown wherever reliable "
            "pricing is available."
        )
        if st.button(
            "Explore AI Advisor →",
            key="home_open_advisor",
            width="content",
        ):
            st.switch_page(PAGE_PATHS["advisor"])

# FEATURE 2 & FEATURE 3 — Side-by-side on desktop, stacked cleanly on mobile
sup_col1, sup_col2 = st.columns(2, gap="medium")

with sup_col1:
    with st.container(border=True, height="stretch", key="uc_feature_trusted_card"):
        with st.container(horizontal=True, vertical_alignment="center", gap="small"):
            st.image(str(ASSETS_DIR / "icon_trusted.svg"), width=36)
            with st.container(gap=None):
                st.markdown(":red-badge[NEW] **Trusted Contacts**")
                st.caption("VISIT SAFETY")
        st.markdown("##### Keep your loved ones in the loop during home visits.")
        st.write(
            "Set up visit check-ins and see how your chosen contacts would be kept informed "
            "while a service professional is working at your home."
        )
        contacts = st.session_state.get("tc_contacts") or []
        svc = st.session_state.get("tc_service")
        if svc:
            st.caption(
                f"Simulated check-in active: {svc['service']} ({svc['state'].replace('_', ' ')})"
            )
        else:
            st.caption(
                f"Simulated check-ins & previews · {len(contacts)} of {MAX_CONTACTS} contacts ready (nothing sent)"
            )
        if st.button(
            "Set up Trusted Contacts →",
            key="home_open_trusted",
            width="content",
        ):
            st.switch_page(PAGE_PATHS["trusted"])

with sup_col2:
    with st.container(border=True, height="stretch", key="uc_feature_discover_card"):
        optin = bool(st.session_state.get("dn_optin"))
        with st.container(horizontal=True, vertical_alignment="center", gap="small"):
            st.image(str(ASSETS_DIR / "icon_discover.svg"), width=36)
            with st.container(gap=None):
                st.markdown(":red-badge[NEW] **Discover More**")
                st.caption("PERSONALISED DISCOVERY")
        st.markdown("##### Don't miss a service that could make home care easier.")
        st.write(
            "Discover useful services you might not know Urban Company offers, from appliance "
            "care to bathroom repairs, and explore ideas relevant to your home."
        )
        history = st.session_state.get("dn_history") or []
        if optin:
            cats = st.session_state.get("dn_categories") or []
            st.caption(
                f"Simulated alerts on · {len(cats)} categories · {len(history)} previewed"
            )
        else:
            st.caption("Simulated notifications · Off by default (up to 3/week)")
        if st.button(
            "Discover Services →",
            key="home_open_discover",
            width="content",
        ):
            st.switch_page(PAGE_PATHS["discover"])

# ---------------------------------------------------------------------------
# 4. Popular Services (supporting discovery below the three hero features)
# ---------------------------------------------------------------------------
st.space("small")
with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
    st.markdown("##### Popular services in Delhi NCR")
    if st.button("View all 134", key="home_view_all_services", icon=":material/arrow_forward:", type="tertiary"):
        open_services_category("All")

FEATURED_IDS = ["A1", "C7", "P3", "W9"]
pop_cols = st.columns(2, gap="small")
for idx, sid in enumerate(FEATURED_IDS):
    svc = BY_ID.get(sid)
    if not svc:
        continue
    rec = get_primary_pricing(sid)
    has_ext_mat = any(
        link["role"] == "required_part" for link in LINKS_BY_SERVICE.get(sid, [])
    )
    meta = CATEGORY_META.get(svc["category"], {"icon": ":material/build:", "short": svc["category"]})
    with pop_cols[idx % 2]:
        with st.container(border=True, height="stretch"):
            with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                st.caption(f"{meta['icon']} {meta['short']}")
                if rec:
                    st.markdown(f":green-badge[{rec['amount_label']}]")
                else:
                    st.markdown(":gray-badge[Price unverified]")
            st.markdown(f"**{svc['name']}**")
            st.caption(svc["description"])
            if rec:
                st.caption(
                    f"UC service charge ({format_price_type(rec['price_type'])}) · {rec['geo_scope']} · "
                    f"Checked {fmt_date(rec['accessed'])}"
                )
            if has_ext_mat:
                st.caption("Materials priced separately (market references available in Advisor).")
            with st.container(horizontal=True, gap="small"):
                if st.button(
                    "Explore AI Advisor",
                    key=f"home_pop_ask_{sid}",
                    type="secondary",
                ):
                    open_advisor_with(f"What is included in {svc['name']} and roughly what does it cost?")
                if st.button(
                    "Details",
                    key=f"home_pop_det_{sid}",
                    type="tertiary",
                ):
                    open_services_category(svc["category"])

# ---------------------------------------------------------------------------
# 5. Session utility footer
# ---------------------------------------------------------------------------
st.space("small")
with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
    st.caption("Contacts, simulated notifications, and chat stay in this browser session only.")
    st.button(
        "Clear demo data",
        key="home_clear_demo_data",
        icon=":material/delete:",
        on_click=clear_demo_data,
    )

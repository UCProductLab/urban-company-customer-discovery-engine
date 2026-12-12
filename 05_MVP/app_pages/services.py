"""Services catalogue browser — grounded in the 134 researched UC records."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from advisor_services import CATEGORIES, SERVICES
from ai_guide_logic import (
    LINKS_BY_SERVICE,
    LISTINGS_BY_TYPE,
    PRICING_BY_SERVICE,
    RANGES_BY_KEY,
    format_price_type,
)
from ui_shell import CATEGORY_META, fmt_date, open_advisor_with

st.subheader("Home services catalogue")
st.caption(
    "Browse all 134 researched services across 8 categories. Urban Company service charges "
    "and external material market references are always kept separate."
)

# Category strip + search filter
filter_col1, filter_col2 = st.columns([2, 1], gap="small")
with filter_col1:
    search_text = st.text_input(
        "Filter services",
        value=st.session_state.get("uc_service_search", ""),
        placeholder="Search by service, room, or task (e.g., tap, AC, facial, painting)…",
        label_visibility="collapsed",
        key="uc_services_filter_input",
    )
    st.session_state["uc_service_search"] = search_text

with filter_col2:
    cat_options = ["All", *CATEGORIES]
    current_cat = st.session_state.get("uc_selected_category", "All")
    if current_cat not in cat_options:
        current_cat = "All"
    selected_cat = st.selectbox(
        "Category",
        cat_options,
        index=cat_options.index(current_cat),
        label_visibility="collapsed",
        key="uc_services_category_select",
    )
    st.session_state["uc_selected_category"] = selected_cat

# Compact category summary strip when viewing All
if selected_cat == "All" and not (search_text or "").strip():
    cat_cols = st.columns(4, gap="small")
    for idx, cat in enumerate(CATEGORIES):
        meta = CATEGORY_META.get(cat, {"short": cat, "icon": ":material/handyman:"})
        count = sum(1 for s in SERVICES if s["category"] == cat)
        with cat_cols[idx % 4]:
            if st.button(
                f"{meta['short']} ({count})",
                key=f"svc_cat_chip_{idx}",
                icon=meta["icon"],
                width="stretch",
            ):
                st.session_state["uc_selected_category"] = cat
                st.rerun()

q = (search_text or "").strip().lower()
filtered = []
for svc in SERVICES:
    if selected_cat != "All" and svc["category"] != selected_cat:
        continue
    if q:
        haystack = " ".join([svc["name"], svc["category"], svc["description"], *svc.get("aliases", [])]).lower()
        if q not in haystack:
            continue
    filtered.append(svc)

st.caption(f"Showing **{len(filtered)}** of {len(SERVICES)} researched services")

if not filtered:
    st.info(
        "No matching service titles found in the researched catalogue. "
        "Try clearing filters or asking the AI Home Service Advisor directly.",
        icon=":material/search_off:",
    )
    if q and st.button(
        f"Explore \"{search_text.strip()}\" with AI",
        key="services_ask_missing",
        icon=":material/psychology:",
        type="primary",
    ):
        open_advisor_with(search_text.strip())
else:
    display_limit = 30
    shown = filtered[:display_limit]
    cols = st.columns(2, gap="small")
    for idx, svc in enumerate(shown):
        pricing = PRICING_BY_SERVICE.get(svc["id"], [])
        links = LINKS_BY_SERVICE.get(svc["id"], [])
        meta = CATEGORY_META.get(svc["category"], {"icon": ":material/build:", "short": svc["category"]})
        with cols[idx % 2]:
            with st.container(border=True, height="stretch"):
                with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                    st.caption(f"{meta['icon']} {meta['short']}")
                    if pricing:
                        st.markdown(f":green-badge[{pricing[0]['amount_label']}]")
                    else:
                        st.markdown(":gray-badge[UC price unverified]")

                st.markdown(f"**{svc['name']}**")
                st.caption(svc["description"])

                if pricing:
                    rec = pricing[0]
                    st.caption(
                        f"UC service charge · {format_price_type(rec['price_type'])} · {rec['geo_scope']} · "
                        f"Checked {fmt_date(rec['accessed'])}"
                    )
                else:
                    st.caption(
                        f"UC service charge not verified in records · {svc['geo_scope']} · "
                        f"Checked {fmt_date(svc['accessed'])}"
                    )

                with st.expander("Pricing provenance, scope & materials", icon=":material/info:"):
                    st.markdown("**Urban Company service record**")
                    st.markdown(f"- **Inclusions:** {svc['inclusions']}")
                    st.markdown(f"- **Exclusions / notes:** {svc['exclusions']}")
                    st.markdown(f"- **Materials stance:** {svc['materials_stance'].replace('_', ' ')}")
                    if pricing:
                        for rec in pricing:
                            st.markdown(
                                f"- **UC {format_price_type(rec['price_type'])}:** {rec['amount_label']} — {rec['qualification']} "
                                f"(*{rec['geo_scope']}*, checked {fmt_date(rec['accessed'])}, source: {rec['source_url']})"
                            )
                    else:
                        st.markdown(
                            f"- **UC service charge:** Not verified in researched records "
                            f"(checked {fmt_date(svc['accessed'])}, source: {svc['source_url']})"
                        )

                    if links:
                        st.markdown("**External material market references (not UC quotations)**")
                        for link in links:
                            tkey = link["product_type_key"]
                            if link["role"] == "consumable_included_in_uc_service":
                                st.markdown(
                                    "- Consumables are included in the UC service per listing; "
                                    "external material prices are not added."
                                )
                                continue
                            rng = RANGES_BY_KEY.get(tkey)
                            if rng:
                                st.markdown(
                                    f"- **Market reference — {rng['specification']}:** "
                                    f"₹{rng['min_inr']:,}–₹{rng['max_inr']:,} "
                                    f"(median ₹{rng['median_inr']:g}, n={rng['n']}, "
                                    f"checked {fmt_date(rng['accessed'])}) — *not an Urban Company quote*."
                                )
                            else:
                                for item in LISTINGS_BY_TYPE.get(tkey, [])[:2]:
                                    st.markdown(
                                        f"- **External listing — {item['brand_model']}:** "
                                        f"{item['price_label']} ({item['retailer']}, "
                                        f"checked {fmt_date(item['accessed'])}) — *not an Urban Company quote*."
                                    )

                if st.button(
                    "Explore with AI",
                    key=f"svc_ask_{svc['id']}",
                    icon=":material/psychology:",
                    width="stretch",
                ):
                    open_advisor_with(f"What is included in {svc['name']} and roughly what does it cost?")

    if len(filtered) > display_limit:
        st.caption(
            f"Showing the first {display_limit} services. Narrow down with the search box "
            "or category selector above to see more."
        )

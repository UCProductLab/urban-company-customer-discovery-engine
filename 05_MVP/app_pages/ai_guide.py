"""AI Home Service Advisor page — consumer UI preserving universal record-grounded backend."""

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from ai_guide_logic import format_price_type, generate_answer
from live_price_search import retailer_name_for_url

if "ag_initialized" not in st.session_state:
    st.session_state["ag_initialized"] = True
    st.session_state["ag_messages"] = []
    st.session_state["ag_last_topic"] = None


def clear_conversation():
    st.session_state["ag_messages"] = []
    st.session_state["ag_last_topic"] = None
    st.session_state["ag_prefill_prompt"] = None


def _fmt_date(iso_date):
    try:
        return datetime.strptime(iso_date, "%Y-%m-%d").strftime("%d %b %Y")
    except (ValueError, TypeError):
        return str(iso_date)


def render_cost_block(cost_lines):
    """Render separated UC service charges vs external material references with provenance."""
    if not cost_lines:
        return
    uc_lines = [
        line
        for line in cost_lines
        if line["kind"] in ("uc_service_price", "material_included_note")
    ]
    external_lines = [
        line
        for line in cost_lines
        if line["kind"] in ("external_material_range", "external_listing")
    ]
    unavailable_lines = [
        line for line in cost_lines if line["kind"] == "material_price_unavailable"
    ]
    floor_lines = [line for line in cost_lines if line["kind"] == "computed_floor"]
    unknown_lines = [
        line for line in cost_lines if line["kind"] == "uc_service_price_unknown"
    ]

    def _compact_source(line):
        """Clickable retailer/listing names instead of raw URLs."""
        retailers = line.get("retailers") or []
        if retailers:
            parts = []
            for group in retailers:
                count_note = f" ({group['count']})" if group.get("count", 1) > 1 else ""
                parts.append(f"[{group['name']}]({group['url']}){count_note}")
            return " · ".join(parts)
        url = (line.get("source_url") or "").split("; ")[0]
        if not url.startswith("http"):
            return line.get("source_url") or ""
        if line.get("retailer"):
            return f"[{line['retailer']}]({url})"
        if line["kind"] in (
            "uc_service_price", "uc_service_price_unknown",
            "material_included_note", "computed_floor",
        ):
            return f"[Urban Company listing]({url})"
        return f"[{retailer_name_for_url(url)}]({url})"

    def _line(line):
        st.markdown(f"- {line['label']}")
        st.caption(
            f"Source: {_compact_source(line)} · Type: {format_price_type(line['price_type'])} · "
            f"Scope: {line['geo_scope']} · Checked: {_fmt_date(line['accessed'])}"
        )

    with st.container(border=True):
        with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
            st.markdown("**:material/receipt_long: Indicative cost breakdown**")
            st.markdown(":gray-badge[Not a final quote]")
        st.caption(
            "Urban Company service charges and external material market references are shown "
            "separately. External prices are market references — never Urban Company quotations."
        )
        if uc_lines:
            st.markdown("**Urban Company service charge**")
            for line in uc_lines:
                _line(line)
        if external_lines:
            st.markdown("**External material price reference**")
            st.caption("Market reference only — not an Urban Company quotation.")
            for line in external_lines:
                if line["kind"] == "external_material_range":
                    _line(line)
            listing_groups = {}
            for line in external_lines:
                if line["kind"] != "external_listing":
                    continue
                retailer = line.get("retailer") or retailer_name_for_url(
                    (line.get("source_url") or "").split("; ")[0]
                )
                listing_groups.setdefault(retailer, []).append(line)
            for retailer, group_lines in listing_groups.items():
                first_url = group_lines[0].get("source_url") or ""
                if len(group_lines) == 1:
                    only = group_lines[0]
                    title = only.get("listing_title") or only["label"]
                    price = only.get("listing_price_label") or ""
                    suffix = f": {price}" if price and price not in title else ""
                    st.markdown(f"- **[{retailer}]({first_url})** — {title}{suffix}")
                else:
                    links = " · ".join(
                        f"[View listing {i + 1}]({gl.get('source_url') or ''})"
                        for i, gl in enumerate(group_lines)
                    )
                    st.markdown(
                        f"- **[{retailer}]({first_url})** ({len(group_lines)} listings): {links}"
                    )
                    with st.expander(
                        f"View individual listings — {retailer} ({len(group_lines)})",
                        expanded=False,
                    ):
                        for gl in group_lines:
                            gl_title = gl.get("listing_title") or gl["label"]
                            gl_price = gl.get("listing_price_label") or ""
                            st.markdown(
                                f"- {gl_title}: {gl_price} · "
                                f"[View listing]({gl.get('source_url') or ''}) · "
                                f"retrieved {_fmt_date(gl['accessed'])}"
                            )
        if unavailable_lines:
            st.markdown("**External material price not verified**")
            st.caption(
                "No verified market price in researched records. Live web search "
                "is not configured on this deployment — no live retailer price was checked."
            )
            for line in unavailable_lines:
                _line(line)
        if floor_lines:
            st.markdown("**Indicative total / starting point (only where fully supported)**")
            for line in floor_lines:
                _line(line)
        if unknown_lines:
            st.markdown("**Unknown or unverified costs**")
            for line in unknown_lines:
                _line(line)


# ---------------------------------------------------------------------------
# Hero Introduction
# ---------------------------------------------------------------------------
with st.container(border=True, key="uc_feature_advisor"):
    with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
        st.markdown("#### :material/psychology: AI Home Service Advisor")
        st.markdown(":red-badge[134 Researched Services]")
    st.markdown("**Understand your problem. Explore your options. Know the likely cost.**")
    st.caption(
        "Describe a home-care problem in everyday language or ask about any researched Urban Company "
        "service. I'll clarify when needed, explain suitable options and materials, and separate "
        "verified UC charges from external material price references."
    )

    cap_col1, cap_col2, cap_col3 = st.columns(3, gap="small")
    with cap_col1:
        st.caption(":material/search_check: **Understand the problem** — Match everyday issues to verified services.")
    with cap_col2:
        st.caption(":material/layers: **Explore options** — Compare inclusions, materials & product specs.")
    with cap_col3:
        st.caption(":material/payments: **Likely cost** — Sourced UC charges kept separate from material references.")

st.info(
    "**Privacy & accuracy notice:** Please don't share personal details (address, phone number, "
    "photos, booking or payment info) — your question goes to the AI provider to compose the reply. "
    "I can't diagnose faults on-site, book services, or guarantee final prices.",
    icon=":material/shield:",
)

SUGGESTIONS = {
    "What happens during a foam-jet AC service?": "What happens during a foam-jet AC service?",
    "Roughly what does a bathroom tap replacement cost?": "Roughly what does a bathroom tap replacement cost?",
    "What does a bedroom painting cost, and is paint included?": "What does a bedroom painting cost, and is paint included?",
    "How does cockroach control work?": "How does cockroach control work?",
    "Is a cleanup the same as a facial?": "Is a face cleanup the same as a facial?",
}

messages = st.session_state["ag_messages"]

# Suggestion pills shown before the first message
selected_label = None
if not messages:
    st.caption("Try asking about any home service:")
    selected_label = st.pills(
        "Try asking:",
        list(SUGGESTIONS.keys()),
        label_visibility="collapsed",
        key="ag_suggestions",
    )

if messages:
    with st.container(horizontal=True, horizontal_alignment="right"):
        st.button(
            "Clear conversation",
            key="ag_clear_btn",
            icon=":material/delete:",
            on_click=clear_conversation,
        )

for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("cost_block"):
            render_cost_block(message["cost_block"])
        if message.get("footer"):
            st.caption(message["footer"])

prompt = st.chat_input(
    "Describe your home problem, or ask about any service…",
    key="ag_chat_input",
    submit_mode="disable",
)

prefill = st.session_state.pop("ag_prefill_prompt", None)
if prefill:
    prompt = prefill
elif selected_label:
    prompt = SUGGESTIONS[selected_label]

if prompt:
    st.session_state["ag_messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Checking verified service records and generating your answer…"):
            result = generate_answer(
                prompt, last_topic=st.session_state.get("ag_last_topic")
            )
        st.markdown(result["content"])
        if result.get("cost_block"):
            render_cost_block(result["cost_block"])
        if result.get("footer"):
            st.caption(result["footer"])
    if result.get("topic"):
        st.session_state["ag_last_topic"] = result["topic"]
    st.session_state["ag_messages"].append(
        {
            "role": "assistant",
            "content": result["content"],
            "footer": result.get("footer"),
            "cost_block": result.get("cost_block", []),
            "depth": result.get("depth"),
        }
    )

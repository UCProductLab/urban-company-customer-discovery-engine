"""Discover More Services page — interest-based simulated discovery notifications."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from notifications_logic import (
    FREQUENCY_LABEL,
    SCHEDULE_LABEL,
    clear_history,
    generate_preview,
    init_notifications_state,
    is_enabled,
    latest_entry,
    opt_out,
    pop_flash,
    simulate_now,
)
from templates import CATEGORIES

init_notifications_state()
enabled = is_enabled()

# ---------------------------------------------------------------------------
# Hero Introduction
# ---------------------------------------------------------------------------
with st.container(border=True, key="uc_feature_discover"):
    with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
        st.markdown("#### :material/notifications_active: Discover More Services")
        if st.session_state.get("dn_optin"):
            st.markdown(":blue-badge[Opted In · Simulated]")
        else:
            st.markdown(":gray-badge[Off by default]")
    st.markdown("**Your home might need more than you think.**")
    st.write("Discover useful services that make everyday home care easier.")
    st.caption(
        ":material/info: Pick the home-care categories you're interested in — we automatically "
        "choose friendly, relevant tips from 15 curated messages. Everything here is an on-screen "
        "**simulation** (no real push, SMS, WhatsApp, or background delivery)."
    )

flash = pop_flash()
if flash:
    kind, text = flash
    if kind == "success":
        st.success(text)
    else:
        st.info(text)

# ---------------------------------------------------------------------------
# Preferences (OFF by default; categories of interest)
# ---------------------------------------------------------------------------
st.subheader("Your interests & preferences")

with st.container(border=True):
    st.toggle(
        "Enable Discover More Services notifications",
        key="dn_optin",
        help="Off by default. Turn on to preview and simulate receiving service discovery messages.",
    )
    st.multiselect(
        "Categories of interest",
        CATEGORIES,
        key="dn_categories",
        help="Choose categories you want to hear about — the system selects a relevant message automatically.",
    )
    st.markdown(f"**Frequency cap:** {FREQUENCY_LABEL}")
    st.caption(
        f"{SCHEDULE_LABEL}. Illustrative schedule only — nothing is scheduled or sent in the background. "
        "In a full product, quiet hours would also apply."
    )

    if not st.session_state.get("dn_optin"):
        st.info(
            "Notifications are **off**. Turn on the toggle above whenever you'd like to preview "
            "or simulate service discovery messages.",
            icon=":material/notifications_off:",
        )
    elif not st.session_state.get("dn_categories"):
        st.warning(
            "You're opted in, but no categories are selected. Pick at least one interest category "
            "above to preview or simulate messages.",
            icon=":material/category:",
        )
    else:
        st.success(
            "Opted in for: " + ", ".join(st.session_state["dn_categories"]) + ". You can opt out anytime.",
            icon=":material/check_circle:",
        )
        st.button(
            "Turn off notifications (opt out)",
            key="dn_opt_out",
            icon=":material/notifications_off:",
            on_click=opt_out,
        )


# ---------------------------------------------------------------------------
# Phone-style Preview & Simulation
# ---------------------------------------------------------------------------
def render_notification_card(heading, category, message, at_label):
    with st.container(border=True, key=f"uc_phone_preview_{heading.lower().replace(' ', '_')}"):
        with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
            st.caption(f":material/notifications: **UrbanEase** · {heading}")
            st.markdown(":gray-badge[SIMULATED]")
        st.markdown(f"**{category}**")
        st.write(message)
        st.caption(f"{at_label} · Preview only — no real push, SMS, or WhatsApp message is sent.")


st.subheader("Notification preview & simulation")
preview = st.session_state.get("dn_preview")
if preview:
    render_notification_card(
        "PREVIEW", preview["category"], preview["message"], preview["at"]
    )
else:
    st.caption("No preview yet. Enable notifications above, then tap Preview next notification.")

col_preview, col_simulate = st.columns(2, gap="small")
with col_preview:
    st.button(
        "Preview next notification",
        key="dn_preview_btn",
        icon=":material/visibility:",
        width="stretch",
        on_click=generate_preview,
        disabled=not enabled,
    )
with col_simulate:
    st.button(
        "Simulate a notification now (demo)",
        key="dn_simulate_btn",
        icon=":material/send:",
        type="primary",
        width="stretch",
        on_click=simulate_now,
        disabled=not enabled,
    )

# ---------------------------------------------------------------------------
# Notifications Centre & History
# ---------------------------------------------------------------------------
st.subheader("Notifications centre")
latest = latest_entry()
if latest:
    render_notification_card(
        "Latest simulated notification",
        latest["category"],
        latest["message"],
        latest["at"],
    )
else:
    st.caption("Nothing received yet in this session. Tap Simulate a notification now (demo) above.")

st.subheader("Notification history")
history = st.session_state.get("dn_history", [])
if not history:
    st.caption("History is empty. Simulated notifications you receive will appear here.")
else:
    for entry in reversed(history):
        with st.container(border=True):
            with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                st.markdown(f"**{entry['category']}**")
                st.caption(entry["at"])
            st.write(entry["message"])

st.button(
    "Clear history",
    key="dn_clear_history",
    icon=":material/delete:",
    disabled=not history,
    on_click=clear_history,
)
st.caption(
    "History lives only in this browser session and disappears on refresh. "
    "Clear all demo data on Home or Profile also resets it."
)

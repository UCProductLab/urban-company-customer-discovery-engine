"""Discovery Notifications (Block D) logic: preferences, rotation,
simulated delivery and session-only history. Nothing is ever really sent.
"""

from datetime import datetime

import streamlit as st

from templates import CATEGORIES, NOTIFICATION_TEMPLATES

DEFAULT_CATEGORIES = ["Home Cleaning", "AC & Appliance Care"]
FREQUENCY_LABEL = "Three times per week (default)"
SCHEDULE_LABEL = "Illustrative schedule: Monday · Wednesday · Friday"


def init_notifications_state():
    if st.session_state.get("dn_initialized"):
        return
    st.session_state["dn_initialized"] = True
    st.session_state["dn_optin"] = False  # DN-01: OFF by default
    st.session_state["dn_categories"] = list(DEFAULT_CATEGORIES)
    st.session_state["dn_history"] = []
    st.session_state["dn_next_id"] = 1
    st.session_state["dn_rotation"] = 0
    st.session_state["dn_preview"] = None
    st.session_state["dn_flash"] = None


def is_enabled():
    """Effective state: opted in AND at least one category selected."""
    return bool(st.session_state.get("dn_optin")) and bool(
        st.session_state.get("dn_categories")
    )


def pop_flash():
    flash = st.session_state.get("dn_flash")
    st.session_state["dn_flash"] = None
    return flash


def _timestamp():
    return datetime.now().strftime("%d %b %Y, %H:%M:%S")


def _selected_templates():
    selected = set(st.session_state.get("dn_categories") or [])
    items = []
    for category in CATEGORIES:  # stable category order, selected only
        if category in selected:
            for message in NOTIFICATION_TEMPLATES[category]:
                items.append({"category": category, "message": message})
    return items


def _next_item():
    items = _selected_templates()
    if not items:
        return None
    index = st.session_state["dn_rotation"] % len(items)
    st.session_state["dn_rotation"] += 1
    return items[index]


def generate_preview():
    """Callback: build the next preview card (consumes one rotation step)."""
    if not is_enabled():
        return
    item = _next_item()
    if item:
        st.session_state["dn_preview"] = {**item, "at": _timestamp()}


def simulate_now():
    """Callback: 'receive' the next notification into centre + history."""
    if not is_enabled():
        return
    item = _next_item()
    if not item:
        return
    entry = {
        "id": st.session_state["dn_next_id"],
        "at": _timestamp(),
        "category": item["category"],
        "message": item["message"],
    }
    st.session_state["dn_next_id"] += 1
    st.session_state["dn_history"].append(entry)
    st.session_state["dn_flash"] = (
        "success",
        "Simulated notification added to your Notifications centre (demo) — "
        "nothing was actually sent.",
    )


def clear_history():
    st.session_state["dn_history"] = []
    st.session_state["dn_flash"] = ("info", "Notification history cleared (this session).")


def opt_out():
    st.session_state["dn_optin"] = False
    st.session_state["dn_flash"] = (
        "info",
        "Notifications are off. No demo notifications will be generated.",
    )


def latest_entry():
    history = st.session_state.get("dn_history") or []
    return history[-1] if history else None

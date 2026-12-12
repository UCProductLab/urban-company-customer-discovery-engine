"""Profile & settings hub — connects Trusted Contacts, Discover More Services, and session data."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from trusted_contacts_logic import MAX_CONTACTS, clear_demo_data
from ui_shell import PAGE_PATHS

st.subheader("Profile & home care preferences")
st.caption("Manage your visit safety circle, service discovery alerts, and prototype session data.")

with st.container(border=True):
    with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
        with st.container(gap=None):
            st.markdown("**Demo Customer (Prototype)**")
            st.caption(f":material/location_on: {st.session_state.get('uc_location', 'Delhi NCR')} · No login required")
        st.markdown(":red-badge[Session Only]")

col1, col2 = st.columns(2, gap="medium")

with col1:
    with st.container(border=True, height="stretch"):
        st.markdown("#### :material/verified_user: Trusted Contacts")
        st.markdown("**A little more peace of mind, right at home.**")
        st.write("Keep your trusted people in the loop when a service professional visits.")
        contacts = st.session_state.get("tc_contacts") or []
        svc = st.session_state.get("tc_service")
        st.metric("Trusted contacts saved", f"{len(contacts)} / {MAX_CONTACTS}")
        if svc:
            st.caption(f"Active simulated visit: **{svc['service']}** ({svc['state'].replace('_', ' ')})")
        else:
            st.caption("No simulated visit running right now.")
        if st.button(
            "Manage Trusted Contacts",
            key="profile_open_trusted",
            icon=":material/arrow_forward:",
            type="primary",
            width="stretch",
        ):
            st.switch_page(PAGE_PATHS["trusted"])

with col2:
    with st.container(border=True, height="stretch"):
        st.markdown("#### :material/notifications: Discover More Services")
        st.markdown("**Your home might need more than you think.**")
        st.write("Discover useful services that make everyday home care easier.")
        optin = bool(st.session_state.get("dn_optin"))
        history = st.session_state.get("dn_history") or []
        cats = st.session_state.get("dn_categories") or []
        st.metric("Simulated alerts received", len(history))
        if optin:
            st.caption(f"Status: **Opted in (simulated)** · {len(cats)} categories")
        else:
            st.caption("Status: **Off (default)** · Opt-in only")
        if st.button(
            "Manage Discovery Alerts",
            key="profile_open_discover",
            icon=":material/arrow_forward:",
            type="secondary",
            width="stretch",
        ):
            st.switch_page(PAGE_PATHS["discover"])

st.space("small")

with st.container(border=True):
    st.markdown("**Prototype boundaries & data reset**")
    st.caption(
        "This prototype is not connected to Urban Company accounts, booking systems, SMS/WhatsApp, "
        "or emergency services. All contacts, visits, notifications, and chat history stay in your "
        "browser session only."
    )
    st.button(
        "Clear all my demo data",
        key="profile_clear_demo",
        icon=":material/delete:",
        on_click=clear_demo_data,
    )

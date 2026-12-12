"""Trusted Contacts page — reassuring consumer UI (fully simulated)."""

import sys
import time
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from trusted_contacts_logic import (
    DEMO_DURATIONS,
    DEMO_SERVICES,
    MAX_CONTACTS,
    add_activity,
    add_contact_from_inputs,
    arrival_message,
    cancel_delete,
    checkin_after_missed,
    clear_demo_data,
    complete_service,
    completion_message,
    confirm_delete,
    dismiss_summary,
    end_service,
    extend_service,
    init_trusted_state,
    jump_to_checkin,
    mark_checkin_ok,
    masked_phone,
    missed_message,
    pop_flash,
    request_delete,
    service_is_active,
    start_service,
    transition_to_missed,
    validate_contact,
)

init_trusted_state()
contacts = st.session_state["tc_contacts"]
svc = st.session_state.get("tc_service")
active = service_is_active()

# ---------------------------------------------------------------------------
# Hero Introduction
# ---------------------------------------------------------------------------
with st.container(border=True, key="uc_feature_trusted"):
    with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
        st.markdown("#### :material/verified_user: Trusted Contacts")
        st.markdown(":green-badge[Visit Safety · Simulated]")
    st.markdown("**A little more peace of mind, right at home.**")
    st.write("Keep your trusted people in the loop when a service professional visits.")
    st.caption(
        ":material/shield: Everything on this screen is a **simulated preview** — no WhatsApp, "
        "SMS, or emergency call is ever sent. In a real emergency, call 112 (India) or your trusted "
        "person directly."
    )

flash = pop_flash()
if flash:
    kind, text = flash
    if kind == "success":
        st.success(text)
    elif kind == "error":
        st.error(text)
    elif kind == "warning":
        st.warning(text)
    else:
        st.info(text)


# ---------------------------------------------------------------------------
# Helpers to render simulated previews and activity
# ---------------------------------------------------------------------------
def render_preview(contact_name, message):
    with st.container(border=True):
        with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
            st.markdown(f":material/chat: **Message preview for {contact_name}**")
            st.markdown(":gray-badge[SIMULATED · NOT SENT]")
        st.write(message)


def render_activity():
    activity = st.session_state.get("tc_activity", [])
    with st.expander(f"Visit activity history ({len(activity)})", icon=":material/history:", expanded=bool(activity)):
        if not activity:
            st.caption("No activity yet in this session.")
            return
        for entry in reversed(activity):
            st.markdown(f"- `{entry['time']}` **{entry['label']}** — {entry['detail']}")


def format_remaining(seconds):
    seconds = max(0, int(seconds))
    return f"{seconds // 60}:{seconds % 60:02d}"


# ---------------------------------------------------------------------------
# Simulated Visit Experience (placed prominently when active or ready to start)
# ---------------------------------------------------------------------------
st.subheader("Visit check-in simulator")
st.caption(
    "Test how Trusted Contacts keeps someone informed during a visit. Timers are scaled down "
    "(90 seconds / 3 / 5 minutes) for quick demonstration."
)

summary = st.session_state.get("tc_summary")
if summary:
    with st.container(border=True):
        if summary["kind"] == "completed":
            st.success(
                f"Demo service completed: **{summary['service']}** at {summary['finished_at']} (simulated)."
            )
            for name in summary["contact_names"]:
                render_preview(name, completion_message(name, summary["service"]))
        else:
            st.info(
                f"Demo service ended without completion: **{summary['service']}** "
                f"at {summary['finished_at']} (simulated)."
            )
        st.button(
            "Done",
            key="tc_dismiss_summary",
            icon=":material/check:",
            type="primary",
            on_click=dismiss_summary,
        )


@st.fragment(run_every=timedelta(seconds=1))
def service_panel():
    current = st.session_state.get("tc_service")
    if not current:
        return
    state = current["state"]

    if state == "in_progress":
        remaining = current["deadline"] - time.time()
        if remaining <= 0:
            transition_to_missed()
            current = st.session_state["tc_service"]
            state = current["state"]
        else:
            fraction = 1 - (remaining / max(1, current["duration_seconds"]))
            with st.container(border=True):
                with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                    st.markdown(f"**{current['service']}**")
                    st.markdown(":blue-badge[Visit in progress]")
                st.progress(min(1.0, max(0.0, fraction)))
                st.markdown(
                    f"Check-in due in **{format_remaining(remaining)}** "
                    f"*(started {current['started_at']} · demo timer)*"
                )
                col_ok, col_jump, col_done = st.columns(3, gap="small")
                with col_ok:
                    st.button(
                        "I'm okay",
                        key="tc_im_okay",
                        icon=":material/check:",
                        type="primary",
                        width="stretch",
                        on_click=mark_checkin_ok,
                    )
                with col_jump:
                    st.button(
                        "Jump to check-in",
                        key="tc_jump",
                        icon=":material/skip_next:",
                        width="stretch",
                        help="Test control: skip straight to missed check-in",
                        on_click=jump_to_checkin,
                    )
                with col_done:
                    st.button(
                        "Complete service",
                        key="tc_complete_active",
                        icon=":material/task_alt:",
                        width="stretch",
                        on_click=complete_service,
                    )

            for name in current["contact_names"]:
                render_preview(
                    name,
                    arrival_message(name, current["service"], current["duration_label"]),
                )

    if state == "checked_ok":
        with st.container(border=True):
            st.success(
                "Check-in recorded — you tapped **I'm okay** (demo). The demo timer has stopped."
            )
            if current.get("checked_in_after_missed"):
                st.info(
                    "You checked in after a missed check-in. The earlier missed check-in remains "
                    "logged in the activity history below."
                )
            st.button(
                "Simulate: service completed",
                key="tc_complete_checked",
                icon=":material/task_alt:",
                type="primary",
                on_click=complete_service,
            )
        for name in current["contact_names"]:
            render_preview(
                name,
                arrival_message(name, current["service"], current["duration_label"]),
            )

    elif state == "missed":
        with st.container(border=True, key="uc_missed_banner"):
            st.markdown("### :material/warning: SIMULATED ALERT — NOT SENT")
            st.error(
                "**Missed check-in (simulated).** The demo timer ended without an 'I'm okay' tap. "
                "In the real product, your trusted contacts would be notified now — in this prototype "
                "nothing is sent to anyone."
            )

        snapshots = current.get("contact_snapshot")
        if not snapshots:
            live_contacts = st.session_state.get("tc_contacts", [])
            snapshots = []
            for name in current.get("contact_names", []):
                match = next((c for c in live_contacts if c.get("name") == name), None)
                snapshots.append(
                    {
                        "name": name,
                        "phone_masked": masked_phone(match.get("phone", ""))
                        if match
                        else "phone not available",
                    }
                )
        for snap in snapshots:
            with st.container(border=True):
                with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                    st.markdown(f"**{snap['name']}** · {snap['phone_masked']}")
                    st.markdown(":red-badge[SIMULATED ALERT — NOT SENT]")
                st.write(missed_message(snap["name"], current["service"]))
                st.caption(
                    "Preview only — no SMS, WhatsApp, push notification, or emergency alert is actually sent."
                )

        col_checkin, col_extend = st.columns(2, gap="small")
        with col_checkin:
            st.button(
                "I'm okay — check in now",
                key="tc_checkin_after_missed",
                icon=":material/check:",
                type="primary",
                width="stretch",
                on_click=checkin_after_missed,
            )
        with col_extend:
            st.button(
                "Extend demo timer by 60 seconds",
                key="tc_extend",
                icon=":material/schedule:",
                width="stretch",
                on_click=extend_service,
            )
        col_complete, col_end = st.columns(2, gap="small")
        with col_complete:
            st.button(
                "Simulate: service completed",
                key="tc_complete_missed",
                icon=":material/task_alt:",
                width="stretch",
                on_click=complete_service,
            )
        with col_end:
            st.button(
                "End demo service",
                key="tc_end_missed",
                icon=":material/stop:",
                width="stretch",
                on_click=end_service,
            )

    render_activity()


if svc:
    service_panel()
else:
    with st.container(border=True):
        s_col1, s_col2 = st.columns(2, gap="small")
        with s_col1:
            service_choice = st.selectbox("Demo service", DEMO_SERVICES, key="tc_service_choice")
        with s_col2:
            duration_choice = st.selectbox(
                "Expected duration (demo timer)",
                DEMO_DURATIONS,
                format_func=lambda item: item[0],
                key="tc_duration_choice",
            )
        if not contacts:
            st.warning(
                "Add at least one trusted contact below before starting a demo service."
            )
        st.button(
            "Simulate: professional has arrived",
            icon=":material/door_open:",
            type="primary",
            disabled=not contacts,
            on_click=start_service,
            args=(service_choice, duration_choice[0], duration_choice[1]),
        )
    render_activity()

st.space("small")

# ---------------------------------------------------------------------------
# Your Trusted Contacts (max 3)
# ---------------------------------------------------------------------------
with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
    st.subheader("Your trusted contacts")
    st.caption(f"**{len(contacts)} of {MAX_CONTACTS}** contacts saved")

if not contacts:
    st.info(
        "No trusted contacts yet. Add one below using a fictional demo number — nothing is ever sent.",
        icon=":material/person_add:",
    )
else:
    for contact in contacts:
        cid = contact["id"]
        with st.container(border=True):
            with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
                with st.container(gap=None):
                    st.markdown(f"**{contact['name']}**")
                    relationship = contact.get("relationship") or "Trusted contact"
                    st.caption(f"{relationship} · {masked_phone(contact['phone'])}")
                st.markdown(":green-badge[Consent confirmed]")

            with st.expander(f"Edit {contact['name']}", icon=":material/edit:"):
                with st.form(key=f"edit_contact_{cid}"):
                    new_name = st.text_input("Name", value=contact["name"])
                    new_relationship = st.text_input(
                        "Relationship (optional)", value=contact.get("relationship", "")
                    )
                    new_phone = st.text_input(
                        "Phone (fictional demo number)",
                        value=contact["phone"],
                        help="Prototype only — please use a fictional demo number.",
                    )
                    saved = st.form_submit_button(
                        "Save changes", icon=":material/save:", type="primary"
                    )
                if saved:
                    error = validate_contact(new_name, new_phone, exclude_id=cid)
                    if error:
                        st.error(error)
                    else:
                        contact["name"] = new_name.strip()
                        contact["relationship"] = new_relationship.strip()
                        contact["phone"] = new_phone.strip()
                        add_activity("Contact updated", new_name.strip())
                        st.success("Contact saved.")
                        st.rerun()

            if st.session_state.get("tc_pending_delete") == cid:
                st.warning(f"Remove **{contact['name']}** from your trusted contacts?")
                col_yes, col_no = st.columns(2, gap="small")
                with col_yes:
                    st.button(
                        "Yes, remove",
                        key=f"tc_confirm_delete_{cid}",
                        icon=":material/delete:",
                        on_click=confirm_delete,
                        args=(cid,),
                        type="primary",
                        width="stretch",
                    )
                with col_no:
                    st.button(
                        "Cancel",
                        key=f"tc_cancel_delete_{cid}",
                        icon=":material/close:",
                        on_click=cancel_delete,
                        width="stretch",
                    )
            else:
                st.button(
                    "Remove contact",
                    key=f"tc_remove_{cid}",
                    icon=":material/delete:",
                    disabled=active,
                    on_click=request_delete,
                    args=(cid,),
                )
                if active:
                    st.caption("Contacts can't be removed while a demo service is in progress.")

# ---------------------------------------------------------------------------
# Add a Trusted Contact
# ---------------------------------------------------------------------------
st.subheader("Add a trusted contact")
if len(contacts) >= MAX_CONTACTS:
    st.info(
        f"You've reached the prototype limit of {MAX_CONTACTS} trusted contacts. "
        "Remove one above to add another.",
        icon=":material/group:",
    )
else:
    with st.container(border=True):
        a_col1, a_col2 = st.columns(2, gap="small")
        with a_col1:
            st.text_input(
                "Contact name", placeholder="Example: Priya Sharma", key="tc_new_name"
            )
        with a_col2:
            st.text_input(
                "Relationship (optional)",
                placeholder="Example: Sister, friend, neighbour",
                key="tc_new_relationship",
            )
        st.text_input(
            "Phone number (fictional demo number, please)",
            placeholder="Example: 9000000001",
            help="Prototype only: use a fictional number. Nothing is ever sent to it.",
            key="tc_new_phone",
        )
        consent = st.checkbox(
            "This person has agreed to be my trusted contact.",
            key="tc_consent_add",
        )
        st.button(
            "Add trusted contact",
            icon=":material/person_add:",
            type="primary",
            disabled=not consent,
            on_click=add_contact_from_inputs,
        )

st.space("small")
st.button(
    "Clear all my demo data",
    key="tc_clear_demo_data",
    icon=":material/delete:",
    on_click=clear_demo_data,
)

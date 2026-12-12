"""Trusted Contacts (Block B) shared logic: session state, validation,
simulated-service state machine and message-preview text builders.

All state lives in st.session_state only (per spec XC-03). Nothing here
sends real messages of any kind.
"""

import re
import time
from datetime import datetime

import streamlit as st

MAX_CONTACTS = 3
DEMO_SERVICES = [
    "Bathroom deep cleaning",
    "Full home deep cleaning",
    "AC foam-jet service",
    "Basic plumbing visit (demo)",
    "Salon-at-home facial (demo)",
]
# (label shown to user, seconds) — demo-scaled clock per spec TC-06.
DEMO_DURATIONS = [
    ("90 seconds (demo timer)", 90),
    ("3 minutes (demo timer)", 180),
    ("5 minutes (demo timer)", 300),
]
EXTEND_SECONDS = 60  # demo extension after a missed check-in

EXAMPLE_CONTACT = {
    "id": 1,
    "name": "Demo Friend (example — replace me)",
    "relationship": "Example",
    "phone": "9000000000",
}


# --------------------------------------------------------------------------
# Session-state initialisation / clearing
# --------------------------------------------------------------------------

def init_trusted_state():
    """Initialise Trusted Contacts keys once (called from app.py)."""
    if st.session_state.get("tc_initialized"):
        return
    st.session_state["tc_initialized"] = True
    st.session_state["tc_contacts"] = [dict(EXAMPLE_CONTACT)]
    st.session_state["tc_next_id"] = 2
    st.session_state["tc_activity"] = []
    st.session_state["tc_service"] = None  # active demo service dict or None
    st.session_state["tc_summary"] = None  # last completed/ended summary
    st.session_state["tc_pending_delete"] = None
    st.session_state["tc_flash"] = None
    st.session_state["tc_add_form_version"] = 0


def clear_demo_data():
    """Callback: remove ALL demo data (contacts, AI chat, notifications)."""
    st.session_state["tc_contacts"] = []
    st.session_state["tc_activity"] = []
    st.session_state["tc_service"] = None
    st.session_state["tc_summary"] = None
    st.session_state["tc_pending_delete"] = None
    st.session_state["tc_flash"] = ("all", "All demo data cleared for this session.")
    # AI Service Guide conversation (Block C keys, if initialised).
    if "ag_messages" in st.session_state:
        st.session_state["ag_messages"] = []
        st.session_state["ag_last_topic"] = None
    # Discovery Notifications preferences + history (Block D keys).
    if "dn_initialized" in st.session_state:
        st.session_state["dn_optin"] = False
        st.session_state["dn_categories"] = ["Home Cleaning", "AC & Appliance Care"]
        st.session_state["dn_history"] = []
        st.session_state["dn_rotation"] = 0
        st.session_state["dn_preview"] = None
        st.session_state["dn_flash"] = None


def pop_flash():
    """Return and clear a one-shot (kind, text) flash message, if any."""
    flash = st.session_state.get("tc_flash")
    st.session_state["tc_flash"] = None
    return flash


def add_activity(label, detail=""):
    now = datetime.now().strftime("%H:%M:%S")
    st.session_state["tc_activity"].append(
        {"time": now, "label": label, "detail": detail}
    )
    # Keep the list short and predictable for the demo.
    st.session_state["tc_activity"] = st.session_state["tc_activity"][-30:]


def service_is_active():
    svc = st.session_state.get("tc_service")
    return bool(svc and svc.get("state") in ("in_progress", "checked_ok", "missed"))


# --------------------------------------------------------------------------
# Contact validation / CRUD helpers
# --------------------------------------------------------------------------

def _digits(phone):
    return re.sub(r"\D", "", phone or "")


def validate_contact(name, phone, exclude_id=None):
    """Return an error string, or None if valid. Fake/demo numbers allowed."""
    if not (name or "").strip():
        return "Please enter the contact's name."
    digits = _digits(phone)
    if len(digits) < 10 or len(digits) > 15:
        return "Please enter a demo phone number with 10–15 digits (fictional numbers are fine)."
    for contact in st.session_state.get("tc_contacts", []):
        if contact["id"] == exclude_id:
            continue
        if _digits(contact.get("phone", "")) == digits:
            return "That phone number is already in your trusted contacts."
    return None


def add_contact_from_inputs():
    """Callback for the Add button: read widget keys, validate, append.

    Runs before the rerun, so clearing the input widgets here is allowed.
    """
    name = st.session_state.get("tc_new_name", "")
    relationship = st.session_state.get("tc_new_relationship", "")
    phone = st.session_state.get("tc_new_phone", "")
    error = validate_contact(name, phone)
    if error:
        st.session_state["tc_flash"] = ("error", error)
        return
    new_id = st.session_state["tc_next_id"]
    st.session_state["tc_next_id"] = new_id + 1
    st.session_state["tc_contacts"].append(
        {
            "id": new_id,
            "name": name.strip(),
            "relationship": relationship.strip(),
            "phone": phone.strip(),
        }
    )
    add_activity("Contact added", name.strip())
    st.session_state["tc_flash"] = (
        "success",
        f"{name.strip()} added as a trusted contact (demo only).",
    )
    st.session_state["tc_new_name"] = ""
    st.session_state["tc_new_relationship"] = ""
    st.session_state["tc_new_phone"] = ""
    st.session_state["tc_consent_add"] = False


def masked_phone(phone):
    digits = _digits(phone)
    if len(digits) >= 4:
        return "••• ••• " + digits[-4:]
    return "•••"


def request_delete(contact_id):
    st.session_state["tc_pending_delete"] = contact_id


def cancel_delete():
    st.session_state["tc_pending_delete"] = None


def confirm_delete(contact_id):
    if service_is_active():
        st.session_state["tc_flash"] = (
            "warning",
            "You can't remove a contact while a demo service is in progress. "
            "Finish or end the demo service first.",
        )
        st.session_state["tc_pending_delete"] = None
        return
    st.session_state["tc_contacts"] = [
        c for c in st.session_state["tc_contacts"] if c["id"] != contact_id
    ]
    st.session_state["tc_pending_delete"] = None
    st.session_state["tc_flash"] = ("success", "Trusted contact removed.")


# --------------------------------------------------------------------------
# Simulated service state machine (callbacks run before rerun)
# --------------------------------------------------------------------------

def _now_label():
    return datetime.now().strftime("%H:%M:%S")


def start_service(service_name, duration_label, duration_seconds):
    """Callback for 'Simulate: professional has arrived'."""
    st.session_state["tc_service"] = {
        "state": "in_progress",
        "service": service_name,
        "duration_label": duration_label,
        "duration_seconds": int(duration_seconds),
        "deadline": time.time() + int(duration_seconds),
        "started_at": _now_label(),
        "missed_announced": False,
        "checked_in_after_missed": False,
        "contact_names": [c["name"] for c in st.session_state["tc_contacts"]],
        # Name + MASKED phone snapshot for alert previews (full numbers are
        # never stored in the service snapshot or shown in previews).
        "contact_snapshot": [
            {"name": c["name"], "phone_masked": masked_phone(c.get("phone", ""))}
            for c in st.session_state["tc_contacts"]
        ],
    }
    st.session_state["tc_summary"] = None
    add_activity(
        "Professional arrived (simulated)",
        f"{service_name} — expected check-in in {duration_label}.",
    )


def mark_checkin_ok():
    svc = st.session_state.get("tc_service")
    if svc and svc.get("state") == "in_progress":
        svc["state"] = "checked_ok"
        add_activity("Check-in OK (demo tap)", "Customer tapped 'I'm okay'.")


def checkin_after_missed():
    """Customer checks in AFTER a missed check-in.

    Moves the visit to checked_ok and appends to the activity log; the
    earlier missed-check-in entries are kept (never erased).
    """
    svc = st.session_state.get("tc_service")
    if svc and svc.get("state") == "missed":
        svc["state"] = "checked_ok"
        svc["checked_in_after_missed"] = True
        add_activity(
            "Checked in after missed check-in (demo tap)",
            "Customer confirmed they're okay after the missed check-in. "
            "The missed check-in remains in this activity log.",
        )


def jump_to_checkin():
    """Test control: move the demo deadline to now so the next tick is missed."""
    svc = st.session_state.get("tc_service")
    if svc and svc.get("state") == "in_progress":
        svc["deadline"] = time.time() - 1


def transition_to_missed():
    """Called by the ticking fragment when the deadline passes unanswered."""
    svc = st.session_state.get("tc_service")
    if svc and svc.get("state") == "in_progress" and not svc.get("missed_announced"):
        svc["state"] = "missed"
        svc["missed_announced"] = True
        add_activity(
            "Missed check-in (simulated)",
            "No 'I'm okay' tap before the demo timer ended. No real alert was sent.",
        )
        count = len(svc.get("contact_snapshot") or svc.get("contact_names") or [])
        add_activity(
            "Simulated missed-check-in alert previews displayed (not sent)",
            f"Alert preview shown for {count} trusted contact(s) — NOT SENT. "
            "No SMS, WhatsApp or push message was actually sent.",
        )


def extend_service():
    svc = st.session_state.get("tc_service")
    if svc and svc.get("state") == "missed":
        svc["state"] = "in_progress"
        svc["missed_announced"] = False
        svc["deadline"] = time.time() + EXTEND_SECONDS
        add_activity(
            "Check-in extended (demo)",
            f"Customer tapped 'I'm okay — extend'; demo timer reset to {EXTEND_SECONDS} seconds.",
        )


def _finish_service(kind, label):
    svc = st.session_state.get("tc_service")
    if not svc:
        return
    st.session_state["tc_summary"] = {
        "kind": kind,  # "completed" or "ended"
        "service": svc["service"],
        "duration_label": svc["duration_label"],
        "contact_names": list(svc.get("contact_names", [])),
        "finished_at": _now_label(),
    }
    st.session_state["tc_service"] = None  # state returns to idle (TC-09)
    add_activity(label, f"{svc['service']}.")


def complete_service():
    _finish_service("completed", "Service completed (simulated)")


def end_service():
    _finish_service("ended", "Demo service ended (simulated)")


def dismiss_summary():
    st.session_state["tc_summary"] = None


# --------------------------------------------------------------------------
# Message preview text (ALL SIMULATED — nothing is ever sent)
# --------------------------------------------------------------------------

def _greeting(contact_name):
    first = (contact_name or "").strip().split(" ")[0] if contact_name else ""
    if not first or first.lower() == "demo":
        return "there"
    return first


def arrival_message(contact_name, service_name, duration_label):
    return (
        f"Hi {_greeting(contact_name)}, the customer who listed you as a trusted "
        f"contact has booked a {service_name}. The professional has arrived. "
        f"Expected duration: {duration_label}. You will be updated when the "
        f"service is finished.\n\n"
        f"— Prototype simulation: in the real product this update would be sent "
        f"when the service starts. Nothing has actually been sent."
    )


def missed_message(contact_name, service_name):
    return (
        f"Hi {_greeting(contact_name)}, missed check-in alert: The customer "
        f"hasn't checked in within the expected time for their "
        f"{service_name}. Please try contacting them to confirm they're okay.\n\n"
        f"— Simulated preview only: this message was NOT SENT. This app cannot "
        f"monitor emergencies or guarantee safety."
    )


def completion_message(contact_name, service_name):
    return (
        f"Hi {_greeting(contact_name)}, the customer's {service_name} is "
        f"finished and the professional has left. Thank you for being their "
        f"trusted contact.\n\n"
        f"— Prototype simulation: in the real product this update would be sent "
        f"when the service finishes. Nothing has actually been sent."
    )

"""Shared UrbanEase consumer app shell and restrained visual system.

Pure presentation/navigation layer inside 05_MVP/. All domain logic, records,
and safety/grounding rules remain authoritative in their backend modules.
"""

from datetime import datetime
from pathlib import Path

import streamlit as st

from ai_guide_logic import PRICING_BY_SERVICE, format_price_type
from notifications_logic import init_notifications_state
from trusted_contacts_logic import init_trusted_state

HERE = Path(__file__).resolve().parent
ASSETS_DIR = HERE / "assets"

PAGE_PATHS = {
    "home": "app_pages/home.py",
    "services": "app_pages/services.py",
    "advisor": "app_pages/ai_guide.py",
    "trusted": "app_pages/trusted_contacts.py",
    "discover": "app_pages/notifications.py",
    "profile": "app_pages/profile.py",
}

CATEGORY_META = {
    "Cleaning & Pest Control": {
        "short": "Cleaning & Pest",
        "icon": ":material/cleaning_services:",
        "tagline": "Home, bathroom & pest care",
    },
    "AC & Appliance Repair": {
        "short": "AC & Appliances",
        "icon": ":material/ac_unit:",
        "tagline": "AC, washer & kitchen care",
    },
    "Women's Salon & Spa": {
        "short": "Women's Salon",
        "icon": ":material/spa:",
        "tagline": "Facials, waxing & spa",
    },
    "Men's Salon & Massage": {
        "short": "Men's Grooming",
        "icon": ":material/content_cut:",
        "tagline": "Haircuts, beard & massage",
    },
    "Electrician, Plumber & Carpenter": {
        "short": "Repairs & Trades",
        "icon": ":material/handyman:",
        "tagline": "Taps, switches, locks & fixes",
    },
    "Painting & Upgrade": {
        "short": "Painting",
        "icon": ":material/format_paint:",
        "tagline": "Rooms, full home & sealants",
    },
    "Wall Panels": {
        "short": "Wall Panels",
        "icon": ":material/wallpaper:",
        "tagline": "Consults & waterproof panels",
    },
    "InstaHelp by UC": {
        "short": "InstaHelp",
        "icon": ":material/bolt:",
        "tagline": "Quick everyday home help",
    },
}


def init_all_session_state():
    """Initialize session state for all three features and shared UI routing."""
    init_trusted_state()
    init_notifications_state()
    if "ag_initialized" not in st.session_state:
        st.session_state["ag_initialized"] = True
        st.session_state["ag_messages"] = []
        st.session_state["ag_last_topic"] = None
    st.session_state.setdefault("ag_prefill_prompt", None)
    st.session_state.setdefault("uc_selected_category", "All")
    st.session_state.setdefault("uc_service_search", "")
    st.session_state.setdefault("uc_location", "Delhi NCR")


def fmt_date(iso_date):
    """Format YYYY-MM-DD cleanly for provenance captions."""
    try:
        return datetime.strptime(iso_date, "%Y-%m-%d").strftime("%d %b %Y")
    except (ValueError, TypeError):
        return str(iso_date)


def get_primary_pricing(service_id):
    """Return the first verified UC pricing dict for a service, or None."""
    records = PRICING_BY_SERVICE.get(service_id, [])
    return records[0] if records else None


def get_service_price_summary(service_id):
    """Return a truthful price label from verified pricing records, or None."""
    rec = get_primary_pricing(service_id)
    return rec["amount_label"] if rec else None


def open_advisor_with(prompt_text):
    """Store a pre-filled prompt and navigate to the AI Home Service Advisor."""
    st.session_state["ag_prefill_prompt"] = prompt_text
    st.switch_page(PAGE_PATHS["advisor"])


def open_services_category(category_name="All"):
    """Select a category filter and navigate to the Services catalogue."""
    st.session_state["uc_selected_category"] = category_name
    st.switch_page(PAGE_PATHS["services"])


def inject_consumer_styles():
    """Apply restrained, compact mobile-first styling on top of config.toml."""
    st.html(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"] {
            overflow-x: hidden;
            background: #FFFFFF;
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 880px;
            margin: 0 auto;
            padding-top: 0.6rem;
            padding-bottom: 2.25rem;
        }
        [data-testid="stHeader"] {
            background: rgba(255, 255, 255, 0.94);
            backdrop-filter: blur(8px);
        }
        h1, h2, h3, h4 {
            color: #16161F !important;
            letter-spacing: -0.015em;
        }
        [data-testid="stCaptionContainer"] {
            color: #45484F !important;
        }
        /* Subtle bordered containers */
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 14px !important;
            border-color: #BEC0CD !important;
            box-shadow: 0 1px 4px rgba(20, 20, 31, 0.03);
        }
        /* Flagship AI Advisor hero card */
        .st-key-uc_feature_advisor_hero [data-testid="stVerticalBlockBorderWrapper"],
        .st-key-uc_feature_advisor [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #F2C4C9 !important;
            background: linear-gradient(135deg, #FFF8F8 0%, #FFFFFF 65%, #FFF2F3 100%) !important;
            box-shadow: 0 3px 12px rgba(220, 53, 69, 0.06);
        }
        .st-key-uc_feature_trusted_card [data-testid="stVerticalBlockBorderWrapper"],
        .st-key-uc_feature_discover_card [data-testid="stVerticalBlockBorderWrapper"],
        .st-key-uc_feature_trusted [data-testid="stVerticalBlockBorderWrapper"],
        .st-key-uc_feature_discover [data-testid="stVerticalBlockBorderWrapper"] {
            background: #FFFFFF !important;
            border-color: #E8E8EE !important;
        }
        /* Understated prototype disclaimer pill */
        .st-key-uc_proto_strip [data-testid="stVerticalBlockBorderWrapper"] {
            background: #F7F7FA !important;
            border-color: #ECECF1 !important;
            border-radius: 10px !important;
            box-shadow: none !important;
            padding: 0.05rem 0.25rem !important;
        }
        .st-key-uc_missed_banner [data-testid="stVerticalBlockBorderWrapper"] {
            background: #FFF5F5 !important;
            border: 1.5px solid #DC3545 !important;
        }
        .st-key-uc_phone_preview [data-testid="stVerticalBlockBorderWrapper"] {
            background: #FAFAFC !important;
            border: 1px solid #E2E2EA !important;
            border-radius: 16px !important;
            box-shadow: 0 3px 10px rgba(20, 20, 31, 0.045);
        }
        /* Restrained compact buttons */
        .stButton > button {
            min-height: 2.1rem !important;
            padding: 0.3rem 0.75rem !important;
            font-size: 0.86rem !important;
            font-weight: 500 !important;
            border-radius: 9px !important;
            line-height: 1.25 !important;
        }
        /* Header compact icon/location buttons */
        .st-key-uc_header_actions .stButton > button,
        .st-key-uc_loc_popover button {
            min-height: 1.95rem !important;
            padding: 0.22rem 0.55rem !important;
            font-size: 0.8rem !important;
            border-radius: 999px !important;
        }
        /* Slim top nav bar */
        .st-key-uc_nav_bar .stButton > button {
            min-height: 1.95rem !important;
            padding: 0.25rem 0.5rem !important;
            font-size: 0.82rem !important;
            border-radius: 8px !important;
        }
        /* Category grid tiles: 4x2 desktop, 2x4 mobile, icon stacked above short label */
        .st-key-uc_cat_grid [data-testid="stHorizontalBlock"] {
            display: grid !important;
            grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
            gap: 0.5rem !important;
        }
        .st-key-uc_cat_grid .stButton > button {
            min-height: 4.1rem !important;
            padding: 0.5rem 0.35rem !important;
            flex-direction: column !important;
            gap: 0.22rem !important;
            background: #FFFFFF !important;
            border: 1px solid #BEC0CD !important;
            border-radius: 12px !important;
            font-size: 0.79rem !important;
            font-weight: 600 !important;
            color: #16161F !important;
            box-shadow: 0 1px 3px rgba(20, 20, 31, 0.03) !important;
        }
        .st-key-uc_cat_grid .stButton > button:hover {
            border-color: #D98E9B !important;
            background: #FFF9FA !important;
        }
        .st-key-uc_cat_grid .stButton > button span[data-testid="stIconMaterial"] {
            color: #DC3545 !important;
            font-size: 1.25rem !important;
        }
        /* Current Streamlit button DOM wraps icon+label in a flex-row span inside
           a single wrapper div, and the label container truncates (ellipsis).
           Fill the grid column, stack icon above label in that wrapper, and
           stop the label truncation so the category name stays visible. */
        .st-key-uc_cat_grid [data-testid="stColumn"] {
            width: 100% !important;
        }
        .st-key-uc_cat_grid .stButton > button > div {
            flex-direction: column !important;
            align-items: center !important;
            width: 100% !important;
        }
        .st-key-uc_cat_grid .stButton > button > div > span[data-has-shortcut] {
            flex-direction: column !important;
            align-items: center !important;
            width: 100% !important;
        }
        .st-key-uc_cat_grid .stButton > button [data-testid="stMarkdownContainer"] {
            overflow: visible !important;
            text-overflow: clip !important;
            white-space: normal !important;
            min-width: 0 !important;
            font-size: 0.79rem !important;
            font-weight: 600 !important;
            line-height: 1.25 !important;
            text-align: center !important;
        }
        .st-key-uc_cat_grid .stButton > button [data-testid="stMarkdownContainer"] p {
            white-space: normal !important;
            font-size: 0.79rem !important;
            font-weight: 600 !important;
            line-height: 1.25 !important;
            text-align: center !important;
        }
        /* Restrained coral link-style feature CTAs */
        .st-key-home_open_advisor button,
        .st-key-home_open_trusted button,
        .st-key-home_open_discover button {
            background: #FFF4F5 !important;
            color: #C82333 !important;
            border: 1px solid #F3C6CB !important;
            font-weight: 600 !important;
            padding: 0.32rem 0.85rem !important;
            min-height: 2rem !important;
            border-radius: 8px !important;
        }
        .st-key-home_open_advisor button {
            background: #DC3545 !important;
            color: #FFFFFF !important;
            border-color: #DC3545 !important;
        }
        .st-key-home_open_advisor button:hover {
            background: #C82333 !important;
        }
        .st-key-home_open_trusted button:hover,
        .st-key-home_open_discover button:hover {
            background: #FFE8EA !important;
            border-color: #E89CA4 !important;
        }
        /* Section heading accent */
        .st-key-uc_section_heading_row {
            border-left: 3.5px solid #DC3545;
            padding-left: 0.6rem;
        }
        .st-key-uc_section_heading_row h3 {
            margin: 0 !important;
            padding: 0 !important;
        }
        /* Readability/contrast pass: Streamlit 1.64 bordered containers are
           the keyed stVerticalBlock itself (theme borderColor drives generic
           bordered cards/inputs), so border visibility is reinforced here
           with border-color only — no layout, size or palette changes. */
        .st-key-uc_feature_advisor_hero,
        .st-key-uc_feature_advisor {
            border-color: #D98E9B !important;
        }
        .st-key-uc_feature_trusted_card,
        .st-key-uc_feature_discover_card,
        .st-key-uc_feature_trusted,
        .st-key-uc_feature_discover,
        .st-key-uc_proto_strip,
        .st-key-uc_phone_preview {
            border-color: #BEC0CD !important;
        }
        .st-key-uc_missed_banner {
            border-color: #DC3545 !important;
        }
        [data-testid="stTextInputRootElement"],
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            border-color: #BEC0CD !important;
        }
        [data-testid="stNotification"] {
            border: 1px solid #BEC0CD !important;
        }
        [data-testid="stExpander"] details {
            border-color: #BEC0CD !important;
        }
        input::placeholder,
        textarea::placeholder {
            color: #55585F !important;
            opacity: 1 !important;
        }
        @media (max-width: 640px) {
            [data-testid="stMainBlockContainer"] {
                padding-left: 0.7rem;
                padding-right: 0.7rem;
                padding-top: 0.45rem;
            }
            .st-key-uc_cat_grid [data-testid="stHorizontalBlock"] {
                grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
                gap: 0.45rem !important;
            }
            .st-key-uc_cat_grid .stButton > button {
                min-height: 3.6rem !important;
                font-size: 0.78rem !important;
            }
        }
        </style>
        """
    )


def render_app_header(current_key):
    """Render compact UrbanEase header (logo, location, bell, profile), nav bar, and disclaimer."""
    history_count = len(st.session_state.get("dn_history") or [])
    notif_optin = bool(st.session_state.get("dn_optin"))
    location = st.session_state.get("uc_location", "Delhi NCR")

    # Compact consumer brand header
    with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="distribute"):
        with st.container(horizontal=True, vertical_alignment="center", gap="small", width="content"):
            st.image(str(ASSETS_DIR / "uc_logo.svg"), width=28)
            with st.container(gap=None, width="content"):
                st.markdown("**UrbanEase**")
                st.caption("A home services experience concept by Urban Company")

        with st.container(horizontal=True, vertical_alignment="center", gap="xsmall", width="content", key="uc_header_actions"):
            with st.popover(location, icon=":material/location_on:", key="uc_loc_popover"):
                st.caption("Researched service pricing & availability scope:")
                st.selectbox(
                    "City",
                    ["Delhi NCR"],
                    key="uc_location_select",
                    label_visibility="collapsed",
                )
            bell_label = f"{history_count}" if history_count else ("On" if notif_optin else "")
            if st.button(
                bell_label,
                key="uc_header_bell",
                icon=":material/notifications:",
                type="secondary",
                help="Discover More Services (simulated alerts)",
            ):
                st.switch_page(PAGE_PATHS["discover"])
            if st.button(
                "",
                key="uc_header_profile",
                icon=":material/person:",
                type="secondary",
                help="Profile & preferences",
            ):
                st.switch_page(PAGE_PATHS["profile"])

    # Slim 4-tab consumer navigation
    nav_items = [
        ("home", "Home", ":material/home:"),
        ("services", "Services", ":material/grid_view:"),
        ("advisor", "Advisor", ":material/psychology:"),
        ("profile", "Profile", ":material/person:"),
    ]
    active_tab = "profile" if current_key in ("profile", "trusted", "discover") else current_key

    with st.container(horizontal=True, gap="small", key="uc_nav_bar"):
        for key, label, icon in nav_items:
            btn_type = "primary" if active_tab == key else "secondary"
            if st.button(
                label,
                key=f"uc_nav_{key}",
                icon=icon,
                type=btn_type,
                width="stretch",
            ):
                if current_key != key:
                    st.switch_page(PAGE_PATHS[key])

    if current_key in ("trusted", "discover"):
        sub_label = "Trusted Contacts" if current_key == "trusted" else "Discover More"
        with st.container(horizontal=True, vertical_alignment="center", gap="small"):
            if st.button("Back to Home", key="uc_sub_back_home", icon=":material/arrow_back:", type="tertiary"):
                st.switch_page(PAGE_PATHS["home"])
            st.caption(f"/ {sub_label}")

    with st.container(border=True, key="uc_proto_strip"):
        st.caption(
            ":material/info: Concept prototype — Not an official Urban Company app. "
            "Check-ins and notifications are simulated previews; session data resets on refresh."
        )

"""Urban Company Consumer App Prototype — MVP entry point.

Run from the project root:  py -m streamlit run 05_MVP/app.py
All MVP files live self-contained inside 05_MVP/.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import streamlit as st

from ui_shell import (
    PAGE_PATHS,
    init_all_session_state,
    inject_consumer_styles,
    render_app_header,
)

st.set_page_config(
    page_title="UrbanEase — Home Services Experience Concept",
    page_icon=":material/home:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_all_session_state()

home_page = st.Page(PAGE_PATHS["home"], title="Home", icon=":material/home:", default=True)
services_page = st.Page(PAGE_PATHS["services"], title="Services", icon=":material/grid_view:")
advisor_page = st.Page(PAGE_PATHS["advisor"], title="AI Home Service Advisor", icon=":material/smart_toy:")
trusted_page = st.Page(PAGE_PATHS["trusted"], title="Trusted Contacts", icon=":material/verified_user:")
discover_page = st.Page(PAGE_PATHS["discover"], title="Discover More Services", icon=":material/notifications:")
profile_page = st.Page(PAGE_PATHS["profile"], title="Profile", icon=":material/person:")

page = st.navigation(
    [
        home_page,
        services_page,
        advisor_page,
        trusted_page,
        discover_page,
        profile_page,
    ],
    position="hidden",
)

PAGE_KEY_MAP = {
    home_page: "home",
    services_page: "services",
    advisor_page: "advisor",
    trusted_page: "trusted",
    discover_page: "discover",
    profile_page: "profile",
}
current_key = PAGE_KEY_MAP.get(page, "home")

inject_consumer_styles()
render_app_header(current_key)

page.run()

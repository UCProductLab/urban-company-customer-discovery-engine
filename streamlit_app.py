"""Urban Company Customer Discovery Engine — Phase 1 (read-only).

Entry point. Uses st.navigation with page scripts in app_pages/.
All data is read from the original research folders; nothing is modified,
and no API key is required in Phase 1.
"""

import streamlit as st

st.set_page_config(
    page_title="Urban Company Customer Discovery Engine",
    page_icon=":material/search:",
    layout="wide",
    initial_sidebar_state="expanded",
)

page = st.navigation(
    {
        "Explore": [
            st.Page("app_pages/overview.py", title="Overview & coverage", icon=":material/home:"),
            st.Page("app_pages/feedback_explorer.py", title="Feedback explorer", icon=":material/search:"),
            st.Page("app_pages/themes.py", title="Themes & unmet needs", icon=":material/category:"),
            st.Page("app_pages/interviews.py", title="Customer interviews", icon=":material/people:"),
        ],
        "Research": [
            st.Page(
                "app_pages/hypotheses_findings.py",
                title="Hypotheses, findings & metric tree",
                icon=":material/lightbulb:",
            ),
            st.Page(
                "app_pages/prompt_validation.py",
                title="Prompt & AI validation",
                icon=":material/science:",
            ),
            st.Page(
                "app_pages/data_quality.py",
                title="Data quality & methodology",
                icon=":material/info:",
            ),
        ],
    },
    position="sidebar",
)

st.title("Urban Company Customer Discovery Engine", icon=":material/search:")
st.caption(
    "Phase 1 · Read-only exploration of the existing customer-feedback research. "
    "Original research files are never modified, and no API key is required."
)

page.run()

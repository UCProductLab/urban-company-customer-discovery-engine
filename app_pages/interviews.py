"""4 · Customer interviews — the 9 active structured responses only."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.content import INTERVIEW_THEMES  # noqa: E402
from uc_engine.data import load_interviews  # noqa: E402
from uc_engine.ui import display_value, load_or_stop, warn  # noqa: E402

interviews = load_or_stop(load_interviews)

st.subheader("9 active customer responses")
warn(
    "**Small, self-selected sample (n = 9).** These are structured phone-interview responses, "
    "not a representative survey: counts describe only these 9 respondents and must not be "
    "generalised to all Urban Company customers. Responses are self-reported and were not verified "
    "against Urban Company booking records. Preliminary themes and hypothesis links are "
    "AI-assisted first-pass coding and require human review."
)
st.caption(
    "Source: `data/interviews_active_anonymised.csv` — deployment copy containing only the 9 approved "
    "active responses (dates only; follow-up consent recoded to Yes/No). "
    "The 5 archived earlier interviews are excluded completely from this app and from the deployment data."
)

with st.container(horizontal=True):
    st.metric("Active respondents", f"{len(interviews):,}", border=True)
    st.metric(
        "Repeat booking within 90 days: Yes",
        f"{(interviews['Rebooked Within 90 Days After First Booking?'] == 'Yes').sum()}",
        border=True,
    )
    st.metric(
        "Needed another service after latest booking",
        f"{(interviews['Needed Another Service After Most Recent Booking?'] == 'Yes, a different service').sum()}",
        border=True,
    )

col_left, col_right = st.columns(2, gap="large")
with col_left:
    with st.container(border=True):
        st.subheader("Rebooked within 90 days after first booking?")
        counts = interviews["Rebooked Within 90 Days After First Booking?"].value_counts()
        st.bar_chart(counts.rename_axis("Response").reset_index(name="Respondents").set_index("Response")["Respondents"], height=260)
        st.caption("Self-reported answer to the first-booking question — not the company's verified repeat-booking metric.")

with col_right:
    with st.container(border=True):
        st.subheader("How comfortable with a professional at home?")
        comfort = interviews["Comfort Having Professional at Home"].value_counts()
        st.bar_chart(comfort.rename_axis("Response").reset_index(name="Respondents").set_index("Response")["Respondents"], height=260)
        st.caption("Comfort/safety is a recurring interview theme (see below).")

with st.container(border=True):
    st.subheader("How a subsequent need was handled")
    handled_counts = interviews["How Need Was Handled"].value_counts()
    handled_df = handled_counts.rename_axis("How need was handled").reset_index(name="Respondents")
    st.bar_chart(handled_df.set_index("How need was handled")["Respondents"], height=340)
    st.dataframe(handled_df, hide_index=True, width="stretch")
    st.caption(
        "Categories are shown exactly as coded in Active_Interviews (including the two "
        "'Not applicable…' wordings). Among the 6 respondents who needed another service, "
        "only 1 reported booking it through Urban Company (see Evidence Log interpretation)."
    )

with st.container(border=True):
    st.subheader("All 9 respondents (summary)")
    summary_cols = [
        "Interview ID",
        "Total Completed UC Bookings",
        "Rebooked Within 90 Days After First Booking?",
        "Needed Another Service After Most Recent Booking?",
        "How Need Was Handled",
        "Comfort Having Professional at Home",
        "Hypothesis Links (tentative)",
    ]
    summary_cols = [c for c in summary_cols if c in interviews.columns]
    st.dataframe(interviews[summary_cols], hide_index=True, width="stretch", height=360)

st.subheader("Inspect one respondent")
selected_id = st.selectbox(
    "Interview ID",
    options=interviews["Interview ID"].astype(str).tolist(),
    key="interview_selector",
)
person = interviews[interviews["Interview ID"].astype(str) == selected_id]
if not person.empty:
    row = person.iloc[0]
    with st.container(border=True):
        st.markdown(f"### {selected_id}")
        st.caption(
            f"Date: {display_value(row.get('Date', row.get('Timestamp', '')))} · "
            f"Last booking: {display_value(row.get('Last Booking Timeframe', ''))} · "
            f"Total completed UC bookings: {display_value(row.get('Total Completed UC Bookings', ''))}"
        )
        detail_pairs = [
            ("Services used", row.get("Services Used", "")),
            ("Rebooked within 90 days after first booking?", row.get("Rebooked Within 90 Days After First Booking?", "")),
            ("Needed another service after most recent booking?", row.get("Needed Another Service After Most Recent Booking?", "")),
            ("How the need was handled", row.get("How Need Was Handled", "")),
            ("Stated reason(s) for not choosing UC", row.get("Stated Reason(s) for Not Choosing UC", "")),
            ("Comfort having a professional at home", row.get("Comfort Having Professional at Home", "")),
            ("Expected post-service follow-up", row.get("Expected Post-Service Follow-up", "")),
            ("First action for an unfamiliar home-service need", row.get("First Action for an Unfamiliar Home-Service Need", "")),
            ("Household / living situation", row.get("Household / Living Situation", "")),
            ("City type", row.get("City Type", "")),
            ("Age group", row.get("Age Group", "")),
            ("Work situation", row.get("Work Situation", "")),
            ("How first found UC", row.get("How First Found UC", "")),
            ("Open to follow-up call?", row.get("Open to Follow-up Call?", "")),
            ("Preliminary themes (AI-assisted; review required)", row.get("Preliminary Themes (AI-assisted; review required)", "")),
            ("Hypothesis links (tentative)", row.get("Hypothesis Links (tentative)", "")),
            ("Evidence / coding notes", row.get("Evidence / Coding Notes", "")),
        ]
        for label, value in detail_pairs:
            st.markdown(f"- **{label}:** {display_value(value)}")

        verbatim = str(row.get("Additional Verbatim Response", "")).strip()
        st.markdown("**Additional verbatim response (open text):**")
        if verbatim:
            st.text(verbatim)
        else:
            st.caption("No open-text response recorded for this respondent.")

with st.container(border=True):
    st.subheader("Emerging interview themes (documented in the Evidence Log)")
    themes_table = pd.DataFrame(
        [
            {
                "Theme": t["theme"],
                "Supporting respondents": t["evidence"],
                "Note": t["note"],
            }
            for t in INTERVIEW_THEMES
        ]
    )
    st.dataframe(themes_table, hide_index=True, width="stretch")
    st.caption(
        "Additional themes (safety/comfort, professional boundaries, post-service recovery, operational "
        "transparency) are kept visible rather than forced into hypotheses H1–H5. Customer suggestions "
        "recorded in interviews are ideas to investigate, not validated product solutions."
    )

"""1 · Overview & coverage."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.data import load_coverage, load_feedback, load_input  # noqa: E402
from uc_engine.ui import load_or_stop  # noqa: E402

feedback = load_or_stop(load_feedback)
coverage, unclassified = load_or_stop(load_coverage)
original = load_or_stop(load_input)

total_collected = len(original)
total_classified = len(feedback)
total_unclassified = len(unclassified)
classified_pct = (total_classified / total_collected) if total_collected else 0.0

st.subheader("What this research covers")
st.write(
    "The project collected **1,294** public customer-feedback records from five sources "
    "(Google Play Store, Apple App Store, YouTube, Reddit and Trustpilot) and AI-assisted "
    "classification was completed for **1,042** of them. The project also adds 9 structured "
    "phone-interview responses, explored on the Customer interviews page."
)
with st.container(horizontal=True):
    st.metric("Total collected feedback", f"{total_collected:,}")
    st.metric(
        "Classified feedback",
        f"{total_classified:,}",
        delta=f"{classified_pct:.1%} of collected",
        border=True,
    )
    st.metric(
        "Unclassified feedback",
        f"{total_unclassified:,}",
    )
    st.metric("Active customer interviews", "9", border=True)

st.caption("Some collected records remain unclassified due to AI usage limits.")

col_left, col_right = st.columns(2, gap="large")
with col_left:
    with st.container(border=True):
        st.subheader("Collected vs classified, by source")
        chart_df = coverage.set_index("Source")[["Collected", "Classified", "Unclassified"]]
        st.bar_chart(chart_df, height=320)
        st.caption(
            "Collected, classified and unclassified records by source. "
            "See the coverage table below for exact source-level counts."
        )

with col_right:
    with st.container(border=True):
        st.subheader("Relevance distribution (classified records only)")
        relevance_counts = (
            feedback["Relevance (display)"].value_counts().rename_axis("Relevance (display)")
        )
        st.bar_chart(relevance_counts.to_frame("Records"), height=320)
        st.caption(
            "Labels are the AI's text-based classification (Relevant / Insufficient information / "
            "Irrelevant). 'Insufficient information' means the text is Urban Company-related but too "
            "vague to identify a specific experience — it is not the same as Irrelevant."
        )

with st.container(border=True):
    st.subheader("Coverage by source")
    display_coverage = coverage.copy()
    display_coverage["Coverage"] = (display_coverage["Coverage"] * 100).round(1).astype(str) + "%"
    display_coverage["Collected"] = display_coverage["Collected"].map(lambda v: f"{v:,}")
    display_coverage["Classified"] = display_coverage["Classified"].map(lambda v: f"{v:,}")
    display_coverage["Unclassified"] = display_coverage["Unclassified"].map(lambda v: f"{v:,}")
    st.dataframe(display_coverage, hide_index=True, width="stretch")
    st.caption(
        "Source totals are computed live from `data/feedback_input.csv` (collected) "
        "and `data/feedback_classified.csv` (classified), joined on Research ID. "
        "Personal names, handles, phone numbers and URLs in quotes are redacted in these deployment copies (see README)."
    )

with st.container(border=True):
    st.subheader("Unclassified records")
    unclassified_by_source = (
        unclassified["Source"].value_counts().rename_axis("Source").reset_index(name="Records")
        if not unclassified.empty
        else pd.DataFrame(columns=["Source", "Records"])
    )
    st.dataframe(unclassified_by_source, hide_index=True, width="content")
    st.write(
        "These records are **excluded from all classified-result charts and filters** in this app. "
        "They remain in the original input file; only their Research IDs and sources are counted "
        "here. Classifying them would require live AI classification, which is out of scope for Phase 1."
    )

with st.container(border=True):
    st.subheader("How to read this dashboard")
    st.markdown(
        "- Start in **Feedback explorer** to read an original customer quote next to its AI classification.\n"
        "- **Themes & unmet needs** separates documented keyword-theme *mentions* from counts of records.\n"
        "- **Customer interviews** covers the 9 active structured responses — a small, self-selected sample, not representative.\n"
        "- **Prompt & AI validation** shows the approved V3 prompt and why its small-sample agreement rates (Golden Set 50%, Fresh 20 80%) are not overall accuracy.\n"
        "- **Data quality & methodology** lists every important warning before you cite a number."
    )

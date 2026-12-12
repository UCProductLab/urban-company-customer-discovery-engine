"""2 · Feedback explorer — original quote beside its AI classification."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.data import CLASSIFICATION_FIELDS, load_feedback  # noqa: E402
from uc_engine.ui import (  # noqa: E402
    download_csv,
    load_or_stop,
    pagination,
    render_feedback_card,
    shortlist,
    warn,
)

feedback = load_or_stop(load_feedback)

st.subheader("Search and filter classified feedback")
st.caption(
    "Each record joins `data/feedback_classified.csv` (AI classification) to "
    "`data/feedback_input.csv` (original quote) on Research ID. "
    "`Rebooked?` is a text-derived label from the prompt's rules — it is **not** verified booking behaviour."
)

with st.container(border=True):
    search = st.text_input(
        "Search quotes and coded fields",
        placeholder="e.g. refund, late, salon, polite…",
        type="search",
        key="explorer_search",
    )

    col_sources, col_relevance, col_rebooked = st.columns(3, gap="large")
    with col_sources:
        source_options = shortlist(feedback["Source"], limit=50)
        selected_sources = st.multiselect(
            "Source", options=source_options, default=[], key="explorer_sources",
            help="Leave empty to include all sources.",
        )
    with col_relevance:
        relevance_options = shortlist(feedback["Relevance (display)"], limit=10)
        selected_relevance = st.multiselect(
            "Relevance (AI label)", options=relevance_options, default=[], key="explorer_relevance",
            help="Leave empty to include all relevance labels, including Insufficient information.",
        )
    with col_rebooked:
        rebooked_options = shortlist(feedback["Rebooked?"], limit=10)
        selected_rebooked = st.multiselect(
            "Rebooked? (text-derived)", options=rebooked_options, default=[], key="explorer_rebooked",
            help="Yes requires explicit text evidence of a later completed booking. Unclear is the most common value.",
        )

    col_service, col_journey, col_evidence = st.columns(3, gap="large")
    with col_service:
        service_options = shortlist(feedback["Service Category"], limit=100)
        selected_services = st.multiselect(
            "Service category (AI label)", options=service_options, default=[], key="explorer_service",
            help="88% of classified records have Service Category = Not stated, so this filter is often empty. 'Not stated' is a genuine coded value, not missing data invented by this app.",
        )
    with col_journey:
        journey_options = shortlist(feedback["Customer Journey Stage"], limit=20)
        selected_journeys = st.multiselect(
            "Customer journey stage", options=journey_options, default=[], key="explorer_journey",
            help="Includes the coded value 'Insufficient information' found in 44 records — flagged on the Data quality page, shown here exactly as stored.",
        )
    with col_evidence:
        evidence_options = shortlist(feedback["Evidence Strength"], limit=10)
        selected_evidence = st.multiselect(
            "Evidence strength", options=evidence_options, default=[], key="explorer_evidence",
            help="Strong = specific first-hand account; Medium = specific second-hand or limited account; Weak = vague/ambiguous.",
        )

filtered = feedback.copy()
if search.strip():
    needle = search.strip().lower()
    haystack_cols = ["Customer Quote", "Research ID"] + CLASSIFICATION_FIELDS
    mask = pd.Series(False, index=filtered.index)
    for col in haystack_cols:
        if col in filtered.columns:
            mask = mask | filtered[col].astype(str).str.lower().str.contains(needle, regex=False)
    filtered = filtered[mask]
if selected_sources:
    filtered = filtered[filtered["Source"].isin(selected_sources)]
if selected_relevance:
    filtered = filtered[filtered["Relevance (display)"].isin(selected_relevance)]
if selected_rebooked:
    filtered = filtered[filtered["Rebooked?"].isin(selected_rebooked)]
if selected_services:
    filtered = filtered[filtered["Service Category"].isin(selected_services)]
if selected_journeys:
    filtered = filtered[filtered["Customer Journey Stage"].isin(selected_journeys)]
if selected_evidence:
    filtered = filtered[filtered["Evidence Strength"].isin(selected_evidence)]

filtered = filtered.reset_index(drop=True)

with st.container(horizontal=True):
    st.metric("Matching records", f"{len(filtered):,}", border=True)
    st.metric("Of classified records", f"{len(feedback):,}", border=True)

if filtered["Quote missing"].any():
    warn("Some matching records have no quote text in the input file; they are shown with an explicit warning on their card.")
if filtered["Source mismatch"].any():
    warn("Some matching records have different Source values in the classification and input files; the classification file's Source is shown. See Data quality & methodology.")

view = st.segmented_control(
    "View", options=["Cards", "Table"], default="Cards", key="explorer_view"
)

download_cols = [
    "Research ID", "Source", "Customer Quote", "Relevance", "Service Category",
    "City", "Customer Journey Stage", "Rebooked?", "Reason", "Alternative Used",
    "Unmet Need", "Customer Expectation", "Trigger for Service", "Evidence Strength",
]
download_cols = [c for c in download_cols if c in filtered.columns]
download_csv(
    filtered[download_cols],
    "Download filtered records as CSV",
    "uc_discovery_engine_filtered_feedback.csv",
    key="explorer_download",
)

if filtered.empty:
    st.info("No classified records match these filters. Try clearing the search or selecting fewer filters — an empty result means the *combination* has no records; it does not mean the underlying value is missing from the dataset.")
    st.stop()

if view == "Table":
    table_cols = [
        "Research ID", "Source", "Customer Quote", "Relevance (display)",
        "Service Category", "Customer Journey Stage", "Rebooked?", "Evidence Strength", "Reason",
    ]
    st.dataframe(
        filtered[table_cols],
        hide_index=True,
        width="stretch",
        height=520,
        column_config={
            "Customer Quote": st.column_config.TextColumn("Customer quote (original)", width="large"),
            "Reason": st.column_config.TextColumn("Reason (AI label)", width="medium"),
        },
        key="explorer_table",
    )
else:
    start, end, label = pagination(len(filtered), key_prefix="explorer", default_size=10)
    st.caption(label)
    for _, row in filtered.iloc[start:end].iterrows():
        render_feedback_card(row)
    st.caption(
        "Values such as 'Not stated' and 'Unclear' are shown exactly as coded by the AI classification — "
        "this app does not fill in missing information. Cards omit Reason/Unmet Need/Expectation lines that are 'Not stated' for that record."
    )

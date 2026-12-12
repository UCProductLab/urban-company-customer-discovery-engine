"""3 · Themes & unmet needs."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.content import MASTER_THEMES  # noqa: E402
from uc_engine.data import is_missing_value, load_feedback  # noqa: E402
from uc_engine.ui import download_csv, load_or_stop, pagination, render_feedback_card, warn  # noqa: E402

feedback = load_or_stop(load_feedback)

st.subheader("Documented preliminary themes")
st.write(
    "The Master Document groups AI-coded Reason, Unmet Need and Customer Expectation text into "
    "preliminary themes using keyword-based grouping:"
)

themes_df = pd.DataFrame(MASTER_THEMES)
with st.container(border=True):
    st.bar_chart(
        themes_df.set_index("Theme")["Preliminary mentions"],
        height=320,
    )
    st.dataframe(themes_df, hide_index=True, width="content")

warn(
    "**Mentions are not unique customers.** A single record could contribute to several themes, "
    "so these figures represent keyword-grouped text mentions in the classified dataset — not a "
    "count of customers, and not proportions of all Urban Company customers. They are reproduced "
    "from the Master Document; this Phase 1 app does not re-run or alter that grouping."
)

st.subheader("Explore the coded fields behind the themes")
st.write(
    "Use the live explorer below to read the actual feedback behind the AI-coded `Reason`, "
    "`Unmet Need` and `Customer Expectation` fields. Counts here are **records per exact coded "
    "value** (with `Not stated` excluded) — a different thing from the keyword-theme mentions above."
)

field_options = ["Reason", "Unmet Need", "Customer Expectation"]
field_labels = {
    "Reason": "Reason",
    "Unmet Need": "Unmet need",
    "Customer Expectation": "Customer expectation",
}

relevant_only = st.checkbox(
    "Only Relevant records",
    value=True,
    key="themes_relevant_only",
    help="Relevant records carry the specific experience text; Insufficient Information and Irrelevant records usually have little or no coded reason.",
)
base = feedback[feedback["Relevance (display)"] == "Relevant"] if relevant_only else feedback
scope_label = "Relevant records" if relevant_only else "all classified records"

field = st.selectbox(
    "Coded field to explore", options=field_options, format_func=lambda f: field_labels[f],
    key="themes_field",
)
field_title = field_labels[field]

non_missing = base[~base[field].map(is_missing_value)]
with st.container(horizontal=True):
    st.metric(f"{scope_label} analysed", f"{len(base):,}", border=True)
    st.metric(
        f"Records with a stated {field_title.lower()}",
        f"{len(non_missing):,}",
        delta=f"{(len(non_missing) / len(base) if len(base) else 0):.1%} of analysed",
        border=True,
    )
    st.metric("Distinct stated values", f"{non_missing[field].nunique():,}", border=True)

search = st.text_input(
    f"Search within {field_title} and quotes",
    placeholder="e.g. refund, price, late, safety…",
    type="search",
    key="themes_search",
)

view_df = non_missing.copy()
if search.strip():
    needle = search.strip().lower()
    mask = (
        view_df[field].astype(str).str.lower().str.contains(needle, regex=False)
        | view_df["Customer Quote"].astype(str).str.lower().str.contains(needle, regex=False)
        | view_df["Research ID"].astype(str).str.lower().str.contains(needle, regex=False)
    )
    view_df = view_df[mask]

top_values = (
    view_df[field].value_counts().head(15).rename_axis(field_title).reset_index(name="Records")
)
with st.container(border=True):
    st.subheader(f"Most repeated exact {field_title} values")
    if top_values.empty:
        st.info("No stated values match the current search.")
    else:
        st.bar_chart(top_values.set_index(field_title)["Records"], height=300)
        st.dataframe(top_values, hide_index=True, width="stretch")
    st.caption(
        "Exact coded values are mostly unique free text, so even the most repeated value may "
        "cover only a handful of records. Counts are records, not customers."
    )

exact_value = st.selectbox(
    "Inspect records with one exact value (optional)",
    options=["All values"] + top_values[field_title].astype(str).tolist(),
    index=0,
    key="themes_exact_value",
    help="Lists only the most repeated exact values shown above. Use search to find rarer values.",
)
if exact_value != "All values":
    view_df = view_df[view_df[field].astype(str) == exact_value]

st.metric("Records to inspect", f"{len(view_df):,}", border=True)
download_csv(
    view_df[
        [c for c in ["Research ID", "Source", "Customer Quote", "Relevance (display)", "Service Category", field] if c in view_df.columns]
    ],
    f"Download inspected {field_title} records as CSV",
    f"uc_discovery_engine_{field.lower().replace(' ', '_')}.csv",
    key="themes_download",
)

if view_df.empty:
    st.info("No records match. Try a different search term or turn off 'Only Relevant records'.")
    st.stop()

start, end, label = pagination(len(view_df), key_prefix="themes", default_size=10)
st.caption(label)
for _, row in view_df.iloc[start:end].iterrows():
    render_feedback_card(row)

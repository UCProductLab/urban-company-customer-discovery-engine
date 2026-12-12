"""6 · Prompt & AI validation."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.content import VALIDATION_LIMITATIONS  # noqa: E402
from uc_engine.data import (  # noqa: E402
    display_relevance,
    is_missing_value,
    load_fresh20,
    load_golden_comparison,
    load_pipeline_counts,
    load_prompt_text,
    load_validation_extras,
)
from uc_engine.ui import load_or_stop, warn  # noqa: E402

prompt_text = load_or_stop(load_prompt_text)
golden = load_or_stop(load_golden_comparison)
fresh, fresh_missing_ai = load_or_stop(load_fresh20)
extras = load_or_stop(load_validation_extras)
pipeline = load_or_stop(load_pipeline_counts)

st.subheader("Approved canonical prompt (V3)")
st.write(
    "The classification prompt approved for this project is "
    "`final_classification_prompt_cloudflare_v3.txt`. It instructs the model to classify each "
    "feedback entry using only explicitly stated information: missing information is `Not stated`, "
    "ambiguity is `Unclear`, positive feedback never proves rebooking, and allegations stay unverified."
)
with st.container(border=True):
    with st.expander("Show the full V3 prompt text", expanded=False):
        st.code(prompt_text.strip(), language="text", height=520)
    st.caption(
        "Returned fields: Research ID, Relevance, Service Category, City, Household Type, "
        "How Customer Found UC, Customer Journey Stage, Customer Expectation, Trigger for Service, "
        "Rebooked?, Reason, Alternative Used, Unmet Need, Evidence Strength (valid JSON only)."
    )

warn(
    "**50% (Golden Set) and 80% (Fresh 20) are small-sample agreement rates, not overall model "
    "accuracy.** Neither sample is large or independent enough to estimate performance across all "
    "1,294 records. The Evidence Log states this explicitly; it is repeated here because these "
    "numbers are easy to misquote."
)


def agreement_pct(labels_a, labels_b) -> float | None:
    pairs = [
        (display_relevance(a), display_relevance(b))
        for a, b in zip(labels_a, labels_b)
        if str(a).strip() and str(b).strip()
    ]
    if not pairs:
        return None
    matches = sum(1 for a, b in pairs if a == b)
    return matches / len(pairs)


golden_original_pct = agreement_pct(golden["Manual Label (display)"], golden["AI Relevance (original)"])
golden_revised_pct = agreement_pct(golden["Manual Label (display)"], golden["AI Relevance (revised)"])
fresh_pct = agreement_pct(fresh["Manual Label (display)"], fresh["AI Label (display)"])

irrelevant_ai = extras["irrelevant_ai"]
sheet1 = extras["relevance_checks"]
company_book = extras["company_docs"]
tuning_results = extras["tuning_results"]

with st.container(border=True):
    st.subheader("Validation results computed from the source files")
    rows = []
    if golden_original_pct is not None:
        rows.append(
            {
                "Exercise": "Golden Set — original AI run",
                "Agreement": f"{golden_original_pct:.0%} ({int(golden['Original match'].sum())}/{len(golden)})",
                "Reading": "Small (n=20), collaboratively labelled; no Irrelevant examples.",
            }
        )
    if golden_revised_pct is not None:
        rows.append(
            {
                "Exercise": "Golden Set — revised prompt run",
                "Agreement": f"{golden_revised_pct:.0%} ({int(golden['Revised match'].sum())}/{len(golden)})",
                "Reading": "Same 20 entries; revision did not improve agreement on this set.",
            }
        )
    if fresh_pct is not None:
        match_count = int(fresh["Match (computed)"].sum())
        rows.append(
            {
                "Exercise": "Fresh 20 — updated prompt",
                "Agreement": f"{fresh_pct:.0%} ({match_count}/{len(fresh)})",
                "Reading": "Separate 20-comment sample (4 per source); not dataset-wide accuracy.",
            }
        )
    rows.append(
        {
            "Exercise": "Irrelevant validation (YouTube, n=5)",
            "Agreement": (
                f"{int((irrelevant_ai['AI Relevance'] == 'Irrelevant').sum())}/5 classified Irrelevant"
                if not irrelevant_ai.empty
                else "—"
            ),
            "Reading": "All five from YouTube; very small sample.",
        }
    )
    if not sheet1.empty and "Expected Classification" in sheet1.columns:
        controlled_matches = int(
            (sheet1["Expected Classification"].map(display_relevance) == sheet1["AI Classification"].map(display_relevance)).sum()
        ) if "AI Classification" in sheet1.columns else 0
        rows.append(
            {
                "Exercise": "Controlled relevance checks (synthetic, n=3)",
                "Agreement": f"{controlled_matches}/3 expected classifications matched",
                "Reading": "Hand-written test sentences, not customer feedback.",
            }
        )
    if not company_book.empty and "Result" in company_book.columns:
        pass_count = int((company_book["Result"].astype(str).str.lower() == "pass").sum())
        rows.append(
            {
                "Exercise": "Company-document validation (n=6)",
                "Agreement": f"{pass_count}/6 reported Pass",
                "Reading": "Checks company claims are not read as customer experience; human review still required.",
            }
        )
    if not tuning_results.empty:
        tuning_counts = tuning_results["Relevance"].map(display_relevance).value_counts()
        distribution = ", ".join(f"{k}: {v}" for k, v in tuning_counts.items())
        rows.append(
            {
                "Exercise": "Initial 30-entry prompt test",
                "Agreement": "Not an accuracy score (no ground truth)",
                "Reading": f"AI predictions only — {distribution}.",
            }
        )
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")

with st.container(border=True):
    st.subheader("Validation limitations")
    for item in VALIDATION_LIMITATIONS:
        st.markdown(f"- {item}")
    if fresh_missing_ai:
        st.markdown(
            f"- File-completeness note: `fresh_20_ai_validation.csv` has 19 rows and is missing "
            f"{', '.join('`' + i + '`' for i in fresh_missing_ai)}; the 20-row comparison file "
            "includes that record, so Fresh 20 agreement above is computed from the comparison file "
            "and verified against the human labels."
        )

st.subheader("Golden Set explorer (20 entries)")
st.caption(
    "Human-reviewed labels vs the original and revised AI runs. Mismatches concentrate on the "
    "Insufficient-information vs Irrelevant/Relevant boundary — exactly what later prompt safeguards targeted."
)
golden_display = golden[
    [
        "Research ID", "Source", "Customer Quote", "Manual Label (display)",
        "AI Relevance (original)", "Original match", "AI Relevance (revised)", "Revised match",
    ]
    + ([c for c in ["Manual Reason"] if c in golden.columns])
].copy()
# Keep the table readable: drop duplicated raw label column if present twice.
golden_display = golden_display.loc[:, ~golden_display.columns.duplicated()]
st.dataframe(
    golden_display,
    hide_index=True,
    width="stretch",
    height=520,
    column_config={
        "Customer Quote": st.column_config.TextColumn("Customer quote", width="large"),
        "Manual Reason": st.column_config.TextColumn("Human reason", width="medium"),
    },
    key="golden_table",
)

st.subheader("Fresh 20 explorer (20 entries)")
st.caption("Human labels were assigned before the AI ran. 16 of 20 matched; the 4 mismatches are visible in the table.")
fresh_display_cols = [
    "Research ID", "Source", "Customer Quote", "Manual Label (display)",
    "AI Label (display)", "Match (computed)", "Manual Reason", "AI Reason",
]
fresh_display_cols = [c for c in fresh_display_cols if c in fresh.columns]
st.dataframe(
    fresh[fresh_display_cols],
    hide_index=True,
    width="stretch",
    height=520,
    column_config={
        "Customer Quote": st.column_config.TextColumn("Customer quote", width="large"),
    },
    key="fresh_table",
)

with st.container(border=True):
    st.subheader("How the 1,042 classified records were produced")
    st.dataframe(pipeline, hide_index=True, width="stretch")
    st.caption(
        "Cloudflare V3 classified 900 records; the remaining 394 (input order) were sent for Groq "
        "classification, which succeeded for 142 more, giving the combined 1,042. Error rows are "
        "pipeline attempts, not extra records — IDs overlap between stages (e.g. one Cloudflare "
        "error ID was recovered in the Cloudflare results, and five were recovered via Groq). "
        "The 252 still-unclassified records are all YouTube (see Overview)."
    )
    if not irrelevant_ai.empty and irrelevant_ai["AI parse error"].astype(str).str.strip().ne("").any():
        warn("Some raw AI outputs in the validation files could not be parsed as JSON and are shown with empty AI labels rather than invented values.")

"""7 · Data quality & methodology."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.content import SAMPLING_NOTES  # noqa: E402
from uc_engine.data import (  # noqa: E402
    ALLOWED_JOURNEY_STAGES,
    CLASSIFICATION_FIELDS,
    load_coverage,
    load_feedback,
    load_input,
    load_interviews,
)
from uc_engine.ui import load_or_stop, warn  # noqa: E402

feedback = load_or_stop(load_feedback)
coverage, unclassified = load_or_stop(load_coverage)
original = load_or_stop(load_input)
interviews = load_or_stop(load_interviews)

st.subheader("Read these warnings before citing any number")
warn(
    "The **252 unclassified records are all YouTube** (AI provider daily limits). Classified-result "
    "shares therefore understate YouTube and cannot be read as the full 1,294-record distribution."
)
warn(
    "`Rebooked?` is a **text-derived AI label**, not verified booking behaviour: Yes requires explicit "
    "text evidence, Unclear is the default. Public feedback does not establish whether a customer "
    "rebooked within 90 days."
)
warn(
    "The 9 interviews are a **small, self-selected sample** (all Tier-1 city types in the active set). "
    "They explain motivations; they do not estimate population rates."
)
warn(
    "**Keyword-theme mentions are not unique customers.** A record can contribute to several documented "
    "themes (see Themes & unmet needs)."
)

st.subheader("Missingness in the classified dataset (1,042 records)")
st.write(
    "The prompt requires `Not stated` when information is absent from the customer's text. "
    "High `Not stated` rates below therefore mostly mean **customers did not mention these things** — "
    "not that this app failed to load them. Blank cells (empty strings) are counted with `Not stated`."
)
missing_rows = []
for field in CLASSIFICATION_FIELDS:
    values = feedback[field].astype(str).str.strip()
    missing = int(((values == "") | (values.str.lower() == "not stated")).sum())
    missing_rows.append(
        {
            "Field": field,
            "Not stated or blank": f"{missing:,} ({missing / len(feedback):.1%})",
            "Usable values": f"{len(feedback) - missing:,}",
            "_missing_n": missing,
        }
    )
missing_df = pd.DataFrame(missing_rows)
with st.container(border=True):
    st.bar_chart(missing_df.set_index("Field")["_missing_n"], height=380)
    st.dataframe(
        missing_df[["Field", "Not stated or blank", "Usable values"]],
        hide_index=True,
        width="stretch",
    )
    st.caption(
        "City (97.7% Not stated) and Household Type (99.7%) carry almost no usable information and are "
        "deliberately not offered as headline filters. Service Category is Not stated for 88.2% of records."
    )

st.subheader("Specific defects found in the coded data")
defects = []

how_found_as_source = feedback[
    (feedback["How Customer Found UC"].astype(str).str.strip() == feedback["Source"].astype(str).str.strip())
    & (feedback["How Customer Found UC"].astype(str).str.strip() != "")
    & (feedback["How Customer Found UC"].astype(str).str.lower() != "not stated")
]
how_found_breakdown = how_found_as_source["Source"].astype(str).str.strip().value_counts()
how_found_detail = ", ".join(f"{k} × {v}" for k, v in how_found_breakdown.items()) or "none"
defects.append(
    {
        "Issue": "Feedback source copied into 'How Customer Found UC'",
        "Count": f"{len(how_found_as_source):,} records ({how_found_detail})",
        "Why it matters": (
            "Where the customer was *collected* (e.g. Google Play Store) is not how they discovered "
            "Urban Company. The V3 prompt explicitly forbids this inference, yet it appears in the coded "
            "data. Do not use this field as a discovery-channel finding."
        ),
    }
)

invalid_journey = feedback[
    ~feedback["Customer Journey Stage"].astype(str).str.strip().isin(ALLOWED_JOURNEY_STAGES)
]
invalid_values = invalid_journey["Customer Journey Stage"].astype(str).str.strip().value_counts()
invalid_text = ", ".join(f"'{k}' × {v}" for k, v in invalid_values.items()) or "none"
defects.append(
    {
        "Issue": "Invalid Customer Journey Stage values",
        "Count": f"{len(invalid_journey):,} records ({invalid_text})",
        "Why it matters": (
            "The prompt allows only Discovery / Consideration / Booking / Service Delivery / Post-Service / "
            "Repeat Booking (or Not stated). Off-vocabulary values are preserved exactly as stored in the "
            "Feedback explorer and flagged here — not silently relabelled."
        ),
    }
)

evidence_not_stated = int((feedback["Evidence Strength"].astype(str).str.strip().str.lower() == "not stated").sum())
defects.append(
    {
        "Issue": "Evidence Strength = Not stated",
        "Count": f"{evidence_not_stated:,} records",
        "Why it matters": "These Groq-classified records have no usable evidence-strength label; treat their strength as unknown, not Weak.",
    }
)

raw_blank = int((feedback["AI Rebooked? Raw"].astype(str).str.strip() == "").sum()) if "AI Rebooked? Raw" in feedback.columns else 0
defects.append(
    {
        "Issue": "AI Rebooked? Raw blank",
        "Count": f"{raw_blank:,} records",
        "Why it matters": "The raw model value is absent for the Groq portion of the combined file (the normalised Rebooked? column is still present). This app displays the normalised column.",
    }
)

duplicate_quotes = int(original["Customer Quote"].astype(str).str.strip().duplicated().sum())
defects.append(
    {
        "Issue": "Duplicate quote strings in the input",
        "Count": f"{duplicate_quotes:,} rows share a quote with an earlier row",
        "Why it matters": (
            "Short texts repeat legitimately (e.g. 'good' appears many times under distinct Research IDs). "
            "Deduplicating by quote text would delete real records — always count by Research ID."
        ),
    }
)

quote_missing_classified = int(feedback["Quote missing"].sum()) if "Quote missing" in feedback.columns else 0
defects.append(
    {
        "Issue": "Classified records with no input quote",
        "Count": f"{quote_missing_classified:,} of 1,042",
        "Why it matters": "Every classified record was found in the input file during the join. If this ever became non-zero, affected cards show an explicit warning.",
    }
)

source_mismatch = int(feedback["Source mismatch"].sum()) if "Source mismatch" in feedback.columns else 0
defects.append(
    {
        "Issue": "Source disagrees between classification and input files",
        "Count": f"{source_mismatch:,} of 1,042",
        "Why it matters": "The join was verified on Research ID; the classified file's Source is displayed. A non-zero count here (checked live) would indicate file drift.",
    }
)

with st.container(border=True):
    st.dataframe(pd.DataFrame(defects), hide_index=True, width="stretch", height=420)

st.subheader("Sampling and source biases")
with st.container(border=True):
    st.dataframe(pd.DataFrame(SAMPLING_NOTES), hide_index=True, width="stretch", height=420)
    st.caption(
        "Documented collection design (Master Document / Evidence Log / workbook data_audit). "
        "Public reviews are unverified customer claims — allegations in quotes are not established facts, "
        "and second-hand accounts are coded Medium evidence at best."
    )

with st.container(border=True):
    st.subheader("Classification coverage (live counts)")
    display_coverage = coverage.copy()
    display_coverage["Coverage"] = (display_coverage["Coverage"] * 100).round(1).astype(str) + "%"
    st.dataframe(display_coverage, hide_index=True, width="stretch")
    st.caption(
        f"Unclassified records: {len(unclassified):,} — by source: "
        + (", ".join(f"{k} × {v}" for k, v in unclassified["Source"].value_counts().items()) or "none")
        + ". Nine additional blank-text YouTube rows exist in the master workbook's research_analysis "
        "sheet but have no text to classify and are not in the 1,294-count input file."
    )

st.subheader("Methodology in brief")
with st.container(border=True):
    st.markdown(
        "- **Sources:** Google Play Store (500, balanced 100/star), Apple App Store (200), YouTube (522 collected / 513 with text in the input), Reddit (51) and Trustpilot (30) — collected into the master workbook, then exported to the 1,294-record classification input.\n"
        "- **Classification:** AI-assisted (Cloudflare V3 for 900 records, Groq for 142 of the remainder) using the approved V3 prompt's codebook: relevance, service, city, household, discovery, journey stage, expectation, trigger, rebooked, reason, alternative, unmet need, evidence strength.\n"
        "- **Validation:** small human-labelled exercises (Golden Set 20, Fresh 20, controlled checks) — agreement on those samples only; see Prompt & AI validation.\n"
        "- **Interviews:** 9 structured phone-interview responses (active sheet). Two contradictory records (INT_001, INT_003) were corrected during data cleaning, as documented in the Evidence Log.\n"
        "- **Analysis boundary:** public feedback shows experience patterns; it does not by itself establish individual 90-day repeat behaviour. Actual repeat rates need internal booking data."
    )

with st.container(border=True):
    st.subheader("Files used by this app (all read-only)")
    st.markdown(
        "- `data/feedback_classified.csv` — 1,042 classified records (deployment copy)\n"
        "- `data/feedback_input.csv` — 1,294 records with quotes (deployment copy; personal names, handles, phone numbers and URLs redacted — see `data/redaction_log.csv`)\n"
        "- `data/interviews_active_anonymised.csv` — 9 active interviews only (dates only; follow-up consent Yes/No); archived interviews are not in the deployment data at all\n"
        "- `data/prompt_cloudflare_v3.txt` — approved canonical prompt (deployment copy)\n"
        "- Validation deployment copies listed on the Prompt & AI validation page (Golden Set, Fresh 20, controlled/company-document checks, prompt-tuning results)\n"
        "- `data/pipeline_counts.csv` — aggregate pipeline stage counts only (no record identifiers, no provider error messages)\n\n"
        "The app reads only deployment copies under `data/`, never modifies any file, requires no API key, and implements no live AI classification in Phase 1. Original research folders are not part of the deployed app."
    )
    st.caption(f"Active interview rows loaded: {len(interviews)} (expected 9).")

"""Data loading for the Urban Company Customer Discovery Engine.

The deployment app is strictly read-only and reads **only** the deployment
copies under ``data/`` relative to the project root. Original research
folders are never read or written by the deployed app.

Paths are resolved relative to this file, so the app keeps working when the
whole project folder is moved or deployed elsewhere.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

# Relative deployment paths (as shown to users when a file is missing).
# These are the ONLY files the deployed app reads.
PATHS = {
    "classified": "data/feedback_classified.csv",
    "input": "data/feedback_input.csv",
    "interviews": "data/interviews_active_anonymised.csv",
    "prompt_v3": "data/prompt_cloudflare_v3.txt",
    "golden_human": "data/validation_golden_human.csv",
    "golden_ai": "data/validation_golden_ai.csv",
    "golden_revised": "data/validation_golden_revised.csv",
    "fresh_human": "data/validation_fresh_human.csv",
    "fresh_ai": "data/validation_fresh_ai.csv",
    "fresh_comparison": "data/validation_fresh_comparison.csv",
    "irrelevant_ai": "data/validation_irrelevant_ai.csv",
    "relevance_checks": "data/validation_relevance_checks.csv",
    "company_docs": "data/validation_company_docs.csv",
    "tuning_results": "data/validation_tuning_results.csv",
    "pipeline_counts": "data/pipeline_counts.csv",
}

CLASSIFICATION_FIELDS = [
    "Relevance",
    "Service Category",
    "City",
    "Household Type",
    "How Customer Found UC",
    "Customer Journey Stage",
    "Customer Expectation",
    "Trigger for Service",
    "Rebooked?",
    "Reason",
    "Alternative Used",
    "Unmet Need",
    "Evidence Strength",
]

# Values defined by the V3 prompt for Customer Journey Stage. Anything else
# (e.g. "Insufficient information" appearing as a journey stage) is flagged
# on the Data quality page rather than silently relabelled.
ALLOWED_JOURNEY_STAGES = {
    "Discovery",
    "Consideration",
    "Booking",
    "Service Delivery",
    "Post-Service",
    "Repeat Booking",
    "Not stated",
}

_RELEVANCE_DISPLAY = {
    "relevant": "Relevant",
    "irrelevant": "Irrelevant",
    "insufficient information": "Insufficient information",
    "insufficient info": "Insufficient information",
}


def resolve(rel_path: str) -> Path:
    return PROJECT_ROOT / rel_path


def is_missing_value(value) -> bool:
    """True when a coded field holds no information in the source data.

    The classification files encode missing information as the literal
    string "Not stated" (per the prompt); blank strings are treated the
    same way for counting purposes only. Display code never invents values.
    """
    return str(value).strip().lower() in {"", "not stated"}


def display_relevance(value) -> str:
    """Normalise only the capitalisation of the Relevance label for display."""
    text = str(value).strip()
    return _RELEVANCE_DISPLAY.get(text.lower(), text)


def _require_columns(df: pd.DataFrame, expected: list[str], rel_path: str) -> None:
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise ValueError(
            f"`{rel_path}` is missing expected column(s): {', '.join(missing)}. "
            f"Found columns: {', '.join(str(c) for c in df.columns)}."
        )


def _clean_frame(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    for col in df.columns:
        if df[col].dtype == object or str(df[col].dtype).startswith("string"):
            df[col] = df[col].fillna("").astype(str).str.strip()
    return df


def read_csv(rel_path: str, expected_columns: list[str] | None = None) -> pd.DataFrame:
    """Read a CSV safely (UTF-8 BOM first, Latin-1 fallback), all values as text."""
    path = resolve(rel_path)
    if not path.is_file():
        raise FileNotFoundError(
            f"Required deployment data file not found: `{rel_path}`. "
            "Run the app from the project root with the `data/` folder next to "
            "`streamlit_app.py`."
        )
    try:
        df = pd.read_csv(
            path, dtype=str, keep_default_na=False, encoding="utf-8-sig", engine="python"
        )
    except UnicodeDecodeError:
        df = pd.read_csv(
            path, dtype=str, keep_default_na=False, encoding="latin-1", engine="python"
        )
    df = _clean_frame(df)
    if expected_columns:
        _require_columns(df, expected_columns, rel_path)
    return df


def parse_ai_output(raw) -> dict:
    """Parse one raw AI-output cell (JSON array, optionally code-fenced)."""
    text = str(raw).strip()
    if not text:
        return {}
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return {"_parse_error": "Could not parse this AI output as JSON."}
    if isinstance(parsed, list):
        for item in parsed:
            if isinstance(item, dict):
                return item
        return {}
    return parsed if isinstance(parsed, dict) else {}


@st.cache_data(ttl=600, max_entries=16)
def load_classified() -> pd.DataFrame:
    return read_csv(
        PATHS["classified"],
        expected_columns=["Research ID", "Source", "Relevance"] + CLASSIFICATION_FIELDS[1:],
    )


@st.cache_data(ttl=600, max_entries=16)
def load_input() -> pd.DataFrame:
    return read_csv(
        PATHS["input"],
        expected_columns=["Research ID", "Source", "Customer Quote"],
    )


@st.cache_data(ttl=600, max_entries=16)
def load_feedback() -> pd.DataFrame:
    """Classified records joined to their original quotes on Research ID."""
    classified = load_classified()
    original = load_input()
    merged = classified.merge(
        original,
        on="Research ID",
        how="left",
        suffixes=("_classified", "_input"),
        indicator="_join",
    )
    merged = merged.rename(
        columns={"Source_classified": "Source", "Source_input": "Source (input file)"}
    )
    merged["Source"] = merged["Source"].where(
        merged["Source"].astype(str).str.strip() != "", merged["Source (input file)"]
    )
    merged["Source mismatch"] = (
        (merged["Source"].astype(str).str.strip() != "")
        & (merged["Source (input file)"].astype(str).str.strip() != "")
        & (merged["Source"] != merged["Source (input file)"])
    )
    merged["Quote missing"] = merged["Customer Quote"].astype(str).str.strip() == ""
    merged["_join"] = merged["_join"].astype(str)
    merged["Relevance (display)"] = merged["Relevance"].map(display_relevance)
    return merged.drop(columns=["_join"])


@st.cache_data(ttl=600, max_entries=8)
def load_coverage():
    """Return (coverage table by source, unclassified input records)."""
    original = load_input()
    classified = load_classified()
    classified_ids = set(classified["Research ID"].astype(str).str.strip())
    unclassified = original[
        ~original["Research ID"].astype(str).str.strip().isin(classified_ids)
    ].copy()

    rows = []
    for source, group in original.groupby("Source", dropna=False):
        collected = len(group)
        n_classified = int(
            group["Research ID"].astype(str).str.strip().isin(classified_ids).sum()
        )
        rows.append(
            {
                "Source": source,
                "Collected": collected,
                "Classified": n_classified,
                "Unclassified": collected - n_classified,
                "Coverage": (n_classified / collected) if collected else 0.0,
            }
        )
    coverage = pd.DataFrame(rows).sort_values("Collected", ascending=False)
    return coverage.reset_index(drop=True), unclassified.reset_index(drop=True)


@st.cache_data(ttl=600, max_entries=8)
def load_interviews() -> pd.DataFrame:
    """The 9 anonymised active interviews from the deployment CSV.

    The deployment file contains only the 9 approved active responses
    (dates only, follow-up consent recoded to Yes/No). Archived interviews
    and raw response sheets are not part of the deployment data at all.
    """
    df = read_csv(
        PATHS["interviews"],
        expected_columns=[
            "Interview ID",
            "Date",
            "Rebooked Within 90 Days After First Booking?",
            "Needed Another Service After Most Recent Booking?",
            "How Need Was Handled",
            "Comfort Having Professional at Home",
            "Preliminary Themes (AI-assisted; review required)",
            "Hypothesis Links (tentative)",
            "Additional Verbatim Response",
        ],
    )
    return df


@st.cache_data(ttl=600, max_entries=4)
def load_prompt_text() -> str:
    rel_path = PATHS["prompt_v3"]
    path = resolve(rel_path)
    if not path.is_file():
        raise FileNotFoundError(
            f"Required prompt file not found: `{rel_path}`. "
            "Keep the `data/` folder next to `streamlit_app.py`."
        )
    return path.read_text(encoding="utf-8-sig", errors="replace")


def _load_raw_ai_table(rel_path: str) -> pd.DataFrame:
    df = read_csv(rel_path, expected_columns=["Research ID", "AI Output"])
    parsed = df["AI Output"].map(parse_ai_output)
    out = pd.DataFrame(
        {
            "Research ID": df["Research ID"],
            "AI Relevance": [display_relevance(p.get("Relevance", "")) for p in parsed],
            "AI Rebooked?": [str(p.get("Rebooked?", "")).strip() for p in parsed],
            "AI Evidence Strength": [
                str(p.get("Evidence Strength", "")).strip() for p in parsed
            ],
            "AI parse error": [str(p.get("_parse_error", "")) for p in parsed],
        }
    )
    return out


@st.cache_data(ttl=600, max_entries=16)
def load_golden_comparison() -> pd.DataFrame:
    human = read_csv(
        PATHS["golden_human"],
        expected_columns=["Research ID", "Source", "Customer Quote", "Manual Label"],
    )
    ai_original = read_csv(
        PATHS["golden_ai"],
        expected_columns=["Research ID", "Relevance"],
    )[["Research ID", "Relevance"]].rename(columns={"Relevance": "AI Relevance (original)"})
    ai_revised = _load_raw_ai_table(PATHS["golden_revised"]).rename(
        columns={"AI Relevance": "AI Relevance (revised)"}
    )[["Research ID", "AI Relevance (revised)"]]

    merged = human.merge(ai_original, on="Research ID", how="left").merge(
        ai_revised, on="Research ID", how="left"
    )
    merged["Manual Label (display)"] = merged["Manual Label"].map(display_relevance)
    for col in ["AI Relevance (original)", "AI Relevance (revised)"]:
        merged[col] = merged[col].fillna("").map(display_relevance)
        match_col = "Original match" if "original" in col else "Revised match"
        merged[match_col] = merged["Manual Label (display)"] == merged[col]
    return merged


@st.cache_data(ttl=600, max_entries=16)
def load_fresh20():
    """Return (comparison table, human IDs missing from the AI file)."""
    comparison = read_csv(
        PATHS["fresh_comparison"],
        expected_columns=["Research ID", "Source", "Manual Label", "AI Label", "Match"],
    )
    human = read_csv(
        PATHS["fresh_human"], expected_columns=["Research ID", "Customer Quote"]
    )
    ai_file = read_csv(PATHS["fresh_ai"], expected_columns=["Research ID", "AI Label"])

    merged = comparison.merge(human[["Research ID", "Customer Quote"]], on="Research ID", how="left")
    merged["Manual Label (display)"] = merged["Manual Label"].map(display_relevance)
    merged["AI Label (display)"] = merged["AI Label"].map(display_relevance)
    merged["Match (computed)"] = (
        merged["Manual Label (display)"] == merged["AI Label (display)"]
    )
    missing_from_ai = sorted(
        set(human["Research ID"].astype(str).str.strip())
        - set(ai_file["Research ID"].astype(str).str.strip())
    )
    return merged, missing_from_ai


@st.cache_data(ttl=600, max_entries=16)
def load_validation_extras() -> dict:
    """Small validation sets computed directly from their source files."""
    extras: dict = {}

    irrelevant = _load_raw_ai_table(PATHS["irrelevant_ai"])
    extras["irrelevant_ai"] = irrelevant

    try:
        extras["relevance_checks"] = read_csv(
            PATHS["relevance_checks"],
            expected_columns=["Test ID", "Expected Classification", "AI Classification"],
        )
    except (FileNotFoundError, ValueError):
        extras["relevance_checks"] = pd.DataFrame()
    try:
        extras["company_docs"] = read_csv(
            PATHS["company_docs"],
            expected_columns=["Company_Doc_Validation", "Result"],
        )
    except (FileNotFoundError, ValueError):
        extras["company_docs"] = pd.DataFrame()

    tuning_results = read_csv(
        PATHS["tuning_results"], expected_columns=["Research ID", "Relevance"]
    )
    extras["tuning_results"] = tuning_results
    return extras


@st.cache_data(ttl=600, max_entries=8)
def load_pipeline_counts() -> pd.DataFrame:
    """Aggregate pipeline stage counts from the deployment counts file.

    The deployment file contains counts only — no record identifiers and
    no provider error messages.
    """
    df = read_csv(
        PATHS["pipeline_counts"], expected_columns=["Stage", "Records"]
    )
    counts = pd.to_numeric(df["Records"], errors="coerce")
    df = df.assign(Records=[None if pd.isna(v) else int(v) for v in counts])
    return df[["Stage", "Records"]]

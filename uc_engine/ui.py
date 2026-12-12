"""Shared UI helpers for the Discovery Engine pages."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# app_pages run as scripts; make sure the project root (which holds the
# uc_engine package) is importable regardless of launch directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from uc_engine.data import is_missing_value  # noqa: E402


def load_or_stop(loader):
    """Run a data loader, showing a helpful error instead of a traceback."""
    try:
        return loader()
    except FileNotFoundError as exc:
        st.error(str(exc))
        st.info(
            "Set-up help: install dependencies with `pip install -r requirements.txt`, "
            "then launch from the project root with `streamlit run streamlit_app.py`."
        )
        st.stop()
    except Exception as exc:  # malformed file, missing sheet/column, ...
        st.error(f"Could not load a required data source: {exc}")
        st.info(
            "Check that the deployment files are present and unmodified under "
            "`data/`, then reload the page."
        )
        st.stop()


def display_value(value) -> str:
    """Show a coded value exactly as stored; never invent a replacement.

    Blank cells (rare) are shown as blank-in-source rather than guessed.
    """
    if value is None:
        return "(blank in source data)"
    text = str(value).strip()
    return text if text != "" else "(blank in source data)"


def shortlist(values, limit: int = 25) -> list[str]:
    """Top values of a categorical column, most frequent first."""
    counts = pd.Series([str(v).strip() for v in values]).value_counts()
    return list(counts.head(limit).index)


def warn(text: str) -> None:
    st.warning(text, icon=":material/warning:")


def render_feedback_card(row, quote: str = "") -> None:
    """Render one feedback record: original quote + its AI classification."""
    with st.container(border=True):
        header = f"{row.get('Research ID', '')}"
        source = str(row.get("Source", "")).strip()
        st.markdown(f"**{header}**" + (f" · {source}" if source else ""))

        quote_text = str(quote if quote else row.get("Customer Quote", "")).strip()
        if quote_text == "":
            st.markdown("*No customer quote text in the input file for this record.*")
        elif len(quote_text) > 1200:
            st.write(quote_text[:1200] + " …")
            with st.expander("Show full customer quote"):
                st.text(quote_text)
        else:
            st.write(quote_text)

        fields = [
            ("Relevance (AI label)", row.get("Relevance (display)", row.get("Relevance", ""))),
            ("Rebooked? (text-derived label)", row.get("Rebooked?", "")),
            ("Evidence strength", row.get("Evidence Strength", "")),
            ("Service category (AI label)", row.get("Service Category", "")),
            ("Customer journey stage", row.get("Customer Journey Stage", "")),
        ]
        for label, value in fields:
            st.caption(f"{label}: **{display_value(value)}**")

        detail_fields = [
            ("Reason", row.get("Reason", "")),
            ("Unmet need", row.get("Unmet Need", "")),
            ("Customer expectation", row.get("Customer Expectation", "")),
            ("Trigger for service", row.get("Trigger for Service", "")),
            ("Alternative used", row.get("Alternative Used", "")),
        ]
        rendered = [(label, value) for label, value in detail_fields if not is_missing_value(value)]
        if rendered:
            for label, value in rendered:
                st.markdown(f"- **{label}:** {display_value(value)}")
        else:
            st.caption(
                "Reason / unmet need / expectation / trigger / alternative: "
                "Not stated in the classification for this record."
            )
        if bool(row.get("Quote missing", False)):
            warn(
                "This record has no quote text in the deployment feedback input file "
                "(see Data quality & methodology)."
            )


def pagination(total: int, key_prefix: str, default_size: int = 10):
    """Return (start, end, page_label) for slice-based browsing."""
    if total == 0:
        return 0, 0, "0 records"
    size = st.selectbox(
        "Records per page",
        options=[5, 10, 25, 50],
        index=[5, 10, 25, 50].index(default_size),
        key=f"{key_prefix}_size",
    )
    max_page = max(1, (total + size - 1) // size)
    page = st.number_input(
        "Page",
        min_value=1,
        max_value=max_page,
        value=1,
        step=1,
        key=f"{key_prefix}_page",
    )
    start = int((page - 1) * size)
    end = min(start + int(size), total)
    return start, end, f"Showing records {start + 1}–{end} of {total} · page {int(page)} of {max_page}"


def download_csv(df: pd.DataFrame, label: str, file_name: str, key: str) -> None:
    """Offer the currently filtered view as a CSV download (read-only export)."""
    if df.empty:
        return
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label,
        data=csv_data,
        file_name=file_name,
        mime="text/csv",
        key=key,
        icon=":material/download:",
    )

"""5 · Hypotheses, findings & metric tree."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from uc_engine.content import (  # noqa: E402
    FINDINGS,
    HYPOTHESES,
    METRIC_BRANCHES,
    PROBLEM_STATEMENT_POINTS,
    TARGET_SEGMENT,
)
from uc_engine.ui import warn  # noqa: E402

st.subheader("Problem statement")
with st.container(border=True):
    for point in PROBLEM_STATEMENT_POINTS:
        st.markdown(f"- {point}")

with st.container(border=True):
    st.subheader("Primary target segment")
    st.write(TARGET_SEGMENT)
    st.caption(
        "Documented in the Master Document. These customers may book a local professional or another "
        "platform, delay/do it themselves, not know UC offers the service, avoid booking over price, "
        "safety or process uncertainty, or need a sooner slot."
    )

st.subheader("90-day repeat booking metric")
warn(
    "No actual repeat-booking rate exists in this project's data. Computing the real metric requires "
    "Urban Company's internal booking records; interview and survey answers are self-reported and "
    "must not be presented as the company's repeat-booking rate."
)
with st.container(border=True):
    st.markdown("**Primary business metric — 90-Day Repeat Booking Rate**")
    st.latex(
        r"\text{90-Day Repeat Booking Rate} = "
        r"\left( \frac{\text{Customers with a qualifying repeat booking within 90 days}}"
        r"{\text{Customers with an eligible anchor booking}} \right) \times 100"
    )
    st.caption(
        "Example from the Master Document: 300 of 1,000 eligible customers repeating within 90 days = 30%. "
        "This is an illustrative example only — the project does not hold the underlying booking counts."
    )
    for branch in METRIC_BRANCHES:
        with st.expander(f"{branch['stage']} — product influence: {branch['product_influence']}", expanded=False):
            st.write(branch["text"])
            st.markdown(f"- **How to measure (documented):** {branch['measure']}")
    st.caption(
        "Initial opportunity areas from the interviews are Branch C (service discovery / brand "
        "consideration) and Branch D (trust and confidence before booking). The Master Document "
        "states these must be compared with Discovery Engine findings before finalising MVP direction."
    )

st.subheader("Hypotheses H1–H5 — unconfirmed")
st.caption(
    "Initial assumptions from `Hypotheses.docx`. They are not confirmed findings: each must be "
    "validated, challenged or rejected against feedback and interview evidence. No solution should "
    "be proposed until the underlying customer problem is better understood."
)
for hyp in HYPOTHESES:
    with st.container(border=True):
        st.markdown(f"**{hyp['id']} · {hyp['title']}**")
        st.badge("Unconfirmed hypothesis", icon=":material/science:")
        st.write(hyp["statement"])
        st.markdown(f"- **Interview evidence (preliminary):** {hyp['interview_evidence']}")
        st.markdown(f"- **Assessment:** {hyp['assessment']}")

st.subheader("Key research findings — Master Document synthesis")
st.caption(
    "Findings 1–7 below combine the classified public-feedback analysis (1,042 records) with the "
    "9 active interviews. Public feedback alone does not establish why an individual customer did "
    "or did not rebook within 90 days."
)
findings_df = pd.DataFrame(
    [{"Finding": f["title"], "Summary": f["text"]} for f in FINDINGS]
)
with st.container(border=True):
    st.dataframe(findings_df, hide_index=True, width="stretch")
for finding in FINDINGS:
    with st.expander(finding["title"], expanded=False):
        st.write(finding["text"])

with st.container(border=True):
    st.subheader("Overall research insight")
    st.write(
        "Repeat booking is influenced by more than the quality of the previous booking. Customers "
        "also consider their next service need, awareness of available services, trust, pricing, "
        "service-process clarity and availability."
    )

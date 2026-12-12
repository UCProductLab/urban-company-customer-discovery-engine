# Urban Company Customer Discovery Engine

A professional, interactive, **read-only** Streamlit dashboard for exploring
Urban Company customer-feedback research: 1,294 collected public-feedback
records (1,042 AI-classified), 9 active customer interviews, the approved V3
classification prompt, and the project's validation results.

Phase 1 performs **no live AI classification** and requires **no API key**.
The app reads only the deployment copies under `data/` — original research
workbooks, provider error logs, and raw personal data are not part of this
repository (see `.gitignore`).

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

## Launch

```bash
streamlit run streamlit_app.py
```

Then open the URL Streamlit prints (by default http://localhost:8501).
For Streamlit Community Cloud, set the main file path to `streamlit_app.py`
at the repository root; no secrets configuration is needed.

Keep the `data/` folder next to `streamlit_app.py`. All paths are resolved
relative to the project root; if a file is missing, the page shows which
relative path is expected.

## Pages

1. **Overview & coverage** — collected vs classified vs unclassified counts,
   source coverage and relevance distribution.
2. **Feedback explorer** — original quote beside its AI classification, with
   search and filters (source, relevance, service category, journey stage,
   rebooked status, evidence strength) and CSV download of the filtered view.
3. **Themes & unmet needs** — documented keyword-theme *mentions* (Master
   Document) distinguished from live counts of records per coded
   Reason / Unmet Need / Customer Expectation value. Mentions are not unique customers.
4. **Customer interviews** — the 9 active structured responses, summaries,
   per-respondent detail and documented themes. Small self-selected sample —
   not representative; responses are self-reported.
5. **Hypotheses, findings & metric tree** — problem statement, target segment,
   90-Day Repeat Booking Rate formula (no actual rate is claimed — internal
   booking data would be required), unconfirmed hypotheses H1–H5, findings 1–7.
6. **Prompt & AI validation** — full V3 prompt; Golden Set (50%) and Fresh 20
   (80%) agreement computed live from the validation files, with limitations.
   These are small-sample agreement rates, **not** overall model accuracy.
7. **Data quality & methodology** — missingness, known coding defects,
   sampling biases, and the unclassified records.

## Deployment data and privacy redactions

`data/` contains deployment copies only:

- `feedback_input.csv` (1,294 rows) and `feedback_classified.csv` (1,042 rows),
  joined in the app on Research ID (252 collected records remain unclassified).
- `interviews_active_anonymised.csv` (9 rows) — only the approved active
  interview responses; dates only (no exact timestamps), follow-up consent
  recoded to plain `Yes`/`No`.
- `prompt_cloudflare_v3.txt` — the approved canonical classification prompt.
- Validation copies (Golden Set, Fresh 20, irrelevant/controlled checks,
  company-document checks, prompt-tuning results).
- `pipeline_counts.csv` — aggregate pipeline stage counts only (no record
  identifiers, no provider error messages).
- `redaction_log.csv` — every privacy redaction applied to the deployment
  copies, by file, Research ID and type (no original names are recorded).

**Redactions applied:** personal names, @handles, phone numbers, emails and
URLs found in quote/classification text were replaced with `[name removed]`,
`[phone removed]`, `[email removed]` or `[url removed]`; Research IDs and all
classification labels were preserved. In total, **82 redactions** were made:
74 in `feedback_input.csv` (65 records affected), 3 in
`feedback_classified.csv` (3 records), 4 in `validation_fresh_human.csv`
(4 records), 1 in the prompt example text, and 0 in the anonymised interviews
file (no names or contact details were present). Note that one name in the
quotes is a public-figure hairstyle reference; it was redacted by the same rule.

## Important interpretations

- `Rebooked?` is a text-derived AI label (Yes only on explicit text evidence;
  Unclear otherwise) — **not** verified booking behaviour.
- `Not stated` / `Unclear` values are shown exactly as coded; the app never
  invents missing values.
- Customer quotes may contain allegations; the research treats them as
  unverified customer claims, not established facts.
- The 9 interviews are a small, self-selected sample: never present them as
  representative of all Urban Company customers.

## Project structure

```
streamlit_app.py            Entry point (sidebar navigation)
app_pages/                  One script per dashboard section
uc_engine/                  data.py (loaders), content.py (documented text), ui.py (shared UI)
data/                       Deployment data copies only (see above)
.streamlit/config.toml      Theme configuration
requirements.txt
README.md
.gitignore
```

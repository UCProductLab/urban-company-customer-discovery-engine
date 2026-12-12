# Urban Company Consumer App Prototype — MVP (`05_MVP/`)

A self-contained Streamlit consumer-app prototype inside `05_MVP/`. It does not modify or
depend on the existing Discovery Engine at the project root.

## Run locally (do not deploy yet)

From the project root:

```bash
py -m streamlit run 05_MVP/app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501).

All contacts, demo services, notification history, and AI chat live only in your
browser session; refreshing the page resets them. Use **Clear all demo data** on
Home or Profile to wipe them.

## Consumer App Pages (`05_MVP/app_pages/`)

| Page | Purpose |
|---|---|
| `home.py` | Consumer home screen with search bar, 8 service categories, popular discovery cards, and the **"More ways we make home care easier"** feature section |
| `services.py` | Interactive browser over all 134 researched service records and verified UC pricing |
| `ai_guide.py` | **AI Home Service Advisor** — live Groq (`openai/gpt-oss-20b`), record-grounded retrieval, separated UC vs external material cost breakdowns, and provenance |
| `trusted_contacts.py` | **Trusted Contacts** — max 3 contacts (masked phone, consent), demo visit timer, check-in, and prominently labelled simulated alerts |
| `notifications.py` | **Discover More Services** — opt-in (OFF by default), category interest selection, 15 pre-written templates, 3×/week schedule info, preview, simulate, and history |
| `profile.py` | Profile & home-care preferences hub linking Trusted Contacts, Discover More Services, and demo data reset |

## Testing

Run from the project root:

```bash
py -B 05_MVP/test_advisor_retrieval.py
py -B 05_MVP/probe_ai_guide.py --no-live
py -B 05_MVP/test_ui_integration.py
```

The Groq API key stays in `05_MVP/.streamlit/secrets.toml` (git-ignored — never commit or share it).

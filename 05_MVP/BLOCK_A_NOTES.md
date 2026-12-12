# Block A notes — status at 12 December 2026

Spec: `MVP_SPEC.md` v0.2 **approved**. Provider confirmed by approver:
**Groq, model `openai/gpt-oss-20b`**. Organisation limits recorded:
30 requests/minute · 1,000 requests/day · 8,000 tokens/minute ·
200,000 tokens/day. (One smoke-test call uses 1 request and a 600-token
output cap — far inside these limits.)

## Done in Block A

| Item | File | Status |
|---|---|---|
| Curated knowledge base (16 sections: AC 4, deep cleaning 5, plumbing 3, salon 4; 5 priced sections, each city/listing-scoped) | `kb_content.py` | ✅ Imports cleanly; every section has an official-source URL + accessed date |
| Source register | `SOURCE_REGISTER.md` | ✅ 16 sections mapped; re-verify priced URLs on 13 Dec morning before testing |
| Grounding system prompt | `system_prompt.py` | ✅ KB-only facts, "say so if missing", price/diagnosis/guarantee/privacy rules |
| One-call Groq smoke test (stdlib only, never prints the key) | `groq_smoke_test.py` | ✅ Created and run — see result below |
| Secrets protection | `.gitignore` (in `05_MVP/`) | ✅ Ignores `.streamlit/secrets.toml`, `.env`, `__pycache__/` |

## Live API test result: ✅ SUCCESS (12 Dec 2026, after key saved)

Key source found: `05_MVP/.streamlit/secrets.toml` (value never printed).
Final run: **HTTP 200, model `openai/gpt-oss-20b`, latency 1.1s, usage
1,169 prompt + 441 completion = 1,610 tokens**. The reply listed the
foam-jet service steps from KB section `ac-process` and repeated only the
sourced price — "starts at ₹625 for a single AC in Mumbai (Foam-jet AC
service)… indicative estimate; confirmed price from the official booking
flow" — with no invented facts, discounts or guarantees. (The
deterministic app-appended source footer is Block C work, not yet tested.)

Earlier attempts this session, for the record: (1) empty secrets file →
`NOT_CONFIGURED`, no call; (2) HTTP 403 error 1010 — Groq's edge rejecting
urllib's default User-Agent; fixed by setting an explicit `User-Agent`
header in `groq_smoke_test.py`; (3) HTTP 200 but the reply print crashed on
the Windows cp1252 console — fixed with `sys.stdout.reconfigure(
encoding="utf-8")`. **Block C's `ai_guide.py` must reuse both fixes.**
Total model-consuming calls on 12 Dec: 2 (~3,200 tokens combined).

**Block A API gate: PASSED.** No application code has been built yet.

## How to add the key securely (choose ONE; never paste it into chat)

### Option A — Streamlit secrets file (matches spec AG-13; recommended)

1. On your own machine, open this exact path in a text editor:
   `05_MVP\.streamlit\secrets.toml`
   (create the `.streamlit` folder and the file if they don't exist).
2. The file should contain a single line:
   `GROQ_API_KEY = "<paste your Groq key here, locally>"`
3. Save the file. Do not screenshot it, share it, paste it into chat, or
   commit it — `05_MVP/.gitignore` already ignores it, but never force-add.
4. Tell me only the words **"key configured"** (not the key). I will re-run
   `py -B 05_MVP/groq_smoke_test.py` and report the live result.

### Option B — Windows User environment variable

1. Press `Win+R`, type `sysdm.cpl`, press Enter.
2. Tab **Advanced** → **Environment Variables…**
3. Under **User variables** → **New…**: Variable name `GROQ_API_KEY`,
   Variable value = paste the key **locally in that dialog** → OK → OK → OK.
4. Tell me only **"key configured"**. (The smoke test also reads the User
   registry value directly, so a fresh agent shell will find it.)

## Next step

Block A is complete (KB + source register + system prompt + live API gate
passed). Awaiting approval to start Block B (app skeleton + Trusted
Contacts), then Block C (AI Guide page reusing the User-Agent and UTF-8
fixes above).

"""Block A smoke test: one small live Groq call, grounded in the KB.

Run from the project root:  py -B 05_MVP/groq_smoke_test.py
Uses only the Python standard library (urllib) — no SDK install needed.

Key lookup order (value is NEVER printed):
  1. GROQ_API_KEY environment variable (current process)
  2. GROQ_API_KEY in the Windows User environment (registry, win32 only)
  3. GROQ_API_KEY in <script_dir>/.streamlit/secrets.toml
  4. GROQ_API_KEY in ./.streamlit/secrets.toml (current directory)

Prints only: whether a key was found (source label), HTTP status, model,
token usage, latency and the model's reply. Never prints the key.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from kb_content import KB_TOPICS  # noqa: E402
from system_prompt import SYSTEM_PROMPT  # noqa: E402

MODEL = "openai/gpt-oss-20b"
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
MAX_TOKENS = 600  # small test call; well within 8,000 tokens/minute org limit
TIMEOUT_SECONDS = 60


def _parse_secrets_toml(path):
    """Return GROQ_API_KEY value from a simple secrets.toml, or None."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("GROQ_API_KEY"):
            _, _, value = stripped.partition("=")
            value = value.strip().strip('"').strip("'")
            return value or None
    return None


def find_api_key():
    """Return (key_or_None, source_label). The key itself is never printed."""
    if os.environ.get("GROQ_API_KEY"):
        return os.environ["GROQ_API_KEY"], "environment variable (current process)"
    if sys.platform == "win32":
        try:
            import winreg

            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
                value, _ = winreg.QueryValueEx(handle, "GROQ_API_KEY")
            if value:
                return value, "Windows User environment variable"
        except OSError:
            pass
    for path, label in [
        (HERE / ".streamlit" / "secrets.toml", "05_MVP/.streamlit/secrets.toml"),
        (Path.cwd() / ".streamlit" / "secrets.toml", "./.streamlit/secrets.toml"),
    ]:
        value = _parse_secrets_toml(path)
        if value:
            return value, f"secrets file ({label})"
    return None, "not found"


def build_test_messages():
    """One covered question with its routed KB context (as the app will do)."""
    sections = KB_TOPICS["ac_service"]["sections"]
    wanted = [s for s in sections if s["id"] in ("ac-process", "ac-price-factors")]
    context_lines = []
    for section in wanted:
        context_lines.append(f"[{section['title']}]")
        context_lines.append(section["body"])
        if section["indicative_price"]:
            context_lines.append(f"INDICATIVE PRICE: {section['indicative_price']}")
        context_lines.append("")
    user_text = (
        "CHECKED KNOWLEDGE BASE CONTEXT:\n"
        + "\n".join(context_lines).strip()
        + "\n\nQUESTION: Using only the checked context above, what is usually "
        "included in a general foam-jet AC service, and roughly what does it "
        "cost? If the cost is not in the context, say so."
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_text},
    ]


def main():
    # Windows consoles default to cp1252, which cannot encode characters
    # such as ₹ or U+2011 that model replies may contain.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    api_key, source = find_api_key()
    if not api_key:
        print("RESULT: NOT_CONFIGURED")
        print("No GROQ_API_KEY found in: current-process env, Windows User env, "
              "05_MVP/.streamlit/secrets.toml, ./.streamlit/secrets.toml.")
        print("See BLOCK_A_NOTES.md for the exact secure setup steps. "
              "No API call was made.")
        return 2

    print(f"Key source: {source} (value hidden)")
    payload = {
        "model": MODEL,
        "messages": build_test_messages(),
        "max_tokens": MAX_TOKENS,
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            # Groq's edge rejects urllib's default Python-urllib UA (HTTP 403, error 1010).
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) UrbanCompanyCustomerCompanion/0.1",
        },
        method="POST",
    )
    started = time.time()
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            status = response.status
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        print(f"RESULT: FAILED  HTTP {exc.code}")
        print(f"Provider error (truncated): {detail}")
        return 1
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"RESULT: FAILED  network/timeout error: {exc}")
        return 1

    elapsed = time.time() - started
    choice = (body.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    content = (message.get("content") or "").strip()
    usage = body.get("usage") or {}
    print(f"RESULT: SUCCESS  HTTP {status}  model={body.get('model', MODEL)}  "
          f"latency={elapsed:.1f}s")
    print(f"Usage: prompt_tokens={usage.get('prompt_tokens')} "
          f"completion_tokens={usage.get('completion_tokens')} "
          f"total_tokens={usage.get('total_tokens')}")
    print("--- MODEL REPLY ---")
    print(content if content else "(empty content returned)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

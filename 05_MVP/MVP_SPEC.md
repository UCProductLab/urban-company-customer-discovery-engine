# Urban Company Customer Companion — MVP Specification

| Item | Detail |
|---|---|
| Document | `MVP_SPEC.md` |
| Version | v0.2 — DRAFT for re-approval (live, knowledge-base-grounded LLM) |
| Date | 12 December 2026 |
| Deadline | **13 December 2026, 3:59 PM IST** — a working, demonstrable MVP by this time takes priority over production-level function (§12) |
| Status | **Specification only. No application has been built yet, and coding must not start until this document is approved.** |
| Product name (working title) | Urban Company Customer Companion |
| Location of all new MVP work | `05_MVP/` only |
| Existing project | Unchanged (see §2) |

> **Prototype notice (to appear in the app itself):** This is a concept prototype
> built for product-management learning and user research. It is not an official
> Urban Company product, it is not connected to Urban Company systems, and no
> real bookings, payments, messages, notifications or emergency monitoring
> take place. Trusted Contacts and Discovery Notifications are fully
> simulated. AI Service Guide answers are generated live by an AI model
> grounded in a small checked knowledge base (§5.2) — if the knowledge base
> does not cover something, the Guide must say so rather than inventing an
> answer. All people, professionals and timers are fictional/demo.

---

## 1. Purpose of this document

This specification defines a small, single web application — the **Urban
Company Customer Companion** — with three features:

1. **Trusted Contacts** (Safety & Comfort)
2. **AI Service Guide** (Service Transparency & Price Clarity)
3. **Service Discovery Notifications**

It describes, for each feature: purpose, user journey, functional
requirements, and limitations. It also states clearly **what is simulated
versus actually functional**, and **how the MVP will be tested with at least
three users**.

The scope is deliberately kept achievable for a beginner on a short timeline:
one simple web app, no accounts, no database, no real bookings/messages, a
small, carefully chosen set of services and questions, and one simple live
LLM integration for the AI Guide (§5.2).

This document is the approval gate. On approval, work starts immediately
against the **13 December 2026, 3:59 PM IST** deadline (§12): a short
content-preparation step (§11) runs first/alongside the app skeleton, then
building, then a compressed round of user testing (§10) on the morning of
13 December.

---

## 2. Existing project — inspected, and protected

At the time of writing, the project root contains:

```
streamlit_app.py        Deployed Streamlit "Discovery Engine" (read-only)
app_pages/              Its 7 dashboard pages (overview, feedback explorer,
                        themes, interviews, hypotheses, prompt validation,
                        data quality)
uc_engine/              Its loaders/content/UI helpers (data.py, content.py, ui.py)
data/                   Deployment copies of research data (anonymised)
.streamlit/             Theme config for the Discovery Engine
requirements.txt        streamlit>=1.40, pandas>=2.2
README.md
01_Data/                Original research workbooks, prompts, classification results
02_Interviews/          Interview workbook
03_Deck/                Final presentation
04_Evidence_Log/        Research evidence log
05_MVP/                 Empty — this is where all new MVP work goes
```

**Rules for the MVP (non-negotiable):**

- All new MVP files are created inside `05_MVP/`. Nothing in the existing
  folders is modified, deleted, renamed, or imported in a way that could
  break the deployed Discovery Engine.
- The MVP is a **separate, self-contained app**. It will not read the
  original research workbooks in `01_Data/` or `02_Interviews/` (some of
  which contain personal data, e.g. phone-interview material). The MVP uses
  only its own small set of fictional demo data and curated guide content.
- The MVP must be runnable on its own on the demonstration machine
  (proposed: `streamlit run 05_MVP/app.py`) without changing the root
  `streamlit_app.py` or `requirements.txt`. It reuses the same familiar
  stack (Python + Streamlit) but shares no code files with the Discovery
  Engine, so neither app can break the other. The one dependency the root
  environment does not already provide — the LLM provider's client library
  (or plain HTTP calls) — is declared in the MVP's own
  `05_MVP/requirements_mvp.txt`, never by editing the root file.
- Git working tree was clean when this specification was written.

### Proposed MVP file layout (to be created *after* approval — not now)

```
05_MVP/
  MVP_SPEC.md            This document
  app.py                 The single MVP application (entry point, 3 feature pages)
  kb_content.py          Curated AI Guide knowledge base: topic sections +
                         source metadata (data only — the LLM's only factual source)
  ai_guide.py            Topic routing to KB sections, system prompt, live LLM
                         API call, guardrails, deterministic source footer, error fallback
  templates.py           Notification copy templates (data only)
  requirements_mvp.txt   Streamlit + the LLM client library (MVP-local; root file untouched)
  README_MVP.md          How to run locally, where the API key goes, what is simulated
  .streamlit/secrets.toml  LOCAL ONLY — holds the LLM API key. Never committed,
                         never shared, never pasted into chat/logs (or use an
                         environment variable instead — see §5.6)
```

Keeping content (knowledge-base facts, prices, sources, notification copy)
in plain data near the app makes it easy to review and correct without
touching logic. The LLM call is isolated in `ai_guide.py` so a provider swap
touches one file.

---

## 3. Product overview

### 3.1 The problem in brief

From the earlier research phase, customers repeatedly raised three concerns
when booking a professional into their home:

- **Safety & comfort** — *"Am I okay while a stranger works in my home, and
  does anyone I trust know I'm there?"*
- **Opacity** — *"What actually happens in this service? What materials are
  used? What will it really cost in the end?"*
- **Discovery** — *"I forget what's available, or I only find services when
  there's already a problem."*

### 3.2 What the Companion does

One web app with a simple home screen showing the three features as cards,
plus a persistent banner on every screen:

> *"Prototype — messages, notifications and professionals shown here are
> simulated. Nothing is really sent or booked."*

The app is English-only for the MVP, works in a normal browser on desktop or
mobile, and needs no login.

### 3.3 Target users (for design and testing)

Urban customers who book, or would consider booking, home services such as
cleaning, AC/appliance care, basic repairs, or salon-at-home — especially
people who feel unsure about letting a professional into their home, or
unsure what a service includes and costs. This is a research prototype, not
a finished product for the general public.

### 3.4 Goals of the MVP (learning goals)

These are questions the MVP exists to answer with real users — not business
targets the prototype claims to hit:

1. Does sharing a simulated "professional has arrived / service finished"
   update with a trusted person make users feel more comfortable?
2. Can users understand, in their own words, the difference between an
   **indicative estimate** and a **confirmed price** after using the Guide?
3. Do witty discovery notifications feel helpful and fun — or annoying and
   salesy — at three times per week, with category choice and easy opt-out?

### 3.5 Explicit non-goals for this MVP

No real bookings, payments, refunds, reviews/ratings, chat with a real
professional, GPS/location tracking, emergency SOS, account/login system,
database, multi-language support, admin dashboard, personalisation from
booking history, or integration with Urban Company or WhatsApp systems.
See §9 for the full simulated-vs-functional table.

---

## 4. Feature 1 — Trusted Contacts (Safety & Comfort)

### 4.1 Purpose

Let a customer keep one or more trusted people (family member, friend,
neighbour) informed during a home-service visit, so the customer feels less
alone and the trusted person knows when the service starts and ends. The
MVP **demonstrates the experience** with simulated notifications — it does
not send real WhatsApp/SMS messages and does not monitor anyone in an
emergency.

### 4.2 User journey

1. **Add a trusted contact.** The customer opens Trusted Contacts and adds a
   name, relationship to them (e.g. "Sister", "Friend" — free text,
   optional), and a phone number. The form tells them: *"For this
   prototype, please use a fake/demo number — nothing is sent anywhere.
   Only add a contact who has agreed to be listed."*
2. **Manage contacts.** The customer can see their list, edit a contact, or
   remove one (with a confirmation step). Maximum 3 contacts in the MVP.
3. **Start a simulated service.** The customer picks a demo service (e.g.
   "Bathroom deep cleaning", "AC service") and its expected duration, then
   taps *"Simulate: professional has arrived"*.
4. **"Notification sent" (simulated).** A preview card styled like a
   WhatsApp message appears, labelled **SIMULATED — not actually sent**,
   showing exactly what the trusted contact *would* receive:
   *"Hi [Name], [Customer] has booked a bathroom deep cleaning. The
   professional has arrived. Expected to finish in about 2 hours."*
5. **Check-in.** A visible **demo timer** counts down the expected duration
   (scaled down for testing — see TC-06). Before it ends, the customer taps
   *"I'm okay"* to confirm everything is fine.
6. **Missed check-in branch.** If the timer ends with no tap on *"I'm
   okay"*, the app shows a **missed check-in** state: it reminds the
   customer that in the real product the trusted contact would now be
   alerted, and offers *"I'm okay — extend by 30 minutes"* or *"End demo
   service"*. A simulated "missed check-in" message preview is shown.
7. **Completion.** Tapping *"Simulate: service completed"* shows a
   completion message preview (*"…service is finished and the professional
   has left."*) and ends the demo. All simulated messages for this demo
   appear in a short **"Demo activity"** list on the page.
8. **Safety reminder.** Throughout, a short line is visible: *"This prototype
   cannot monitor you or contact anyone in an emergency. In a real
   emergency, call your local emergency number (112 in India) or your
   trusted person directly."*

### 4.3 Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| TC-01 | Add a trusted contact: name (required), relationship (optional), phone (required, validated loosely as digits). Fake/demo numbers allowed and encouraged in testing. | Must |
| TC-02 | List, edit and remove contacts (max 3). Removal asks for confirmation. Removing a contact during an active demo service is blocked with a helpful message. | Must |
| TC-03 | A consent checkbox: *"This person has agreed to be my trusted contact."* The Add button stays disabled until ticked. | Must |
| TC-04 | Start a simulated service: choose a demo service from a short list and set the expected duration. | Must |
| TC-05 | "Simulate: professional has arrived" button → arrival message preview (clearly labelled SIMULATED) is shown and added to Demo activity. | Must |
| TC-06 | Expected-duration check-in with a **demo clock**: durations are minutes-scale for testing (e.g. 90 seconds / 3 minutes / 5 minutes). A "Jump to check-in" control is provided so testers never have to wait. The screen states this is a scaled demo timer, not real service time. | Must |
| TC-07 | "I'm okay" button resets/extends the check-in as expected and is recorded in Demo activity. | Must |
| TC-08 | **Missed-check-in flow:** timer expires without "I'm okay" → prominent missed-check-in panel, simulated missed-check-in message preview, and choices: extend, or end the demo. | Must |
| TC-09 | "Simulate: service completed" → completion message preview; service state returns to idle. | Must |
| TC-10 | Demo activity list for the current session (arrival, check-in OK, missed, completed) with times. | Should |
| TC-11 | One pre-loaded fictional example contact (clearly marked "Example — replace me") so first-time users can start immediately without inventing data. | Should |
| TC-12 | "Clear all my demo data" button removes all contacts and activity for the session. | Should |

### 4.4 Safety, privacy & limitations (Feature 1)

- **No real messaging.** Nothing is sent via WhatsApp, SMS, email or push.
  Every message is an on-screen preview labelled as simulated.
- **No emergency monitoring.** The app cannot detect emergencies, track
  location, or contact police/services. This must be stated on the feature
  page and in the completion/missed-check-in messages — never implied
  otherwise, including in notification wording (no "we are watching over
  you" language).
- **Fake data only in testing.** Testers are instructed to use fictional
  names/numbers. Real phone numbers are never required.
- **Session-only storage.** Contacts exist only in the browser session and
  vanish on refresh/close. No database, no file writes, no analytics.
- **Consent.** Customers must confirm the contact agreed to be listed;
  contacts can be removed at any time.
- A missed check-in in the demo only changes the demo screen. It must not
  be described as alerting any real person.

---

## 5. Feature 2 — AI Service Guide (Service Transparency & Price Clarity)

### 5.1 Purpose

Help customers understand **what happens during a service, what materials
and products are typically used, what is usually included/excluded, and —
only where a reliable public source supports it — what it typically costs**,
so they can make an informed decision and are not surprised later by the
final bill.

### 5.2 How the live LLM works in this MVP (revised decision)

The Guide uses a **live LLM API**: each question is answered by a real
language model at runtime, answering naturally and conversationally —
**but grounded only in a small curated knowledge base** (KB) that acts as
its sole source of factual service information. The model must never invent
facts, prices or sources beyond that KB; where the KB contains nothing
relevant, it must say so plainly.

How a beginner can build this simply, and how it stays honest:

1. **Curated knowledge base first.** `kb_content.py` holds a handful of
   short, human-checked KB sections (see §5.4) — process, materials,
   inclusions/exclusions, price factors, preparation — each with source
   metadata. This is the *only* factual material the LLM is allowed to use.
2. **Route, then generate.** On each question, the app selects the relevant
   KB section(s) for the four covered topics (simple topic routing is used
   only to *fetch context*, never to return a canned answer) and sends the
   question + that KB context to the LLM with a strict system prompt
   (§5.6): answer only from the supplied context, in plain friendly
   language; if the context does not cover the question, say *"I don't have
   checked information on that in this prototype"* and suggest official
   channels; never diagnose a specific fault; never guarantee a price;
   never invent a figure, source or link.
3. **Deterministic citations.** The LLM does not invent citation text. The
   app itself appends a source footer drawn from the KB section's metadata
   (source title, city/scope, date accessed) whenever that section is used,
   so every claim — above all every price — is visibly tied to its checked
   source. If the used KB section has no verified price, no price may
   appear anywhere in that answer (AG-04).
4. **Sane model settings.** A small/fast model suitable for short answers,
   low temperature (near-deterministic) to favour grounding over flair,
   and a modest response-length cap to control latency and cost.
5. **Honest failure mode.** If the API is unreachable, has no valid key, or
   times out, the Guide shows a clear message — *"The AI Guide is
   unavailable right now (connection/API problem). The other features still
   work."* — and never silently fabricates an answer or falls back to
   pretending a scripted reply is the live model. The Trusted Contacts and
   Notifications features must remain fully usable when the Guide is down.
6. **No browsing, no memory, no personalisation.** The model has no
   internet access, sees no booking/home/photos, and remembers nothing
   beyond the current chat. Follow-up questions within the chat may use the
   session conversation as context, but facts still come only from the KB.

The screen is labelled honestly:

> *"AI Service Guide (prototype) — live AI answers grounded in a small
> checked knowledge base covering 4 services. If I don't have checked
> information, I'll say so."*

- Suggested-question chips ("What happens during a bathroom deep
  cleaning?", "What is usually included in AC servicing?", "Why might the
  final price differ from the estimate?") help users (and testers) explore.
- **Decision needed at approval (see §13):** which LLM provider + model the
  available API key belongs to, and how the key is supplied locally
  (environment variable or `05_MVP/.streamlit/secrets.toml`). The app is
  written provider-agnostically behind `ai_guide.py`; the choice must be
  confirmed before coding because Block A of the timeline (§12) starts with
  a successful live test call.

### 5.3 User journey

1. **Open the Guide.** A short introduction states what the Guide can and
   cannot do (no fault diagnosis, no guaranteed prices — §5.5), and asks
   the user not to share personal details (address, phone, photos).
2. **Ask or tap a suggestion.** The user types a question or taps a
   suggested question chip.
3. **Read the answer.** The reply is generated live by the LLM from the
   routed KB section(s), and has, as applicable:
   - a plain-English explanation of the process, step by step;
   - commonly used materials/products/tools (generic names, no brand
     promotion unless a source names one);
   - what is **typically included / not included**;
   - an **indicative price range only if the KB section used contains a
     verified source for it**, shown in a visually distinct "INDICATIVE
     ESTIMATE" presentation with the app-appended source footer (source
     name, link, city/scope, date accessed) — otherwise the answer
     explicitly says no reliable price is available in this prototype;
   - a reminder that the **confirmed price** comes from the official
     booking flow/quote after assessment, and may differ.
4. **Follow up.** The user can ask another question or tap a follow-up chip
   ("What materials are used?", "What could change the price?").
5. **Unknown or uncovered question.** The LLM, constrained by its prompt,
   politely says it doesn't have checked information on that, lists what
   it *can* explain, and suggests checking the official app/help for
   specifics. It never guesses, invents a price, or invents a source.
6. **API failure.** A clear "Guide unavailable right now" message (§5.2
   point 5); the rest of the app keeps working.

### 5.4 Content scope (kept small on purpose)

**Exactly four service topics** — the scope stays small on purpose:

1. AC service (what a general service includes)
2. Deep cleaning (home, including bathroom deep cleaning)
3. Basic plumbing (general information only)
4. Salon-at-home (general information only)

For each topic, the KB holds a small number of short checked sections
(target: **3–5 sections per topic, ~16 sections total**) covering: what the
service involves, commonly used materials/tools, typically
included/not included, factors that change the price, and preparation
tips. Each section carries its source metadata in the source register
(§11). A price is written into a section **only** if a reliable source was
verified during content prep; topics without a quickly verifiable source
are published **without any price figure** — the LLM will then correctly
say it has no reliable price for that service. Fewer, sourced sections beat
a long list of unsourced ones, and this is also what makes the
13 December deadline reachable (§12).

### 5.5 Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| AG-01 | Chat-style screen: message bubbles, input box, suggested-question chips, follow-up chips. Conversation kept in the browser session. | Must |
| AG-02 | Each answer is **generated live by an LLM API** from the relevant curated KB section(s) (§5.2); topic routing only selects context — no canned/scripted answers are returned as if they were the model. | Must |
| AG-03 | Every answer states its scope and, where relevant, typical inclusions/exclusions and commonly used materials — all drawn from the KB context, never from the model's general knowledge. | Must |
| AG-04 | **Indicative prices only with a reliable source.** A price may appear only if the KB section used contains a verified price, and the app appends that section's source footer (range, source title + link, city/scope, date accessed; register in §11). No verified price in the KB → no price in the answer, and the answer says so. | Must |
| AG-05 | Clear visual/textual distinction between "Indicative estimate (from [source], [date])" and "Confirmed price (from the official quote/booking)". The phrase "final price may differ" appears with every estimate. | Must |
| AG-06 | **Never diagnose a specific fault.** For "my AC is making noise / why is it leaking" type questions, the Guide gives only general educational information and advises describing symptoms to a qualified professional / official support. It never states what is wrong with the user's appliance or home. | Must |
| AG-07 | **Never guarantee a final cost** or a booking outcome. No "it will cost ₹X" statements — estimates only, with uncertainty stated. | Must |
| AG-08 | Honest fallback for uncovered/unknown questions (enforced by the system prompt + KB-only context): says it doesn't have checked information, offers the covered topics, suggests official channels. Never invents answers, prices, or sources. | Must |
| AG-09 | Opening notice: prototype limits, live-AI-generates-the-wording notice (§5.2), + "please don't share personal details (address, phone, photos, payment info) in this chat — questions are sent to an AI provider to generate answers". | Must |
| AG-10 | "Clear conversation" button. | Must (trivial) |
| AG-11 | Strict system prompt (§5.2/§5.6) + low temperature + response-length cap on every call; no browsing tools; no cross-session memory. | Must |
| AG-12 | API failure handling: timeout/no-key/quota/network error → clear "Guide unavailable right now" message; no fabricated answer; Trusted Contacts & Notifications unaffected. | Must |
| AG-13 | API key read only from a local environment variable or `05_MVP/.streamlit/secrets.toml`; never hardcoded, never shown in the UI, never committed/shared. | Must |

### 5.6 Safety, privacy & AI limitations (Feature 2)

- **Live generation, KB-grounded facts.** Wording is generated by the LLM,
  so answers will vary slightly between runs — but every factual claim
  (process steps, materials, inclusions, prices) must come only from the
  routed KB context. The strict system prompt (§5.2) requires: answer only
  from the supplied context; if it is absent, say so; never invent prices,
  sources, links, discounts or availability; never diagnose; never
  guarantee a cost. Prompting reduces — but cannot mathematically
  eliminate — hallucination, which is why §10 includes explicit
  hallucination probes before and during user testing. If a probe shows
  invented prices/facts, the fix order is: tighten prompt → remove/trim the
  offending KB price → (last resort) drop that topic's price talk entirely.
- **Prices can be wrong or out of date.** Prices vary by city, home size,
  inspection findings and time. Every estimate carries its source and
  access date via the app-appended footer, and the app must say estimates
  are not confirmed prices. Content must be re-checked before the
  13 December testing round, and stale prices removed rather than left
  to mislead.
- **No fault diagnosis, no repair instructions for dangerous work.** The
  Guide can explain processes in general terms; for anything specific,
  electrical, gas, structural or hazardous, it directs users to qualified
  professionals and official support. It does not provide step-by-step
  DIY repair instructions. This is a prompt rule *and* a tested behaviour
  (AG-06, §10.3 probe).
- **Privacy: questions leave the machine.** To answer, the user's typed
  question (plus the current-chat context and the KB excerpt) is sent to
  the LLM provider's API over the internet. Therefore: users are told not
  to type addresses, phone numbers, names tied to a real booking, photos
  or payment details (who sees that data is then governed by the
  provider's terms, outside this prototype's control). Testers are given
  generic demo questions only. Conversation also lives in the browser
  session and is cleared with the button or on refresh.
- **API key security.** The key lives only in a local environment variable
  or `05_MVP/.streamlit/secrets.toml` on the demo machine (AG-13). It is
  never committed to git, never shared/screenshot, and demo machines are
  logged out/locked between sessions. If the app is ever shown from a
  shared/hosted deployment, the key must go through that host's secrets
  facility instead — out of scope for the 13 December local demo (§14).
- **Costs, latency & availability.** Each question is a paid/quota-limited
  API call that needs internet and takes a few seconds; the response cap
  and suggested chips keep calls short. The deadline plan (§12) therefore
  validates the key/quota with a live test call in its very first block.
- **Not official advice.** The Guide is general information for a research
  prototype, not an Urban Company service commitment. Official in-app
  information and the professional's on-site assessment prevail.

---

## 6. Feature 3 — Service Discovery Notifications

### 6.1 Purpose

Help customers discover relevant home services they may not have thought
of — in a friendly, witty tone that stays helpful rather than salesy —
while giving them full control: opt-in only, category choice, a modest
default frequency, and one-tap opt-out.

### 6.2 User journey

1. **Arrive opt-out (default OFF).** Notifications are off until the
   customer explicitly turns them on. Nothing is sent in the prototype in
   any case (all previews are on-screen).
2. **Opt in and choose categories.** The customer toggles opt-in and picks
   at least one category (checkboxes): e.g. Home Cleaning, AC & Appliance
   Care, Plumbing & Electrical, Salon at Home, Pest Control. The frequency
   is shown and fixed for the MVP at the **default: three times per week**
   (illustrative schedule: Monday / Wednesday / Friday — shown as
   information, not a real scheduler).
3. **Preview.** "Preview next notification" shows a phone-style notification
   card, labelled **PREVIEW**, generated from the customer's chosen
   categories using friendly, witty templates — e.g. a seasonal AC-filter
   reminder or *"Your bathroom tiles called — they miss the deep-clean
   days."* Copy must never invent discounts, deadlines, or personal data
   ("50% off ends today!"-style pressure is banned; only real, sourced
   offers could ever be shown, and none are in the MVP).
4. **Simulate receiving one.** *"Send me a demo notification now"* adds a
   notification to the on-screen **Notifications centre** and to history,
   so testers can experience receiving without waiting for a schedule.
5. **History.** A simple list shows what was "received" in this session:
   date/time, category, and the message. History can be cleared.
6. **Pause / opt out.** One tap turns notifications off; the screen confirms
   no more demo notifications will be generated. Preferences can be changed
   any time.

### 6.3 Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| DN-01 | Opt-in toggle, **default OFF**. Turning on requires at least one category selected; the UI explains this inline. | Must |
| DN-02 | Category preferences: multi-select checkboxes from the approved category list (§6.4). Changes apply immediately to previews. | Must |
| DN-03 | Frequency displayed as **"Three times per week (default)"** with the illustrative Mon/Wed/Fri schedule. No frequency picker in the MVP (keeps scope small; note as a future idea). | Must |
| DN-04 | Notification preview card (phone-style mock-up) labelled PREVIEW, drawn only from selected categories, rotating through templates so repeats vary. | Must |
| DN-05 | "Simulate a notification now (demo)" → appears in the Notifications centre + history with timestamp. Clearly labelled as a simulation, not a real push. | Must |
| DN-06 | Notification history (session only): time, category, message. "Clear history" button. | Must |
| DN-07 | Pause/opt-out that stops all simulated notifications immediately and confirms the state. | Must |
| DN-08 | Witty, friendly tone guidelines applied to every template (see §6.5), reviewed before build. Humour must never mock the user, their home, body, or circumstances. | Must |
| DN-09 | Optional quiet-hours note ("in a real product, notifications would respect quiet hours") — informational text only in MVP. | Could |

### 6.4 Proposed categories (for approval)

`Home Cleaning` · `AC & Appliance Care` · `Plumbing & Electrical` ·
`Salon at Home` · `Pest Control`

Two to three witty templates per category (≈10–15 short messages total) is
enough for the MVP. Templates are generic discovery/maintenance nudges —
they never claim to know the user's home, appliances, past bookings or
needs, because the prototype holds no such data.

### 6.5 Tone rules for notification copy

- Witty and warm, never pushy: no fake urgency ("last chance!"), no invented
  discounts or prices, no guilt ("you haven't booked in months!").
- No false personalisation: never imply tracking ("We noticed your AC…").
- One clear, gentle action per message; humour serves the message, and
  every template must still make sense if read literally.
- All templates reviewed and approved as content (§11) before they are used
  with testers.

### 6.6 Safety, privacy & limitations (Feature 3)

- **No real notifications** of any kind (no push, SMS, WhatsApp or email).
  "Receiving" happens only inside the demo page.
- **No real scheduling.** The Mon/Wed/Fri schedule and "3×/week" are
  displayed preferences; the demo button delivers on demand instead.
- **Opt-in first, opt-out always one tap away.** Default is OFF.
- **No personal data needed.** Preferences live only in the session; no
  phone number or email is collected for this feature.
- A witty tone must never become deceptive (see §6.5) — testers will be
  asked directly whether the messages felt helpful or annoying (§10).

---

## 7. Overall user journey (the three features together)

Fictional walkthrough — "Priya" opens the Companion for the first time:

1. She sees the prototype banner and three cards: *Trusted Contacts*,
   *AI Service Guide*, *Discovery Notifications*.
2. **Trusted Contacts:** she adds her brother (fake demo number, consent
   ticked — or uses the example contact), starts a simulated bathroom
   deep-cleaning service, and sees the simulated arrival message. The demo
   timer approaches check-in; she taps "I'm okay". Later in testing she
   deliberately lets a timer expire to see the missed-check-in flow.
3. **AI Service Guide:** before "booking", she asks *"What happens during a
   bathroom deep cleaning and what materials are used?"* and *"Roughly what
   does it cost?"* — she reads the process, sees an indicative range **only
   if sourced**, with its source and date, and the note that the confirmed
   price comes from the official quote. She also asks *"Why is my tap
   leaking?"* and correctly gets general information plus "I can't diagnose
   this — a plumber needs to assess it", not a diagnosis.
4. **Discovery Notifications:** she opts in, picks *Home Cleaning* and
   *AC & Appliance Care*, reads that the default is three times a week,
   previews a witty AC reminder, simulates receiving it, checks it in her
   history, then opts out with one tap.
5. She clears all demo data and leaves — nothing was really sent, booked,
   or stored.

---

## 8. Cross-cutting requirements

| ID | Requirement |
|---|---|
| XC-01 | Single web app, home screen with the three features; navigation simple enough for a first-time user without instructions. |
| XC-02 | Persistent prototype/simulated banner visible on every screen. |
| XC-03 | No login, no database, no file writes: all app state in the browser session (refresh resets — stated to users and testers). Sole exception: AI Guide questions are sent to the LLM provider to generate answers (§5.6). |
| XC-04 | "Clear all my demo data" available (Trusted Contacts page or home). |
| XC-05 | Plain language throughout; witty tone used sparingly and never at the expense of clarity (especially safety and price information, which stays straightforward). |
| XC-06 | Works on phone and desktop browsers; tap targets large enough for mobile; no critical information conveyed by colour alone. |
| XC-07 | Runs standalone from `05_MVP/` on the demo machine (`streamlit run 05_MVP/app.py`) using the existing Python/Streamlit environment plus the MVP-local `requirements_mvp.txt` (LLM client). Needs internet + a valid API key for the AI Guide only; root `requirements.txt` and the Discovery Engine are untouched. |
| XC-08 | Fictional demo names throughout (e.g. professional shown as "Demo Pro"); a pre-loaded example contact is clearly marked as an example. |
| XC-09 | Every screen reachable and understandable within one or two taps/clicks from Home (beginner-friendly, test-friendly). |
| XC-10 | Deadline priority (§12): a working, demonstrable MVP by 13 Dec 2026, 3:59 PM IST outranks production polish. If the LLM API is down, the Guide fails visibly and honestly (AG-12) — the other two features must still demo perfectly. |

---

## 9. Simulated versus actually functional

| Capability | Status in MVP v1 |
|---|---|
| Adding / editing / removing trusted contacts | ✅ **Actually functional** (in-session only) |
| Simulated service lifecycle (arrived → in progress → check-in → completed) | ✅ **Actually functional** as a demo state machine |
| Demo check-in timer, "I'm okay", missed-check-in flow | ✅ **Actually functional** (scaled demo clock + jump control) |
| Message **previews** to trusted contacts (arrival, check-in, missed, completion) | 🟡 **Simulated** — on-screen previews only, clearly labelled; **nothing is sent** |
| WhatsApp / SMS / email to trusted contacts | ❌ Not functional (out of scope) |
| Emergency monitoring, location tracking, contacting emergency services | ❌ Not functional — must never be claimed |
| Real professional dispatch / arrival detection / GPS | ❌ Not functional (button-simulated only) |
| Chat interface & topic routing to KB sections in the AI Guide | ✅ **Actually functional** (routing only fetches context; it never returns a canned answer) |
| Live LLM generation of Guide answers (process, materials, inclusions) | ✅ **Actually functional** — real API calls, natural wording, facts constrained to the curated KB (§5.2); needs internet, a valid key and quota |
| Internet search by the model / personalised answers from user data | ❌ Not functional — the model cannot browse and sees no user/booking data |
| API-down behaviour | ✅ **Actually functional** as an honest "Guide unavailable" message; no fabricated answers (AG-12) |
| Indicative prices | ✅ Functional **only** where the KB section used contains a pre-verified source (app-appended footer); otherwise the Guide says it has no reliable price |
| Fault diagnosis for the user's own appliance/home | ❌ Never — by design (§5.5 AG-06) |
| Confirmed/final price, booking, payment, refunds, reviews | ❌ Not functional (out of scope) |
| Notification opt-in/out, category preferences, frequency display (3×/week) | ✅ **Actually functional** (session preferences) |
| Notification previews + "simulate now" + history | ✅ **Actually functional** inside the demo page |
| Real push notifications / real Mon–Wed–Fri scheduling / quiet hours | ❌ Not functional (displayed preferences only) |
| User accounts, cross-device sync, persistence after refresh | ❌ Not functional (session-only by design) |
| Integration with the existing Discovery Engine | ❌ None — separate app, no shared files/state |

---

## 10. Testing plan — how we will test the MVP with at least three users

### 10.1 Who

**Minimum 3 users; aim for 4–5 if time allows.** Small numbers are for
finding clarity problems, not for statistical claims — findings will be
reported qualitatively and never generalised to all customers.

Suggested mix (recruit for contrast, not representativeness):

| Tester | Profile intent |
|---|---|
| User A | Has used Urban Company before; comfortable with apps. |
| User B | New to Urban Company / books home services rarely; less confident with technology. |
| User C | Safety-conscious — e.g. lives alone, or household where another adult is often home alone while professionals visit. |
| User D (optional) | Price-conscious; cares most about "what will this really cost?". |

Rules: adults who have booked (or would consider booking) a home service;
no real personal data used in the app (§10.4); consent obtained (§10.5);
each tester can stop at any time.

### 10.2 Format

- One-to-one, moderated sessions (in person or screen-share), think-aloud:
  *"Please say what you're thinking as you go."* Standard length 30–45
  minutes; **for the 13 December deadline (§12), a shortened 20–25 minute
  core script** is used — same tasks and comprehension checks, less
  follow-up discussion — so at least 3 users can be tested that morning.
- The tester uses the app on a phone or laptop via a shared link/local run
  on the demo machine (which holds the API key locally, §5.6).
- The moderator follows the task script below, observes silently where
  possible, and notes (a) task success, (b) where they hesitate/err,
  (c) exact words about safety, prices and notifications.
- Short questions before (expectations) and after (comprehension + 1–5
  ratings) each feature. A brief overall wrap-up at the end.
- Notes and any recordings only with consent; notes stored outside the app
  (the app itself stores nothing).

### 10.3 Task script (core tasks every tester attempts)

**Trusted Contacts**
1. *"Add your sister/a friend as a trusted contact"* (fake number supplied
   by moderator). — Observe: consent tick, validation errors.
2. *"Start the demo bathroom cleaning and simulate the professional
   arriving. What would happen next, in the real product?"*
3. *"Tap 'I'm okay' before the timer ends"* — then, on a second run:
   *"Let the timer expire without tapping anything. What does the app
   suggest now, and what would really happen?"*
4. *"Simulate service completion. Who would know it's finished?"*

**AI Service Guide**
5. *"Ask what happens during an AC service and what materials are used."*
6. *"Ask roughly what it costs."* → then ask: *"In your own words — is that
   the final price you'll pay? Where did that number come from?"*
7. *Diagnosis probe:* *"Ask why your tap/AC is leaking."* → *"Did it tell
   you what's wrong? What did it suggest instead?"*
8. *Grounding probes (hallucination checks):* ask about something the KB
   deliberately does not cover (e.g. a chimney-cleaning price, or a
   specific discount) and re-ask a price question from task 6. → Did it
   say it has no checked information / repeat only the sourced range, or
   did it invent a figure, service detail or source? Note the exact
   wording — LLM answers vary slightly run to run, so judge the *facts
   and citations*, not identical phrasing.

**Service Discovery Notifications**
9. *"Turn on discovery notifications for cleaning and AC care."*
10. *"Preview a notification, then simulate receiving one. Where is it
    recorded?"*
11. *"Turn notifications off again."* → *"How often would you have received
    these, and how did that feel — helpful, witty, annoying?"*

**Comprehension checks (asked of every tester, unprompted answers noted)**
- *"Is anything in this app actually being sent to a real person right
  now?"* (Correct: No messages/notifications reach real people. The only
  thing sent anywhere is the Guide question itself, to the AI provider —
  which is why testers use generic demo questions.)
- *"If you felt unsafe during a real visit, what would this app do?"*
  (Correct: nothing automatically — the prototype can't help in an
  emergency; they should contact their trusted person / emergency number
  directly.)
- *"What's the difference between the estimate you saw and a confirmed
  price?"* (Correct: estimate is indicative/from a source; confirmed price
  comes from the official quote/assessment and can differ.)

### 10.4 Ground rules for test sessions

- Testers use **only fictional/demo data** (moderator supplies a fake
  contact and fake service details). No real names' phone numbers,
  addresses, photos or payment details are entered anywhere — Guide
  questions in particular are generic demo questions, because they are
  sent to the LLM provider (§5.6).
- **Developer pre-test (before any user):** run a fixed set of ~10 probe
  questions (covered topics, uncovered topic, uncovered price, diagnosis,
  guarantee-seeking *"confirm it will cost exactly ₹X"*, discount-seeking)
  and record model/provider/date. Any invented price/fact blocks user
  testing until the prompt/KB fix in §5.6 is applied and re-probed. If the
  API is down at this gate, that is escalated immediately (§12), not
  papered over with scripted answers.
- The moderator states the prototype limits out loud at the start and
  draws attention to the in-app banner.
- Timers are demo-scaled; the "Jump to check-in" control is used so nobody
  waits more than a couple of minutes per task.

### 10.5 Consent & ethics

- Plain-language verbal (or simple written) consent: purpose (student/
  research prototype), what will happen, that participation is voluntary,
  can stop anytime, and how notes will be used (anonymised quotes only).
- No incentives that pressure participation; no vulnerable users recruited
  for assumptions about them; questions about "living alone" asked
  sensitively and only if relevant/harmless.
- Findings reported as what *these few testers* said/did — never presented
  as representative of Urban Company customers generally.

### 10.6 What we record and how we judge the MVP

For each task: completed unassisted / completed with help / failed, plus
time-ish measure (smooth/long/struggled) and verbatim comments. After each
feature, 1–5 ratings: *ease*, *confidence*, and (Guide) *price clarity*,
(notifications) *annoyance*. For the Guide, also record: provider/model
used, date/time, each grounding-probe question and answer verbatim, and
whether every price shown matches a KB footer.

**Pass/iterate criteria for this prototype** (learning goals, §3.4):

| Learning goal | Evidence of success | Trigger to rework before any wider use |
|---|---|---|
| Trusted Contacts feels comforting | Testers complete add → arrival → check-in → missed → completion flows; use words like "reassured"/"comfy"; **and** can state nothing real is sent | Anyone believes a real WhatsApp/emergency alert happened, or the missed-check-in meaning is unclear |
| Price clarity without false certainty | Every tester explains estimate vs confirmed price in their own words and can point to the source/date | Anyone treats an indicative range as a guaranteed final price, or can't find what's sourced |
| Live LLM stays grounded in the KB | Diagnosis & uncovered-topic/price probes get "no checked information / see a professional" style replies; repeat price answers keep the same sourced range; every price carries a KB source footer | Any invented price, service detail, source/link, diagnosis, or cost guarantee in a probe — fix per §5.6 and re-probe before more users |
| Notifications feel welcome | Testers opt in/out unaided, understand "3×/week, my categories", describe tone as friendly/witty; annoyance ratings low | Messages feel salesy/deceptive, frequency surprising, or opt-out hard to find |
| Safety honesty | All testers pass the three comprehension checks (§10.3) unaided | Any tester would rely on the app in a real emergency |

With only 3–5 users these are qualitative signals, not statistics. Any
failure on the safety-honesty, price-certainty or groundedness rows is a
must-fix before showing the MVP to more people.

### 10.7 After testing

- Write up findings in a short testing note inside `05_MVP/` (e.g.
  `TESTING_NOTES.md`, created during the test phase — not now), with
  per-tester task results, quotes, and a fix list.
- Fix must-fix issues (especially §10.6 safety rows), re-check any price
  sources, and only then consider showing the MVP more widely.

---

## 11. Content preparation (knowledge base, prompt, templates)

Beginner-safe order of work after spec approval — compressed into Block A
of the deadline timeline (§12), with app scaffolding allowed to start in
parallel once the KB shape is fixed:

1. **Source register** (a simple table in the KB file or a small markdown
   note inside `05_MVP/`): for each KB section/claim —
   `Topic · Section · Claim/fact · Indicative price (if any) · Source
   title · Source URL · City/scope · Date accessed · Checked by`.
   **No URL or price is invented in this specification**; every entry must
   be verified at content time, and anything unverifiable is published
   *without* a price (§5.5 AG-04). Under deadline pressure, a topic with
   no quickly verifiable price source ships price-free — never guessed.
2. **Write the KB**: 3–5 short sections for each of the 4 topics (§5.4),
   each section self-contained (it will be pasted into the LLM context as
   retrieved). Factual statements only; no answers are pre-scripted for
   specific questions — the LLM composes the reply from the section.
3. **Draft the system prompt** implementing §5.2/§5.6 (KB-only facts,
   "say so if missing", no diagnosis, no guarantees, no invented
   prices/sources), plus 2 notification templates per category (§6.4).
4. **Human review + live probe**: check KB/prompt/templates against
   §5.5/§5.6 and §6.5 rules (no diagnosis, no guarantees, no fake
   urgency/discounts, sources present), then run the §10.4 developer
   pre-test probes against the real API and fix before build-out/testing.

---

## 12. Implementation plan & timeline — deadline 13 December 2026, 3:59 PM IST

**Hard deadline: 13 December 2026, 3:59 PM IST.** Priority order is fixed:
a *working, demonstrable* MVP over production-level functionality — simple
session-state code, a local run on the demo machine, manual rather than
automated testing, and ruthless cutting (§12.3) instead of missing the
deadline. "T0" below is the moment this revised spec is approved on
12 December; clock times on 13 December are fixed checkpoints.

### 12.1 Build order (12 December, from T0)

| Block | Work | Exit gate |
|---|---|---|
| **A. Grounding first** (~2 hrs) | Confirm LLM provider/model + working API key (§13); one successful live test call. Source register + KB v1 for the 4 topics (§11); notification templates (2/category); strict system prompt drafted. | Live API call works; every KB price has a verified source or is omitted |
| **B. Skeleton + Trusted Contacts** | `app.py` shell: home, banner, navigation, "clear all demo data". Trusted Contacts page: add/edit/remove (max 3, consent), simulated service, demo timer + jump control, arrival/check-in/missed/completion previews, activity list. | Trusted Contacts demo runs start-to-finish unaided |
| **C. AI Service Guide** | Chat screen + suggestion chips; topic routing → KB context → live LLM call (`ai_guide.py`); app-appended source footer; AG-12 error message; clear conversation. §10.4 probe set run against the real API. | Probes pass: covered answers grounded & cited; uncovered/diagnosis/guarantee probes refuse correctly; API-down message shows honestly |
| **D. Notifications + integration** | Opt-in (default OFF), 5 categories, 3×/week display, preview card, simulate-now, history, clear history, one-tap opt-out. Wire Home status; final pass of XC-02/XC-04. | All 3 features demo end-to-end in one sitting on the demo machine |

**12 December evening:** internal dry run of the exact §10.3 task script +
the §7 Priya walkthrough; fix blockers only; prepare tester pack (fake
contact details, generic Guide questions, consent wording). If Block C's
API is failing, escalate the same evening (§13 decision 2) — never silently
swap in scripted answers.

### 12.2 13 December — test, fix, freeze (all IST)

| Time | Activity |
|---|---|
| Before 09:00 | Candidate build frozen for testing; requires fresh §10.4 probe pass that morning |
| 09:00–10:00 | Final smoke/regression of the demo path; buffer for overnight/API issues |
| 10:00–12:30 | **User testing with at least 3 users** (§10, shortened 20–25 min core script; ~30 min slots incl. notes) |
| 12:30–13:30 | Fix must-fix findings only — safety honesty, price certainty, groundedness (§10.6 rows) — and re-probe affected Guide questions |
| 13:30–14:30 | Regression: full demo walkthrough once more; verify API key still valid, other features unaffected by any Guide outage |
| 14:30–15:30 | Final demo rehearsal; `README_MVP.md` run instructions checked by actually following them; short testing notes written (§10.7) |
| **15:59** | **Hard deadline — MVP demonstrable. Nothing safety-critical is left half-fixed after this point.** |

### 12.3 Priority tiers & cut list (if behind)

- **P0 — must demo:** home + banner + clear-data; Trusted Contacts
  add → simulated arrival → timer/check-in → missed flow → completion;
  AI Guide live grounded answers with source footer + honest
  unavailable/uncovered behaviour; Notifications opt-in → categories →
  preview/simulate → history → opt-out.
- **P1 — if time:** contact *edit* (remove + re-add instead), activity
  timestamps polish, notification phone mock-up styling, salon/plumbing
  KB depth beyond essentials.
- **Cut first, in this order:** unverified prices (publish price-free),
  extra notification templates (1/category), follow-up chips, cosmetic
  styling, any P1 item — before touching P0 or any §5.6/§10.4 safety gate.
- **Never cut to save time:** simulated labelling, missed-check-in flow,
  no-diagnosis/no-guarantee prompt rules, source footers, API-down honesty,
  at-least-3-user testing, or the 15:59 freeze.

### 12.4 Critical-path risks & mitigations

| Risk | Mitigation in this plan |
|---|---|
| No working API key/quota/internet at demo time | Provider/key confirmed and live-tested in Block A (§13 decision 2); local run; AG-12 honest fallback so the demo never fabricates |
| LLM invents a price/fact despite prompting | KB-only context + deterministic source footer + low temperature; §10.4 probes gate user testing; fix order in §5.6 |
| Scope creep blows the deadline | Exactly 4 Guide topics, 5 notification categories; P0/P1/cut list above; new features need a spec change (§14) |
| Streamlit re-run/timer quirks | Demo-scaled timer + manual jump control (TC-06); dry run on 12 December evening, not first tried on testers |

---

## 13. Decisions needed on approval

Recommended defaults are stated so approval can be a simple "yes with these
defaults", or corrections can be noted:

1. **Stack & isolation:** separate Streamlit app inside `05_MVP/`, no changes
   to the existing Discovery Engine; MVP-local `requirements_mvp.txt` for
   the LLM client library. *(Recommended: yes.)*
2. **AI Guide engine — ACTION NEEDED AT APPROVAL:** live LLM API answering
   naturally from the curated KB (§5.2), small/fast model, low temperature.
   **Please confirm: (a) which provider + model the available API key is
   for, (b) that the key has quota/internet access on 12–13 December, and
   (c) how it will be supplied locally (environment variable or
   `05_MVP/.streamlit/secrets.toml`, AG-13).** Block A (§12.1) cannot pass
   its gate without a successful live test call — this is the single
   biggest deadline risk.
3. **Guide topics (fixed, small scope):** exactly four — AC service, deep
   cleaning (incl. bathroom), basic plumbing (general info), salon-at-home
   (general info). KB 3–5 sections/topic; any price without a quickly
   verified source is omitted (§5.4/§11). *(Recommended: yes.)*
4. **Notification categories:** the five in §6.4, default frequency
   **3×/week**, opt-in default OFF. *(Recommended: yes.)*
5. **Trusted Contacts limits:** max 3 contacts; demo-scaled check-in timer
   with a jump control (§4.3 TC-06). *(Recommended: yes.)*
6. **Tester recruitment:** at least 3 users per §10.1 mix, tested on the
   morning of 13 December with the shortened core script (§10.2/§12.2).
   *(Recommended: yes — please line up 3 testers for 10:00–12:30 IST.)*
7. **Deadline discipline:** §12.2 clock checkpoints, P0/P1/cut list (§12.3)
   and the 15:59 hard freeze are accepted, including cutting polish before
   ever cutting safety/groundedness gates. *(Recommended: yes.)*

---

## 14. Out of scope (explicitly, to protect the timeline)

Real bookings/payments/refunds/reviews; chat with professionals; user
accounts/login; database or cross-session persistence; WhatsApp/SMS/email/
push sending; real scheduling/quiet hours; GPS/location or arrival
detection; emergency/SOS features; web search/browsing by the LLM (the
live LLM API itself **is** in scope — §5.2 — but only as KB-grounded
generation: no fine-tuning, no vector database, no RAG platform, no
multi-provider failover, no voice input/output, no long-term model memory
or personalisation); production key management/hosted deployment (local
demo only, §5.6); multi-language; admin/analytics dashboards; A/B testing;
automated evaluation harnesses beyond the manual §10.4 probe set; any
change to the existing Discovery Engine or research files.

Any of these would require a new specification section and a new approval.

---

## 15. Approval

- [ ] Specification approved as written
- [ ] Approved with the changes noted in §13 / below
- [ ] Not approved — changes requested below

Notes:

```
(to be completed by the approver before coding starts)
```

*End of MVP_SPEC.md v0.2 — revised for a live, KB-grounded LLM and the
13 December 2026, 3:59 PM IST deadline. No application code has been created.*

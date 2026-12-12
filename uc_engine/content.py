"""Documented research content used by the app.

Wording below paraphrases / directly summarises the project's own documents
(UC_Project_Master_Document.docx, Urban Company – Research Evidence Log.docx,
Hypotheses.docx). Nothing here is new analysis: no booking rates, theme
frequencies or validation results are invented. Anything derived live from
the CSV/XLSX files is computed in the pages from the source data instead.
"""

# Documented in the Master Document: preliminary keyword-based grouping of
# AI-generated Reason / Unmet Need / Customer Expectation text. A record could
# contribute to several themes, so these are text *mentions*, not customers.
MASTER_THEMES = [
    {"Theme": "Service quality", "Preliminary mentions": 175},
    {"Theme": "Timeliness & reliability", "Preliminary mentions": 99},
    {"Theme": "Customer support", "Preliminary mentions": 88},
    {"Theme": "Pricing & transparency", "Preliminary mentions": 56},
    {"Theme": "Trust & safety", "Preliminary mentions": 54},
    {"Theme": "Refunds & compensation", "Preliminary mentions": 42},
]

TARGET_SEGMENT = (
    "Existing Urban Company customers who have completed at least one "
    "satisfactory booking, subsequently develop a need for another home "
    "service, but do not automatically choose Urban Company for that need."
)

PROBLEM_STATEMENT_POINTS = [
    "Customers who have used Urban Company once do not always return when "
    "they need another home service.",
    "Research suggests they may choose other providers because they are "
    "unaware of all the services Urban Company offers, find prices too high, "
    "have safety concerns, are unsure how a service works, or need a service "
    "sooner than Urban Company can provide it.",
    "Some customers also do not book again simply because they do not need "
    "another service.",
    "The opportunity is to help existing customers discover other relevant "
    "services on Urban Company and feel more confident about booking them.",
]

# Hypotheses are the project's initial, unconfirmed assumptions
# (Hypotheses.docx). Interview evidence references are from the Evidence Log
# interview mapping and the Active_Interviews preliminary coding.
HYPOTHESES = [
    {
        "id": "H1",
        "title": "Lack of awareness about other services",
        "statement": (
            "Customers may only know the specific service they first booked "
            "and be unaware Urban Company offers other services (e.g. "
            "plumbing, carpentry, electrical work, pest control), so a new "
            "need goes elsewhere without Urban Company being considered."
        ),
        "interview_evidence": "INT_006 explicitly reported not knowing Urban Company offered the service needed.",
        "assessment": "Some support in the interview sample — not a confirmed finding.",
    },
    {
        "id": "H2",
        "title": "Uncertainty about materials and service operations",
        "statement": (
            "For hardware-heavy services, customers may be unsure whether the "
            "professional brings materials, whether they must buy parts "
            "themselves, whether bills are provided, or whether material "
            "prices can be compared first — making a familiar local route "
            "feel safer."
        ),
        "interview_evidence": "INT_004 raised uncertainty about work/materials; INT_006 wanted tracking of parts taken away for repair.",
        "assessment": "Some support in the interview sample — not a confirmed finding.",
    },
    {
        "id": "H3",
        "title": "Preference for comparing alternatives and evaluating price fairness",
        "statement": (
            "Customers may be accustomed to comparing quotes and may be "
            "unsure whether Urban Company prices are competitive versus local "
            "alternatives, particularly when the service is not urgent."
        ),
        "interview_evidence": "INT_005, INT_007 and INT_009 raised pricing / value-comparison concerns.",
        "assessment": "Recurring signal in the interview sample — not a confirmed finding.",
    },
    {
        "id": "H4",
        "title": "Existing relationships with regular service providers",
        "statement": (
            "Customers may already have a trusted regular beautician, "
            "plumber/electrician, or society-arranged vendor, and continue "
            "using that familiar route instead of considering Urban Company "
            "for a new requirement."
        ),
        "interview_evidence": "INT_006 and INT_009 described using known local/regular professionals for a subsequent need.",
        "assessment": "Some support in the interview sample — not a confirmed finding.",
    },
    {
        "id": "H5",
        "title": "Postponing services due to limited time and convenience",
        "statement": (
            "Working customers may postpone arranging a service (it feels "
            "like an extra task) until it becomes urgent or beyond the "
            "90-day window, even when they recognise the need."
        ),
        "interview_evidence": "Preliminary interview themes coded as time/urgency/availability appear for INT_004, INT_006, INT_007 and INT_008.",
        "assessment": "Preliminary theme signal only — not a confirmed finding.",
    },
]

FINDINGS = [
    {
        "title": "Finding 1 — Service quality and reliability influence customer experience",
        "text": "Public feedback frequently highlighted service quality and timeliness; interviews also showed customers value reliable professionals and consistent delivery.",
    },
    {
        "title": "Finding 2 — Price and perceived value influence provider choice",
        "text": "Some interview respondents preferred alternatives because they perceived Urban Company as more expensive than available options.",
    },
    {
        "title": "Finding 3 — Trust and safety affect willingness to book",
        "text": "Customers uncomfortable with unfamiliar professionals entering the home may hesitate; professional behaviour and boundaries also matter.",
    },
    {
        "title": "Finding 4 — Customers may not know which services Urban Company offers",
        "text": "One interview respondent chose a known local professional because they were unaware Urban Company offered the required service.",
    },
    {
        "title": "Finding 5 — Uncertainty about service processes creates hesitation",
        "text": "Customers may want greater clarity about materials, procedures and how a service will be performed before booking.",
    },
    {
        "title": "Finding 6 — Availability and urgency affect booking decisions",
        "text": "Customers may choose another provider when they need a service sooner than Urban Company can provide it.",
    },
    {
        "title": "Finding 7 — Not every non-repeat customer represents a lost opportunity",
        "text": "Some respondents had simply not needed another service. Analysis must distinguish 'no new need' from 'had a need but chose not to return'.",
    },
]

METRIC_BRANCHES = [
    {
        "stage": "A. Does the customer need another service?",
        "text": "A customer must have another home-service need within 90 days (new problem or recurring requirement).",
        "product_influence": "Limited",
        "measure": "Ask whether they needed another home service within 90 days.",
    },
    {
        "stage": "B. Does the customer recognise the need?",
        "text": "Customers must notice or realise that a service is required.",
        "product_influence": "Partly",
        "measure": "Ask how they identify and plan home-service needs.",
    },
    {
        "stage": "C. Does the customer think of Urban Company?",
        "text": "Even with a need, customers may not remember that Urban Company offers the service or consider the platform.",
        "product_influence": "Yes",
        "measure": "Ask whether they knew UC offered the service and whether they considered booking through UC.",
    },
    {
        "stage": "D. Does the customer trust Urban Company for that service?",
        "text": "Hesitation may come from safety, quality, professionals, materials, or how the service will be performed.",
        "product_influence": "Partly",
        "measure": "Ask what concerns or reassurances influenced the booking decision.",
    },
    {
        "stage": "E. Does Urban Company meet customer expectations?",
        "text": "Customers may choose another provider if pricing, availability or service options do not meet expectations.",
        "product_influence": "Partly",
        "measure": "Ask whether price, availability and service options influenced their choice.",
    },
    {
        "stage": "F. Does the customer complete an eligible booking?",
        "text": "The customer must successfully complete another eligible booking within 90 days for it to count as a repeat booking.",
        "product_influence": "Yes, partly",
        "measure": "Ask whether they completed, abandoned, delayed or cancelled their booking.",
    },
]

# Emerging themes from the Evidence Log interview section (supporting IDs as
# documented there). These sit alongside — not inside — H1–H5.
INTERVIEW_THEMES = [
    {
        "theme": "A. Safety, comfort and professional choice",
        "evidence": "INT_001, INT_004, INT_009",
        "note": "Hesitation about unfamiliar professionals, especially when home alone; one respondent suggested choosing a female professional.",
    },
    {
        "theme": "B. Price fairness and perceived value",
        "evidence": "INT_005, INT_007, INT_009",
        "note": "Prices felt higher than alternatives; one respondent questioned fixed category pricing versus task complexity.",
    },
    {
        "theme": "C. Awareness of other services",
        "evidence": "INT_006",
        "note": "Did not know Urban Company offered the service that was needed.",
    },
    {
        "theme": "D. Existing trusted providers",
        "evidence": "INT_006, INT_009",
        "note": "Preference for local professionals the customer already knows.",
    },
    {
        "theme": "E. Urgency and availability",
        "evidence": "INT_007, INT_008",
        "note": "Alternatives chosen because the service was needed sooner than Urban Company could provide it.",
    },
    {
        "theme": "F. Professional boundaries",
        "evidence": "INT_004, INT_008",
        "note": "Discomfort with personal questions during an in-home salon visit; preference for clearer professional boundaries.",
    },
    {
        "theme": "G. Post-service follow-up and recovery",
        "evidence": "INT_002",
        "note": "Wanted follow-up after negative feedback, clearer technical diagnosis, and clearer handling of property damage.",
    },
    {
        "theme": "H. Operational transparency",
        "evidence": "INT_006",
        "note": "Suggested digital tracking of parts taken away for repair (what was taken, when it returns).",
    },
]

VALIDATION_LIMITATIONS = [
    "The Golden Set has only 20 entries and was labelled collaboratively with AI assistance and human review — it was not an independent, blind human-only annotation.",
    "The Golden Set contains no Irrelevant examples, so it cannot by itself show how well irrelevant feedback is identified.",
    "Fresh 20 is a separate 20-comment sample (4 per source). Its 80% agreement is a small-sample result with a different composition — not overall model accuracy on the 1,294 records.",
    "Controlled checks (3 unrelated examples; 3 relevance distinctions; 6 company documents) are sanity checks, not performance evaluations.",
    "AI classification can still confuse Insufficient Information with Irrelevant, over-read vague praise, assume missing parent-comment/video context, and misread future intentions as past behaviour — which is why the prompt forbids inference and why human review remains necessary.",
]

SAMPLING_NOTES = [
    {
        "Source": "Google Play Store",
        "Sample": "500 reviews — balanced research sample of 100 per star rating (1–5).",
        "Implication": "Rating distribution is deliberately balanced, not representative of the store's actual ratings. Do not read star-rating proportions as market proportions.",
    },
    {
        "Source": "Apple App Store",
        "Sample": "200 imported reviews, kept as a separate source.",
        "Implication": "App-store opinion only; collection method differs from a verified-booking sample.",
    },
    {
        "Source": "YouTube",
        "Sample": "522 comments/replies from 9 selected videos collected; 513 with text in the classification input; 261 classified in the combined dataset.",
        "Implication": "Commenters on selected videos are not a customer sample; 252 YouTube records remain unclassified (provider limits), so YouTube is under-represented in classified results.",
    },
    {
        "Source": "Reddit",
        "Sample": "51 entries (posts and comments) from Urban Company-related discussions.",
        "Implication": "Self-selected discussion content; one original source ID (REDDIT_020) appears twice with distinct Research IDs — always join on Research ID.",
    },
    {
        "Source": "Trustpilot",
        "Sample": "30 reviews retained as collected.",
        "Implication": "Small qualitative source; reviews are unverified customer claims, not booking records.",
    },
    {
        "Source": "Phone interviews",
        "Sample": "9 structured phone-interview respondents, all Tier-1 city types in the active set.",
        "Implication": "Small, self-selected sample. Counts describe these 9 respondents only and must not be generalised to all Urban Company customers.",
    },
]

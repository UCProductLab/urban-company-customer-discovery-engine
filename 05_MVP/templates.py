"""Service Discovery Notification templates (Block D) — data only.

Tone rules (MVP_SPEC.md §6.5): witty and warm; no fake urgency, discounts,
deadlines or prices; no false personalisation (templates never claim to
know the user's home, past bookings or a specific fault); never mock the
user, their home, body or circumstances. Every message still makes sense
read literally and ends with a gentle, optional action.
"""

CATEGORIES = [
    "Home Cleaning",
    "AC & Appliance Care",
    "Plumbing & Electrical",
    "Salon at Home",
    "Pest Control",
]

NOTIFICATION_TEMPLATES = {
    "Home Cleaning": [
        "Your floors called — they miss the deep-clean days. Explore a home deep clean whenever you're ready for a reset.",
        "Dust bunnies have had their fun. A friendly deep clean can help show them the door.",
        "A calmer home starts with a clean slate. Take a peek at deep-cleaning options for a fresher-feeling space.",
    ],
    "AC & Appliance Care": [
        "Your AC called — it misses regular servicing. Explore a foam-jet refresh for a cooler, calmer home.",
        "Warm evenings ahead? A clean AC filter works harder so you can relax easier. Take a peek at AC servicing options.",
        "Dust happens — AC filters catch plenty of it. A professional AC clean can help your home feel fresher.",
    ],
    "Plumbing & Electrical": [
        "Small drips can become big puddles. A quick plumbing check-up keeps things shipshape — explore visit options whenever you need one.",
        "Squeaky taps and slow drains are easier dealt with early. Book a plumbing visit when something feels off.",
        "Bright idea: tick a small home check-up off the list. Explore plumbing and electrical visits at your pace.",
    ],
    "Salon at Home": [
        "A little at-home pamper is calling — salon services that come to you, no salon trip required.",
        "Me-time, delivered. Explore facials, clean-ups and more from the comfort of your sofa.",
        "Fresh nails, tidy brows, calmer evenings — a salon visit without leaving home. Explore at-home options.",
    ],
    "Pest Control": [
        "Creepy-crawlies love uninvited visits too. A professional pest-control check keeps your guest list to friends only.",
        "Ants at the picnic… in your kitchen? A pest-control visit can help show them the door.",
        "Unwanted roommates aren't on the guest list. Explore a gentle pest-control check for a comfier home.",
    ],
}

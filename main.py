"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt: a solo developer with
$0 upfront and an AI coding assistant earns a first $500 in 72 hours,
paid on delivery via Stripe link. Three distinct buyers, three distinct
fixes: 150 + 150 + 200 = $500. No network, no dependencies.
"""

ENTRY = (
    "72H, $0 to $500. AI builds; you sell. Paid on delivery via Stripe link.\n"
    "H0-6 prep: AI builds demo booking pages. Targets on Google Maps: dentists, "
    "gyms, realtors with no booking or slow sites.\n"
    "1. H6-24, Gmail: dentist, no online booking. Booking landing page, $150. "
    '"Hi Dr [Name] - patients can\'t book online, so they call rivals. I '
    "rebuilt your booking page (demo link); $150, live in 24h, pay only once "
    'live. Reply YES?"\n'
    "2. H24-48, Gmail: gym, slow site losing sign-ups. Fast landing page, "
    "$150. \"Hi [Name] - your slow site loses sign-ups. I rebuilt it fast "
    "(demo link); $150, live in 24h, pay only once live. Reply YES?\"\n"
    "3. H48-72, Gmail: realtor, enquiries lost after 6pm. AI FAQ/lead "
    "chatbot on their site, $200. \"Hi [Name] - after-hours enquiries go "
    "unanswered. My AI chatbot answers them instantly (demo link); $200, "
    'live in 24h, pay only once live. Reply YES?"\n'
    "Deliver, send Stripe link, collect on completion. "
    "Total: 150+150+200=$500 in 72h."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

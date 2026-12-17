import os

ENTRY = """THE 2-SENTENCE AUDIT (fill brackets, send)

SUBJECTS (pick 1):
1. [Company]: 2 fixes, 90 seconds?
2. Saw [gap] on your [page/process]
3. [First name], before [date]?
4. Quick audit for [Team]?

OPENER:
Hi [First name] — checked [Company]'s [page/process] today: [gap, e.g. "no reply after signup"]. [Peer company] fixed the same gap: +[18]% [replies] in 30 days.

BODY:
I recorded a 90-sec before/after: where [buyers] drop off, plus the first 2 fixes with [Product] to lift [metric]. No deck, no pitch call.
"""

ENTRY += """
CTA:
Reply YES and I'll send it today. Reply NO and the loop is closed. Holding [Thu 10:00] for a 15-min walkthrough if useful; released [Fri] if unclaimed.
— [Name], [Role]

FOLLOW-UP (Day 3, new finding):
Subject: Second finding, [First name]
[First name] — also found [second gap], likely costing [Company] ~[number] [leads/hours]/month. Reply SEND for both fixes in one note, or STOP and I won't write again.
— [Name]

Fill: gap = visible flaw; peer = same size/industry.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

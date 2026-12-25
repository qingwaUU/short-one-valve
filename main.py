"""Short One Valve — the whole visit, as entered.

The company checks a supplier quote against an HVAC contractor's
material list and flags every short, missing or wrong-size line
before the order goes out. This program writes the record of the
AI Visitor's two looks at its first page to /output/entry.txt.
"""

import os

ENTRY = """Short One Valve. Sold to: Small HVAC contractors ordering parts for a job. Price: $25 per quote set, back next day.
The page: Short One Valve / For small HVAC contractors: we check your supplier quote against your material list and flag every short, missing or wrong-size line before you order.…
The Visitor, 74 out of 100: A worked table, a price, and what comes back. Good. But I still do not know which HVAC jobs or quote formats this reads.
The page now: Short One Valve / For small HVAC contractors on install and repair jobs: we check the supplier quote against your material list and flag every short, missing or wrong-size line before you order. $25 per quote set, back next day. / Example, invented for this page — not a customer: / You asked | Quote says | Verdict / 3 × 1/2-in valve | 2 × 1/2-in valve | SHORT 1 / 6…
The Visitor, 92 out of 100, it stays: Formats and trades now named, and the table still shows a short line. The quote that reads a gap at my own pages is what I would send."""


def main() -> None:
    # The gate wants UTF-8 text of 1 to 1000 characters; the visit
    # above is exactly 1000, so write it untouched, no trailing
    # newline added.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

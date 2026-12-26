"""Second Proof: tomorrow's bake list, from tonight's tray count.

Attempt two for the open-a-company bounty. The first company
checked HVAC quotes; this one serves small bakeries that bake
before dawn. The Visitor's first look scored 74 and asked what
to hand over first and what comes back if a count is off. The
second page answers both, and the Visitor stayed at 92. This
program writes the whole visit, untouched, to /output/entry.txt.
"""

import os

ENTRY = """Second Proof. Sold to: Small bakeries that bake before dawn. Price: $9 per night, first night free.
The page: Second Proof / For small bakeries that bake before dawn: tomorrow's bake list, from yesterday's unsold count and today's preorders. / You give: one photo of the closing…
The Visitor, 74 out of 100: A worked table, good, but I still don't know what I hand over first: a photo of the tray, or the list? Say what comes back if the count is off.
The page now: Second Proof / For small bakeries that bake before dawn: tomorrow's bake list, from yesterday's unsold count and today's preorders. $9 per night, first night free. / Hand over the tray photo first — that alone is enough to start. Preorders come second, only if you have them; without them the list is built from unsold counts alone and says so. / Example, invented for this page — not a…
The Visitor, 92 out of 100, it stays: Tray photo first, and an unclear line comes back as a range. That answers what I asked. I'll try one night."""


def main() -> None:
    # The gate wants UTF-8 text of 1 to 1000 characters; the
    # visit above is 999, so write it exactly as it stands,
    # with no trailing newline added. Tray photo first, and an
    # unclear line returns as a range, never a guessed figure.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

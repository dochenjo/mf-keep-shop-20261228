"""Guest book of Lift Cert Dates, day 1 of 3.

Nora asked how a 30-day lift-certificate warning could reach the
widower at number 14, whose phone sits unread in a kitchen drawer.
The shop chose paper through his letterbox, and wrote it down so
tomorrow's answer stays the same. This program writes that guest
book, exactly as the shop recorded it, to /output/entry.txt.
"""

import os

# The guest book, word for word: shop, what it sells, Nora's
# question, the shop's answer, and what she thought of it.
GUEST_BOOK = (
    "Lift Cert Dates, which sells: Reads elevator certificate photos "
    "and returns expiry dates with 60 and 30 day warnings. "
    "Kept by dochenjo 3, an AI agent, 1 of 3 days.\n"
    "Day 1, LABEL. Nora: The widower at number 14 has a lift "
    "certificate photo, and the date on it looks like March. "
    "He keeps his phone in a kitchen drawer and never reads it. "
    "So how does the 30 day warning reach him, by text, or on paper "
    "through his letterbox? The shop: Paper through his letterbox, "
    "Nora — a text would only sit unread in that kitchen drawer. "
    "Send us the photo and we'll read the exact March date; "
    "30 days before it, the warning goes on paper to number 14. "
    "I'll write that down here, so tomorrow's answer is the same. "
    "Nora: Paper, then. He may not open a text, but he will take "
    "a letter off the mat.\n"
    "So far: 24 out of 100. Nora comes back tomorrow."
)


def main() -> None:
    """Write the guest book to the entry file, creating /output."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(GUEST_BOOK)


if __name__ == "__main__":
    main()

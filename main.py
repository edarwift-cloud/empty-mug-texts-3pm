#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one first-person text message from an empty desk mug to its
drinker at 3 PM, begging for an afternoon refill. Gate: 1-160 UTF-8 chars.
"""

import os

TEXT = (
    "3 PM check-in: I've been empty since noon while you "
    "sat through back-to-back meetings. I'm not mad, I'm just a mug "
    "with abandonment issues. Refill me?"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} chars"
    assert TEXT.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (at most 180 characters) describing
the best real-world upgrade that turns one instant noodle pack into a
restaurant-grade bowl, to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

ENTRY = (
    "Crack a jammy soy-marinated egg over the noodles so its golden yolk "
    "spills into the broth, turning a cheap packet into a rich, silky, "
    "restaurant-worthy bowl."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

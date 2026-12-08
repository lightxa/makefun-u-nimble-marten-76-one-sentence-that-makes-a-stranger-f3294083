#!/usr/bin/env python3
"""One sentence that makes a stranger smile (variant 3).

Writes a single original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "You are having the worst Tuesday when the old man on the bench beside you, "
    "without looking up from his newspaper, slides half his sandwich toward you "
    "and says the pigeons told him you looked hungry, and suddenly the grey day "
    "tastes like salt and butter and somebody noticing you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

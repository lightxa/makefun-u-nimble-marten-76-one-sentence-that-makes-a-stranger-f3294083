"""One sentence that makes a stranger smile.

Writes a single original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network access.
"""

import os

ENTRY = (
    "You are halfway up the stairs with both arms full of groceries when an "
    "orange escapes and rolls back down to the stranger at the bottom, who "
    "catches it, tosses it back up to you with a grin, "
    "and suddenly the two of you are laughing like old friends who only met "
    "five seconds ago."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    """Check the entry against the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

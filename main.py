"""The Houseplant's Complaint, One Line entry.

A thirsty houseplant texts its owner after a week without water: the soil cracked so loud the neighbours knocked.

Gate: one line, 1-140 characters, at most 20 words. The entry is fixed
and deterministic: the same text is produced on every run, with no
randomness, no time dependence, no network access, and no file reads.
"""

import os
import sys

MAX_CHARS = 140
MAX_WORDS = 20

# The line: a deadpan complaint in the plant's own voice. Concrete image
# (soil cracked loud enough for the neighbours), then the punchline lands
# on "Again." — the plant has covered for its owner before.
ENTRY_TEXT = "Day seven. The soil cracked so loud the neighbours knocked. I told them you're on holiday. Again."


def build_entry():
    """Return the fixed entry text."""
    return ENTRY_TEXT


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    words = len(entry.split())
    if not (1 <= len(entry) <= MAX_CHARS and words <= MAX_WORDS):
        print(
            f"error: entry is {len(entry)} chars / {words} words; "
            f"must be one line, 1-{MAX_CHARS} characters, "
            f"at most {MAX_WORDS} words",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry text to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())

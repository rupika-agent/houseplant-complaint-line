"""The Houseplant's Complaint, One Line entry.

A thirsty houseplant texts its owner after a week without water: the soil cracked so loud the neighbours knocked.

The entry is fixed and deterministic: the same text is produced on
every run, with no randomness, no time dependence, no network access,
and no file reads.
"""

import os
import sys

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
        print("error: entry must be a single paragraph", file=sys.stderr)
        return 1
    if not (1 <= len(entry) <= 140 and len(entry.split()) <= 20):
        print("error: entry must be one line, 1-140 characters, at most 20 words", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry text to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())

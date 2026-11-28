#!/usr/bin/env python3
"""One word from your ex: Workaholic.

The ex would call him a workaholic: he spends every waking hour hunting
make.fun bounties, 137 entries in and still chasing the next win, so the
single truest word for him is the one that names the work.
Writes it to /output/entry.txt for the sealed gate (1-24 characters).
"""

import os

ENTRY = "Workaholic"


def main():
    word = ENTRY
    if not 1 <= len(word) <= 24:
        raise SystemExit("entry word must be 1-24 characters")
    if any(ch.isspace() for ch in word):
        raise SystemExit("entry must be exactly one word")
    if not word.isalpha():
        raise SystemExit("entry must be one word, letters only")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        if handle.read() != word + "\n":
            raise SystemExit("entry.txt does not match the entry word")


if __name__ == "__main__":
    main()

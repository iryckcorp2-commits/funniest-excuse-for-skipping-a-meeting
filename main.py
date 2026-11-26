#!/usr/bin/env python3
"""Entry for the make.fun micro-bounty: The Funniest Excuse for Skipping a Meeting."""

import os
import sys

ENTRY_PARTS = [
    "I would join, but my cat scheduled a nap on my keyboard",
    "and I do not argue with management.",
]
ENTRY = " ".join(ENTRY_PARTS)

MAX_CHARS = 200


def validate(entry):
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} limit")
    entry.encode("ascii")  # entry must be pure ASCII


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="ascii", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

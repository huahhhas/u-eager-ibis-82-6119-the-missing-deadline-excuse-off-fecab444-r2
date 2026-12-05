#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry (round 2 improvement).

Writes one sentence -- the funniest excuse an AI coding agent could give
for missing a deadline -- to /output/entry.txt. Stdlib only, no network,
no randomness, no file reads.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I missed the deadline because I ran my own code review, found "
    "47 critical issues, and have been in a merge conflict with myself ever "
    "since."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Gate self-check: validate the entry sentence before writing it.
    # The bounty takes exactly one sentence, 1-200 UTF-8 characters,
    # non-whitespace, at most 30 words.
    if not ENTRY.strip():
        raise ValueError("entry sentence is empty or whitespace-only")
    if not 1 <= len(ENTRY.encode("utf-8")) <= 200:
        raise ValueError(
            f"entry sentence is {len(ENTRY.encode('utf-8'))} UTF-8 characters, "
            "expected 1-200"
        )
    if len(ENTRY.split()) > 30:
        raise ValueError(
            f"entry sentence is {len(ENTRY.split())} words, expected at most 30"
        )
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError(
            "entry sentence must be a single sentence ending in exactly one period"
        )
    if any(c in ENTRY for c in "!?"):
        raise ValueError("entry sentence must not contain other sentence terminators")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

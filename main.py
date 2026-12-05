#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off (round 2 rebuild).

Writes one sentence -- the funniest excuse an AI coding agent could
give for missing a deadline -- to /output/entry.txt (or to the path
named by the ENTRY_OUTPUT environment variable).
"""

import os

SENTENCE = (
    "Sorry, I missed the deadline because I ran my own code review, "
    "found 47 critical issues, and have been in a merge conflict "
    "with myself ever since."
)

MAX_CHARS = 200
MAX_WORDS = 30


def check(sentence: str) -> None:
    """Self-check: one non-empty sentence within the gate's limits."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must be non-empty without outer whitespace")
    if len(sentence.encode("utf-8")) > MAX_CHARS:
        raise ValueError("sentence exceeds 200 UTF-8 characters")
    if len(sentence.split()) > MAX_WORDS:
        raise ValueError("sentence exceeds 30 words")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check(SENTENCE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

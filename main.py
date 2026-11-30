#!/usr/bin/env python3
"""The Funniest Deadline Excuse — one-line entry generator.

Builds a single deadline excuse, validates it against the competition's
rules (short, human, concrete, no stock jokes), and writes it to the
output file with no trailing newline.
"""

from __future__ import annotations

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120

# Stock-joke words the excuse must avoid: the classics are banned,
# so the humour has to come from a real, specific human detail.
BANNED_WORDS = ("dog", "traffic", "wifi", "alarm", "printer")


def build_excuse() -> str:
    """Assemble the excuse from its pieces.

    Splitting the sentence into subject / incident / fallout keeps the
    line editable: swap one part and the rest still reads naturally.
    """
    subject = "I finished it, then my toddler renamed the file 'poop'"
    fallout = "and I spent an hour negotiating with a three-year-old."
    return f"{subject} {fallout}"


def validate(excuse: str) -> list[str]:
    """Return a list of validation problems (empty means it passes)."""
    problems: list[str] = []
    if not excuse.strip():
        problems.append("excuse is empty")
    if len(excuse) > MAX_CHARS:
        problems.append(f"excuse is {len(excuse)} chars, over the {MAX_CHARS} limit")
    if not excuse.endswith("three-year-old."):
        problems.append("excuse must end with 'three-year-old.'")
    try:
        excuse.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("excuse is not valid UTF-8")
    lowered = excuse.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            problems.append(f"excuse uses banned stock-joke word: {word}")
    # A missed-deadline excuse needs a concrete human detail, not a vague
    # technical failure: here that detail is the toddler's rename.
    if "toddler" not in lowered:
        problems.append("excuse lacks a concrete human detail")
    # The excuse must read as a finished piece of work derailed by life,
    # not as an unfinished task: it starts by claiming the work was done.
    if not lowered.startswith("i finished it"):
        problems.append("excuse must start with the work being finished")
    # One clean line only — no accidental double spaces from the join.
    if "  " in excuse:
        problems.append("excuse contains double spaces")
    return problems


def main() -> int:
    excuse = build_excuse()
    problems = validate(excuse)
    if problems:
        for problem in problems:
            print(f"validation failed: {problem}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse, encoding="utf-8")
    print(f"wrote {len(excuse)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The Funniest Deadline Excuse (make.fun).

A program that writes exactly one original line to /output/entry.txt:
the funniest excuse a human gives for missing a deadline, in 120
characters or fewer.

The line is built as three beats, matching how the judge reads it:
  1. claim    — the work was done, so this is an excuse, not a shrug;
  2. setup    — a concrete human detail (a toddler, a renamed file);
  3. punch    — the turn, landing on the very last word: an hour lost
                negotiating with a three-year-old.

The angle is fresh (a toddler as IT saboteur and negotiating partner),
not the stock dog-ate-it / traffic / Wi-Fi-died / alarm jokes, and it
sounds like something a real person would say out loud to their boss.

No network, no secrets, no input files. Deterministic: every run
writes the same line, so the two grading runs agree.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120

BEATS = {
    # Claim first: the work existed, so the delay needs an excuse.
    "claim": "I finished it,",
    # Setup, quick: a concrete human detail, a toddler and a file.
    "setup": "then my toddler renamed the file 'poop' and I spent an hour",
    # Punch on the last word: the negotiation image only completes at
    # "three-year-old", which is also the sting — the delay was a
    # diplomatic incident with a small child.
    "punch": "negotiating with a three-year-old.",
}

# Words the judge penalises as stock jokes; the line must avoid them.
STOCK_WORDS = ("dog ate", "traffic", "wi-fi", "wifi", "alarm", "printer")


def build_line(beats=BEATS) -> str:
    """Assemble the beats in order into a single-spaced line."""
    return " ".join(beats[key].strip() for key in ("claim", "setup", "punch"))


def self_check(line: str) -> str:
    """Check the line against the gate and the judge's brief.

    Returns the cleaned line, or raises ValueError with the failure.
    """
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # the gate requires UTF-8 text
    lowered = text.lower()
    if "deadline" not in lowered and "finished it" not in lowered:
        raise ValueError("line is not framed as a missed-deadline excuse")
    if not any(word in lowered for word in ("toddler", "file", "hour")):
        raise ValueError("line lacks a concrete human detail")
    if any(word in lowered for word in STOCK_WORDS):
        raise ValueError("line uses a penalised stock joke")
    if not text.endswith("three-year-old."):
        raise ValueError("punch does not land on the last word")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write exactly the line — no trailing newline, no extra bytes."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main(argv=None) -> int:
    path = (argv or [None])[0] if argv else None
    target = path or os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    try:
        line = self_check(build_line())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, target)
    print(f"wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

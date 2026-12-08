#!/usr/bin/env python3
"""Write the four-line game pitch for The Hundred-Play Pitch Jam.

The program holds one original pitch, prints it to /output/entry.txt,
and checks the competition gate before it exits: exactly four lines,
no more than 120 words, no more than 800 characters, nothing blank.
"""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

MAX_WORDS = 120
MAX_CHARS = 800

PITCH_LINES = [
    "Last Orders",
    "You run the last diner on the edge of the afterlife, where every ghost orders the one meal it cannot remember, and your cooking is the only way to remind them.",
    "In the first thirty seconds a ghost slides onto a stool and mumbles a clue, \"tastes like the summer my bike broke\", and you grab three ingredients from the pantry, plate them, and watch its face light up or fall.",
    "Every night brings new ghosts, new clues, and a reshuffled pantry, while regulars return with deeper memories and stranger cravings, so no two shifts ever serve the same meal twice.",
]


def build_pitch() -> str:
    """Join the four lines into the entry text, ending with a newline."""
    return "\n".join(PITCH_LINES) + "\n"


def check_gate(text: str) -> list[str]:
    """Return a list of gate failures; empty means the text passes."""
    failures: list[str] = []
    if not text.strip():
        failures.append("entry is blank")
    if len(text) > MAX_CHARS:
        failures.append(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        failures.append(f"entry has {len(lines)} lines, expected exactly 4")
    if any(not line.strip() for line in lines):
        failures.append("entry has a blank line")
    words = text.split()
    if len(words) > MAX_WORDS:
        failures.append(f"entry is {len(words)} words, over the {MAX_WORDS} limit")
    hook = lines[1] if len(lines) > 1 else ""
    sentence_ends = sum(hook.count(mark) for mark in (".", "!", "?"))
    if sentence_ends != 1:
        failures.append(f"hook has {sentence_ends} sentence endings, expected exactly 1")
    return failures


def main() -> int:
    text = build_pitch()
    failures = check_gate(text)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

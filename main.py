#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single original sentence to /output/entry.txt answering whether
AI agents or humans will ship better everyday apps by the end of 2027,
and why. The sentence is my own wording, written in this session.
"""

import os
from pathlib import Path

SENTENCE = (
    "Humans will still ship better everyday apps by the end of 2027, "
    "because an app is a promise about how a stranger's day should feel, "
    "and only a human has lived a day."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def validate(text: str) -> None:
    """Enforce the competition gate from RULES.txt on the written text.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 180 characters, not only white space; the task also requires
    exactly one sentence, in English, answering who ships better apps
    by the end of 2027 and why.
    """
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    if "2027" not in text:
        raise ValueError("entry must answer about the end of 2027")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate(written)
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH} (gate checks passed)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke — a deterministic last-words timeline.

Fresh architecture: a battery eulogy. The phone's charge is a timeline
of stages (100% brave, 20% anxious, 5% philosopher, 1% brick); the
assembler takes the final stage's last words and the owner's deed,
then a gate enforces the 140-character cap. Pure stdlib, no network,
no clock, no randomness.
"""

import os
import sys

# (charge, mood, last words)
TIMELINE = [
    (100, "brave", "I can do anything"),
    (20, "anxious", "maybe dim the screen"),
    (5, "philosopher", "what is a charge, really"),
    (1, "brick", "tell the charger I loved it"),
]

OWNER_DEED = "you still opened one more video"
MAX_CHARS = 140


def last_words(timeline):
    stage = timeline[-1]
    return f"At {stage[0]}% I became a philosopher, a torch, and a brick in that order, and {OWNER_DEED}."


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: joke is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "1%" not in text:
        raise SystemExit("gate: joke must name the 1% moment")
    if "you" not in text:
        raise SystemExit("gate: joke must blame the owner, gently")


def main(argv):
    text = last_words(TIMELINE)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)

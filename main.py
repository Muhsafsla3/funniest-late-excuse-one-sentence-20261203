#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one sentence (the funniest late excuse) to /output/entry.txt.
Python 3.13 stdlib only. Deterministic: same bytes every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 I got locked in a staring contest with my own reflection and lost, so I had to wait for it to blink first."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 199, "entry must be 1-199 chars"
    assert text.strip(), "entry must not be whitespace only"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

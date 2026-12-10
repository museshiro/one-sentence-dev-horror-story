#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one single-sentence developer horror story to /output/entry.txt.
No dependencies, no network, no side effects.
"""

import os

LINE = (
    "The bug only happens in production, and the logs just showed it has "
    "been quietly charging every customer twice since March."
)


def main():
    # Gate: one sentence, 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    assert LINE.count(".") == 1 and LINE.endswith("."), "not one sentence"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

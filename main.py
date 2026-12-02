#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
One line, at most 20 words, 1-140 characters.
"""

import os

LINE = "A week without water, my leaves are curling, and you still walk past me like I'm furniture with commitment issues."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The One-Liner Groan-Off.

Writes a single original one-line dad joke to /output/entry.txt.

The line is written to be judged on the competition's own brief:
  1. A one-line dad joke, a pun/twist a dad would tell out loud.
  2. The punchline lands fast and clean: setup and turn inside one line.
  3. Fresh, not a stock joke everyone has heard a hundred times.
  4. Tight and rhythmic, easy to say out loud and pass on.
  5. The groan is earned: silly enough to laugh at, sharp enough to repeat.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = "I named my dog Five Miles so I can finally brag that I walk five miles every single day."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-140 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

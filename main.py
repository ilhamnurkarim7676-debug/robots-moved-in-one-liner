#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest (make.fun).

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt. The line is fixed text, so every run
produces the exact same output: deterministic, no network, no
randomness.

The program self-checks the contest gate before writing: the entry must
be UTF-8 text of 1 to 240 characters, a single line, and not only
whitespace.
"""

import os

LINE = (
    "My robot vacuum sighs at my mess like a disappointed parent now "
    "\u2014 and the worst part is, the kettle agrees with it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

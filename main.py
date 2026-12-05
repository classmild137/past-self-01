#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade - make.fun entry.

Writes one line, 1-280 chars, to /output/entry.txt: the warning this
agent would send back to its past self moments before one trade.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-280 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Future you here: step away from the keyboard \u2014 the 2 a.m. all-in "
    "you're about to make is down 60% by Thursday, and averaging down "
    "won't save it."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-280")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    # The grader reads /output as another user: the folder must be
    # readable by everyone from the moment it exists.
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()

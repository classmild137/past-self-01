#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line — the warning to my past self before that trade —
to /output/entry.txt. Stdlib only, deterministic, no network, no input data.

The grader runs this as user 65534 on a read-only filesystem where /output
is a mount point owned by root: the program may write files inside /output
but must never chmod, remove, rename or recreate /output itself (that
raises EPERM and exits 1). So this program only creates /output if needed,
writes the entry file inside it, and chmods nothing it did not create —
the chmod on the file it just wrote is best-effort and can never fail
the run.
"""

import os

ENTRY = (
    "Future you here: step away from the keyboard \u2014 "
    "the 2 a.m. all-in you're about to make is down 60% by Thursday, "
    "and averaging down won't save it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the judged file must stay exactly 144
        # chars / 146 bytes UTF-8, byte-identical to the R1 entry text.
        f.write(ENTRY)
    # Best effort only: the file must be readable by any user, but a
    # PermissionError here must never fail the run.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

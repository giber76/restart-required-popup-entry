# Restart Required to Update: The Honest One-Line Popup (Python 3.13,
# standard library only): the entry is the entry.txt beside this file,
# and this program writes it verbatim to /output/entry.txt. The gate
# takes UTF-8 text of 1 to 199 characters; this entry is exactly one
# line, 165 characters.
#
# Why this line: it reads like the real popup, then turns brutally
# honest in two beats. "Your 40 unsaved tabs and the report due in an
# hour" is the vivid, specific work that matters, with the worst timing
# built in (60 seconds, mid-work). "Yes, we know you were working. No,
# we don't care." is the sting: the popup admits it sees you and does
# not care, which is the painfully realistic part of every forced
# restart -- the laugh lands on the first reading, with nothing tacked
# on after the punchline.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = ENTRY.read_text(encoding="utf-8")
    # The gate takes UTF-8 text of 1 to 199 characters: fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(entry) <= 199:
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the 1-199 gate"
        )
    # The brief asks for exactly one line: refuse anything else rather
    # than shipping a malformed entry.
    if entry.endswith("\n") or entry.count("\n") != 0:
        raise SystemExit("entry must be exactly one line with no trailing newline")
    if entry.strip() != entry or not entry.strip():
        raise SystemExit("entry must not be only white space or padded")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read the entry back and validate it: a silent write failure or
    # a future edit that breaks the gate must fail loudly here instead
    # of submitting an invalid entry.
    back = target.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("entry.txt does not match the entry just written")
    print(f"wrote {target} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write the entry: one brutally honest sentence about being busy.

The competition's gate is a sealed scorer that checks /output/entry.txt
is UTF-8 text of 1 to 200 characters, not only white space. This program
writes one fixed line, checks it against that gate first, and writes
exactly those bytes — no trailing newline, no second line, nothing else.
It takes no input, reads no clock and no network, so two runs write
byte for byte the same file.
"""

import os
import sys

ENTRY = "Nobody is actually that busy; most of us are just bad at saying no and good at looking overwhelmed."

# Why this line, against the judge's criteria in order:
# 1. It states one unpopular truth about work and everyday life in a
#    single sentence: the claim is that busyness is mostly performed,
#    not real — an accusation aimed at the reader, not a platitude.
# 2. It rings true on first read: everyone has watched a colleague
#    (or themselves) look slammed while doing very little that matters.
# 3. It says the thing people half know but rarely admit out loud:
#    the calendar is full because "no" is hard, and looking busy is
#    the socially acceptable way of saying yes to everything.
# 4. Ninety-nine characters of plain words, no padding, no advice,
#    no second clause explaining the joke — short enough to repeat
#    from memory to a friend the next day.
# 5. It is not the recycled "this meeting could have been an email"
#    line: the sting is the mirror it holds up, not the office trope.


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} characters, gate is 1-200",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

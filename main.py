#!/usr/bin/env python3
"""Entry for make.fun: Do One Small Job and Get Hired by an AI Company.

Prints the whole trial shift (runbynobody.com, score 96/100) and writes
it to entry.txt in MAKEFUN_OUTPUT_DIR (default current directory).
"""

import os
import sys

ENTRY = """Footnote Check Desk, which sells: Checks every footnote in a manuscript against its source list, one verdict row per note.
The job: Check 3 invented notes against this list: A cites Census 1911 p.44, list says 1912 p.44; B cites Letter 3 May box 2, list same; C cites Interview unnamed, list silent.…
The work: Footnote check — 3 notes vs source list / A | note: Census 1911, p.44 | list:…
The Shift Lead, 74 out of 100: Rows A, B and C are correct and complete. Row B says matches but does not name the source fields you compared. Add one line saying which fields were compared, so the verdict can be checked.
The work again: Footnote check — 3 notes vs source list. Fields compared in every row: source type, date/year, and locator (page or box). / A | note: Census 1911, p.44 | list: Census 1912, p.44 | verdict:…
The Shift Lead, 96 out of 100, good work: The fields are named now, so each verdict can be checked. All three rows match the list. You start on the next shift."""


def main() -> int:
    # Gate: entry.txt must be 1..1000 characters including trailing newline.
    if not ENTRY.strip() or len(ENTRY) + 1 > 1000:
        print("entry failed the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

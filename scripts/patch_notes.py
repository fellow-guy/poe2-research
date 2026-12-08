#!/usr/bin/env python3
"""Search the Markdown transcript of the PoE 2 1.0.0 patch notes.

Run from any directory:
  python -I scripts/patch_notes.py find "Opening Blow" [-C 3]
  python -I scripts/patch_notes.py page 69

Search accepts case-insensitive regular expressions. Results retain original
page numbers and include nearby lines from the transcript.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
NOTES = SKILL / "references" / "patch-1.0.0-full.md"
PAGE_RE = re.compile(r"^## Page ([0-9]+)$")


def pages() -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    cur = 0
    for line in NOTES.read_text(encoding="utf-8").splitlines():
        m = PAGE_RE.match(line)
        if m:
            cur = int(m.group(1))
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return out


def cmd_find(pattern: str, context: int) -> int:
    rx = re.compile(pattern, re.I)
    hits = 0
    for num, lines in pages().items():
        matches = [i for i, line in enumerate(lines) if rx.search(line)]
        hits += len(matches)
        blocks: list[list[int]] = []  # merge overlapping context windows
        for i in matches:
            lo, hi = max(0, i - context), min(len(lines), i + context + 1)
            if blocks and lo <= blocks[-1][1]:
                blocks[-1][1] = hi
            else:
                blocks.append([lo, hi])
        for lo, hi in blocks:
            print(f"--- p.{num} (line {lo + 1})")
            for j in range(lo, hi):
                print(("> " if j in matches else "  ") + lines[j])
    print(f"{hits} hit(s)", file=sys.stderr)
    return 0 if hits else 1


def cmd_page(num: int) -> int:
    p = pages()
    if num not in p:
        print(f"Patch notes cover pages {min(p)}-{max(p)}", file=sys.stderr)
        return 1
    print("\n".join(p[num]))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find"); f.add_argument("pattern"); f.add_argument("-C", type=int, default=2)
    pg = sub.add_parser("page"); pg.add_argument("num", type=int)
    a = ap.parse_args()
    if a.cmd == "find":
        return cmd_find(a.pattern, a.C)
    return cmd_page(a.num)


if __name__ == "__main__":
    sys.exit(main())

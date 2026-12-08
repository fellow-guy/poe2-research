#!/usr/bin/env python3
"""Search the bundled PoE 2 1.0.0 patch notes and render PDF pages for visual checks.

Usage (from the skill folder):
  python -I scripts/patch_notes.py find "Opening Blow" [-C 3]
  python -I scripts/patch_notes.py page 69                 # print the OCR text of one page
  python -I scripts/patch_notes.py render 5 [--out DIR] [--zoom 2] [--clip x0,y0,x1,y1]

`find` is a case-insensitive regex search that reports the PDF page of every hit.
`render` writes a PNG (needs PyMuPDF: pip install pymupdf). Image tooltips (ascendancy
nodes, new skills) are unreadable in the OCR, so read the rendered PNG for those.
Page coordinates for --clip are PDF points; a page is 612 x 792.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
OCR = SKILL / "references" / "patch-1.0.0-ocr.txt"
PDF = SKILL / "sources" / "poe2-1.0.0-patch-notes.pdf"
PAGE_RE = re.compile(r"^=== PDF page (\d+) ===$")


def pages() -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    cur = 0
    for line in OCR.read_text(encoding="utf-8").splitlines():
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
        print(f"OCR covers pages {min(p)}-{max(p)}", file=sys.stderr)
        return 1
    print("\n".join(p[num]))
    return 0


def cmd_render(num: int, out: str | None, zoom: float, clip: str | None) -> int:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        print("PyMuPDF missing: pip install pymupdf", file=sys.stderr)
        return 2
    if not PDF.is_file():
        print("Save a copy of the official notes as sources/poe2-1.0.0-patch-notes.pdf. See README.md.", file=sys.stderr)
        return 2
    outdir = Path(out) if out else Path(tempfile.gettempdir())
    outdir.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(PDF) as doc:
        page = doc[num - 1]
        rect = pymupdf.Rect(*map(float, clip.split(","))) if clip else None
        target = outdir / f"poe2-1.0.0-p{num}{'-clip' if rect else ''}.png"
        page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=rect).save(target)
    print(target)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find"); f.add_argument("pattern"); f.add_argument("-C", type=int, default=2)
    pg = sub.add_parser("page"); pg.add_argument("num", type=int)
    r = sub.add_parser("render"); r.add_argument("num", type=int)
    r.add_argument("--out"); r.add_argument("--zoom", type=float, default=2.0); r.add_argument("--clip")
    a = ap.parse_args()
    if a.cmd == "find":
        return cmd_find(a.pattern, a.C)
    if a.cmd == "page":
        return cmd_page(a.num)
    return cmd_render(a.num, a.out, a.zoom, a.clip)


if __name__ == "__main__":
    sys.exit(main())

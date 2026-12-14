#!/usr/bin/env python3
"""Generate a simple Markdown Table of Contents from headings.

Usage:
  python dev-tools/markdown_toc.py README.md
  python dev-tools/markdown_toc.py README.md --min 2 --max 3 --insert
"""
from __future__ import annotations
import argparse, re
from pathlib import Path

def slug(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s).strip("-")
    return s

def build_toc(lines: list[str], min_level: int, max_level: int) -> list[str]:
    toc = []
    seen = {}
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if not m:
            continue
        level = len(m.group(1))
        if level < min_level or level > max_level:
            continue
        title = m.group(2).strip()
        anchor = slug(title)
        n = seen.get(anchor, 0)
        seen[anchor] = n + 1
        if n:
            anchor = f"{anchor}-{n}"
        indent = "  " * (level - min_level)
        toc.append(f"{indent}- [{title}](#{anchor})")
    return toc

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--min", type=int, default=2)
    ap.add_argument("--max", type=int, default=3)
    ap.add_argument("--insert", action="store_true", help="Insert/replace TOC between <!-- TOC --> markers")
    args = ap.parse_args()

    p = Path(args.file)
    text = p.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    toc = build_toc(lines, args.min, args.max)
    block = "\n".join(["<!-- TOC -->", *toc, "<!-- /TOC -->"])

    if args.insert:
        if "<!-- TOC -->" in text and "<!-- /TOC -->" in text:
            new = re.sub(r"<!-- TOC -->.*?<!-- /TOC -->", block, text, flags=re.S)
        else:
            # insert after first H1
            out = []
            inserted = False
            for line in lines:
                out.append(line)
                if not inserted and re.match(r"^#\s+", line):
                    out.extend(["", block, ""])
                    inserted = True
            new = "\n".join(out) if inserted else block + "\n\n" + text
        p.write_text(new + ("\n" if not new.endswith("\n") else ""), encoding="utf-8")
        print(f"Inserted TOC ({len(toc)} items) into {p}")
    else:
        print(block)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

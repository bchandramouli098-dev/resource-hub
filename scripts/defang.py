#!/usr/bin/env python3
"""Defang/refang IOCs for safe sharing in tickets/reports.
No network calls.

Examples:
  python defang.py --file iocs.txt
  echo "http://evil.example.com 1.2.3.4" | python defang.py
  echo "hxxp://evil[.]example[.]com 1[.]2[.]3[.]4" | python defang.py --refang
"""
from __future__ import annotations
import argparse, sys
from pathlib import Path

def defang(s: str) -> str:
    s = s.replace("http://", "hxxp://").replace("https://", "hxxps://")
    s = s.replace(".", "[.]")
    s = s.replace("@", "[@]")
    return s

def refang(s: str) -> str:
    return (s.replace("hxxp://", "http://").replace("hxxps://", "https://")
             .replace("[.]", ".").replace("(@)", "@").replace("[@]", "@"))

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--refang", action="store_true")
    args = ap.parse_args()
    text = Path(args.file).read_text(encoding="utf-8", errors="ignore") if args.file else sys.stdin.read()
    fn = refang if args.refang else defang
    out = []
    for line in text.splitlines():
        if not line.strip():
            out.append(line)
            continue
        out.append(fn(line))
    print("\n".join(out))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

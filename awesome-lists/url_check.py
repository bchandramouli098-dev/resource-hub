#!/usr/bin/env python3
"""Extract URLs from a markdown file and optionally check HTTP status.
Usage:
  python url_check.py --file README.md
  python url_check.py --file README.md --check
"""
from __future__ import annotations
import argparse, re, urllib.request
from pathlib import Path

URL = re.compile(r"https?://[^\s)\]>\"']+")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    text = Path(args.file).read_text(encoding="utf-8", errors="ignore")
    urls = sorted(set(URL.findall(text)))
    for u in urls:
        if not args.check:
            print(u)
            continue
        try:
            req = urllib.request.Request(u, method="HEAD", headers={"User-Agent":"resource-hub-link-check/1.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                print(f"{r.status}\t{u}")
        except Exception as e:
            print(f"ERR\t{u}\t{e}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

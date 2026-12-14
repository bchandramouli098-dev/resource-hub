#!/usr/bin/env python3
"""Filter JSONL records by simple field matches (SOC triage helper).

Examples:
  python scripts/jsonl_filter.py --file events.jsonl --field EventID --equals 1
  python scripts/jsonl_filter.py --file events.jsonl --field Image --contains powershell
  python scripts/jsonl_filter.py --file events.jsonl --field CommandLine --contains "-enc" --ignore-case

Notes:
- Reads .jsonl (one JSON object per line). Bad lines are skipped with a warning.
- No network, no changes to input files.
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any


def get_field(obj: dict[str, Any], field: str) -> Any:
    # Support dotted paths like "EventData.Image"
    cur: Any = obj
    for part in field.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def main() -> int:
    ap = argparse.ArgumentParser(description="Filter JSONL records by field value.")
    ap.add_argument("--file", required=True, help="Path to JSONL file")
    ap.add_argument("--field", required=True, help="Field name (supports dotted path)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--equals", help="Exact string match")
    g.add_argument("--contains", help="Substring match")
    ap.add_argument("--ignore-case", action="store_true", help="Case-insensitive match")
    ap.add_argument("--count", action="store_true", help="Print only match count")
    args = ap.parse_args()

    needle = args.equals if args.equals is not None else args.contains
    if args.ignore_case:
        needle = needle.lower()

    matches = 0
    try:
        with open(args.file, "r", encoding="utf-8", errors="replace") as f:
            for lineno, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    print(f"[warn] skipping invalid JSON at line {lineno}", file=sys.stderr)
                    continue
                val = get_field(obj, args.field)
                if val is None:
                    continue
                hay = str(val)
                if args.ignore_case:
                    hay_cmp = hay.lower()
                else:
                    hay_cmp = hay
                ok = (hay_cmp == needle) if args.equals is not None else (needle in hay_cmp)
                if ok:
                    matches += 1
                    if not args.count:
                        print(json.dumps(obj, ensure_ascii=False))
    except FileNotFoundError:
        print(f"[error] file not found: {args.file}", file=sys.stderr)
        return 2

    if args.count:
        print(matches)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

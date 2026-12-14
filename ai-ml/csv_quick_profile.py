#!/usr/bin/env python3
"""Quick CSV profiler (no pandas required).

Gives a fast, practical summary before you load data into a notebook/pipeline:
- row/column count
- missing values per column
- unique count (sampled)
- numeric min/max/mean
- top values for categorical columns

Usage:
  python ai-ml/csv_quick_profile.py --file data.csv
  python ai-ml/csv_quick_profile.py --file data.csv --max-rows 50000 --top 5
"""
from __future__ import annotations
import argparse, csv, math
from collections import Counter, defaultdict
from pathlib import Path


def is_number(s: str) -> bool:
    try:
        float(s)
        return True
    except Exception:
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--max-rows", type=int, default=200000)
    ap.add_argument("--top", type=int, default=5)
    args = ap.parse_args()

    p = Path(args.file)
    with p.open(newline="", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        if not fields:
            print("No columns found.")
            return 2

        total = 0
        missing = Counter()
        uniques = {c: set() for c in fields}
        num_count = Counter()
        num_sum = defaultdict(float)
        num_min = {}
        num_max = {}
        top = {c: Counter() for c in fields}

        for row in reader:
            total += 1
            for c in fields:
                v = (row.get(c) or "").strip()
                if v == "" or v.lower() in {"na", "n/a", "null", "none"}:
                    missing[c] += 1
                    continue
                if len(uniques[c]) < 2000:
                    uniques[c].add(v)
                if is_number(v):
                    x = float(v)
                    num_count[c] += 1
                    num_sum[c] += x
                    num_min[c] = x if c not in num_min else min(num_min[c], x)
                    num_max[c] = x if c not in num_max else max(num_max[c], x)
                else:
                    if len(top[c]) < 5000:
                        top[c][v] += 1
            if total >= args.max_rows:
                break

    print(f"File: {p}")
    print(f"Rows scanned: {total}")
    print(f"Columns: {len(fields)}")
    print("")
    header = f"{'column':30} {'missing':>8} {'unique<=':>9} {'type':>10} {'min/mean/max or top values'}"
    print(header)
    print("-" * len(header))
    for c in fields:
        miss = missing[c]
        uniq = len(uniques[c])
        if num_count[c] > 0 and num_count[c] >= (total - miss) * 0.7:
            mean = num_sum[c] / num_count[c]
            info = f"{num_min[c]:g} / {mean:g} / {num_max[c]:g}"
            typ = "numeric"
        else:
            common = ", ".join([f"{k}({v})" for k, v in top[c].most_common(args.top)]) or "-"
            info = common
            typ = "text/mixed"
        print(f"{c[:30]:30} {miss:8} {uniq:9} {typ:>10}  {info}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

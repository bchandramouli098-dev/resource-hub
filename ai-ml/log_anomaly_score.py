#!/usr/bin/env python3
"""Simple anomaly scorer for count-based logs (SOC/ops helper).

Use case: you have hourly/daily counts (failed logins, 4625 events, DNS NXDOMAIN, WAF blocks)
and want a quick "this spike is weird" signal without ML deps.

Method: z-score on a numeric column. Flags rows where |z| >= threshold.
No network. No external packages.

Examples:
  python log_anomaly_score.py --file counts.csv --column failed_logins
  python log_anomaly_score.py --file counts.csv --column failed_logins --threshold 2.5 --out flagged.csv
CSV format:
  timestamp,failed_logins
  2026-12-14T00:00:00Z,3
  ...
"""
from __future__ import annotations
import argparse, csv, math, sys
from pathlib import Path


def to_float(v: str):
    try:
        return float(v.strip())
    except Exception:
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--column", required=True, help="Numeric column to score")
    ap.add_argument("--threshold", type=float, default=3.0, help="Absolute z-score threshold (default: 3.0)")
    ap.add_argument("--out", help="Optional output CSV for flagged rows")
    args = ap.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[error] file not found: {p}", file=sys.stderr)
        return 2

    rows = list(csv.DictReader(p.open(newline="", encoding="utf-8-sig")))
    if not rows:
        print("[error] no rows", file=sys.stderr)
        return 2
    if args.column not in rows[0]:
        print(f"[error] column not found: {args.column}. columns={list(rows[0].keys())}", file=sys.stderr)
        return 2

    vals = []
    for r in rows:
        v = to_float(r.get(args.column, ""))
        if v is not None:
            vals.append(v)
    if len(vals) < 2:
        print("[error] need at least 2 numeric values", file=sys.stderr)
        return 2

    mean = sum(vals) / len(vals)
    var = sum((v - mean) ** 2 for v in vals) / (len(vals) - 1)
    std = math.sqrt(var)
    if std == 0:
        print("[warn] standard deviation is 0; nothing to flag")
        return 0

    flagged = []
    print(f"column={args.column} mean={mean:.3f} std={std:.3f} threshold={args.threshold}")
    for r in rows:
        v = to_float(r.get(args.column, ""))
        if v is None:
            continue
        z = (v - mean) / std
        r2 = dict(r)
        r2["z_score"] = f"{z:.3f}"
        r2["anomaly"] = "yes" if abs(z) >= args.threshold else "no"
        if abs(z) >= args.threshold:
            flagged.append(r2)
            preview = {k: r[k] for k in list(r.keys())[:3]}
            print(f"[ANOMALY] z={z:+.3f} value={v} row={preview}")

    if args.out:
        fieldnames = list(rows[0].keys()) + ["z_score", "anomaly"]
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            for r in rows:
                v = to_float(r.get(args.column, ""))
                z = ((v - mean) / std) if (v is not None and std) else ""
                row = dict(r)
                row["z_score"] = f"{z:.3f}" if isinstance(z, float) else ""
                row["anomaly"] = "yes" if isinstance(z, float) and abs(z) >= args.threshold else "no"
                w.writerow(row)
        print(f"[ok] wrote {args.out} (flagged={len(flagged)})")
    else:
        print(f"flagged={len(flagged)} / total_numeric={len(vals)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

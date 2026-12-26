#!/usr/bin/env python3
"""Reproducible train/test split for CSV files (stdlib only).

Examples:
  python dataset_split.py sample_housing.csv --target price --test-size 0.2 --seed 42
  python dataset_split.py data.csv --test-size 0.25 --seed 7 --out-dir splits

Notes:
- Splits rows (not time series aware). For time series, split by date.
- Keep preprocessing fit on TRAIN only to avoid leakage.
- For classification stratified splits, use scikit-learn train_test_split(stratify=y).
"""
from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise SystemExit("CSV has no header")
        rows = list(reader)
    return list(reader.fieldnames), rows


def write_rows(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("csv", help="Input CSV path")
    p.add_argument("--test-size", type=float, default=0.2, help="Fraction for test set (0-1)")
    p.add_argument("--seed", type=int, default=42, help="Random seed")
    p.add_argument("--target", help="Optional target column (used only for basic checks)")
    p.add_argument("--out-dir", default=".", help="Output directory")
    args = p.parse_args()

    if not 0 < args.test_size < 1:
        raise SystemExit("--test-size must be between 0 and 1")

    src = Path(args.csv)
    fieldnames, rows = read_rows(src)
    if args.target and args.target not in fieldnames:
        raise SystemExit(f"target column not found: {args.target}")
    if len(rows) < 2:
        raise SystemExit("need at least 2 rows to split")

    rng = random.Random(args.seed)
    indices = list(range(len(rows)))
    rng.shuffle(indices)
    test_n = max(1, int(round(len(rows) * args.test_size)))
    if test_n >= len(rows):
        test_n = len(rows) - 1
    test_idx = set(indices[:test_n])

    train_rows = [rows[i] for i in range(len(rows)) if i not in test_idx]
    test_rows = [rows[i] for i in range(len(rows)) if i in test_idx]

    out_dir = Path(args.out_dir)
    stem = src.stem
    train_path = out_dir / f"{stem}.train.csv"
    test_path = out_dir / f"{stem}.test.csv"
    write_rows(train_path, fieldnames, train_rows)
    write_rows(test_path, fieldnames, test_rows)

    print(f"input_rows={len(rows)} train_rows={len(train_rows)} test_rows={len(test_rows)} seed={args.seed}")
    print(f"train={train_path}")
    print(f"test={test_path}")
    if args.target:
        # Basic visibility check; not a full stratification implementation.
        def dist(items: list[dict[str, str]]) -> dict[str, int]:
            d: dict[str, int] = {}
            for r in items:
                k = r.get(args.target, "")
                d[k] = d.get(k, 0) + 1
            return d
        print(f"target_distribution_train={dist(train_rows)}")
        print(f"target_distribution_test={dist(test_rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

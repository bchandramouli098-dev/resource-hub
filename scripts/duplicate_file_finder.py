#!/usr/bin/env python3
"""Find duplicate files by SHA-256 hash (read-only).

Usage:
  python duplicate_file_finder.py /path/to/dir
  python duplicate_file_finder.py . --min-size 1024

Prints groups of files that share identical content.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def sha256(path: Path, chunk: int = 1024 * 1024) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", help="Directory to scan")
    ap.add_argument("--min-size", type=int, default=1, help="Minimum file size in bytes")
    args = ap.parse_args()

    root = Path(args.root)
    if not root.exists():
        print(f"ERROR: not found: {root}")
        return 2

    by_size: dict[int, list[Path]] = {}
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        try:
            size = p.stat().st_size
        except OSError:
            continue
        if size < args.min_size:
            continue
        by_size.setdefault(size, []).append(p)

    dup_groups = 0
    dup_files = 0
    for size, paths in sorted(by_size.items()):
        if len(paths) < 2:
            continue
        by_hash: dict[str, list[Path]] = {}
        for p in paths:
            try:
                digest = sha256(p)
            except OSError:
                continue
            by_hash.setdefault(digest, []).append(p)
        for digest, group in by_hash.items():
            if len(group) < 2:
                continue
            dup_groups += 1
            dup_files += len(group)
            print(f"DUPLICATE size={size} sha256={digest}")
            for g in group:
                print(f"  - {g}")
    print(f"SUMMARY duplicate_groups={dup_groups} duplicate_files={dup_files}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

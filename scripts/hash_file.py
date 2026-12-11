#!/usr/bin/env python3
"""Hash a file (SHA256) - safe SOC helper."""

from __future__ import annotations
import argparse
import hashlib
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    p = argparse.ArgumentParser(description="Print SHA256 hash of a file")
    p.add_argument("file", help="Path to file")
    args = p.parse_args()
    path = Path(args.file)
    if not path.exists() or not path.is_file():
        print(f"File not found: {path}")
        return 1
    print(sha256_file(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

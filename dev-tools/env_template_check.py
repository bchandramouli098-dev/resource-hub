#!/usr/bin/env python3
"""Compare .env.example keys with a local .env file (no secret values printed).

Usage:
  python env_template_check.py --example .env.example --env .env

Exit code 1 if keys are missing/extra (useful in CI).
"""
from __future__ import annotations

import argparse
from pathlib import Path


def parse_keys(path: Path) -> set[str]:
    keys: set[str] = set()
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        key = line.split("=", 1)[0].strip()
        if key:
            keys.add(key)
    return keys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--example", default=".env.example", help="Template file (committed)")
    ap.add_argument("--env", default=".env", help="Local env file (not committed)")
    ap.add_argument("--strict-extra", action="store_true", help="Fail if .env has keys not in template")
    args = ap.parse_args()

    ex = Path(args.example)
    env = Path(args.env)
    if not ex.exists():
        print(f"ERROR: template not found: {ex}")
        return 2
    if not env.exists():
        print(f"ERROR: env file not found: {env}")
        return 2

    ex_keys = parse_keys(ex)
    env_keys = parse_keys(env)

    missing = sorted(ex_keys - env_keys)
    extra = sorted(env_keys - ex_keys)

    print(f"template_keys={len(ex_keys)} env_keys={len(env_keys)}")
    if missing:
        print("MISSING_IN_ENV:")
        for k in missing:
            print(f"  - {k}")
    if extra:
        print("EXTRA_IN_ENV (not in template):")
        for k in extra:
            print(f"  - {k}")

    if missing or (args.strict_extra and extra):
        return 1
    print("OK: env keys match template" + (" (extras allowed)" if extra else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

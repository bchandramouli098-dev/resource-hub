#!/usr/bin/env python3
"""
Failed login finder (Linux auth.log quick triage)
- Reads a log file and prints top source IPs/users with failed password attempts.
- Safe, read-only helper for SOC/Linux triage practice.

Usage:
  python scripts/failed_login_finder.py --file /var/log/auth.log
  python scripts/failed_login_finder.py --file sample_auth.log --top 10
"""
from __future__ import annotations
import argparse
import re
from collections import Counter
from pathlib import Path

FAILED_RE = re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, help="Path to auth.log-like file")
    ap.add_argument("--top", type=int, default=10)
    args = ap.parse_args()

    text = Path(args.file).read_text(encoding="utf-8", errors="ignore")
    users, ips = Counter(), Counter()
    total = 0
    for line in text.splitlines():
        m = FAILED_RE.search(line)
        if not m:
            continue
        total += 1
        users[m.group("user")] += 1
        ips[m.group("ip")] += 1

    print(f"Total failed password events: {total}")
    print("\nTop users:")
    for user, count in users.most_common(args.top):
        print(f"{count:>6}  {user}")
    print("\nTop source IPs:")
    for ip, count in ips.most_common(args.top):
        print(f"{count:>6}  {ip}")
    if total == 0:
        print("No failed password lines matched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

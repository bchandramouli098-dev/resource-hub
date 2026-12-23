#!/usr/bin/env python3
"""Simple TCP port check for a host (defensive/admin use).
Usage:
  python port_check.py --host 127.0.0.1 --ports 22,80,443
  python port_check.py --host example.com --top
"""
from __future__ import annotations
import argparse, socket

TOP = [22, 53, 80, 110, 143, 443, 445, 3389, 8080, 8443]

def check(host: str, port: int, timeout: float) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", required=True)
    ap.add_argument("--ports", help="Comma-separated ports")
    ap.add_argument("--top", action="store_true")
    ap.add_argument("--timeout", type=float, default=1.0)
    args = ap.parse_args()
    ports = TOP if args.top else [int(p.strip()) for p in (args.ports or "22,80,443").split(",") if p.strip()]
    for p in ports:
        ok = check(args.host, p, args.timeout)
        print(f"{args.host}:{p} {'OPEN' if ok else 'closed'}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

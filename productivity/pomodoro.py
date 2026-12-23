#!/usr/bin/env python3
"""Simple Pomodoro timer (terminal).
Usage: python pomodoro.py --work 25 --break 5 --cycles 4
"""
from __future__ import annotations
import argparse, time

def countdown(minutes: int, label: str) -> None:
    total = minutes * 60
    while total > 0:
        m, s = divmod(total, 60)
        print(f"\r{label} {m:02d}:{s:02d}", end="", flush=True)
        time.sleep(1)
        total -= 1
    print(f"\r{label} done!        ")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=int, default=25)
    ap.add_argument("--break", dest="brk", type=int, default=5)
    ap.add_argument("--cycles", type=int, default=4)
    args = ap.parse_args()
    for i in range(1, args.cycles + 1):
        print(f"Cycle {i}/{args.cycles}")
        countdown(args.work, "Work")
        if i < args.cycles:
            countdown(args.brk, "Break")
    print("All cycles complete.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

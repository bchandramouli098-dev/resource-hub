#!/usr/bin/env python3
"""
log_timeline.py - merge and sort log lines by timestamp (SOC/IR helper).

Use case: you have multiple log snippets (auth.log, app.log, firewall.log) and
need a quick timeline. This is a simple heuristic parser (not a full SIEM).

Examples:
  python scripts/log_timeline.py auth.log app.log
  python scripts/log_timeline.py --file auth.log --file app.log --out timeline.txt
  cat auth.log | python scripts/log_timeline.py -

Notes:
- Supports common ISO timestamps and syslog-style "Dec 12 10:11:22".
- Lines with no detectable timestamp are kept with timestamp "UNKNOWN" at the end.
- Read-only. No network calls.
"""
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

ISO_RE = re.compile(r"(?P<ts>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)")
SYSLOG_RE = re.compile(r"(?P<ts>(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})")
SYSLOG_MONTHS = {m: i for i, m in enumerate(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], 1)}


@dataclass
class Row:
    sort_key: tuple
    ts_label: str
    source: str
    line: str


def parse_ts(line: str, default_year: int) -> tuple[tuple, str] | None:
    m = ISO_RE.search(line)
    if m:
        raw = m.group("ts").replace("Z", "+00:00")
        try:
            dt = datetime.fromisoformat(raw)
            # normalize to sortable naive-ish tuple
            return ((0, dt.timestamp()), dt.isoformat())
        except ValueError:
            return ((0, float("inf")), raw)

    m = SYSLOG_RE.search(line)
    if m:
        raw = m.group("ts")
        try:
            dt = datetime.strptime(f"{default_year} {raw}", "%Y %b %d %H:%M:%S")
            return ((0, dt.timestamp()), dt.strftime("%Y-%m-%d %H:%M:%S"))
        except ValueError:
            return ((1, raw), raw)
    return None


def read_lines(path: str) -> Iterable[tuple[str, str]]:
    if path == "-":
        import sys
        for line in sys.stdin:
            yield ("stdin", line.rstrip("\n"))
        return
    p = Path(path)
    with p.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            yield (p.name, line.rstrip("\n"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Merge/sort log lines into a simple timeline")
    ap.add_argument("files", nargs="*", help="Log files (use - for stdin)")
    ap.add_argument("--file", action="append", default=[], help="Log file (repeatable)")
    ap.add_argument("--out", help="Write output to file")
    ap.add_argument("--year", type=int, default=datetime.now().year, help="Year for syslog timestamps (default: current year)")
    args = ap.parse_args()

    inputs = list(args.files) + list(args.file)
    if not inputs:
        ap.error("provide at least one file or -")

    rows: list[Row] = []
    for path in inputs:
        for source, line in read_lines(path):
            parsed = parse_ts(line, args.year)
            if parsed:
                sort_key, label = parsed
            else:
                sort_key, label = ((2, 10**18), "UNKNOWN")
            rows.append(Row(sort_key=sort_key, ts_label=label, source=source, line=line))

    rows.sort(key=lambda r: (r.sort_key, r.source, r.line))
    out_lines = [f"[{r.ts_label}] [{r.source}] {r.line}" for r in rows]
    text = "\n".join(out_lines) + ("\n" if out_lines else "")

    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {len(rows)} lines to {args.out}")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

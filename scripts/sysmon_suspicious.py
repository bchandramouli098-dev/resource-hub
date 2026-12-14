#!/usr/bin/env python3
"""
sysmon_suspicious.py - flag suspicious process-create events (Sysmon-like JSONL).

Input: JSON lines with fields (best effort):
  EventID, UtcTime, Image, CommandLine, ParentImage, User, Hostname

Usage:
  python scripts/sysmon_suspicious.py --file labs/sysmon-detection/sample_sysmon.jsonl
  python scripts/sysmon_suspicious.py --file events.jsonl --json
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def norm(s: str | None) -> str:
    return (s or "").strip().lower()


def exe_name(path: str) -> str:
    p = norm(path).replace('"', '')
    name = p.replace('\\', '/').split('/')[-1]
    return name


def detect(event: dict) -> list[str]:
    cmd = norm(event.get("CommandLine"))
    parent = exe_name(event.get("ParentImage"))
    image = exe_name(event.get("Image"))
    reasons: list[str] = []

    if "powershell" in image or "powershell" in cmd:
        if re.search(r"(^|\s)(-enc|-encodedcommand)(\s|$)", cmd) or "encodedcommand" in cmd:
            reasons.append("ENCODED_POWERSHELL")
        if any(x in cmd for x in ["iwr ", "invoke-webrequest", "downloadstring", "curl ", "wget ", "new-object net.webclient"]):
            reasons.append("DOWNLOAD_CRADLE")

    office = {"winword.exe", "excel.exe", "outlook.exe", "powerpnt.exe"}
    shells = {"cmd.exe", "powershell.exe", "wscript.exe", "cscript.exe", "mshta.exe", "rundll32.exe", "regsvr32.exe"}
    if parent in office and image in shells:
        reasons.append("OFFICE_SPAWNS_SHELL")

    lolbins = {"mshta.exe", "rundll32.exe", "regsvr32.exe", "certutil.exe", "bitsadmin.exe", "wmic.exe"}
    if image in lolbins:
        reasons.append("LOLBIN_EXECUTION")

    discovery = {"whoami.exe", "net.exe", "net1.exe", "systeminfo.exe", "ipconfig.exe", "nltest.exe", "qwinsta.exe", "quser.exe", "hostname.exe"}
    if image in discovery:
        reasons.append("DISCOVERY_COMMAND")

    return reasons


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--json", action="store_true", help="JSON output")
    args = ap.parse_args()

    alerts = []
    for i, line in enumerate(Path(args.file).read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        reasons = detect(ev)
        if reasons:
            alerts.append({
                "line": i,
                "time": ev.get("UtcTime"),
                "host": ev.get("Hostname"),
                "user": ev.get("User"),
                "image": ev.get("Image"),
                "parent": ev.get("ParentImage"),
                "command_line": ev.get("CommandLine"),
                "reasons": reasons,
            })

    if args.json:
        print(json.dumps(alerts, indent=2))
    else:
        print(f"Suspicious events: {len(alerts)}")
        for a in alerts:
            print("-" * 60)
            print(f"Time: {a['time']}  Host: {a['host']}  User: {a['user']}")
            print(f"Image: {a['image']}")
            print(f"Parent: {a['parent']}")
            print(f"Command: {a['command_line']}")
            print(f"Reasons: {', '.join(a['reasons'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

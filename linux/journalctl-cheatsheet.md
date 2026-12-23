# Journalctl Triage Cheatsheet (Linux)

Practical commands I use when triaging a Linux host/service issue. No guesswork - confirm time window first.

## Time window (always start here)
```bash
timedatectl status
journalctl --since "2026-03-01 10:00:00" --until "2026-03-01 10:30:00"
```

## Service-focused triage
```bash
journalctl -u ssh --since "-2h" --no-pager
journalctl -u nginx -p err..alert --since today
journalctl -xeu <service>   # recent context + errors
```

## Boot / crash clues
```bash
journalctl -b -1 -p err..alert   # previous boot errors
journalctl --list-boots
```

## Kernel / OOM / sudo signals
```bash
journalctl -k --since "-1h"
journalctl _COMM=sudo --since today
journalctl | grep -i "oom-killer\|segfault\|denied"
```

## Output for evidence
```bash
journalctl -u ssh --since "-1h" -o json-pretty > ssh-triage.json
journalctl -u ssh --since "-1h" --no-pager > ssh-triage.txt
```

## SOC note
When you escalate, include: host, timezone, exact time window, service name, and 3-5 log lines that prove the issue. Raw dumps without context slow everyone down.

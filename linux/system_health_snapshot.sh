#!/usr/bin/env bash
# system_health_snapshot.sh - quick Linux health snapshot for troubleshooting.
# Usage: ./system_health_snapshot.sh > health.txt
# Safe/read-only commands only.

set -u

echo "=== SYSTEM HEALTH SNAPSHOT ==="
date -Is 2>/dev/null || date
echo "host: $(hostname 2>/dev/null)"
echo "uptime: $(uptime 2>/dev/null)"
echo

echo "## OS"
if [ -f /etc/os-release ]; then cat /etc/os-release; else uname -a; fi
echo

echo "## CPU / Load"
lscpu 2>/dev/null | grep -E 'Model name|CPU\(s\)|Thread|Core' | head -n 10
echo

echo "## Memory"
free -h 2>/dev/null || vm_stat 2>/dev/null
echo

echo "## Disk"
df -hT 2>/dev/null || df -h
echo

echo "## Top processes (CPU)"
ps -eo pid,ppid,%cpu,%mem,comm --sort=-%cpu 2>/dev/null | head -n 15
echo

echo "## Top processes (MEM)"
ps -eo pid,ppid,%cpu,%mem,comm --sort=-%mem 2>/dev/null | head -n 15
echo

echo "## Listening ports"
ss -tulpn 2>/dev/null | head -n 30 || netstat -tulpn 2>/dev/null | head -n 30
echo

echo "## Recent failed services (systemd)"
systemctl --failed 2>/dev/null | head -n 30
echo

echo "## Recent kernel errors"
dmesg --level=err,warn 2>/dev/null | tail -n 30
echo "=== END ==="

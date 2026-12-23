#!/usr/bin/env bash
# disk_usage_report.sh - quick disk/inode usage report with biggest directories.
# Usage: ./disk_usage_report.sh [path]
set -euo pipefail
TARGET="${1:-/}"
echo "== Filesystem usage =="
df -hT
echo
echo "== Inode usage =="
df -i
echo
echo "== Largest directories under $TARGET (top 15) =="
du -xhd1 "$TARGET" 2>/dev/null | sort -h | tail -n 15
echo
echo "Tip: check deleted-but-open files when disk stays full after cleanup:"
echo "  sudo lsof +L1 | head"

#!/usr/bin/env bash
# check_listening_ports.sh
# Read-only Linux helper: show listening TCP/UDP ports with owning process.
# Safe to run on most distros (uses ss if available, falls back to netstat).

set -euo pipefail

echo "== Listening ports ($(hostname) / $(date -Is)) =="

if command -v ss >/dev/null 2>&1; then
  echo
  echo "-- TCP listeners --"
  ss -ltnp || true
  echo
  echo "-- UDP listeners --"
  ss -lunp || true
elif command -v netstat >/dev/null 2>&1; then
  echo
  echo "-- TCP listeners --"
  netstat -ltnp || true
  echo
  echo "-- UDP listeners --"
  netstat -lunp || true
else
  echo "Neither ss nor netstat found. Install iproute2 or net-tools." >&2
  exit 1
fi

echo
echo "-- Notes --"
echo "Review unexpected listeners, confirm owning process, and document changes before closing ports."

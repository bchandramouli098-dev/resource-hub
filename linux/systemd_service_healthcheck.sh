#!/usr/bin/env bash
# systemd_service_healthcheck.sh - quick systemd triage (read-only)
# Usage:
#   ./systemd_service_healthcheck.sh            # overall health
#   ./systemd_service_healthcheck.sh nginx      # specific service

set -u

SERVICE="${1:-}"

echo "=== SYSTEMD HEALTHCHECK ==="
date -Is 2>/dev/null || date
echo "host: $(hostname 2>/dev/null)"
echo

echo "## Failed units"
systemctl --failed --no-pager 2>/dev/null || echo "systemctl not available"
echo

echo "## Recent high-priority logs (last 30 min)"
journalctl -p warning --since "-30 min" --no-pager 2>/dev/null | tail -n 40 || echo "journalctl not available"
echo

if [ -n "$SERVICE" ]; then
  echo "## Service: $SERVICE"
  systemctl status "$SERVICE" --no-pager -l 2>/dev/null || echo "service not found or systemctl unavailable"
  echo
  echo "## Last 50 log lines: $SERVICE"
  journalctl -u "$SERVICE" -n 50 --no-pager 2>/dev/null || true
fi

echo "## Tip"
echo "If a unit is flapping: check 'systemctl show <svc> -p Restart,RestartUSec,ExecStart' and inspect logs around first failure."

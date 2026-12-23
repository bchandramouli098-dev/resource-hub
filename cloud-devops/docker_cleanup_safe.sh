#!/usr/bin/env bash
# docker_cleanup_safe.sh - show Docker disk usage and optionally prune unused resources.
# DevOps housekeeping script. Default is DRY-RUN (shows what would be removed).
# Usage:
#   ./docker_cleanup_safe.sh           # dry-run/info
#   ./docker_cleanup_safe.sh --prune   # actually prune (asks docker)
set -euo pipefail

if ! command -v docker >/dev/null 2>&1; then
  echo "docker not found"; exit 1
fi

echo "== Docker disk usage =="
docker system df || true
echo
echo "== Dangling images =="
docker images -f dangling=true || true
echo
echo "== Stopped containers =="
docker ps -a --filter status=exited || true

if [[ "${1:-}" == "--prune" ]]; then
  echo
  echo "Running: docker system prune -f"
  docker system prune -f
  echo "Running: docker image prune -f"
  docker image prune -f
  echo "Done."
else
  echo
  echo "Dry-run only. Re-run with --prune to remove unused dangling resources."
fi

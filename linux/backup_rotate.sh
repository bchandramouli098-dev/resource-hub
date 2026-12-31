#!/usr/bin/env bash
# backup_rotate.sh - create a timestamped tar.gz backup and keep only last N.
# Safe defaults: does not delete source; only prunes old backups in DEST.
#
# Usage:
#   ./backup_rotate.sh /path/to/source /path/to/backup_dir [keep_count]
# Example:
#   ./backup_rotate.sh /etc ./backups 7
set -euo pipefail

SRC="${1:-}"
DEST="${2:-}"
KEEP="${3:-7}"

if [[ -z "$SRC" || -z "$DEST" ]]; then
  echo "Usage: $0 <source_dir_or_file> <backup_dir> [keep_count]" >&2
  exit 2
fi
if [[ ! -e "$SRC" ]]; then
  echo "ERROR: source not found: $SRC" >&2
  exit 2
fi
if ! [[ "$KEEP" =~ ^[0-9]+$ ]] || [[ "$KEEP" -lt 1 ]]; then
  echo "ERROR: keep_count must be a positive integer" >&2
  exit 2
fi

mkdir -p "$DEST"
TS="$(date -u +%Y%m%dT%H%M%SZ)"
BASE="$(basename "$SRC")"
HOST="$(hostname -s 2>/dev/null || echo host)"
OUT="$DEST/${BASE}_${HOST}_${TS}.tar.gz"

# Create archive (source remains untouched).
tar -czf "$OUT" -C "$(dirname "$SRC")" "$BASE"

echo "CREATED: $OUT"
echo "SIZE_BYTES: $(wc -c < "$OUT" | tr -d ' ')"

# Prune old backups matching this source/host pattern (newest first).
mapfile -t files < <(ls -1t "$DEST/${BASE}_${HOST}_"*.tar.gz 2>/dev/null || true)
if (( ${#files[@]} > KEEP )); then
  echo "PRUNING: keeping $KEEP, removing $((${#files[@]} - KEEP)) old backup(s)"
  for f in "${files[@]:KEEP}"; do
    rm -f -- "$f"
    echo "REMOVED: $f"
  done
else
  echo "PRUNE: nothing to remove (count=${#files[@]}, keep=$KEEP)"
fi

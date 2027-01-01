#!/usr/bin/env bash
# k8s_pod_triage.sh - read-only Kubernetes pod triage helper.
# Requires: kubectl, access to the target cluster context.
#
# Usage:
#   ./k8s_pod_triage.sh -n <namespace> <pod-name>
#   ./k8s_pod_triage.sh -n <namespace> --selector app=myapp
set -euo pipefail

NS="default"
SELECTOR=""
POD=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    -n|--namespace) NS="$2"; shift 2 ;;
    -s|--selector) SELECTOR="$2"; shift 2 ;;
    -h|--help) sed -n '1,20p' "$0"; exit 0 ;;
    *) POD="$1"; shift ;;
  esac
done

if ! command -v kubectl >/dev/null 2>&1; then
  echo "ERROR: kubectl not found in PATH" >&2
  exit 2
fi

echo "== Context =="
kubectl config current-context || true
echo

if [[ -n "$POD" ]]; then
  echo "== Pod status =="
  kubectl get pod "$POD" -n "$NS" -o wide
  echo
  echo "== Describe pod =="
  kubectl describe pod "$POD" -n "$NS" | sed -n '1,220p'
  echo
  echo "== Recent events (namespace) =="
  kubectl get events -n "$NS" --sort-by=.lastTimestamp | tail -n 30
  echo
  echo "== Container logs (tail) =="
  kubectl logs "$POD" -n "$NS" --all-containers --tail=100 || true
  exit 0
fi

if [[ -n "$SELECTOR" ]]; then
  echo "== Pods by selector ($SELECTOR) =="
  kubectl get pods -n "$NS" -l "$SELECTOR" -o wide
  echo
  echo "== Non-running pods =="
  kubectl get pods -n "$NS" -l "$SELECTOR" --field-selector=status.phase!=Running 2>/dev/null || true
  echo
  echo "== Recent warning events =="
  kubectl get events -n "$NS" --field-selector type=Warning --sort-by=.lastTimestamp | tail -n 30 || true
  exit 0
fi

echo "Usage: $0 -n <namespace> <pod-name> | --selector app=myapp" >&2
exit 2

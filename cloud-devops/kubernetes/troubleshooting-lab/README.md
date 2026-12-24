# Kubernetes Troubleshooting Lab: CrashLoopBackOff (Real Practice)

A small, safe lab to practice diagnosing a crashing Pod. Uses the public `busybox` image and intentionally exits with code 1.

## Prerequisites
- A local cluster (kind/minikube/k3d) or any test namespace.
- `kubectl` configured to that cluster.

## Run the lab
```bash
# 1) Create an isolated namespace
kubectl create namespace lab-troubleshooting

# 2) Apply the broken manifest
kubectl apply -n lab-troubleshooting -f crashloop-demo.yaml

# 3) Observe status
kubectl get pods -n lab-troubleshooting -w
```

## Diagnose (what to check)
```bash
# Pod details and events (look for BackOff / exit code)
kubectl describe pod crashloop-demo -n lab-troubleshooting

# Container logs (current and previous)
kubectl logs crashloop-demo -n lab-troubleshooting
kubectl logs crashloop-demo -n lab-troubleshooting --previous

# Structured view
kubectl get pod crashloop-demo -n lab-troubleshooting -o yaml
```

## Expected findings
- `State: Waiting` / `Reason: CrashLoopBackOff`
- `Last State: Terminated` with `Exit Code: 1`
- Logs show the intentional failure message.

## Fix exercise
Edit `crashloop-demo.yaml` command to keep running, then re-apply:
```yaml
command: ["sh", "-c"]
args: ["echo healthy; sleep 3600"]
```
```bash
kubectl delete pod crashloop-demo -n lab-troubleshooting
kubectl apply -n lab-troubleshooting -f crashloop-demo.yaml
kubectl get pods -n lab-troubleshooting
```

## Cleanup
```bash
kubectl delete namespace lab-troubleshooting
```

## Legal/free references
- Kubernetes docs (Pods): https://kubernetes.io/docs/concepts/workloads/pods/
- kubectl cheat sheet: https://kubernetes.io/docs/reference/kubectl/quick-reference/
- Debug Pods: https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/
- busybox image (Docker Official): https://hub.docker.com/_/busybox

*Last updated: 2026-12-24*

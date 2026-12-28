# Pre-Deploy Checklist (DevOps / SRE)

Use this checklist before a production deploy. Keep it short, real, and auditable.

## Build / artifact
- [ ] CI passed on the exact commit/tag being deployed.
- [ ] Artifact/image tag is immutable (no `latest` for prod).
- [ ] Rollback artifact/version is identified.

## Config / secrets
- [ ] Config diff reviewed (env vars, flags, limits).
- [ ] Secrets are in the secret manager (not in git, not in chat).
- [ ] DB migrations reviewed; backward-compatibility confirmed.

## Capacity / safety
- [ ] Health checks/readiness probes pass in staging.
- [ ] Resource limits/requests set (CPU/memory/storage).
- [ ] Rate limits/timeouts/retry behavior verified for new dependencies.

## Observability
- [ ] Dashboards open: latency, errors, saturation, traffic.
- [ ] Alerts are not muted accidentally; on-call owner known.
- [ ] Logs include deploy version/commit for correlation.

## Rollout / rollback
- [ ] Rollout plan chosen (rolling/canary/blue-green).
- [ ] Rollback command/runbook is tested or known-good.
- [ ] Post-deploy smoke test steps are written.

## After deploy
- [ ] Smoke tests passed.
- [ ] Error rate/latency checked for 10-15 min.
- [ ] Deploy note recorded (what changed, who, when, rollback version).

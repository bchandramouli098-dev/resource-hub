# Cloud Security Basics Checklist (Original)

Simple checklist for cloud/security beginners (works across AWS/Azure/GCP concepts).

## Identity (most important)
- [ ] MFA enabled for all privileged users
- [ ] No shared admin accounts
- [ ] Least privilege (role-based access)
- [ ] Old keys/tokens removed

## Logging & monitoring
- [ ] Audit logs enabled (CloudTrail/Activity Log/Admin logs)
- [ ] Logs sent to central location (SIEM/storage)
- [ ] Alerts for risky actions (root/admin login, key creation, public bucket)

## Network
- [ ] Security groups/firewall rules least-open
- [ ] No public admin ports (22/3389) to internet unless justified
- [ ] Private subnets for internal workloads

## Storage
- [ ] No accidental public storage buckets/blobs
- [ ] Encryption at rest enabled
- [ ] Access reviews done

## Incident readiness
- [ ] Know who owns the account/project
- [ ] Know how to disable keys/users quickly
- [ ] Have backup/restore tested

*Cloud incidents often start with identity misuse. Protect identity first.*

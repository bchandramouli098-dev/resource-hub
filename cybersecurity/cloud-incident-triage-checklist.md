# Cloud Incident Triage Checklist (SOC/Blue Team)

Use when you get a cloud alert (suspicious login, IAM change, exposed key, unusual API calls). Evidence first.

## 0) Scope (first 5 minutes)
- Cloud/provider: AWS / Azure / GCP / M365
- Account/subscription/project: 
- Time window (UTC + IST): 
- Alert source: GuardDuty / Defender / Sentinel / SCC / custom
- Affected identity: user / service principal / role / access key

## 1) Identity & access (highest priority)
- Was this successful? (auth success/failure, MFA, new device/geo)
- What changed? (new key, role assumption, policy change, password reset)
- Is the identity privileged? (admin/owner/root)
- Immediate action if malicious: disable key/session, reset creds, revoke tokens, require MFA

## 2) Evidence to collect (save before it rotates)
- Audit logs: CloudTrail / Entra sign-in + audit / GCP Audit Logs
- Source IPs, user agents, regions, request IDs
- IAM diff: before/after policy/role/trust
- Affected resources (instances, storage, secrets, functions)

## 3) Impact questions
- Data access? (S3/Blob/GCS reads, downloads, public exposure)
- Persistence? (new users, keys, backdoor roles, scheduled tasks/functions)
- Lateral movement? (assume-role chains, new principals)
- Cost abuse? (crypto-mining instances, unusual regions)

## 4) Containment & recovery
- Contain identity first, then network/resource
- Rotate exposed secrets/keys
- Document timeline and decisions
- Open detection gap ticket (what rule/logging was missing)

## My SOC note
Cloud incidents are identity incidents until proven otherwise. Start with "who did what, from where, and was it authorized?"

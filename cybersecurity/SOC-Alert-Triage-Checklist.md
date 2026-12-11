# SOC Alert Triage Checklist (Original)

A quick, practical checklist for first-pass SOC alert triage.

## 1) Understand the alert
- [ ] Alert name / rule / source (SIEM/EDR/AV/email gateway)
- [ ] Severity and confidence
- [ ] Time window (first seen / last seen)
- [ ] Affected user/host/IP

## 2) Validate context
- [ ] Is this expected behavior for this user/system?
- [ ] Any recent changes (patches, admin activity, deployments)?
- [ ] Asset criticality (server, VIP user, normal endpoint)

## 3) Gather evidence
- [ ] Related logs (auth, endpoint, DNS, proxy, firewall, email)
- [ ] Process tree / command line (if endpoint alert)
- [ ] Source/destination IP, domain, hash, URL reputation
- [ ] Same indicator seen on other hosts?

## 4) Decide
- [ ] False positive (document reason)
- [ ] Benign true positive (policy violation / expected but risky)
- [ ] True positive (needs incident response)

## 5) Respond / escalate
- [ ] Contain (isolate host, disable account, block IOC) if required
- [ ] Escalate with clear summary: what/when/who/impact/evidence
- [ ] Document timeline and actions

## 6) Close properly
- [ ] Evidence attached
- [ ] IOC list recorded
- [ ] Detection tuning recommendation (if noisy)

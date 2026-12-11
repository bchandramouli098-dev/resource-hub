# Incident Response Mini Guide (Original)

This is the IR flow I use when things get noisy: confirm, contain, understand, recover, learn.

## 1. Prepare (before the incident)
- Know asset owners and escalation contacts.
- Make sure logs are actually landing (endpoint, auth, DNS, firewall, proxy, email).
- Keep isolation and account-disable procedures ready.
- Have a place for notes/timeline. If it’s not written down, it didn’t happen.

## 2. Detect & verify
- What triggered the alert?
- Is the signal real or a known noisy pattern?
- Validate with at least one independent source (EDR + auth logs, SIEM + DNS, etc.).
- Define the scope question: one host/user or many?

## 3. Triage
- Collect the basics: host, user, IP, domain, hash, process, timestamp (UTC).
- Check prevalence: seen on other machines?
- Check intent: admin activity, scheduled task, user mistake, or malicious behavior?
- Assign priority based on impact + confidence.

## 4. Contain
- Isolate affected endpoint if active compromise is likely.
- Disable/reset compromised credentials.
- Block confirmed bad IOC (domain/IP/hash) where appropriate.
- Don’t destroy evidence while containing.

## 5. Eradicate
- Remove persistence (scheduled task, startup, rogue account, malicious service).
- Patch/fix the root cause (phishing click, exposed service, weak creds, etc.).
- Re-scan/validate clean state.

## 6. Recover
- Restore service safely.
- Monitor for reappearance of same IOC/TTP.
- Confirm user/business function is back.

## 7. Lessons learned
- Timeline: first seen, detected, contained, recovered.
- What worked / what slowed us down.
- Detection gap: what rule/log was missing?
- Action items with owners.

## Quick escalation note template
- **What:** 
- **When (UTC):** 
- **Affected assets/users:** 
- **Evidence:** 
- **Current impact:** 
- **Actions taken:** 
- **Next step / help needed:** 

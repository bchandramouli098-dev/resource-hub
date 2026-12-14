# Lab: Auth Log Triage (SSH Failed Logins)

**Goal:** triage a suspicious SSH brute-force pattern from Linux auth logs and produce defensible notes.

## Files
- `sample_auth.log` - sample log input (safe, synthetic)
- `expected_output.txt` - output from the script

## Run
```bash
python ../../scripts/failed_login_finder.py --file sample_auth.log --top 10
```

## Expected output
See `expected_output.txt`.

## What to observe
- **Total failed password events:** 13
- **Top targeted users:** `admin`, `root` (common brute-force targets)
- **Top source IP:** `45.83.91.12` (7 attempts) followed by `103.44.21.9` (4)

## Analyst triage steps (real workflow)
1. **Confirm the signal**
   - Count failed attempts and time window.
   - Command: `grep "Failed password" sample_auth.log | wc -l`
2. **Identify pattern**
   - Same IP trying many users => password spraying / brute force.
   - Same user from many IPs => distributed spray.
3. **Check for success**
   - Command: `grep "Accepted password" sample_auth.log`
   - In this sample: `chandra` logged in from `10.0.0.15` (internal) — not from attacker IPs.
4. **Scope**
   - Which hosts? Which accounts? Any privileged account success?
5. **Decide action**
   - Block/rate-limit offending IPs at firewall/fail2ban (if policy allows).
   - Enforce MFA/SSH keys, disable password auth where possible.
   - Escalate if any success came from same suspicious source.

## Evidence to capture in ticket
- Time window (first/last seen)
- Source IPs + attempt counts
- Targeted usernames
- Any successful login (user, source IP, time)
- Hostname (`web01`)
- Action taken / recommended

## MITRE ATT&CK mapping (for learning)
- T1110 - Brute Force (credential guessing/spraying behavior)

## Limitations
This is a simple parser. Real environments need timezone normalization, correlation across hosts, and enrichment (geo/asset/identity).

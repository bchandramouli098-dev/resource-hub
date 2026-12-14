# Case Study: SSH Brute-Force Triage (Auth Log)

*Type: defensive writeup / reproducible lab (synthetic data)*

## Summary
A Linux host (`web01`) recorded repeated SSH `Failed password` events over a short window. Triage shows a small brute-force/spray pattern against common usernames (`admin`, `root`) from a few external IPs. One successful login occurred during the window, but from a different internal IP and user, indicating no confirmed compromise from the attacking IPs in this sample.

## Evidence (from sample)
Source: `labs/auth-log-triage/sample_auth.log`

Key findings (from `scripts/failed_login_finder.py`):
- Total failed password events: **13**
- Top targeted users: **admin (4), root (4), test/ubuntu/oracle/postgres/deploy (1 each)**
- Top source IPs: **45.83.91.12 (7), 103.44.21.9 (4), 185.220.101.5 (2)**
- Successful login observed: **chandra from 10.0.0.15** (06:03:01)

## Timeline (condensed)
| Time (Dec 12) | Event | Source | User | Notes |
|---|---|---:|---|---|
| 06:01:11-06:01:28 | Failed password bursts | 45.83.91.12 | admin/test/ubuntu | Spray/common users |
| 06:02:03-06:02:20 | Failed password bursts | 103.44.21.9 | root | Privileged account targeted |
| 06:03:01 | **Accepted password** | 10.0.0.15 | chandra | Internal source; different from attackers |
| 06:03:44-06:06:01 | Failed password continues | 45.83.91.12 / 185.220.101.5 | oracle/postgres/admin/deploy | Continued guessing |

## Assessment
- **Likely activity:** SSH brute force / password spraying (T1110).
- **Confidence:** Medium (clear repeated failures; limited to one host sample).
- **Compromise indicator:** No direct evidence in this sample (no success from offending IPs).
- **Risk:** Elevated if password auth is enabled and weak passwords/MFA absent.

## Actions (recommended)
**Immediate (safe/defensive):**
- Rate-limit SSH (fail2ban) and block abusive IPs per policy.
- Confirm SSH hardening: disable root login, disable password auth (use keys), enforce MFA where possible.
- Review logs for any `Accepted` from `45.83.91.12`, `103.44.21.9`, `185.220.101.5`.

**Hunt / validation commands:**
```bash
grep "Failed password" auth.log | grep "45.83.91.12"
grep "Accepted password" auth.log | egrep "45.83.91.12|103.44.21.9|185.220.101.5"
last -a | head
```

## Detection ideas
- Alert on N failed SSH logins from same IP in 5 minutes.
- Alert on failed logins across many usernames from same IP (spray).
- High-severity alert: failed attempts followed by success from same IP.

## Lessons / notes
- Always check for **success after failures** from the same source.
- Don’t block blindly without scope; confirm owner/legit admin IPs.
- Good ticket notes save time during escalation.

# Phishing Triage Report (Example)

## Case
- Reported by: user (simulated)
- Email file: `sample_phish.eml`
- Subject: "Urgent: Password Expiry - Verify Your Account Now"
- Reported date: 2026-12-12

## Verdict
**Malicious / Phishing (credential harvesting lure)** — High confidence.

## Why
- Sender domain looks spoofed (`micros0ft-helpdesk.com` uses `0` instead of `o`).
- Urgency/fear tactic ("expire today", "avoid account suspension").
- Suspicious login URL with unrelated nested domain (`verify-account[.]com` path) and user param.
- Requests credential action via link.

## Extracted IOCs (defanged)
- Sender: `it-support[@]micros0ft-helpdesk[.]com`
- Reply/support: `support[@]micros0ft-helpdesk[.]com`
- Source IP (Received): `45[.]155[.]204[.]22`
- URL: `hxxps://micros0ft-login-secure[.]example[.]verify-account[[.]]com/login?user=chandra[.]mouli[@]example[.]com`
- Domains to review: `micros0ft-helpdesk[.]com`, `micros0ft-login-secure[.]example[.]verify-account[.]com`, `mail[.]micros0ft-helpdesk[.]com`

> Note: `ioc_extract.py` output is heuristic; validate before blocking/enrichment.

## Recommended actions
- Block sender/domain/URL per policy (after validation).
- Search mailboxes for same sender/subject/URL hash.
- If user clicked: reset password, revoke sessions, check sign-in logs/MFA prompts.
- Report to phishing mailbox/security team.

## Evidence
- Original `.eml` preserved
- IOC extraction output saved (`expected_iocs.txt`)

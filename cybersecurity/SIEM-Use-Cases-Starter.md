# SIEM Use Cases Starter (Original)

Start with high-signal use cases. Tune before you add more noise.

## Identity / Auth
- Multiple failed logins followed by success (same user/source)
- Impossible travel / unusual geo login (if data available)
- New admin account created or privilege added
- Password reset + mailbox rule change sequence

## Endpoint
- Suspicious PowerShell/cmd command line
- New service/scheduled task created on endpoint
- EDR detects malware + outbound connection to rare domain
- Office app spawning shell/scripting process

## Network / DNS
- Repeated DNS queries to newly seen/rare domains
- Beacon-like outbound connections (regular intervals)
- Large outbound transfer from unusual host
- Internal host scanning many ports/hosts

## Email
- Phishing reported + user clicked + login from new IP
- Inbox forwarding rule created
- Suspicious attachment execution after mail event

## How I tune a noisy rule
1. Confirm the business reason for false positives.
2. Narrow scope (known admins, scanners, backup servers).
3. Add context (asset criticality, user role, time window).
4. Keep the original logic documented before changing.
5. Test with historical logs before enabling.

# Real Problem: Too Many Failed SSH Logins

## Problem
You see repeated `Failed password` events in `/var/log/auth.log` from one IP.

## Goal
Find the source, confirm scope, and decide block/escalation.

## Commands
```bash
# 1) Count failed attempts
sudo grep "Failed password" /var/log/auth.log | wc -l

# 2) Top source IPs
sudo grep "Failed password" /var/log/auth.log | grep -oE '([0-9]{1,3}\.){3}[0-9]{1,3}' | sort | uniq -c | sort -nr | head

# 3) Top targeted usernames
sudo grep "Failed password" /var/log/auth.log | awk '{for(i=1;i<=NF;i++) if($i=="for"){print $(i+1); break}}' | sort | uniq -c | sort -nr | head

# 4) Check if any success happened from same IP
sudo grep "Accepted password" /var/log/auth.log | grep "<IP>"
```

## Decision
- **Only failures, no success:** likely brute-force/noise. Block/rate-limit, monitor.
- **Failure then success from same IP:** possible compromise. Escalate, reset creds, check sessions.

## Evidence to save
- Source IP, usernames, timestamps, success/failure sequence, host name.

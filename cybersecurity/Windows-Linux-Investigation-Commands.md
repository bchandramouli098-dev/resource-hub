# Windows & Linux Investigation Commands (Original)

Quick commands I use during triage. Always follow your org policy and capture evidence.

## Windows (triage)
```powershell
# System / user context
whoami
hostname
systeminfo
query user

# Network
ipconfig /all
netstat -ano
arp -a

# Processes / services / tasks
tasklist /v
wmic process list full
schtasks /query /fo LIST /v
Get-Service | Where-Object {$_.Status -eq "Running"}

# Persistence quick checks
reg query HKCU\Software\Microsoft\Windows\CurrentVersion\Run
reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run

# Event logs (examples)
Get-WinEvent -LogName Security -MaxEvents 50
Get-WinEvent -LogName "Microsoft-Windows-PowerShell/Operational" -MaxEvents 50
```

## Linux (triage)
```bash
# System / user
whoami
hostname
uname -a
id
w

# Network
ip a
ss -tulpn
ip route
arp -a

# Processes
ps aux --sort=-%cpu | head
ps aux --sort=-%mem | head

# Persistence / scheduled
crontab -l
ls -la /etc/cron.*
systemctl list-units --type=service --state=running

# Logs
journalctl -xe
tail -n 100 /var/log/auth.log
```

## What I look for
- Unknown process + unknown outbound connection
- New admin/user creation
- Suspicious scheduled task/cron
- Encoded PowerShell / curl|bash / odd temp-folder execution

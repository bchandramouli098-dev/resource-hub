# Linux Triage Cheat Sheet (Original)

Quick commands I use during basic Linux triage.

## Identity & system
```bash
whoami
id
hostname
uname -a
uptime
cat /etc/os-release
```

## Users & logins
```bash
w
last -a | head
lastb | head        # failed logins (if available)
cat /etc/passwd | tail
sudo -l
```

## Processes & services
```bash
ps aux --sort=-%cpu | head
ps aux --sort=-%mem | head
systemctl list-units --type=service --state=running
```

## Network
```bash
ip a
ip route
ss -tulpn
ss -antp
curl -I https://example.com
```

## Persistence / scheduled tasks
```bash
crontab -l
ls -la /etc/cron.*
ls -la /etc/systemd/system/
find /tmp /var/tmp -type f -mtime -2 2>/dev/null | head
```

## Logs
```bash
journalctl -xe
journalctl -u ssh --since "1 hour ago"
tail -n 100 /var/log/auth.log
```

## My note
Don''t trust one command output. Correlate process + network + user + timestamp.

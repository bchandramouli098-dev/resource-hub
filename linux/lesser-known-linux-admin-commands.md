# Lesser-Known Linux Admin Commands (Practical)

Short, safe commands that are easy to miss but useful in day-to-day Linux administration. Tested mentally against common GNU/Linux distros; verify flags with `man <command>` on your system.

## 1) `findmnt` - see mounts as a tree
```bash
findmnt                  # tree view of mounts
findmnt -t ext4,xfs      # filter by filesystem type
findmnt --real           # real filesystems only
```
Use when `/etc/fstab` and actual mounts disagree.

## 2) `lsblk -f` - disks, filesystems, UUIDs
```bash
lsblk -f                 # filesystem + UUID + mountpoint
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT,UUID
```
Safer than guessing device names before mounting.

## 3) `ss` - socket inspection (modern `netstat`)
```bash
ss -tulpn                # listening TCP/UDP with process
ss -s                    # summary
ss -tan state established
```

## 4) `journalctl` slices for quick triage
```bash
journalctl -xeu nginx.service --since "30 min ago"
journalctl --disk-usage
journalctl --vacuum-time=7d
```

## 5) `systemd-analyze` - boot slowness
```bash
systemd-analyze blame | head
systemd-analyze critical-chain
```

## 6) `pidstat` - per-process CPU over time
```bash
pidstat -p <PID> 1 5     # every 1s, 5 samples
pidstat -urd 1
```
From `sysstat` package.

## 7) `lsof` - "what is using this file/port?"
```bash
lsof -i :8080
lsof +D /var/log
lsof -p <PID>
```

## 8) `watch` - repeat a command safely
```bash
watch -n 2 'df -h /'
watch -d 'ss -s'         # highlight differences
```

## 9) `timeout` - prevent runaway commands
```bash
timeout 30s ./long-task.sh
timeout --preserve-status 10s curl https://example.com
```

## 10) `namei -l` - debug permission path issues
```bash
namei -l /var/www/app/config.yml
```
Shows permissions on every path component (great for "Permission denied" mysteries).

## Legal/free references (official)
- man7 Linux man-pages: https://man7.org/linux/man-pages/
- util-linux (`findmnt`, `lsblk`): https://man7.org/linux/man-pages/man8/findmnt.8.html
- iproute2 (`ss`): https://man7.org/linux/man-pages/man8/ss.8.html
- systemd (`journalctl`, `systemd-analyze`): https://www.freedesktop.org/software/systemd/man/latest/
- procps-ng (`ps`, `top`): https://man7.org/linux/man-pages/man1/ps.1.html
- lsof project: https://github.com/lsof-org/lsof
- GNU coreutils: https://www.gnu.org/software/coreutils/manual/

*Last updated: 2026-12-24*

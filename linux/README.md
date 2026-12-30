# Linux

## In this folder (real files)
- [Linux Permissions Practice](./linux-permissions-practice.md) - hands-on chmod/chown/umask practice.
- [journalctl Cheatsheet](./journalctl-cheatsheet.md) - service/log troubleshooting commands.
- [Lesser-Known Linux Admin Commands](./lesser-known-linux-admin-commands.md) - practical `findmnt`/`ss`/`namei`/`timeout` notes with official refs.
- [system_health_snapshot.sh](./system_health_snapshot.sh) - read-only health snapshot script (CPU/mem/disk/ports/services).
- [systemd_service_healthcheck.sh](./systemd_service_healthcheck.sh) - read-only systemd triage (failed units, recent warnings, service status/logs).
- [disk_usage_report.sh](./disk_usage_report.sh) - disk/inode/largest-dir report (includes deleted-but-open file tip).
- [sysctl_performance_tuning.conf](./sysctl_performance_tuning.conf) - example sysctl tuning (network/fs/vm) with test-before-prod notes.
- [useful_bashrc_snippets.sh](./useful_bashrc_snippets.sh) - practical aliases/functions (`extract`, `mkcd`, git shortcuts).
- [check_listening_ports.sh](./check_listening_ports.sh) - read-only listener check (ss/netstat) with process ownership.

## Learn (legal/free)
- Linux Journey - https://linuxjourney.com/
- The Linux Command Line (free book) - https://linuxcommand.org/tlcl.php
- OverTheWire Bandit (practice) - https://overthewire.org/wargames/bandit/
- Linux Foundation: Introduction to Linux (LFS101, free) - https://training.linuxfoundation.org/training/introduction-to-linux/
- Linux Foundation free resources (system administration) - https://training.linuxfoundation.org/resources?_sft_topic_area=system-administration
- tldr pages (quick command examples, open source) - https://tldr.sh/
- explainshell (break down shell commands) - https://explainshell.com/
- man7 Linux man-pages (official reference) - https://man7.org/linux/man-pages/
- GNU coreutils manual (official) - https://www.gnu.org/software/coreutils/manual/
- Linux kernel admin guide (official) - https://docs.kernel.org/admin-guide/index.html
- systemd documentation (official) - https://www.freedesktop.org/software/systemd/man/latest/

## Notes
Practice on a VM or WSL. Break things safely, then fix them.
When triaging a box, start with basics (`who`, `last`, `ss -tulpn`, `ps auxf`, `journalctl -xe`) before running heavy tools - saves time and preserves context.




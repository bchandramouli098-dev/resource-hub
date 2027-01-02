# systemd timer example (backup)

Real, copy-adapt example showing a **systemd timer** replacing a cron job for a daily backup.

## Files
- `backup-home.service` - oneshot service that runs the backup script
- `backup-home.timer` - daily schedule (`OnCalendar`) with `Persistent=true`

## Install (example)
```bash
sudo cp backup-home.service /etc/systemd/system/
sudo cp backup-home.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now backup-home.timer
```

## Verify
```bash
systemctl list-timers --all | grep backup-home
systemctl status backup-home.timer
systemctl status backup-home.service
journalctl -u backup-home.service -n 50 --no-pager
# dry-run trigger
sudo systemctl start backup-home.service
```

## Notes
- Test paths and permissions first; keep backups on a separate disk.
- `Persistent=true` catches up after downtime (useful for laptops).
- `RandomizedDelaySec` avoids thundering-herd on fleets.

## Official references
- systemd.timer(5): https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html
- systemd.service(5): https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html
- systemd.time(7): https://www.freedesktop.org/software/systemd/man/latest/systemd.time.html
- ArchWiki (practical examples): https://wiki.archlinux.org/title/Systemd/Timers

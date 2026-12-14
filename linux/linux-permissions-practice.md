# Linux Permissions Practice (Real Exercise)

Goal: understand why a script/service fails with "Permission denied" and fix it safely.

## Scenario
You created a script `/opt/tools/check.sh` but it won't run.

## Practice
```bash
# 1) Create a test script
mkdir -p ~/lab-perms && cd ~/lab-perms
cat > check.sh <<'SH'
#!/usr/bin/env bash
echo "health ok"
SH

# 2) Inspect permissions
ls -l check.sh
# example: -rw-r--r--  (not executable)

# 3) Try running (will fail)
./check.sh

# 4) Fix execute bit
chmod +x check.sh
./check.sh

# 5) Simulate wrong owner (only if on your own VM/lab)
# sudo chown root:root check.sh
# ./check.sh   # still runs if readable/executable, but ownership matters for writes

# 6) Safe permission pattern for scripts
chmod 755 check.sh   # owner rwx, others rx
```

## Real troubleshooting checklist
- `ls -l` shows `x`?
- Correct user/group? (`whoami`, `id`, `ls -l`)
- Parent directory has execute/traverse permission? (`ls -ld /path /path/to`)
- SELinux/AppArmor/context? (`getenforce`, `aa-status` when applicable)
- Filesystem mounted read-only? (`mount | grep ro`)

## Common mistakes
- Using `chmod 777` as a shortcut (bad habit; exposes files).
- Fixing file permission but forgetting directory permission.
- Running as wrong user and assuming the file is broken.

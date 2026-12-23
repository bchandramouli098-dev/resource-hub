# Scripts

Small, safe, original utilities for learning and automation workflows.
No malware, no exploitation tools, no secrets.

## Available
- `ioc_extract.py` - extract IPs/URLs/domains/emails/hashes from text; optional `--defang` for safe ticket sharing.
- `defang.py` - defang/refang IOCs for safe sharing in tickets/chats.
- `url_features.py` - extract URL features for analysis (no network calls).
- `hash_file.py` - print SHA256 hash of a file.
- `failed_login_finder.py` - parse auth.log-style file and show top failed-login users/IPs.
- `log_timeline.py` - merge/sort multiple log files into a simple timestamped timeline (ISO + syslog formats).
- `sysmon_suspicious.py` - flag suspicious process-create events from Sysmon JSONL (LOLBins, encoded PowerShell, suspicious paths).
- `jsonl_filter.py` - filter JSONL logs by field (equals/contains), supports dotted paths; useful for quick triage.

## Usage
```bash
python scripts/ioc_extract.py --file sample.txt --defang
python scripts/hash_file.py suspicious.exe
python scripts/failed_login_finder.py --file /var/log/auth.log --top 10
python scripts/log_timeline.py auth.log app.log --out timeline.txt
python scripts/log_timeline.py --year 2026 auth.log -
python scripts/sysmon_suspicious.py --file labs/sysmon-detection/sample_sysmon.jsonl
python scripts/jsonl_filter.py --file labs/sysmon-detection/sample_sysmon.jsonl --field EventID --equals 1 --count
python scripts/jsonl_filter.py --file labs/sysmon-detection/sample_sysmon.jsonl --field CommandLine --contains "-enc" --ignore-case
```

## Safe-use note
These are helpers for learning/triage. Always validate output before taking action (especially IOCs/blocks).

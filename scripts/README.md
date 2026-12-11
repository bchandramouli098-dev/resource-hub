# Scripts

Small, safe, original utilities for SOC/learning workflows.
No malware, no exploitation tools, no secrets.

## Available
- `ioc_extract.py` - extract IPs/URLs/domains/emails/hashes from text; optional `--defang` for safe ticket sharing.

## Usage
```bash
python scripts/ioc_extract.py --file sample.txt
python scripts/ioc_extract.py --file sample.txt --defang
```

## Planned (this week)
- log quick-filter helper (auth failures / suspicious keywords)
- hash-a-file helper (SHA256)
- simple CSV alert-note formatter

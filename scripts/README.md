# Scripts

Small, safe, original utilities for SOC/learning workflows.
No malware, no exploitation tools, no secrets.

## Available
- `ioc_extract.py` - extract IPs/URLs/domains/emails/hashes from text; optional `--defang` for safe ticket sharing.
- `hash_file.py` - print SHA256 hash of a file.

## Usage
```bash
python scripts/ioc_extract.py --file sample.txt
python scripts/ioc_extract.py --file sample.txt --defang
python scripts/hash_file.py suspicious.exe
```

## Planned (this week)
- log quick-filter helper (auth failures / suspicious keywords)
- simple CSV alert-note formatter

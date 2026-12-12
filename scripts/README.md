# Scripts

Small, safe, original utilities for SOC/learning workflows.
No malware, no exploitation tools, no secrets.

## Available
- `ioc_extract.py` - extract IPs/URLs/domains/emails/hashes from text; optional `--defang` for safe ticket sharing.
- `hash_file.py` - print SHA256 hash of a file.
- `failed_login_finder.py` - parse auth.log-style file and show top failed-login users/IPs.

## Usage
```bash
python scripts/ioc_extract.py --file sample.txt --defang
python scripts/hash_file.py suspicious.exe
python scripts/failed_login_finder.py --file /var/log/auth.log --top 10
```

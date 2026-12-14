# Lab: Sysmon Suspicious Process Detection (Mini)

**Goal:** detect suspicious process-creation behavior from Sysmon-like JSONL logs using a simple Python rule engine.

## Files
- `sample_sysmon.jsonl` - synthetic Sysmon Event ID 1 style events (JSONL)
- `expected_alerts.txt` - detector output
- detector: `../../scripts/sysmon_suspicious.py`

## Run
```bash
python ../../scripts/sysmon_suspicious.py --file sample_sysmon.jsonl
```

## What it detects (current rules)
- `ENCODED_POWERSHELL` - PowerShell with `-enc` / encoded command
- `DOWNLOAD_CRADLE` - PowerShell download patterns (IWR/curl/wget/DownloadString)
- `OFFICE_SPAWNS_SHELL` - Office app spawning cmd/PowerShell/mshta/etc.
- `LOLBIN_EXECUTION` - mshta/rundll32/regsvr32/certutil/bitsadmin/wmic
- `DISCOVERY_COMMAND` - whoami/net/systeminfo/ipconfig/nltest/quser/hostname

## Sample findings
The sample flags:
1. **Word -> PowerShell encoded command** (high signal)
2. **whoami** discovery (low/medium context-dependent)
3. **mshta** remote payload URL (high signal LOLBin)

## Analyst notes
- A single "discovery" command can be benign; correlate with parent/process chain.
- Encoded PowerShell from Office is a strong triage priority.
- Always capture full command line, parent, user, host, and time.

## Limitations
- Heuristic rules (not a full EDR).
- Does not decode Base64.
- No process-tree correlation across events.
- Command-line-only discovery inside cmd.exe may be missed unless image/args are normalized further.

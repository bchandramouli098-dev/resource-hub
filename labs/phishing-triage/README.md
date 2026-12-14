# Lab: Phishing Triage (Email IOC Extraction)

**Goal:** triage a suspicious email, extract IOCs safely, and write a short analyst report.

## Files
- `sample_phish.eml` - synthetic phishing email sample
- `expected_iocs.txt` - extracted/defanged IOCs (from `scripts/ioc_extract.py`)
- `triage_report.md` - example analyst report

## Run
```bash
python ../../scripts/ioc_extract.py --file sample_phish.eml --defang
```

## Workflow
1. **Preserve evidence** (headers/body/attachments hash if any).
2. **Read headers**: From, Reply-To, Received, SPF/DKIM/DMARC (if available).
3. **Extract IOCs** (defanged for tickets/chats).
4. **Validate IOCs** (remove false positives, confirm domains/URLs).
5. **Check context**: known sender? user reported? credential lure? brand spoof?
6. **Decide**: block/report/educate/escalate.

## Notes (important)
- The extractor is heuristic. Validate domains/URLs before blocking.
- Never click suspicious links on your analysis machine.
- Defang IOCs when sharing: `http` -> `hxxp`, `.` -> `[.]`, `@` -> `[@]`.

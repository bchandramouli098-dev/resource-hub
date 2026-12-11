# SOC Home Lab Plan (Original)

A small lab is enough to learn real SOC skills. Don’t overbuild.

## Phase 1 (1 week) — Basics
- 1 Windows VM + 1 Linux VM
- Enable logs (Windows Security, Sysmon; Linux auth logs)
- Install one SIEM (Wazuh or Elastic) and send logs

## Phase 2 (2 weeks) — Detections
- Create 3 use cases: failed logins, suspicious PowerShell, new admin user
- Trigger safely with Atomic Red Team / manual tests
- Write alert notes: what happened, evidence, verdict

## Phase 3 (ongoing) — IR practice
- Simulate phishing -> credential use -> containment
- Practice timeline writing and escalation notes
- Tune one noisy rule every week

## What to save in this repo
- Screenshots (no sensitive data)
- Detection notes
- Playbooks and lessons learned

# SOC Shift Handoff & Incident Notes Template

Use this during shift handoff or active triage. Keep it factual (evidence first). No secrets/passwords in notes.

## 1) Shift summary (what changed)
- Shift: `YYYY-MM-DD HH:MM–HH:MM (IST)` | Analyst: 
- Environment status: `Normal / Degraded / Under incident`
- Top alerts/incidents handled:
  1. 
  2. 
- Open items to watch next shift:
  - 

## 2) Case / alert notes (copy per case)
- Case ID / Ticket: 
- Severity: `Low/Med/High/Critical` | Status: `Open/Monitoring/Contained/Closed`
- Alert name/source:  (SIEM/EDR/Email/Cloud)
- Time window (UTC + IST): 
- Affected host/user/IP: 
- What triggered it (verbatim): 

### Evidence collected
- Logs/queries run:
- Hashes / domains / IPs / URLs (defanged):
- Process tree / command line:
- User context (legit admin? MFA? geo? new device?):

### Assessment (my SOC take)
- Verdict: `True Positive / False Positive / Benign True Positive / Needs More Data`
- Why (2-3 lines):
- MITRE ATT&CK (if known): 

### Actions taken
- Contained? (isolate/disable/reset/block) 
- Ticket updates / stakeholders notified:
- Time spent:

### Next actions / handoff
- [ ] 
- [ ] 

## 3) Quick quality check before closing
- [ ] Timeline written (first seen → last seen)
- [ ] IOCs defanged in ticket
- [ ] Evidence attached (query, log snippet, screenshot ref)
- [ ] No secrets/credentials pasted
- [ ] Detection tuning note added (if noisy FP)

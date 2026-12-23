# Cybersecurity / SOC

Curated legal/free resources for learning and practice (Blue Team / SOC focus).

## Start here (this repo)
- [Incident Response Playbook (Starter)](./Incident-Response-Playbook-Starter.md)
- [Phishing Triage Checklist](./Phishing-Triage-Checklist.md)
- [Alert Triage Template](./Alert-Triage-Template.md)
- [SIEM Query Starters](./SIEM-Query-Starters.md)
- [Blue Team Tools Quick Reference](./Blue-Team-Tools-Quick-Reference.md)
- [SOC L1 Daily Routine](./SOC-L1-Daily-Routine.md)
- [Detection Engineering Notes](./Detection-Engineering-Notes.md)
- [Case Study: SSH Brute-Force Triage](./case-study-bruteforce-triage.md)
- [Cloud Incident Triage Checklist](./cloud-incident-triage-checklist.md)
- [Cloud Security Basics Checklist](./Cloud-Security-Basics-Checklist.md)
- [IAM Least Privilege Example](./iam-least-privilege-example.md)
- [AI for SOC Notes](./AI-for-SOC-Notes.md)
- [MISP v3.0.0 update (2026-03-17) - source links](./MISP-v3-what-changed-2026-03-17.md)
- [Incident flow diagram (SVG)](./incident-flow.svg)
- [Sigma starter: failed logon burst (4625)](./sigma_failed_logon_4625.yml)

## Reproducible labs
- [Auth Log Triage Lab](../labs/auth-log-triage/README.md) - sample auth.log + expected output + triage steps.

## Free training / labs (legal)
- CISA Learning (free, login.gov) - https://learning.cisa.gov/login/index.php
- CISA free cybersecurity services & tools - https://www.cisa.gov/resources-tools/resources/free-cybersecurity-services-and-tools
- CyberDefenders (free blue team labs) - https://cyberdefenders.org/
- LetsDefend (hands-on blue team training) - https://letsdefend.io/
- TryHackMe (free rooms available) - https://tryhackme.com/
- Blue Team Labs Online (free + paid) - https://blueteamlabs.online/
- Splunk free training (SOC/defense analyst, SIEM/SOAR/UBA courses) - https://www.splunk.com/en_us/training/free-courses/overview.html
- Microsoft Sentinel Training Lab (official open-source lab with sample data + exercises) - https://github.com/Azure/Azure-Sentinel/tree/master/Tools/Sentinel-Training-Lab

## Reference frameworks (official/free)
- MITRE ATT&CK - https://attack.mitre.org/
- MITRE D3FEND (defensive countermeasures) - https://d3fend.mitre.org/
- NIST Cybersecurity Framework - https://www.nist.gov/cyberframework
- CISA Known Exploited Vulnerabilities (KEV) Catalog - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- OWASP - https://owasp.org/

## Open-source tools worth knowing (legal)
- Sigma (detection rules, shareable SIEM logic) - https://github.com/SigmaHQ/sigma
- Wazuh (open-source SIEM/XDR) - https://wazuh.com/
- Velociraptor (endpoint visibility/DFIR/hunting) - https://docs.velociraptor.app/
- Sysmon (Windows telemetry) - https://learn.microsoft.com/sysinternals/downloads/sysmon

## My note (SOC analyst voice)
Learn by doing: take an alert/log sample, write the timeline, map to ATT&CK, and document evidence. Tools are secondary to good triage notes.
When a "free lab" gives sample data, treat it like a real case: build a timeline, extract IOCs, write the verdict, then document what you would tune.
Use KEV when prioritizing: if an alert touches a KEV-listed vuln, treat patch/containment as urgent and confirm exposure fast.

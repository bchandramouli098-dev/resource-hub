# Free & Open-Source Blue Team Tools (Curated)

Legal/free tools worth knowing. I picked these because they are useful in real SOC learning/labs, not because they look good on a list.

## Endpoint / DFIR / Hunting
- **Wazuh** (SIEM/XDR platform) - endpoint monitoring, rules, FIM, compliance. Good "one platform" lab start. https://wazuh.com/
- **Velociraptor** (DFIR/hunting) - fast endpoint collection and hunting with VQL. Great when you need answers from many endpoints quickly. https://docs.velociraptor.app/
- **osquery** - endpoint visibility using SQL-style queries. Nice for inventory/baseline hunts. https://osquery.io/
- **Sysmon** (Windows telemetry) - deep process/network logging for Windows. Pair with SIEM + Sigma. https://learn.microsoft.com/sysinternals/downloads/sysmon
- **KAPE** (triage collection, by Kroll) - useful DFIR collection workflow (check licensing/terms before commercial use). https://www.kroll.com/en/services/cyber-risk/incident-response-litigation-support/kroll-artifact-parser-extractor-kape

## Network detection / NSM
- **Zeek** - network security monitoring/logs. Best for understanding what actually happened on the wire. https://zeek.org/
- **Suricata** - IDS/IPS/NSM engine. Good signature-based detection + EVE JSON. https://suricata.io/
- **Security Onion** - SOC distro bundling Zeek/Suricata and more (review license/use case). https://securityonionsolutions.com/

## Detection engineering
- **Sigma** - vendor-neutral detection rules. Write/tune logic once, convert where possible. https://github.com/SigmaHQ/sigma
- **YARA / YARA-X** - pattern matching for malware/files/memory. YARA-X is the active Rust successor; classic YARA is in maintenance mode. https://virustotal.github.io/yara-x/
- **Atomic Red Team** - test detections safely in labs. https://github.com/redcanaryco/atomic-red-team
- **Hayabusa** - fast Windows event log triage using Sigma rules. https://github.com/Yamato-Security/hayabusa

## IR / Case management / Automation
- **TheHive** - case/IR platform (check license/edition before commercial use). https://thehive-project.org/
- **Cortex** - observable analysis/responders (pairs with TheHive ecosystem). https://github.com/TheHive-Project/Cortex
- **Shuffle** - SOAR workflows (open-source edition). https://shuffler.io/
- **DFIR-IRIS** - incident/case management (open-source). https://dfir-iris.org/
- **MISP** - threat intelligence sharing/correlation platform (open source). https://www.misp-project.org/

## Malware / Analysis labs
- **REMnux** - Linux toolkit for malware analysis. https://remnux.org/
- **FLARE-VM** - Windows malware analysis setup scripts. https://github.com/mandiant/flare-vm
- **CyberChef** - data decode/transform in browser ("cyber swiss army knife"). https://gchq.github.io/CyberChef/

## Practice platforms (legal)
- **TryHackMe** (free rooms available) - https://tryhackme.com/
- **Blue Team Labs Online** (free challenges available) - https://blueteamlabs.online/
- **LetsDefend** (free content available) - https://letsdefend.io/
- **CyberDefenders** (free blue team labs available) - https://cyberdefenders.org/

## 2026 notes (checked from official sources)
- **Velociraptor** `v0.77.4` release downloads are available (Windows/Linux/macOS builds). Good reminder: powerful tools need scope/permissions control.
- **Sigma** rules repo latest tagged release: `r2026-07-01` (July 2026) with ongoing rule updates/fixes. Use the release packages if you want stable rule sets.
- **Sysmon**: Microsoft Sysinternals Sysmon remains a key Windows telemetry source; Windows 11/Server 2025 also includes built-in Sysmon as an optional feature (off by default) per Microsoft docs. Sysmon gives telemetry, not detections.
- **Wazuh**: `4.14.x` is the stable line; Wazuh 5.0 is in release-candidate stage (major architecture/rule changes). For labs, stable is usually less pain.
- **osquery**: still actively maintained (5.x line). Best when you have a place to send/query results.
- **MISP**: v3.0 release announced (Dec 2026) - major UI/workflow update; useful open-source platform for threat intel/correlation (self-hosted).

*My take: don't install everything. Pick 1 SIEM (Wazuh/Elastic stack) + 1 endpoint telemetry source (Sysmon/osquery/Velociraptor) + 1 network tool (Zeek or Suricata), then practice real investigations.*

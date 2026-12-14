# Blue Team Tools Quick Reference (Free/Open-Source)

Practical shortlist for SOC labs and small teams. Pick a few, learn them well.

## SIEM / Logs
- **Wazuh** (https://wazuh.com/) - open-source SIEM/XDR platform (agents + rules + dashboards). Good for lab + small org.
- **Elastic Stack** (https://www.elastic.co/elastic-stack) - search/visualize logs; needs tuning.
- **Graylog Open** (https://graylog.org/products/source-available/) - central log management/search.

## Endpoint / Host
- **Sysmon** (https://learn.microsoft.com/sysinternals/downloads/sysmon) - Windows telemetry (free). Pair with SIEM.
- **Osquery** (https://osquery.io/) - endpoint visibility via SQL.
- **Velociraptor** (https://docs.velociraptor.app/) - DFIR/endpoint collection at scale.

## Network / Detection
- **Wireshark** (https://www.wireshark.org/) - packet analysis.
- **Zeek** (https://zeek.org/) - network telemetry.
- **Suricata** (https://suricata.io/) - IDS/IPS + NSM.

## Threat Intel / IR
- **MISP** (https://www.misp-project.org/) - threat intel sharing/platform.
- **TheHive** (https://thehive-project.org/) - incident/case management.
- **OpenCTI** (https://filigran.io/solutions/open-cti/) - threat intel knowledge platform.

## How I’d pick for a home SOC lab
1. Start with logs: Sysmon/Windows logs + Wazuh or Elastic.
2. Add one network source: Zeek or Suricata.
3. Add case notes: TheHive (or even a structured ticket template).
4. Only then add automation.

## Safety / legal
Use only on systems/data you own or have permission to test. No malware/exploitation tools.

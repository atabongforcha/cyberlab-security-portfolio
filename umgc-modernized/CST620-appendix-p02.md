# Malicious Network Activity Detection and Response
CST 620 – Project 2 | Atabong Romanus Forcha | Modernized portfolio edition, December 2026

## Executive recommendation
A fictional consortium of banks reports two security concerns: compromised files and degraded or unavailable online banking services. Deploy layered integrity monitoring and network detection, correlate telemetry in a SIEM and establish distinct incident-response playbooks for file tampering and denial of service (DoS). The report is structured for a bank SOC and a simulated FS-ISAC-style sharing bulletin. It does not assert that a real bank experienced an incident.

The original report used Wireshark, Snort, network diagrams and false-positive/negative analysis. Retain packet-analysis skills but address the scenario with explicit hypotheses, evidence and decisions. Netstat is a local connection-inspection utility, not a service on port 15. DNS uses UDP and TCP in common deployments; UDP has a checksum but does not guarantee delivery or ordering. A Wireshark color denotes a configured display rule, not proof of an attack.

## Detection architecture
| Data source / layer | Telemetry and purpose |
|---|---|
| Internet edge | CDN/WAF and DDoS provider: request rate, source distribution, blocked requests, service health. |
| Network perimeter | Firewall flow records, Suricata EVE JSON or Zeek connection logs: permitted/denied flows, byte rates, protocol anomalies. |
| Bank application zone | Reverse proxy, authentication, transaction service and database audit logs: latency, status codes, change/audit events. |
| Endpoint zone | Wazuh file integrity monitoring (FIM), Windows Security events and host health: path/hash changes, identity and process context. |
| Analytics zone | Splunk01 or Sentinel ingests normalized UTC events; SIEM correlation links identities, hostnames and change tickets. |
| Response boundary | SOC triage → incident commander → authorized network/endpoint owner → evidence archive and recovery validation. |

Segment internet, application, data and management zones; deny unnecessary cross-zone traffic. Store telemetry in restricted, append-resistant storage and retain evidence according to approved policy. Synchronize clocks and record the source timezone. TLS traffic visibility requires endpoint/application metadata or appropriately authorized inspection; do not assume a network IDS can inspect encrypted payloads.

## Detection engineering and validation design
| Detection | Signal and analytic | Action / ATT&CK |
|---|---|---|
| D-01 File integrity | FIM sees a change to an approved monitored file; correlate hash, process, user and change ticket. | Validate authorization, preserve evidence; possible T1565 Data Manipulation, including stored data where appropriate. |
| D-02 Availability | Rising connections/bytes at edge and rising error rate or p95 latency; compare to baseline and maintenance. | Escalate to edge owner only after correlation; possible T1498 Network DoS or T1499 Endpoint DoS. |
| D-03 Authentication context | DC01 4625 failures followed by 4740 lockout, with targeted account and source. | Investigate credential attacks or stale service credentials; potential T1110 Brute Force, not conclusive. |
| D-04 Sensor failure | Expected telemetry absent beyond 5 minutes; compare ingestion and system health. | Restore collection, open coverage-gap ticket; distinguish loss of visibility from lack of attacks. |

Example normalized Splunk search for D-02 (synthetic field names; configure extractors first): index=bank_lab sourcetype=proxy | bin _time span=1m | stats count as requests count(eval(status>=500)) as errors perc95(latency_ms) as p95_ms by _time host | eval error_pct=round(100*errors/requests,2) | where requests>=100 AND (error_pct>=5 OR p95_ms>=1000). Thresholds are provisional lab values. A production alert should use seasonal baselines, minimum sample size and independent network telemetry. A high rate alone can be legitimate traffic.

For D-01, match normalized Wazuh FIM records from monitored paths against approved change windows; avoid blanket exclusions. A legitimate update without a change record still warrants verification. Store both false positives and false negatives. Calculate precision = TP/(TP+FP), recall = TP/(TP+FN), and report sample sizes. Do not calculate rates when denominators are zero.

## Incident response and simulated sharing bulletin
| Phase | Compromised file | Availability disruption |
|---|---|---|
| Triage | Compare hash to known-good copy; capture identity, timestamp, affected path and authorized change record. | Correlate edge flow, availability probes and app latency; distinguish ISP outage, application failure and abnormal traffic. |
| Contain | Isolate affected test workload through approved control; preserve snapshots; restrict compromised identity if confirmed. | Coordinate authorized WAF/rate-limit or upstream provider mitigation; preserve legitimate customer access. |
| Eradicate | Investigate root cause, rebuild from trusted signed artifact, rotate credentials if warranted. | Remove misconfiguration, tune protection, validate capacity and rate-limit policy. |
| Recover | Restore verified file, compare hash, monitor integrity and scoped access. | Confirm service health, p95 latency and error rates return to baseline; roll back ineffective changes. |

Simulated FS-ISAC-style bulletin (for course portfolio only; issuer: fictional consortium SOC; date: December 26, 2026; audience: participating bank security teams). Issue: unexpected file integrity changes and online banking availability degradation. Impact: possible data integrity loss and customer transaction delays. Recommended actions: verify critical file hashes against an approved baseline; investigate unexplained modifications; review rate and error telemetry; contact authorized upstream mitigation providers when indicated; report sanitized indicators and known-good attributes through approved sharing channels. No attribution, real indicators, or actual notification is claimed. Use designated internal incident contacts, not historical personal contact information.

## Authorized home-lab validation
Use DC01, WIN11-CLIENT01, Wazuh SIEM01 and SPLUNK01; optional isolated Ubuntu proxy and passive Suricata sensor. Use only synthetic logs or benign, low-volume requests on an owned private network. Do not launch floods, scan third-party systems, or use real banking data.

| Test ID | Procedure | Expected evidence |
|---|---|---|
| P2-T01 | Edit a designated harmless test file in a monitored directory. | FIM change, old/new hash, host, time; analyst records disposition. |
| P2-T02 | Make an approved test-file update and attach a change-ticket ID. | Correctly labeled benign case; no unnecessary escalation. |
| P2-T03 | Ingest synthetic proxy/flow records for a service degradation scenario. | Correlated D-02 alert; no live traffic flood. |
| P2-T04 | Ingest normal and busy-but-healthy proxy telemetry. | No D-02 alert for legitimate baseline samples. |
| P2-T05 | Use your existing lab lockout evidence or synthetic 4625/4740 records. | D-03 correlation with correct identity and timeline. |
| P2-T06 | Pause a test collector briefly during maintenance. | D-04 visibility-gap alert, restoration confirmed. |

Target ≥ 90% precision and recall on a documented, labeled sample; target detection latency ≤ 5 minutes for seeded cases. Capture log excerpts, search version, time range, screenshots, expected/actual result and remediation. True production performance cannot be inferred from synthetic results. Map SI-4, AU-6, IR-4, CP-2, CP-10 and CSF Detect/Respond/Recover to this evidence. All tests remain pending.

## References
- NIST. (2025). SP 800-61 Rev. 3, Incident Response Recommendations and Considerations for Cybersecurity Risk Management. https://csrc.nist.gov/pubs/sp/800/61/r3/final
- NIST. SP 800-53 Rev. 5. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- MITRE ATT&CK. Network Denial of Service, T1498. https://attack.mitre.org/techniques/T1498/
- MITRE ATT&CK. Endpoint Denial of Service, T1499. https://attack.mitre.org/techniques/T1499/
- MITRE ATT&CK. Enterprise techniques. https://attack.mitre.org/
- NIST. Cybersecurity Framework FAQs (CSF 2.0). https://www.nist.gov/cyberframework/faqs

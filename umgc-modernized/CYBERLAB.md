# CyberLab modernization roadmap

Current lab context is user-reported, not independently inspected in this workspace.

```mermaid
flowchart LR
 subgraph VM["Private VMware lab — verify isolation"]
   D["DC01: Windows Server / AD"] --> S["SPLUNK01"]
   W["WIN11-CLIENT01"] --> S
   W --> Z["SIEM01: Wazuh"]
   D --> Z
   X["Dedicated isolated test segment"] -.-> S
 end
 A["Synthetic event fixtures"] --> S
 S --> E["Redacted evidence / case studies"]
 Z --> E
 C["Optional cloud sandbox (not connected)"] -.-> E
```

No live network, VMs or cloud accounts were accessible. The diagram is a proposed logical view; actual VM configuration must be checked.

| Sequence | Projects | Validation path / gate |
| --- | --- | --- |
| 1 | CST620-P02, CST610-P01 | Confirm lab isolation / time sync and agent connectivity; verify file integrity and auth correlation in dedicated test data. |
| 2 | CST610-P02/P03, CST630-P01/P02 | Inventory permitted nodes, read-only baseline, risk register, positive/negative network-policy check; approve scoped change. |
| 3 | CST610-P06, CST640-P01–P04, CYB670-P02 | Synthetic evidence acquisition, custody, hash and timeline; do not image real devices. |
| 4 | CST620-P03/P04, CYB670-P03 | Threat model, test policy gates, artifact evidence, conceptual cloud backup/rollback; verify cost/budget if a sandbox is later used. |
| 5 | CST620-P01/P05, CST630-P03–P05, CST610-P04/P05 | Document policy, review architecture, vendor requirements, DLP and crypto agility; stage tests with synthetic data. |
| 6 | CBR600-P01–P07, CYB670-P01/P04 | Conduct mock risk reviews, leadership brief, tabletop and after-action review; record review outcome. |

Kali and Metasploitable should remain isolated from personal or office networks. No intrusive activity is required to validate the supplied offline fixture and integrity tests.

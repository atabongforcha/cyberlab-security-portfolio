# Malicious network activity detection and response

**Academic origin:** UMGC (formerly UMUC), CST620 Project 2 · Prevention of Cyber Attack Methodologies  
**Portfolio domain:** Threat detection & intelligence  
**Status:** Offline reference tests passed; live lab pending  
**Modernization date:** December 26, 2026

## Executive summary

Banking network availability and integrity threats; IDS/IPS and packet analysis. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Layer file integrity monitoring, availability signals, authentication correlation and telemetry-gap monitoring; define thresholds as provisional and separate scenarios.

## Architecture and engineering approach

Splunk, Wazuh, synthetic events; prior reference kit. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Threat detection & intelligence requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| MITRE ATT&CK; SP 800-61 Rev. 3; CIS Controls | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CST620-P02-T01  
**Expected result:** Reproduce offline positive and negative fixture tests; in live lab record FIM, SIEM search matches, latency and telemetry health.  
**Actual result:** See linked offline kit; no live validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Prevention of Cyber Attack Methodologies (CST620); project folder 2.
- Source anchors: Malicious Network Activity Report_.docx.
- Review scope: Source read; offline kit included; live validation pending.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CBR600-P04](CBR600-P04-healthcare-threat-research.md)

[Standards reference map](REFERENCES.md).
See [expanded modernization](CST620-appendix-p02.md).

See [existing implementation and validation kit](CST620-P02-lab-guide.md); all live tests pending.


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CST620-P02-T01 |
| Objective | Malicious network activity detection and response |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Splunk, Wazuh, synthetic events; prior reference kit |
| Expected outcome | Reproduce offline positive and negative fixture tests; in live lab record FIM, SIEM search matches, latency and telemetry health. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

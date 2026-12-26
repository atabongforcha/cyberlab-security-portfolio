# Coordinated DFIR and information-sharing architecture

**Academic origin:** UMGC (formerly UMUC), CYB670 Project 2 · Capstone in Cybersecurity  
**Portfolio domain:** Incident response & resilience  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Group forensic incident, sharing and response planning. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Design multi-team investigation, evidence manifest, incident classification, sanitized intelligence sharing and ownership/SLAs; keep attribution provisional.

## Architecture and engineering approach

Mock SIEM evidence packet, incident case timeline, RACI. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Incident response & resilience requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| SP 800-61 Rev. 3; SP 800-86; MITRE ATT&CK | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CYB670-P02-T01  
**Expected result:** Two fictional responders exchange minimal approved data, verify digest and preserve timestamp; no confidential details leak.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Capstone in Cybersecurity (CYB670); project folder 2.
- Source anchors: Deliverables/Final Forensic Report.docx; incident response plan; SLA.
- Review scope: Group forensic report reviewed; original teammates and results not republished.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CBR600-P07](CBR600-P07-cross-functional-incident-leadership.md); [CST610-P04](CST610-P04-financial-incident-risk.md); [CST630-P02](CST630-P02-byod-incident-response.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CYB670-P02-T01 |
| Objective | Coordinated DFIR and information-sharing architecture |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Mock SIEM evidence packet, incident case timeline, RACI |
| Expected outcome | Two fictional responders exchange minimal approved data, verify digest and preserve timestamp; no confidential details leak. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

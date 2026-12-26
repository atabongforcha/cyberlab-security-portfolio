# Financial-sector cyber risk and coordinated response

**Academic origin:** UMGC (formerly UMUC), CST610 Project 4 · Cyberspace and Cybersecurity Foundations  
**Portfolio domain:** Incident response & resilience  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Financial institution attack scenario with group SAR and after-action reporting. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Design defense-in-depth for online transactions, segmented administrative access, fraud telemetry and escalation coordination across business, SOC and legal.

## Architecture and engineering approach

Splunk synthetic auth and transaction events; tabletop SAR/AAR. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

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
| SP 800-61 Rev. 3; CSF 2.0; SP 800-53 IR/AU | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CST610-P04-T01  
**Expected result:** Simulated abnormal access triggers triage and authorized containment decision; clean traffic does not; recovery sign-off recorded.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Cyberspace and Cybersecurity Foundations (CST610); project folder 4.
- Source anchors: CYB610 Project 4/Deliverables/AAR.docx; SAR.docx; Financial Dept.doc.
- Review scope: Group archive basis; legacy individual file only partially readable.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CBR600-P07](CBR600-P07-cross-functional-incident-leadership.md); [CST630-P02](CST630-P02-byod-incident-response.md); [CYB670-P02](CYB670-P02-cross-border-dfir.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CST610-P04-T01 |
| Objective | Financial-sector cyber risk and coordinated response |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Splunk synthetic auth and transaction events; tabletop SAR/AAR |
| Expected outcome | Simulated abnormal access triggers triage and authorized containment decision; clean traffic does not; recovery sign-off recorded. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

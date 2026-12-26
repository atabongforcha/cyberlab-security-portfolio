# SOC workforce and capacity planning

**Academic origin:** UMGC (formerly UMUC), CBR600 Project 5 · Communicating, Problem Solving, and Leading in Cybersecurity  
**Portfolio domain:** Governance & leadership  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Quantitative workforce composition analysis intended for strategic leadership. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Use synthetic team roles and workload volumes to size coverage; track queues, staffing gaps, skills development and on-call resiliency without individual demographic scoring.

## Architecture and engineering approach

Synthetic staffing matrix, coverage calculation, workload and capacity assumptions. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Governance & leadership requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| CSF 2.0 Govern; NICE workforce framework | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CBR600-P05-T01  
**Expected result:** Reconcile total hours, handling capacity and demand; stress-test absence or incident surge; exclude sensitive personal attributes.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Communicating, Problem Solving, and Leading in Cybersecurity (CBR600); project folder 5.
- Source anchors: Workforce_Composition_Analysis.xlsx; P5_Transcript.pdf.
- Review scope: Transcript read; no original personnel dataset published.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CBR600-P01](CBR600-P01-security-leadership-profile.md); [CBR600-P02](CBR600-P02-security-strategy-research.md); [CBR600-P03](CBR600-P03-executive-communication.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CBR600-P05-T01 |
| Objective | SOC workforce and capacity planning |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Synthetic staffing matrix, coverage calculation, workload and capacity assumptions |
| Expected outcome | Reconcile total hours, handling capacity and demand; stress-test absence or incident surge; exclude sensitive personal attributes. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

# Healthcare Zero Trust identity architecture

**Academic origin:** UMGC (formerly UMUC), CST610 Project 1 · Cyberspace and Cybersecurity Foundations  
**Portfolio domain:** Security architecture & IAM  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Assessment of hypothetical hospital information infrastructure, mission systems and access controls. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Map assets and trust boundaries; require MFA, least privilege, separate admin identities, access lifecycle and audited policy decision points.

## Architecture and engineering approach

DC01 / WIN11-CLIENT01; role matrix; Splunk authentication logs. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Security architecture & IAM requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| NIST SP 800-207; SP 800-53 AC/IA/AU; CIS Controls | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CST610-P01-T01  
**Expected result:** Approved test role permitted; unmatched role denied; disabled lab identity loses access; audit record shows outcome.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Cyberspace and Cybersecurity Foundations (CST610); project folder 1.
- Source anchors: Executive Summary.docx.
- Review scope: Read academic executive summary; fictional hospital.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CST610-P05](CST610-P05-crypto-agility.md); [CST620-P01](CST620-P01-enterprise-key-management.md); [CST630-P01](CST630-P01-network-security-assessment.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CST610-P01-T01 |
| Objective | Healthcare Zero Trust identity architecture |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | DC01 / WIN11-CLIENT01; role matrix; Splunk authentication logs |
| Expected outcome | Approved test role permitted; unmatched role denied; disabled lab identity loses access; audit record shows outcome. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

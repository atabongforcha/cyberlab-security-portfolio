# Executive cyber crisis simulation and sector risk management

**Academic origin:** UMGC (formerly UMUC), CYB670 Project 4 · Capstone in Cybersecurity  
**Portfolio domain:** Governance & leadership  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Capstone telecommunications business simulation with risk, operational health, recovery and lessons learned. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Build fictional critical-service crisis exercise and executive dashboard; evaluate decisions against service health, customer impact, risk appetite and recovery readiness.

## Architecture and engineering approach

Scenario injects, decision log, recovery metrics and lessons register. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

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
| CSF 2.0 Govern/Respond/Recover; SP 800-61 Rev. 3 | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CYB670-P04-T01  
**Expected result:** Tabletop tracks decisions and assumptions, prioritizes service recovery and assigns remedial owners/dates; no fabricated historical scores.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Capstone in Cybersecurity (CYB670); project folder 4.
- Source anchors: After Action Report (AAR).docx; Cyber Operations and Risk Management Briefing; Risk Threat Matrix.
- Review scope: Group simulation AAR reviewed; no real telecommunications incident or employer work claimed.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CBR600-P01](CBR600-P01-security-leadership-profile.md); [CBR600-P02](CBR600-P02-security-strategy-research.md); [CBR600-P03](CBR600-P03-executive-communication.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CYB670-P04-T01 |
| Objective | Executive cyber crisis simulation and sector risk management |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Scenario injects, decision log, recovery metrics and lessons register |
| Expected outcome | Tabletop tracks decisions and assumptions, prioritizes service recovery and assigns remedial owners/dates; no fabricated historical scores. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

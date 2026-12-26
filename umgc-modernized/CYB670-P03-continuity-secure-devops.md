# Business continuity and resilient secure SDLC

**Academic origin:** UMGC (formerly UMUC), CYB670 Project 3 · Capstone in Cybersecurity  
**Portfolio domain:** Cloud security & DevSecOps  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Group continuity plan, cyber operations briefing and software lifecycle assessment. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Design secure delivery with resilience targets, tested backups/restore, dependency failure handling, staged release and incident communications.

## Architecture and engineering approach

Mock cloud dependency graph; offline recovery drill; CI rubric. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Cloud security & DevSecOps requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| SP 800-53 CP/SA; SP 800-218; CSF 2.0 Recover | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CYB670-P03-T01  
**Expected result:** Set explicit RTO/RPO targets; tabletop validates recovery order and logs measured/unknown results; gated deployment rollback exercised later.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Capstone in Cybersecurity (CYB670); project folder 3.
- Source anchors: Final Deliverables/Business Continuity Plan.docx; SDLC assessment; matrix; situation reports.
- Review scope: Group plan reviewed, targets proposed not measured.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CST620-P04](CST620-P04-secure-cloud-sdlc.md)

[Standards reference map](REFERENCES.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CYB670-P03-T01 |
| Objective | Business continuity and resilient secure SDLC |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Mock cloud dependency graph; offline recovery drill; CI rubric |
| Expected outcome | Set explicit RTO/RPO targets; tabletop validates recovery order and logs measured/unknown results; gated deployment rollback exercised later. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

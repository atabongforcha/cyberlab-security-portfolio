# Vendor security and software supply-chain assurance

**Academic origin:** UMGC (formerly UMUC), CST620 Project 5 · Prevention of Cyber Attack Methodologies  
**Portfolio domain:** Governance & risk  
**Status:** Modernized design; validation pending  
**Modernization date:** December 26, 2026

## Executive summary

Database security-product procurement; Common Criteria and acquisition requirements. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Define testable vendor requirements for secure development, SBOM, vulnerability disclosure, signed updates, access logging, incident notification and exit.

## Architecture and engineering approach

Mock vendor evidence scorecard and contract security annex. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["Governance & risk requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| SP 800-161 Rev. 1; SP 800-218; CSF 2.0 Govern | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CST620-P05-T01  
**Expected result:** Reviewer rejects a vendor with missing critical evidence; exceptions require named approver, compensation and expiry.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Prevention of Cyber Attack Methodologies (CST620); project folder 5.
- Source anchors: VENDOR SECURITY STANDARDS REQUIREMENTS (teammate-labeled source; name withheld).docx.
- Review scope: Source is teammate-labeled; themes only, no ownership claim; earlier modernization appended.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CYB670-P01](CYB670-P01-international-security-governance.md)

[Standards reference map](REFERENCES.md).
See [expanded modernization](CST620-appendix-p05.md).


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CST620-P05-T01 |
| Objective | Vendor security and software supply-chain assurance |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Mock vendor evidence scorecard and contract security annex |
| Expected outcome | Reviewer rejects a vendor with missing critical evidence; exceptions require named approver, compensation and expiry. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

# Forensic acquisition and integrity verification

**Academic origin:** UMGC (formerly UMUC), CST640 Project 2 · Digital Forensics Technology and Practices  
**Portfolio domain:** DFIR  
**Status:** Modernized design; generic offline integrity demo passed; live acquisition pending  
**Modernization date:** December 26, 2026

## Executive summary

Disk image acquisition and validation lab resources. This portfolio redesign applies a senior engineering and security architecture approach to a fictional or isolated scenario.

**Recommended decision:** Create a synthetic file corpus and immutable acquisition copy with SHA-256; document tool/version, source, destination and verification; never image a real device without authority.

## Architecture and engineering approach

Python offline integrity demo; approved imaging tool proposed. Identify assets and trust boundaries, assign a control and accountable owner, and capture evidence rather than assuming a control works.

```mermaid
flowchart LR
  A["DFIR requirements"] --> B["Risk and trust-boundary review"]
  B --> C["Proposed controls and artifacts"]
  C --> D["Authorized test and evidence"]
  D --> E["Review and remediation"]
  E -.-> B
```

This is a decision/evidence workflow, not a deployed network topology. For production use, first resolve system-specific requirements, architecture, owners, data handling and operational constraints.

## Control and assurance mapping

| Design reference | Engineering application |
| --- | --- |
| SP 800-86; SP 800-53 AU/SI | Risk-based control selection and acceptance criteria; verify exact requirements in applicable context. |
| Evidence traceability | Record UTC time, tool/version, scoped asset, expected vs actual result, and reviewer disposition. |
| Operational risk | Approve scope, preserve prior configuration, establish rollback and track exceptions to expiry. |

## Implementation backlog

1. Scope the approved fictional or isolated environment and document the baseline, dependencies and owner.
2. Build the design artifact(s) listed above using synthetic data; choose a least-privileged test identity.
3. Obtain review before changing the lab; perform positive and negative tests from the acceptance criterion.
4. Record redacted evidence, compare against the expected outcome and open remediation items for failures.
5. Repeat after remediation; document any residual risk before changing the project status.

## Acceptance criterion and evidence plan

**Test ID:** CST640-P02-T01  
**Expected result:** Mismatched hash triggers failure; verified clean copy matches; no original modified.  
**Actual result:** Pending project-specific validation.  
**Evidence:** timestamped sanitized logs, test manifest, architecture decision record or screenshot; no real credentials, client data, or private IP information.  
**Measurement:** report pass/fail and the scope/limitations; publish real measurements only after review.

## Academic provenance and limits

- Original academic archive: Digital Forensics Technology and Practices (CST640); project folder 2.
- Source anchors: Laboratory Work/Windows tool for acquiring images.docx; lab instructions.
- Review scope: Lab instructions and tool reference reviewed; no final lab results found.
- This is an independent portfolio redesign. No claim of employer implementation, real incident involvement, official approval, or sole authorship of group work. Original submissions and licensed materials are intentionally excluded.

Related case studies: [CST610-P06](CST610-P06-forensic-triage.md); [CST640-P01](CST640-P01-forensic-readiness.md); [CST640-P03](CST640-P03-mobile-dfir.md)

[Standards reference map](REFERENCES.md).

Run the [offline integrity demo](CST640-evidence-integrity-guide.md) on synthetic bytes only.


## Validation worksheet

| Field | Record |
| --- | --- |
| Test | CST640-P02-T01 |
| Objective | Forensic acquisition and integrity verification |
| Scope | Synthetic case or approved isolated CyberLab only |
| Proposed tooling/artifact | Python offline integrity demo; approved imaging tool proposed |
| Expected outcome | Mismatched hash triggers failure; verified clean copy matches; no original modified. |
| Observed output | Not recorded |
| Result | PENDING |
| Evidence reference | Pending |
| Tool/version and UTC time | Pending |
| Reviewer / decision owner | Pending |
| Follow-up | Open |

Before execution: record explicit authorization, backup/rollback, test assets, baseline and change owner. For a design review rather than a live system, record reviewer evidence and decision instead of implying an implementation. Do not modify a production environment or publish real credentials, identifiers, customer data, or unredacted logs.

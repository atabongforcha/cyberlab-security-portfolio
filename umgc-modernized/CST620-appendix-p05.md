# Vendor Security and Software Supply Chain Assurance
CST 620 – Project 5 | Atabong Romanus Forcha | Modernized portfolio edition, December 2026

## Executive recommendation
A fictional healthcare procurement team is selecting a database security product that will protect sensitive healthcare records. Establish security requirements in the solicitation, validate evidence before award, and monitor the supplier throughout the contract. Retain the original project’s Common Criteria (CC) concepts but add modern software composition transparency, vulnerability management, signed updates, incident notification, cloud/data access governance and exit requirements.

The original instructor requested explicit numbered requirements rather than general explanations. Accordingly, the two requirement sections below use testable “shall” statements. They are proposed contractual security requirements, not claims that any vendor meets them. Procurement, privacy and legal teams must tailor them for actual regulatory obligations and risk appetite. Require a business associate agreement where applicable; avoid claiming HIPAA certification from a security report.

## Evaluation approach
A Common Criteria Protection Profile identifies a category's security needs; a Security Target describes a specific Target of Evaluation (TOE). Evaluation assurance requirements relate to the strength of the evaluation evidence, not a universal measure of product resistance to every threat. Use CC:2022 where applicable and check the evaluated version, scope, configuration, certification status, and relevant PP/ST. A higher Evaluation Assurance Level alone is not proof of greater suitability.

Apply NIST SP 800-161 Rev. 1 to governance and lifecycle supplier risk, NIST SP 800-218 to software producer practices, and SLSA to build provenance. Evaluate independent evidence alongside actual product configuration and vulnerability status. Use a software bill of materials (SBOM) in SPDX or CycloneDX format; it is an inventory, not proof that all dependencies are safe.

## 3.1 National, international and industry standards compliance
| ID | The supplier shall… | Acceptance evidence |
|---|---|---|
| VR-01 | Provide a current security assessment and describe scope, product version, assessed configuration, exclusions and findings. If claiming CC evaluation, provide certificate and ST/PP details. | Verified assessment or CC listing; scope matches proposal. |
| VR-02 | Provide a documented secure development process mapped to applicable NIST SSDF practices; describe review, testing, remediation and release controls. | Process mapping, sample sanitized CI/security evidence. |
| VR-03 | Deliver a machine-readable SBOM for each release, including component identities, versions and dependency relationships. | Parseable SPDX/CycloneDX tied to release digest; sample reconciliation. |
| VR-04 | Sign update artifacts and provide verifiable build provenance linked to the released digest; document signing and key lifecycle. | Consumer verification succeeds; tampered artifact is rejected. |
| VR-05 | Enforce least privilege, distinct administrator/service roles, privileged MFA and auditable access to protected records. | Role matrix and positive/negative functional tests. |
| VR-06 | Encrypt protected records in transit and at rest, disclose key custody and validated module scope when required. | Architecture, crypto config and applicable FIPS validation evidence. |
| VR-07 | Identify relevant subcontractors and data-processing locations; obtain written approval before material change, with contractual security obligations flowed down. | Supplier register and contract terms. |
| VR-08 | Provide a data return/deletion plan, including backups, access revocation, retention exceptions and written confirmation at offboarding. | Tested export and documented deletion/retention process. |

## 3.2 Security performance measurement and monitoring
| ID | The supplier shall… | Acceptance evidence |
|---|---|---|
| VR-09 | Maintain a documented vulnerability disclosure channel and remediation process; notify customer of credible material exposures. | Disclosure policy, contact path, example advisory and tracking record. |
| VR-10 | Provide a risk-based patch SLA: proposed mitigations for actively exploited critical issues within 72 h, permanent remediation within 15 days or documented exception; high risk within 30 days. | Patch metrics, severity/exploitation rationale and exception approvals. |
| VR-11 | Notify designated customer contacts of a confirmed security incident affecting their data or service within 24 h of confirmation (proposed contractual target); provide updates and RCA. | Contract language and tabletop notification record. |
| VR-12 | Provide centralized security audit export with time, actor, event, object and result; support integrity protection and access restrictions. | Sample log, integration test and retention configuration. |
| VR-13 | Test continuity and recovery at least annually; provide measured restore results against agreed proposed RTO 4 h and RPO 24 h. | Sanitized exercise and gap closure report. |
| VR-14 | Provide quarterly metrics covering outstanding critical/high issues, patch timeliness, SBOM coverage, update verification and incident notifications. | Quarterly scorecard with counts, denominators and issue owners. |

The proposal deliberately separates what the supplier must deliver from how it implements controls. Additional requirements may be necessary based on product type, federal procurement applicability, actual contract and risk assessment.

## Procurement decision rubric
Score each domain 0 (absent), 1 (asserted only), 2 (partial evidence), 3 (satisfactory evidence), 4 (independently validated). Weighted score = sum(weight × score/4). The sample weights and threshold are design assumptions.

| Domain | Weight | Mandatory checks |
|---|---:|---|
| Product security and assurance | 25% | VR-01, 05, 06 |
| Secure development and artifacts | 25% | VR-02, 03, 04 |
| Operational security and incident response | 25% | VR-09, 10, 11, 12, 14 |
| Resilience and exit | 15% | VR-08, 13 |
| Subcontractor / data governance | 10% | VR-07 |

Approve only if score ≥ 80/100 AND all mandatory criteria pass. Any unverified material criterion is a decision gap, not a pass; missing signed updates, unacceptable data access or inability to recover are blockers regardless of score. Business risk owner approves time-limited exceptions with compensating measures; never waive legal obligations. Re-evaluate at least annually and after material changes.

## Implementation and validation exercise
Use a simulated supplier product and evidence packet, not a real procurement. Create a sample SBOM from a benign demonstration image with Syft or equivalent, scan dependencies with Trivy, pin the digest and use Cosign verification on a signed test artifact. Create a mock supplier questionnaire, change advisory, incident tabletop notification and restore test. Do not run untrusted binaries from the original archive. Keep all evidence synthetic.

| Test ID | Procedure | Expected acceptance evidence |
|---|---|---|
| P5-T01 | Review simulated CC certificate/ST scope against stated release. | Match or explicit evidence gap; no unverified certification claim. |
| P5-T02 | Parse SBOM and reconcile sample components against known dependencies. | Machine-readable and tied to correct artifact digest. |
| P5-T03 | Verify signed artifact; submit tampered test artifact to same gate. | Valid artifact accepted; tampered one rejected. |
| P5-T04 | Score a mock supplier with one missing mandatory requirement. | Procurement decision blocked even if weighted score exceeds 80. |
| P5-T05 | Run tabletop incident and patch notification with mock timestamps. | SLA measured against proposed targets and corrective action assigned. |
| P5-T06 | Export and restore synthetic database; document backup/exit pathway. | Data hash matches, measured RTO/RPO, revocation checklist. |

Evidence status: pending for every test. Track missing artifacts, date received, owner, pass/fail, risk, corrective action and due date in the shared register. Map requirements to SP 800-53 SA-4, SA-9, SR-3, SR-4, SR-6, SR-8, SR-11, SI-2, SI-7, IR-6 and CP-10. Under CSF Govern, supplier risk decisions have named accountable owners; Identify inventory/dependencies; Protect signed updates and access; Detect monitored changes; Respond notify and remediate; Recover restore and exit.

## References
- Common Criteria Recognition Arrangement. CC:2022 publications. https://www.commoncriteriaportal.org/cc/index.cfm
- NIST. SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations. https://csrc.nist.gov/pubs/sp/800/161/r1/final
- NIST. (2022). SP 800-218, SSDF v1.1. https://csrc.nist.gov/pubs/sp/800/218/final
- NIST. SP 800-53 Rev. 5, Release 5.2.0. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- SLSA. Specification v1.2, About SLSA. https://slsa.dev/spec/v1.2/about

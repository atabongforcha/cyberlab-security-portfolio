# Secure Cloud Software Development Life Cycle
CST 620 – Project 4 | Atabong Romanus Forcha | Modernized portfolio edition, December 2026

## Executive recommendation
A fictional human resources company is migrating employee applications and data into a cloud service. Recommend an incremental migration using Agile delivery with embedded security engineering and auditable DevSecOps controls. The original group assignment included a cloud HR architecture and individual sections 7.0–7.5 (life cycle plans). This independent modernization expands that contribution into an end-to-end proposal without claiming ownership of the original team's work.

Assume the HR application manages synthetic employee profiles, payroll metadata and employment documents. Migration must preserve confidentiality, integrity, availability and tenant isolation. No real personnel or payroll data may enter lower environments. Prefer managed services where they reduce operational burden; define shared responsibility, applicable data residency/retention requirements, and service availability goals before production.

## Architecture and migration choice
| Layer / interface | Proposed security architecture |
|---|---|
| User → app | Corporate identity provider, phishing-resistant MFA for administrators, conditional access and role-based access; WAF/TLS edge. |
| Runtime | AWS private application services or managed containers with restricted network egress; AWS EKS is an optional lab extension, not a prerequisite. |
| Data | Managed private relational database, encrypted object store and backups via KMS customer-managed keys; secrets in Secrets Manager. |
| Delivery | Protected GitLab branch → isolated runner → security testing → signed digest-pinned image → approved deploy → smoke tests. |
| Identity | GitLab OIDC federation to short-lived AWS deployment role scoped to environment; workload roles instead of long-lived access keys. |
| Observability | CloudTrail, GuardDuty, application/security logs → centralized archive and SIEM; alert on policy drift or deployment anomalies. |

A managed cloud HR platform may reduce maintenance but constrains customization and evidence access; IaaS offers control but increases patch responsibility. Select managed app/database services for a new prototype and evaluate migration compatibility with existing Hadoop analytics if still required. Do not migrate the legacy Hadoop stack simply because it appeared in the original template. Document data exports, interfaces, identity mapping, backups, cutover and rollback. Separate dev/test/prod accounts, artifact permissions and keys; prevent public database access.

## SSDF-integrated engineering lifecycle
Use final NIST SP 800-218 SSDF v1.1 as the reference, not draft v1.2 as a finalized obligation. Map the work to Prepare the Organization (PO), Protect Software (PS), Produce Well-Secured Software (PW), Respond to Vulnerabilities (RV).

| Phase | Mandatory security activity and release evidence |
|---|---|
| 1. Requirements (PO/PW) | Classify HR data; identify business and privacy goals; define threat model, roles, security acceptance criteria and retention. |
| 2. Design (PW) | Review trust boundaries, STRIDE, identity, encryption, failover and abuse cases; document architecture decision records. |
| 3. Build (PS/PW) | Protected branches, peer reviews and pinned dependencies; secret scanning, SAST, SCA and infrastructure-as-code scanning. |
| 4. Test (PW) | Unit tests for authorization and isolation; authenticated DAST in test; image scan; restore rehearsal; synthetic data only. |
| 5. Release (PS/PW) | Generate SBOM, signed artifact and provenance; verify identity/digest at deployment; approve production environment independently. |
| 6. Operate (RV) | Monitor runtime config and incidents; triage vulnerabilities by exposure, exploitation, criticality; assign remediation SLAs and owners. |
| 7. Dispose (PO/RV) | Export required records securely; revoke roles, archive audit evidence, verify data and key dependencies before deletion; document disposition. |

## Pipeline baseline and control gates
A GitLab CI pipeline uses independent stages: verify → build → scan → attest → deploy-test → validate → release. Tool examples are GitLab SAST or Semgrep for source scanning, Gitleaks for secrets, Trivy for dependencies/images, Checkov for Terraform policy, Syft for SBOM, Cosign for identity-bound signing, and OWASP ZAP against the authorized staging service. Pin container images and tool versions to vetted digests; do not copy unknown runner scripts. A scan result does not prove a vulnerability is exploitable or absent.

| Gate ID | Blocking condition | Verifiable release artifact |
|---|---|---|
| SD-01 | Unreviewed merge or failed unit/authorization tests | Merge approvals and test report. |
| SD-02 | Verified secret, exploitable critical vulnerability or unapproved high risk | Scan report and issue disposition; leaked secrets revoked. |
| SD-03 | IaC permits public DB, unrestricted admin path or unencrypted sensitive store | Policy result and corrected Terraform plan. |
| SD-04 | Image digest/signature/provenance missing or invalid | SBOM, digest, signature verification and provenance. |
| SD-05 | Staging DAST high-risk finding or failed restoration/tenant test | DAST, isolation-test and restore reports. |
| SD-06 | No approved deployment identity, release approver or rollback plan | OIDC role evidence, deployment record and rollback test. |

Do not make scanner jobs nonblocking just to pass CI. Record any exception with business impact, compensating measure, risk owner and expiry; restrict exceptions to approved findings, not unsigned artifacts or exposed secrets. Use a signed known-good rollback artifact, migration-safe database strategy and verified backup restore to prevent destructive rollbacks.

## Threat and compliance evidence
| Threat | Treatment / illustrative mapping |
|---|---|
| Compromised CI identity or poisoned runner | Short-lived OIDC, isolated ephemeral runner, protect variables and branches; AC-6, IA-5, SA-15. |
| Dependency or artifact tampering | SBOM, trusted build and verified signing/provenance; SI-7, SR-4, SR-11; SLSA build track. |
| Cloud misconfiguration or secret exposure | IaC policy gates, managed secret storage, runtime drift alerts; CM-6, SC-28, SI-4. |
| Cross-tenant HR record disclosure | Row/object authorization and negative application tests; AC-3, AC-6, SC-8. |
| Data loss during migration | Backup, verified restore, reconciliation and rollback; CP-9, CP-10. |

CSF Govern and Identify: assign product owner, security architect, developers and SRE; Protect through SDLC gates; Detect and Respond through telemetry and RV; Recover through tested restoration. Map the project to applicable organizational policy and selected NIST SP 800-53 controls, not an asserted ATO or certification. For an actual HR service, verify applicable privacy, contractual and record retention requirements with stakeholders.

## Lab implementation and acceptance
Use an owned GitLab project, minimal mock HR API and Terraform test infrastructure, preferably with local policy tests first. Use a cost-limited separate cloud account only if needed. Implement a simple two-role API with synthetic records; build a disposable image and deploy to local Docker/authorized staging. Keep sensitive credentials out of source, screenshots and CI logs.

| Test ID | Procedure | Expected evidence |
|---|---|---|
| P4-T01 | Open a merge request with a deliberately failing unit test. | Pipeline blocks merge; passing correction is reviewed. |
| P4-T02 | Add an intentionally invalid test fixture matching secret or IaC policy. | Scan blocks; fixture removed; no actual secret used. |
| P4-T03 | Build approved artifact, produce SBOM/provenance, sign and verify digest before deployment. | Verified artifact and scan output tied to commit. |
| P4-T04 | Submit a modified test artifact or missing signature to verification gate. | Verification fails; deployment prevented. |
| P4-T05 | Test two synthetic HR users and run scoped DAST in staging. | No cross-user data exposure; findings triaged and resolved. |
| P4-T06 | Deploy known-good build, introduce harmless test failure, roll back and verify test record. | Restored health and data integrity; target recovery ≤ 30 minutes. |

Target 100% production-bound artifacts verified, no hard-coded credentials, 100% passing high-risk authorization tests and no unresolved critical release findings. These are proposed policy targets. Record actual CI run ID, commit SHA, artifact digest, report link, test outcome and remediation. All tests remain pending.

## References
- NIST. (2022). SP 800-218, Secure Software Development Framework v1.1. https://csrc.nist.gov/pubs/sp/800/218/final
- NIST. SP 800-53 Rev. 5, Release 5.2.0. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST. (2020). SP 800-207, Zero Trust Architecture. https://csrc.nist.gov/pubs/sp/800/207/final
- SLSA. Specification v1.2, About SLSA. https://slsa.dev/spec/v1.2/about
- OWASP. Top 10 web application security risks. https://owasp.org/projects/top-ten

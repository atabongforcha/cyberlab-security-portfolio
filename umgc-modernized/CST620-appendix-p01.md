# Enterprise Key Management Architecture and Policy
CST 620 – Project 1 | Atabong Romanus Forcha | Modernized portfolio edition, December 2026

## Executive recommendation
Superior Health Care (SHC) is migrating its electronic file interchange (eFi) service to a web-based platform for billing, insurance claims and patient records. Adopt a centrally governed, cloud-native enterprise key management architecture before migrating electronic protected health information (ePHI). The architecture separates key administration from data access, reduces the exposure of plaintext keys and gives the SOC an auditable record of key usage. This is a proposed design using a fictional academic scenario; no SHC infrastructure was accessed.

The original project used classical ciphers, DES/3DES, PKI and CrypTool exercises. Retain these as historical learning artifacts only. For new protection, use authenticated encryption (AES-256-GCM with unique nonces when applied by an approved library), TLS 1.3 where supported, managed key custody and certificate lifecycle automation. A CA signs with its private key; clients verify signatures with the CA public key and validate the trust chain and identity.

## Architecture and trust boundaries
| Component | Proposed design and security decision |
|---|---|
| Public trust boundary | Patient or claims browser → TLS edge/WAF → authenticated API. No ePHI in URLs, analytics or KMS encryption context. |
| Application boundary | Private application services use workload identities and short-lived credentials. Each request enforces tenant and record authorization. |
| Data boundary | Private database, object storage and backups use distinct customer-managed keys by environment and data class. Deny public storage access. |
| Cryptographic boundary | AWS KMS, with HSM-backed service custody; use dedicated HSM only if the risk and contractual requirements justify it. Azure Key Vault/Managed HSM is an alternative. |
| Management boundary | Federated identity, phishing-resistant MFA, time-bound privileged access and separate key-administrator and key-user roles. |
| Audit boundary | KMS/CloudTrail, application and database audit events → centralized, restricted log archive → Splunk/Sentinel. |

Use envelope encryption: a data-encryption key (DEK) encrypts the data; a key-encryption key (KEK) protects the DEK. Store ciphertext and the encrypted DEK together; do not persist the plaintext DEK. For service-managed encryption, use the provider integration rather than custom cryptography. A regional outage requires separately authorized recovery keys and recovery procedures; replication alone is not a restore strategy.

## Enterprise key management policy
| ID | Mandatory proposed requirement | Owner / verification |
|---|---|---|
| KM-01 | Maintain a cryptographic inventory: key ID, purpose, algorithm, owner, environment, cryptoperiod, dependencies and status. | Key custodian; monthly inventory reconciliation. |
| KM-02 | Restrict decrypt permissions to approved workload roles and scoped resources; deny wildcard principals and enforce explicit authorization. | IAM lead; policy review and negative test. |
| KM-03 | Separate key-policy changes, cryptographic use and audit access; require approval for disabling or scheduled deletion. | Security architect; change record and independent approval. |
| KM-04 | Encrypt ePHI and backups at rest and in transit; use validated cryptographic modules where required. | Platform lead; configuration evidence, validation scope. |
| KM-05 | Rotate eligible KEKs on a risk-based schedule (lab target 365 days); re-encrypt or rewrap affected data when compromise requires it. | Key custodian; rotation status and incident exercise. |
| KM-06 | Monitor policy changes, disabled keys, deletion scheduling and abnormal decrypt volume; route high-risk events to SOC. | SOC; alert test and ticket evidence. |
| KM-07 | Test encrypted-backup restores and controlled key recovery quarterly; verify that only authorized recovery identities can decrypt. | Resilience lead; restore report and hash comparison. |
| KM-08 | Inventory RSA/ECC uses, long-lived confidential data and vendor upgrade dependencies; assess ML-KEM and ML-DSA/SLH-DSA compatibility in nonproduction. | Architecture lead; crypto-agility roadmap. |

AWS KMS automatic rotation of eligible customer-managed keys changes key material while retaining old material for existing ciphertext; it does not automatically rotate DEKs or re-encrypt data. Do not delete a key until data retention, dependency discovery, backup decryption and recovery have been verified. If a key is compromised, revoke affected access, contain the workload, determine the affected ciphertext set, rewrap or re-encrypt as appropriate, and review audit evidence.

## Risk analysis and standards mapping
| Risk | Treatment and control reference |
|---|---|
| Excessive key access or compromised workload | Least privilege, conditional key policy, short-lived identity; NIST SP 800-53 AC-6, IA-2, SC-12. |
| Exposure of records or backup media | Envelope encryption, TLS, restricted storage; SC-8, SC-13, SC-28. |
| Key deletion or lockout prevents clinical operations | Recovery approval, restoration rehearsal and break-glass role; CP-9, CP-10. |
| Undetected key policy modification | Central event logging and alerting; AU-2, AU-6, SI-4. |
| Long-term cryptographic obsolescence | Inventory, crypto-agility and phased migration; SP 800-57 and FIPS 203–205. |

Map the program to CSF 2.0: Govern (policy and stewardship), Identify (inventory), Protect (key custody), Detect (audit alerts), Respond (compromise procedure), Recover (key and backup restoration). HIPAA applicability is assumed for the fictional healthcare entity; risk analysis, safeguards, business associate arrangements and legal review are still required. This design is not proof of compliance or a formal assessment.

## Implementation and lab validation
Use a separate AWS sandbox account with a budget alert; never use real patient information. Create a customer-managed symmetric KMS key and an encrypted S3 bucket, block public access, create separate test workload and audit roles, enable CloudTrail, then write a harmless synthetic object using SSE-KMS. Do not store credentials or key material in Git. Restrict IAM changes to the test account and remove resources after preserving sanitized evidence; avoid key deletion until recovery has been tested.

| Test ID | Test procedure | Expected acceptance evidence |
|---|---|---|
| P1-T01 | Upload and retrieve a synthetic record as the authorized role. | Successful read, SSE-KMS metadata and matching SHA-256. |
| P1-T02 | Repeat read with a second role lacking decrypt authorization. | AccessDenied; no plaintext returned; audit event. |
| P1-T03 | Review rotation configuration and use a nonproduction rotation workflow. | Rotation enabled for eligible key; old ciphertext remains readable. |
| P1-T04 | Trigger an approved test policy change and examine the SIEM. | Alert and CloudTrail record within 5 minutes (target). |
| P1-T05 | Restore synthetic backup using designated recovery role. | Hash matches; target RTO ≤ 60 minutes; RPO ≤ 24 hours. |
| P1-T06 | Inspect logs and repository for data/secret leakage. | No plaintext test secrets or sensitive payloads; documented review. |

All results are pending; record observed values, timestamps, evidence files, pass/fail and remediation in the shared evidence register. Success targets: 100% scoped stores encrypted; 100% authorized test reads succeed; all unauthorized test reads denied; zero unapproved key-policy changes. These are proposed acceptance targets, not measured outcomes.

## References
- NIST. (2020). SP 800-57 Part 1 Rev. 5, Recommendation for Key Management. https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
- NIST. (2019). FIPS 140-3, Security Requirements for Cryptographic Modules. https://csrc.nist.gov/pubs/fips/140-3/final
- NIST. (2024). Approved post-quantum FIPS 203, 204 and 205. https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved
- NIST. (2020, updated 2025). SP 800-53 Rev. 5, Release 5.2.0. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- HHS. Summary of the HIPAA Security Rule. https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html
- AWS. Rotate AWS KMS keys. https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html
- AWS. Logging AWS KMS API calls with AWS CloudTrail. https://docs.aws.amazon.com/kms/latest/developerguide/logging-using-cloudtrail.html

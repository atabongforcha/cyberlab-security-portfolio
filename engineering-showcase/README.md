# Engineering showcase: cloud, DevSecOps and AI security

A supplemental implementation reference for the existing [50-project CyberLab roadmap](../ROADMAP.md) and [31 UMGC graduate case studies](../umgc-modernized/README.md). It does not introduce or count additional completed projects.

## Evidence status

- **33/33 local unit tests passed on December 26, 2026** using synthetic fixtures on an isolated Python runtime.
- Separate from the [94 UMGC offline reference checks](../umgc-modernized/VALIDATION-STATUS-2026-12-26.md).
- **Live CyberLab, AWS, Azure and AI runtime acceptance: pending.** No infrastructure was deployed and no actual Terraform plan was generated. The two example templates have not been validated with Terraform or its providers.
- The reference evaluator tests specific expected resource addresses/attributes, not complete cloud security, IaC scanning, exact encryption/key policy, dependency linkage, or all resources/unknowns in a plan. Treat a pass as narrow reference evidence, not a compliance assertion.
- AI metadata in tests is synthetic; production must source identity, labels, approval, and destinations independently of model input.

## Browse

| Artifact | Purpose |
|---|---|
| [Architecture and trust boundaries](ARCHITECTURE.md) | Hybrid telemetry, AWS/Azure evidence storage, AI authorization/data-flow, and risk decisions |
| [Python gate](security_gate.py) | Fail-closed fixture evaluator for modelled AWS/Azure plan controls and AI permissions |
| [Unit tests](test_security_gate.py) | Positive and negative cases with synthetic Terraform-shaped / authorization data |
| [Executed test results](test-results.txt) | Local run transcript, 33 tests |
| [AWS Terraform example](aws-evidence-bucket.tf.example) | Proposed public-access block, KMS encryption and versioning |
| [Azure Terraform example](azure-evidence-storage.tf.example) | Proposed private-only storage, TLS and identity controls |
| [Validation plan](VALIDATION.md) | Evidence gates, rollback considerations, and measurable acceptance criteria |

## Reproduce safely

From this folder:

```bash
python3 -m unittest -v test_security_gate
```

The suite requires Python 3.10 or later and uses only the standard library. No credentials, remote scans, provider installs or cloud accounts are involved. To run the CLI on an approved synthetic JSON fixture: `python3 security_gate.py aws <synthetic-json>` (profiles: aws, azure, ai). Use the test fixtures as examples.

The Terraform snippets are review-only references for separate sandbox configurations. Never apply these on the basis of the fixture result; they omit controls needed for an actual deployment. The Azure sample intentionally disables public access and needs a private endpoint, DNS and RBAC before use. Do not upload real Terraform plans or credentials. Verify provider versions and syntax, build a budget and teardown plan, and obtain approval before any real environment change.

## Design provenance

Independent public portfolio reference, using only fictional scenarios and synthetic fixture data. This does not claim previous-employer delivery, production effectiveness, live validation, official compliance certification, or an independently audited result.

# UMGC CyberLab implementation — reference validation status

**Scope:** Offline isolated workspace; the actual VMware lab and cloud accounts were not reached. This is not a declaration of live implementation or control effectiveness.

**Execution:** December 26, 2026

- 31/31 project IDs covered by an offline reference exercise.
- 94/94 individual reference checks passed; models and fixture tests only.
- CST620-P02: 2,940 synthetic events, 32 labeled classification cases, no false positives or negatives on that fixed dataset; not a live Splunk or Wazuh test.
- 0/31 live project acceptance checks verified during this run; all remain pending.

| Project | Offline exercise | Checks | Live/human acceptance |
|---|---|---:|---|
| CBR600-P01 | Risk exception schema and expiry gate | 3/3 | Pending |
| CBR600-P02 | Evidence-linked strategy scoring | 3/3 | Pending |
| CBR600-P03 | Executive brief decision schema | 2/2 | Pending |
| CBR600-P04 | Threat research hypothesis register | 2/2 | Pending |
| CBR600-P05 | Synthetic queue-capacity model | 3/3 | Pending |
| CBR600-P06 | Conflict routing decision | 2/2 | Pending |
| CBR600-P07 | Tabletop action tracking | 2/2 | Pending |
| CST610-P01 | Deny-by-default RBAC reference | 3/3 | Pending |
| CST610-P02 | Baseline comparison and retest | 3/3 | Pending |
| CST610-P03 | Risk prioritization and deduplication | 3/3 | Pending |
| CST610-P04 | Financial incident triage rule | 3/3 | Pending |
| CST610-P05 | Cryptographic lifecycle policy model | 3/3 | Pending |
| CST610-P06 | Synthetic endpoint artifact copy and timeline | 3/3 | Pending |
| CST620-P01 | Key authorization and dependency model | 3/3 | Pending |
| CST620-P02 | Replayed existing detection reference | 4/4 | Pending |
| CST620-P03 | Threat-to-test mapping and API authorization model | 4/4 | Pending |
| CST620-P04 | CI policy gate evaluator | 4/4 | Pending |
| CST620-P05 | Vendor evidence gate | 3/3 | Pending |
| CST630-P01 | Segmentation policy evaluator | 3/3 | Pending |
| CST630-P02 | Device-posture decision model | 3/3 | Pending |
| CST630-P03 | Merger trust boundary gate | 3/3 | Pending |
| CST630-P04 | Meeting and recording access model | 4/4 | Pending |
| CST630-P05 | Synthetic DLP decision and exception analysis | 3/3 | Pending |
| CST640-P01 | Chain-of-custody manifest gate | 3/3 | Pending |
| CST640-P02 | Actual synthetic file SHA-256 verification | 3/3 | Pending |
| CST640-P03 | Mobile artifact timeline and access limits | 3/3 | Pending |
| CST640-P04 | Synthetic PNG metadata and evidence integrity | 3/3 | Pending |
| CYB670-P01 | Mock international data-flow policy | 3/3 | Pending |
| CYB670-P02 | Minimized incident exchange and SHA-256 | 4/4 | Pending |
| CYB670-P03 | Recovery dependency ordering and objectives | 3/3 | Pending |
| CYB670-P04 | Executive crisis decision and remediation register | 3/3 | Pending |

## Next steps

Collect read-only baseline evidence from authorized CyberLab nodes, then conduct approved scoped tests with dummy data. Review human decision artifacts independently; use the existing 50-project roadmap as the canonical implementation record. Update individual case studies only after evidence substantiates their acceptance criteria.

Reference checks are intentionally narrow. Policy model outputs do not establish AD, KMS, firewall, DLP, TLS or CI/CD enforcement; tabletop artifacts are not independently reviewed. Do not infer live detection performance or assurance from these numbers.

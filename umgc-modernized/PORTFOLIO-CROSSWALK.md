# UMGC case studies × CyberLab roadmap

The existing [CyberLab roadmap](../ROADMAP.md) retains its 50 lab project IDs and existing statuses. The 31 graduate case studies are an architecture, governance and validation layer, not 31 additional completed labs. Use existing lab evidence as the primary implementation record; use these links for distinct academic provenance, design decisions, acceptance criteria and gaps. Roadmap IDs below are related work, not evidence of completion.

| UMGC case study | Related roadmap IDs | Distinct contribution / non-duplication rule |
|---|---|---|
| [CBR600-P01 — Security leadership and engineering charter](CBR600-P01-security-leadership-profile.md) | 46, 49 | Engineering charter and decision rights |
| [CBR600-P02 — Evidence-based security strategy and CIO evaluation](CBR600-P02-security-strategy-research.md) | 46, 49 | Strategy evaluation and evidence-based investment priorities |
| [CBR600-P03 — Executive communication and risk translation](CBR600-P03-executive-communication.md) | 49 | Executive risk communication and audience-specific briefing |
| [CBR600-P04 — Healthcare threat research and defensive priorities](CBR600-P04-healthcare-threat-research.md) | 24, 25, 26 | Sector-specific threat intelligence and detection priorities |
| [CBR600-P05 — SOC workforce and capacity planning](CBR600-P05-soc-capacity-planning.md) | 46, 49 | SOC staffing, workload, and service capacity governance |
| [CBR600-P06 — Security ethics and conflict-of-interest governance](CBR600-P06-security-ethics-conflicts.md) | 46 | Ethics and conflict-of-interest controls |
| [CBR600-P07 — Cross-functional incident leadership case study](CBR600-P07-cross-functional-incident-leadership.md) | 23, 49, 50 | Incident coordination, tabletop and stakeholder communications |
| [CST610-P01 — Healthcare Zero Trust identity architecture](CST610-P01-zero-trust-iam.md) | 19, 30, 48 | Healthcare identity trust boundaries; reference existing AD and AWS IAM implementations |
| [CST610-P02 — Windows and Linux security baseline assessment](CST610-P02-os-baseline-risk.md) | 21, 22 | Windows/Linux baseline assessment; reuse existing AD and endpoint evidence |
| [CST610-P03 — Enterprise vulnerability assessment and remediation pipeline](CST610-P03-risk-remediation.md) | 21, 27 | Risk-ranked remediation and acceptance workflow |
| [CST610-P04 — Financial-sector cyber risk and coordinated response](CST610-P04-financial-incident-risk.md) | 23, 49 | Financial-sector risk and response coordination |
| [CST610-P05 — Enterprise cryptography and crypto-agility architecture](CST610-P05-crypto-agility.md) | 38, 48 | Cryptography inventory, migration and crypto agility |
| [CST610-P06 — Endpoint digital forensic triage](CST610-P06-forensic-triage.md) | 23, 25 | Endpoint forensic triage distinct from SIEM-only monitoring |
| [CST620-P01 — Enterprise key management architecture and policy](CST620-P01-enterprise-key-management.md) | 38, 48 | Key management lifecycle, separation of duties and assurance |
| [CST620-P02 — Malicious network activity detection and response](CST620-P02-network-detection.md) | 17, 24, 26 | Network availability and telemetry gap tests; reference existing auth and lockout work rather than duplicate it |
| [CST620-P03 — Mobile application and API threat modeling](CST620-P03-mobile-threat-model.md) | 48 | Mobile application/API threat model |
| [CST620-P04 — Secure cloud SDLC and DevSecOps](CST620-P04-secure-cloud-sdlc.md) | 34, 35, 36, 37 | Secure delivery control gates and architectural assurance |
| [CST620-P05 — Vendor security and software supply-chain assurance](CST620-P05-vendor-supply-chain.md) | 35, 46 | Vendor and software supply-chain assurance |
| [CST630-P01 — Enterprise network security assessment and segmentation](CST630-P01-network-security-assessment.md) | 15, 18, 19, 20 | Enterprise segmentation assessment and remediation design |
| [CST630-P02 — BYOD and unauthorized-device incident response](CST630-P02-byod-incident-response.md) | 23, 48 | BYOD-specific response and device trust |
| [CST630-P03 — M&A security architecture and integration risk](CST630-P03-post-merger-security.md) | 38, 48 | M&A integration trust boundaries and governance |
| [CST630-P04 — Secure video conferencing and collaboration architecture](CST630-P04-secure-collaboration.md) | 19, 48 | Collaboration platform security and identity controls |
| [CST630-P05 — Data loss prevention and information protection architecture](CST630-P05-data-loss-prevention.md) | 38, 48 | Data classification and DLP policy architecture |
| [CST640-P01 — Digital forensic readiness and investigation plan](CST640-P01-forensic-readiness.md) | 23, 46 | Forensic readiness and evidence custody |
| [CST640-P02 — Forensic acquisition and integrity verification](CST640-P02-evidence-imaging.md) | 23 | Evidence-copy integrity and imaging workflow (offline only) |
| [CST640-P03 — Mobile incident response and evidence planning](CST640-P03-mobile-dfir.md) | 23, 48 | Mobile evidence acquisition planning |
| [CST640-P04 — Forensic graphics evidence and reporting workflow](CST640-P04-forensic-reporting.md) | 23, 49 | Forensic reporting and graphics-evidence workflow |
| [CYB670-P01 — International cyber governance and secure delegation architecture](CYB670-P01-international-security-governance.md) | 46, 47, 48 | Cross-border governance and secure delegation |
| [CYB670-P02 — Coordinated DFIR and information-sharing architecture](CYB670-P02-cross-border-dfir.md) | 23, 46 | Cross-border DFIR information sharing |
| [CYB670-P03 — Business continuity and resilient secure SDLC](CYB670-P03-continuity-secure-devops.md) | 35, 38, 48 | Resilient secure delivery and continuity design |
| [CYB670-P04 — Executive cyber crisis simulation and sector risk management](CYB670-P04-executive-crisis-risk.md) | 46, 49, 50 | Executive crisis tabletop and risk decisions |

## Reuse existing implementation evidence

- [AD security](../01-active-directory-security/), [AD account monitoring](../09-active-directory-account-monitoring/) and [AWS IAM/SSM](../07-aws-ec2-iam-ssm-hardening/) remain canonical for implemented identity controls.
- [Windows logging](../02-windows-security-logging/), [Splunk](../03-splunk-siem-detection-engineering/), [Wazuh](../05-wazuh-siem-endpoint-monitoring/), [failed logons](../06-failed-logon-detection/), [account lockouts](../04-account-lockout-detection/) and [password spray](../10-password-spray-detection/) remain canonical for observed telemetry and authentication tests.
- [AWS CloudTrail/CloudWatch](../08-aws-cloudtrail-cloudwatch-alerting/) remains canonical for AWS monitoring.
- CST620-P02 provides synthetic network and telemetry-gap tests distinct from existing host authentication detections; its synthetic authentication fixture is a regression test, not another completed detection project.
- Keep the existing roadmap and its AI security projects intact; no new AI lab completion is inferred from the academic case studies.

All academic project validation remains pending except the explicitly identified offline synthetic checks. No live CyberLab results are asserted by this crosswalk.

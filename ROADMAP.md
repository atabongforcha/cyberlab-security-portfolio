# Forcha CyberTech Lab — Integrated project roadmap

**Revision: January 1, 2027 (ET).** Graduate-case-study-led, evidence-first roadmap aligned to senior cybersecurity engineering and security architecture.

This is the canonical implementation plan. All 50 historical roadmap IDs and all 31 UMGC modernization case-study IDs are retained in the reconciliation tables. Related academic case studies are design/validation deliverables, not additional completed deployments. Existing evidence folders and files are unchanged. The source coursework remains private. The [prior roadmap revision](https://github.com/atabongforcha/cyberlab-security-portfolio/blob/6265758b71f168c6a9cb2d8bd911a09ce3a1072e/ROADMAP.md) remains available for historical reference.

## Roadmap summary

| Canonical portfolio entries | Count |
| --- | ---: |
| Completed evidence packages (11 legacy outcomes, 10 evidence folders) | 10 |
| Graduate-led implementation work packages | 12 |
| AI-security extension packages | 3 |
| **Total distinct packages** | **25** |

| Package status | Count |
| --- | ---: |
| Completed | 10 |
| In Progress | 2 |
| Started | 2 |
| Planned | 11 |
| **Total** | **25** |

This is a consolidation, not an increase in completed work. Legacy completion remains **11/50** outcomes; canonical package completion is **10/25**. The denominators measure different units and must not be compared as implementation progress. P30 and P31 are distinct completed outcomes in the same AWS evidence folder, counted once as a package. No new live work or completion is inferred.

## Status and acceptance rules

- **Completed:** existing roadmap completion retained and linked to canonical evidence; future packages require all assigned implementation and academic acceptance criteria to be evidenced and reviewed.
- **In Progress:** inherited from at least one in-progress legacy task; this is not proof of a live deployment.
- **Started:** inherited from at least one started legacy task, without an in-progress task.
- **Planned:** no legacy implementation has been marked started or in progress for this package. Design, offline fixtures and reference tests do not change that status.
- [December 26 UMGC reference validation](umgc-modernized/VALIDATION-STATUS-2026-12-26.md): 31/31 IDs exercised, 94/94 offline reference checks passed; 0/31 live or human acceptance checks verified in that run. These are fixed reference checks, not actual control effectiveness. Preserve individual case-study qualifications.
- Use scoped, authorized lab assets, synthetic identities/data, change approvals, snapshots/rollback and sanitized evidence. No employer, private student or real operational data.

## Current priority and execution sequence

1. **WP01 (CST 640 pilot):** establish authorized connectivity, capture read-only baselines and verify the forensic evidence-handling workflow before changing any live status.
2. **WP02–WP05:** senior architecture, cloud, DevSecOps and RMF core; deliver design-to-test traceability and documented control assurance.
3. **WP06–WP11:** vulnerability risk, detection, incident response, data protection, mobile/API security and executive governance.
4. **WP12–WP14:** retain AI-security extensions with controlled tests and human review.
5. **WP15:** integrate reviewed results in the capstone; reuse the evidence rather than counting the same implementation twice.

## Completed evidence packages (preserved)

| Package / original IDs | Completed outcome(s) | Canonical evidence |
| --- | --- | --- |
| P01 | Active Directory Security & Domain Controller Administration | [Evidence folder](01-active-directory-security/) |
| P02 | Windows Security Logging & Event Forwarding | [Evidence folder](02-windows-security-logging/) |
| P03 | Splunk SIEM Deployment & Detection Engineering | [Evidence folder](03-splunk-siem-detection-engineering/) |
| P04 | Wazuh SIEM / Endpoint Monitoring | [Evidence folder](05-wazuh-siem-endpoint-monitoring/) |
| P05 | Failed Logon Detection | [Evidence folder](06-failed-logon-detection/) |
| P06 | Account Lockout Detection | [Evidence folder](04-account-lockout-detection/) |
| P07 | Password Spray Detection | [Evidence folder](10-password-spray-detection/) |
| P11 | Active Directory Account Administration Monitoring | [Evidence folder](09-active-directory-account-monitoring/) |
| P30/P31 | AWS IAM Least-Privilege Project; AWS Secure EC2 Administration | [Evidence folder](07-aws-ec2-iam-ssm-hardening/) |
| P32 | AWS Security Monitoring | [Evidence folder](08-aws-cloudtrail-cloudwatch-alerting/) |

## Prioritized implementation work packages

| ID | Work package | Status | UMGC case-study deliverables | Primary legacy tasks |
| --- | --- | --- | --- | --- |
| [WP01](#wp01) | Digital forensics readiness, acquisition and reporting | Planned | [CST610-P06](umgc-modernized/CST610-P06-forensic-triage.md), [CST640-P01](umgc-modernized/CST640-P01-forensic-readiness.md), [CST640-P02](umgc-modernized/CST640-P02-evidence-imaging.md), [CST640-P03](umgc-modernized/CST640-P03-mobile-dfir.md), [CST640-P04](umgc-modernized/CST640-P04-forensic-reporting.md) | New distinct case-study scope |
| [WP02](#wp02) | Enterprise Zero Trust, network segmentation and collaboration security | Planned | [CST610-P01](umgc-modernized/CST610-P01-zero-trust-iam.md), [CST630-P01](umgc-modernized/CST630-P01-network-security-assessment.md), [CST630-P04](umgc-modernized/CST630-P04-secure-collaboration.md) | P18, P19, P20 |
| [WP03](#wp03) | Hybrid AWS/Azure security architecture and M&A integration | In Progress | [CST630-P03](umgc-modernized/CST630-P03-post-merger-security.md) | P29, P33, P38, P48 |
| [WP04](#wp04) | Secure cloud SDLC, DevSecOps and software supply chain | Planned | [CST620-P04](umgc-modernized/CST620-P04-secure-cloud-sdlc.md), [CST620-P05](umgc-modernized/CST620-P05-vendor-supply-chain.md), [CYB670-P03](umgc-modernized/CYB670-P03-continuity-secure-devops.md) | P34, P35, P36, P37 |
| [WP05](#wp05) | Enterprise GRC, NIST RMF and system security plan | Planned | [CBR600-P01](umgc-modernized/CBR600-P01-security-leadership-profile.md), [CBR600-P06](umgc-modernized/CBR600-P06-security-ethics-conflicts.md), [CYB670-P01](umgc-modernized/CYB670-P01-international-security-governance.md) | P46, P47 |
| [WP06](#wp06) | Risk-based vulnerability management and system hardening | Started | [CST610-P02](umgc-modernized/CST610-P02-os-baseline-risk.md), [CST610-P03](umgc-modernized/CST610-P03-risk-remediation.md) | P15, P21, P22, P27 |
| [WP07](#wp07) | Detection engineering lifecycle and threat hunting | In Progress | [CBR600-P04](umgc-modernized/CBR600-P04-healthcare-threat-research.md), [CST620-P02](umgc-modernized/CST620-P02-network-detection.md) | P08, P09, P10, P12, P13, P14, P16, P17, P24, P25, P26 |
| [WP08](#wp08) | Enterprise incident response, SOAR and information sharing | Planned | [CBR600-P07](umgc-modernized/CBR600-P07-cross-functional-incident-leadership.md), [CST610-P04](umgc-modernized/CST610-P04-financial-incident-risk.md), [CYB670-P02](umgc-modernized/CYB670-P02-cross-border-dfir.md) | P23, P28 |
| [WP09](#wp09) | Enterprise cryptography, key management and data protection | Planned | [CST610-P05](umgc-modernized/CST610-P05-crypto-agility.md), [CST620-P01](umgc-modernized/CST620-P01-enterprise-key-management.md), [CST630-P05](umgc-modernized/CST630-P05-data-loss-prevention.md) | New distinct case-study scope |
| [WP10](#wp10) | Mobile/API security and BYOD incident architecture | Planned | [CST620-P03](umgc-modernized/CST620-P03-mobile-threat-model.md), [CST630-P02](umgc-modernized/CST630-P02-byod-incident-response.md) | New distinct case-study scope |
| [WP11](#wp11) | Executive security strategy, risk communication and SOC capacity | Planned | [CBR600-P02](umgc-modernized/CBR600-P02-security-strategy-research.md), [CBR600-P03](umgc-modernized/CBR600-P03-executive-communication.md), [CBR600-P05](umgc-modernized/CBR600-P05-soc-capacity-planning.md) | P49 |
| [WP12](#wp12) | AI security lab, prompt injection, data leakage and RAG controls | Started | AI extension — none | P39, P40, P41, P42 |
| [WP13](#wp13) | AI agent security and authorized adversarial assurance | Planned | AI extension — none | P43, P44 |
| [WP14](#wp14) | AI governance and risk management | Planned | AI extension — none | P45 |
| [WP15](#wp15) | Integrated purple-team and executive cyber-crisis capstone | Planned | [CYB670-P04](umgc-modernized/CYB670-P04-executive-crisis-risk.md) | P50 |

### WP01

**Digital forensics readiness, acquisition and reporting** — Planned.

- **Case-study provenance:** [CST610-P06](umgc-modernized/CST610-P06-forensic-triage.md), [CST640-P01](umgc-modernized/CST640-P01-forensic-readiness.md), [CST640-P02](umgc-modernized/CST640-P02-evidence-imaging.md), [CST640-P03](umgc-modernized/CST640-P03-mobile-dfir.md), [CST640-P04](umgc-modernized/CST640-P04-forensic-reporting.md)
- **Primary legacy tasks:** Distinct case-study deliverables; related legacy work is reused, not duplicated.
- **Reuse / dependencies:** P23,P25,P46,P48,P49; completed P02–P04 telemetry is supporting evidence.
- **Acceptance evidence:** CST 640 pilot. Use authorized Windows/Linux test images and synthetic mobile artifacts; produce custody records, hash verification, a timeline, evidence report and documented limitations. Validate repeatability and integrity on the lab; review mobile acquisition plan separately.

### WP02

**Enterprise Zero Trust, network segmentation and collaboration security** — Planned.

- **Case-study provenance:** [CST610-P01](umgc-modernized/CST610-P01-zero-trust-iam.md), [CST630-P01](umgc-modernized/CST630-P01-network-security-assessment.md), [CST630-P04](umgc-modernized/CST630-P04-secure-collaboration.md)
- **Primary legacy tasks:** P18 (Firewall / pfSense Security Architecture); P19 (Zero Trust Architecture Demonstration); P20 (DMZ Architecture Project)
- **Reuse / dependencies:** P01,P11,P30; WP06 assessment findings.
- **Acceptance evidence:** Build authorized trust zones, deny-by-default policies, identity and DMZ boundaries, and a collaboration access design. Record allowed and denied test paths, configuration evidence and a threat model.

### WP03

**Hybrid AWS/Azure security architecture and M&A integration** — In Progress.

- **Case-study provenance:** [CST630-P03](umgc-modernized/CST630-P03-post-merger-security.md)
- **Primary legacy tasks:** P29 (AWS CyberLab Security); P33 (AWS Misconfiguration Detection); P38 (Cloud Multi-Environment Security); P48 (Security Architecture Documentation)
- **Reuse / dependencies:** P30,P31,P32 completed AWS evidence; WP02 trust policy and WP09 data controls.
- **Acceptance evidence:** Document target architecture, IAM, control boundaries, telemetry, integrations and migration risks; validate a bounded AWS/Azure sandbox configuration and misconfiguration remediation, or document blockers. Include an architecture decision record.

### WP04

**Secure cloud SDLC, DevSecOps and software supply chain** — Planned.

- **Case-study provenance:** [CST620-P04](umgc-modernized/CST620-P04-secure-cloud-sdlc.md), [CST620-P05](umgc-modernized/CST620-P05-vendor-supply-chain.md), [CYB670-P03](umgc-modernized/CYB670-P03-continuity-secure-devops.md)
- **Primary legacy tasks:** P34 (Infrastructure as Code Security); P35 (DevSecOps Pipeline); P36 (Container Security); P37 (Kubernetes Security)
- **Reuse / dependencies:** WP03 architecture; WP05 control mapping.
- **Acceptance evidence:** Create a synthetic CI/CD pipeline with IaC review, dependency and image checks, security gates, Kubernetes policy validation, vendor assurance and recovery test. Record positive/negative gate results, rollback and recovery objectives.

### WP05

**Enterprise GRC, NIST RMF and system security plan** — Planned.

- **Case-study provenance:** [CBR600-P01](umgc-modernized/CBR600-P01-security-leadership-profile.md), [CBR600-P06](umgc-modernized/CBR600-P06-security-ethics-conflicts.md), [CYB670-P01](umgc-modernized/CYB670-P01-international-security-governance.md)
- **Primary legacy tasks:** P46 (GRC / RMF Portfolio Project); P47 (System Security Plan (SSP) Project)
- **Reuse / dependencies:** WP02–WP04 and WP06–WP11 control evidence.
- **Acceptance evidence:** Produce a lab system boundary, control applicability matrix, SSP, POA&M, risk and exception registers, governance charter and secure-delegation decisions. Have human review recorded; no authorization or accreditation claim.

### WP06

**Risk-based vulnerability management and system hardening** — Started.

- **Case-study provenance:** [CST610-P02](umgc-modernized/CST610-P02-os-baseline-risk.md), [CST610-P03](umgc-modernized/CST610-P03-risk-remediation.md)
- **Primary legacy tasks:** P15 (Metasploitable2 Vulnerability Assessment); P21 (Vulnerability Management Program); P22 (SCAP / STIG Compliance Hardening); P27 (Security Automation with Python)
- **Reuse / dependencies:** P01–P04 canonical host and telemetry evidence; WP02 segmentation.
- **Acceptance evidence:** Use isolated authorized targets, Windows/Linux baselines, scanning and remediation with Python-supported reporting. Document risk ranking, exceptions, pre/post retest evidence and patch/hardening measurements.

### WP07

**Detection engineering lifecycle and threat hunting** — In Progress.

- **Case-study provenance:** [CBR600-P04](umgc-modernized/CBR600-P04-healthcare-threat-research.md), [CST620-P02](umgc-modernized/CST620-P02-network-detection.md)
- **Primary legacy tasks:** P08 (Brute-Force Authentication Detection); P09 (Successful Login After Failed Attempts); P10 (Privileged Account Monitoring); P12 (PowerShell Security Monitoring); P13 (Windows Persistence Detection); P14 (Kali Reconnaissance Detection); P16 (Controlled Exploitation Lab); P17 (Network Attack Detection); P24 (MITRE ATT&CK Mapping); P25 (Threat Hunting); P26 (Detection Engineering Lifecycle)
- **Reuse / dependencies:** P02–P07,P11,P32 completed detections and logs; WP02 network design.
- **Acceptance evidence:** Extend existing detections with authorized synthetic and controlled lab telemetry; cover authentication transitions, privileged identities, PowerShell, persistence, reconnaissance and network events. Validate coverage and false positives with labeled test cases, ATT&CK mapping and investigation records.

### WP08

**Enterprise incident response, SOAR and information sharing** — Planned.

- **Case-study provenance:** [CBR600-P07](umgc-modernized/CBR600-P07-cross-functional-incident-leadership.md), [CST610-P04](umgc-modernized/CST610-P04-financial-incident-risk.md), [CYB670-P02](umgc-modernized/CYB670-P02-cross-border-dfir.md)
- **Primary legacy tasks:** P23 (Incident Response Case Study); P28 (SOAR-Style Automation)
- **Reuse / dependencies:** WP01 forensics, WP07 detections, WP05 governance.
- **Acceptance evidence:** Develop an incident case, approval-gated automation, tabletop and minimized information-sharing workflow. Record triage, evidence, containment decisions, recovery, communications and lessons learned.

### WP09

**Enterprise cryptography, key management and data protection** — Planned.

- **Case-study provenance:** [CST610-P05](umgc-modernized/CST610-P05-crypto-agility.md), [CST620-P01](umgc-modernized/CST620-P01-enterprise-key-management.md), [CST630-P05](umgc-modernized/CST630-P05-data-loss-prevention.md)
- **Primary legacy tasks:** Distinct case-study deliverables; related legacy work is reused, not duplicated.
- **Reuse / dependencies:** Legacy P38,P48 related (owned by WP03); WP05 controls.
- **Acceptance evidence:** Build a synthetic data classification and cryptographic inventory, key authorization and lifecycle model, and DLP policy. Validate allowed/denied operations, rotation/dependency planning, exception handling and migration risk.

### WP10

**Mobile/API security and BYOD incident architecture** — Planned.

- **Case-study provenance:** [CST620-P03](umgc-modernized/CST620-P03-mobile-threat-model.md), [CST630-P02](umgc-modernized/CST630-P02-byod-incident-response.md)
- **Primary legacy tasks:** Distinct case-study deliverables; related legacy work is reused, not duplicated.
- **Reuse / dependencies:** Legacy P23,P48 related (owned by WP08/WP03); mobile evidence plan in WP01.
- **Acceptance evidence:** Threat-model a synthetic mobile/API service, test authorization decisions and document device trust and BYOD containment options. Record secure design review and evidence-handling limits.

### WP11

**Executive security strategy, risk communication and SOC capacity** — Planned.

- **Case-study provenance:** [CBR600-P02](umgc-modernized/CBR600-P02-security-strategy-research.md), [CBR600-P03](umgc-modernized/CBR600-P03-executive-communication.md), [CBR600-P05](umgc-modernized/CBR600-P05-soc-capacity-planning.md)
- **Primary legacy tasks:** P49 (Executive Security Reporting)
- **Reuse / dependencies:** WP05 control and risk register; WP07 detection metrics.
- **Acceptance evidence:** Use synthetic operational metrics to produce an investment decision, capacity model, executive risk brief and prioritization rationale with human review. Distinguish measured lab evidence from hypothetical business outcomes.

### WP12

**AI security lab, prompt injection, data leakage and RAG controls** — Started.

- **Case-study provenance:** Retained AI-security extension; no graduate case study claimed.
- **Primary legacy tasks:** P39 (AI Security Lab); P40 (Prompt Injection Testing); P41 (LLM Data Leakage Testing); P42 (RAG Security)
- **Reuse / dependencies:** AI extension retained from original roadmap; no UMGC completion inferred.
- **Acceptance evidence:** Build a local isolated test harness using synthetic inputs; validate access boundaries and defenses for prompt injection, disclosure and retrieval. Record reproducible reference vs live results and limitations.

### WP13

**AI agent security and authorized adversarial assurance** — Planned.

- **Case-study provenance:** Retained AI-security extension; no graduate case study claimed.
- **Primary legacy tasks:** P43 (AI Agent Security); P44 (AI Red Teaming)
- **Reuse / dependencies:** WP12 test harness; no real credentials or external systems.
- **Acceptance evidence:** Validate agent tool permissions, approval gates, least privilege and safe failure using isolated mock tools and synthetic scenarios. Record blocked/allowed cases and remediation.

### WP14

**AI governance and risk management** — Planned.

- **Case-study provenance:** Retained AI-security extension; no graduate case study claimed.
- **Primary legacy tasks:** P45 (AI Governance & Risk Management)
- **Reuse / dependencies:** WP12–WP13 and WP05 governance.
- **Acceptance evidence:** Produce an AI risk inventory, accountable roles, control tests and review workflow tied to NIST AI RMF concepts and actual lab evidence; record residual risks and human review.

### WP15

**Integrated purple-team and executive cyber-crisis capstone** — Planned.

- **Case-study provenance:** [CYB670-P04](umgc-modernized/CYB670-P04-executive-crisis-risk.md)
- **Primary legacy tasks:** P50 (Full Purple-Team Capstone)
- **Reuse / dependencies:** WP01–WP14 reviewed deliverables; synthetic identities and approved test scope.
- **Acceptance evidence:** Re-use validated work-package evidence in a bounded end-to-end exercise. Assess detection, response, recovery, executive decisions and remediation; produce one integrated evidence report without recounting constituent deployments.

## Legacy reconciliation (50/50 retained)

Each original ID has one canonical package. Its original status is frozen here for auditability; package status is tracked above. Original tasks within an unfinished package are still open until their respective acceptance evidence is reviewed.

| Legacy ID | Original project | Original status | Canonical package |
| --- | --- | --- | --- |
| P01 | [Active Directory Security & Domain Controller Administration](01-active-directory-security/) | Completed | P01 |
| P02 | [Windows Security Logging & Event Forwarding](02-windows-security-logging/) | Completed | P02 |
| P03 | [Splunk SIEM Deployment & Detection Engineering](03-splunk-siem-detection-engineering/) | Completed | P03 |
| P04 | [Wazuh SIEM / Endpoint Monitoring](05-wazuh-siem-endpoint-monitoring/) | Completed | P04 |
| P05 | [Failed Logon Detection](06-failed-logon-detection/) | Completed | P05 |
| P06 | [Account Lockout Detection](04-account-lockout-detection/) | Completed | P06 |
| P07 | [Password Spray Detection](10-password-spray-detection/) | Completed | P07 |
| P08 | Brute-Force Authentication Detection | Planned | WP07 |
| P09 | Successful Login After Failed Attempts | Planned | WP07 |
| P10 | Privileged Account Monitoring | Planned | WP07 |
| P11 | [Active Directory Account Administration Monitoring](09-active-directory-account-monitoring/) | Completed | P11 |
| P12 | PowerShell Security Monitoring | Planned | WP07 |
| P13 | Windows Persistence Detection | Planned | WP07 |
| P14 | Kali Reconnaissance Detection | Planned | WP07 |
| P15 | Metasploitable2 Vulnerability Assessment | Started | WP06 |
| P16 | Controlled Exploitation Lab | Planned | WP07 |
| P17 | Network Attack Detection | Planned | WP07 |
| P18 | Firewall / pfSense Security Architecture | Planned | WP02 |
| P19 | Zero Trust Architecture Demonstration | Planned | WP02 |
| P20 | DMZ Architecture Project | Planned | WP02 |
| P21 | Vulnerability Management Program | Planned | WP06 |
| P22 | SCAP / STIG Compliance Hardening | Planned | WP06 |
| P23 | Incident Response Case Study | Planned | WP08 |
| P24 | MITRE ATT&CK Mapping | Planned | WP07 |
| P25 | Threat Hunting | Planned | WP07 |
| P26 | Detection Engineering Lifecycle | In Progress | WP07 |
| P27 | Security Automation with Python | Planned | WP06 |
| P28 | SOAR-Style Automation | Planned | WP08 |
| P29 | AWS CyberLab Security | In Progress | WP03 |
| P30 | [AWS IAM Least-Privilege Project](07-aws-ec2-iam-ssm-hardening/) | Completed | P30/P31 |
| P31 | [AWS Secure EC2 Administration](07-aws-ec2-iam-ssm-hardening/) | Completed | P30/P31 |
| P32 | [AWS Security Monitoring](08-aws-cloudtrail-cloudwatch-alerting/) | Completed | P32 |
| P33 | AWS Misconfiguration Detection | Planned | WP03 |
| P34 | Infrastructure as Code Security | Planned | WP04 |
| P35 | DevSecOps Pipeline | Planned | WP04 |
| P36 | Container Security | Planned | WP04 |
| P37 | Kubernetes Security | Planned | WP04 |
| P38 | Cloud Multi-Environment Security | Planned | WP03 |
| P39 | AI Security Lab | Started | WP12 |
| P40 | Prompt Injection Testing | Planned | WP12 |
| P41 | LLM Data Leakage Testing | Planned | WP12 |
| P42 | RAG Security | Planned | WP12 |
| P43 | AI Agent Security | Planned | WP13 |
| P44 | AI Red Teaming | Planned | WP13 |
| P45 | AI Governance & Risk Management | Planned | WP14 |
| P46 | GRC / RMF Portfolio Project | Planned | WP05 |
| P47 | System Security Plan (SSP) Project | Planned | WP05 |
| P48 | Security Architecture Documentation | In Progress | WP03 |
| P49 | Executive Security Reporting | Planned | WP11 |
| P50 | Full Purple-Team Capstone | Planned | WP15 |

## Academic reconciliation (31/31 retained)

| Case study | Primary work package | Evidence state |
| --- | --- | --- |
| [CBR600-P01 — Security leadership and engineering charter](umgc-modernized/CBR600-P01-security-leadership-profile.md) | [WP05](#wp05) | Modernized design; validation pending |
| [CBR600-P02 — Evidence-based security strategy and CIO evaluation](umgc-modernized/CBR600-P02-security-strategy-research.md) | [WP11](#wp11) | Modernized design; validation pending |
| [CBR600-P03 — Executive communication and risk translation](umgc-modernized/CBR600-P03-executive-communication.md) | [WP11](#wp11) | Modernized design; validation pending |
| [CBR600-P04 — Healthcare threat research and defensive priorities](umgc-modernized/CBR600-P04-healthcare-threat-research.md) | [WP07](#wp07) | Modernized design; validation pending |
| [CBR600-P05 — SOC workforce and capacity planning](umgc-modernized/CBR600-P05-soc-capacity-planning.md) | [WP11](#wp11) | Modernized design; validation pending |
| [CBR600-P06 — Security ethics and conflict-of-interest governance](umgc-modernized/CBR600-P06-security-ethics-conflicts.md) | [WP05](#wp05) | Modernized design; validation pending |
| [CBR600-P07 — Cross-functional incident leadership case study](umgc-modernized/CBR600-P07-cross-functional-incident-leadership.md) | [WP08](#wp08) | Modernized design; validation pending |
| [CST610-P01 — Healthcare Zero Trust identity architecture](umgc-modernized/CST610-P01-zero-trust-iam.md) | [WP02](#wp02) | Modernized design; validation pending |
| [CST610-P02 — Windows and Linux security baseline assessment](umgc-modernized/CST610-P02-os-baseline-risk.md) | [WP06](#wp06) | Modernized design; validation pending |
| [CST610-P03 — Enterprise vulnerability assessment and remediation pipeline](umgc-modernized/CST610-P03-risk-remediation.md) | [WP06](#wp06) | Modernized design; validation pending |
| [CST610-P04 — Financial-sector cyber risk and coordinated response](umgc-modernized/CST610-P04-financial-incident-risk.md) | [WP08](#wp08) | Modernized design; validation pending |
| [CST610-P05 — Enterprise cryptography and crypto-agility architecture](umgc-modernized/CST610-P05-crypto-agility.md) | [WP09](#wp09) | Modernized design; validation pending |
| [CST610-P06 — Endpoint digital forensic triage](umgc-modernized/CST610-P06-forensic-triage.md) | [WP01](#wp01) | Modernized design; validation pending |
| [CST620-P01 — Enterprise key management architecture and policy](umgc-modernized/CST620-P01-enterprise-key-management.md) | [WP09](#wp09) | Modernized design; validation pending |
| [CST620-P02 — Malicious network activity detection and response](umgc-modernized/CST620-P02-network-detection.md) | [WP07](#wp07) | Offline reference tests passed; live lab pending |
| [CST620-P03 — Mobile application and API threat modeling](umgc-modernized/CST620-P03-mobile-threat-model.md) | [WP10](#wp10) | Modernized design; validation pending |
| [CST620-P04 — Secure cloud SDLC and DevSecOps](umgc-modernized/CST620-P04-secure-cloud-sdlc.md) | [WP04](#wp04) | Modernized design; validation pending |
| [CST620-P05 — Vendor security and software supply-chain assurance](umgc-modernized/CST620-P05-vendor-supply-chain.md) | [WP04](#wp04) | Modernized design; validation pending |
| [CST630-P01 — Enterprise network security assessment and segmentation](umgc-modernized/CST630-P01-network-security-assessment.md) | [WP02](#wp02) | Modernized design; validation pending |
| [CST630-P02 — BYOD and unauthorized-device incident response](umgc-modernized/CST630-P02-byod-incident-response.md) | [WP10](#wp10) | Modernized design; validation pending |
| [CST630-P03 — M&A security architecture and integration risk](umgc-modernized/CST630-P03-post-merger-security.md) | [WP03](#wp03) | Modernized design; validation pending |
| [CST630-P04 — Secure video conferencing and collaboration architecture](umgc-modernized/CST630-P04-secure-collaboration.md) | [WP02](#wp02) | Modernized design; validation pending |
| [CST630-P05 — Data loss prevention and information protection architecture](umgc-modernized/CST630-P05-data-loss-prevention.md) | [WP09](#wp09) | Modernized design; validation pending |
| [CST640-P01 — Digital forensic readiness and investigation plan](umgc-modernized/CST640-P01-forensic-readiness.md) | [WP01](#wp01) | Modernized design; validation pending |
| [CST640-P02 — Forensic acquisition and integrity verification](umgc-modernized/CST640-P02-evidence-imaging.md) | [WP01](#wp01) | Modernized design; generic offline integrity demo passed; live acquisition pending |
| [CST640-P03 — Mobile incident response and evidence planning](umgc-modernized/CST640-P03-mobile-dfir.md) | [WP01](#wp01) | Modernized design; validation pending |
| [CST640-P04 — Forensic graphics evidence and reporting workflow](umgc-modernized/CST640-P04-forensic-reporting.md) | [WP01](#wp01) | Modernized design; validation pending |
| [CYB670-P01 — International cyber governance and secure delegation architecture](umgc-modernized/CYB670-P01-international-security-governance.md) | [WP05](#wp05) | Modernized design; validation pending |
| [CYB670-P02 — Coordinated DFIR and information-sharing architecture](umgc-modernized/CYB670-P02-cross-border-dfir.md) | [WP08](#wp08) | Modernized design; validation pending |
| [CYB670-P03 — Business continuity and resilient secure SDLC](umgc-modernized/CYB670-P03-continuity-secure-devops.md) | [WP04](#wp04) | Modernized design; validation pending |
| [CYB670-P04 — Executive cyber crisis simulation and sector risk management](umgc-modernized/CYB670-P04-executive-crisis-risk.md) | [WP15](#wp15) | Modernized design; validation pending |

## Documentation and completion standard

For each package record the objective, scope and authorization; reference architecture and assets; design decision and applicable controls; implementation steps and versioned configuration; positive/negative tests; reproducible evidence with provenance; findings, remediation and retest; residual risk and human acceptance; relevant standards/ATT&CK mapping; lessons learned and a truthful resume-ready result. Record completed sub-outcomes separately, and never promote an offline result to live completion.

See the [academic crosswalk](umgc-modernized/PORTFOLIO-CROSSWALK.md), [case-study catalog](umgc-modernized/README.md), [engineering showcase](engineering-showcase/README.md), and [historical validation report](umgc-modernized/VALIDATION-STATUS-2026-12-26.md).

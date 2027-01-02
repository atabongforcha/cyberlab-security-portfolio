# CyberLab Security Portfolio

**Atabong Forcha | Senior Cybersecurity Engineer & Security Architect**

Cybersecurity engineering and architecture portfolio spanning hybrid/cloud security, Zero Trust and IAM, detection engineering, DevSecOps, incident response, vulnerability management and governance. Independent home-lab and academic-derived work; no employer systems, proprietary material or operational data are published.

## Start here — featured case studies

| Case study | Senior-level capability | Evidence scope |
|---|---|---|
| [AWS EC2 / IAM / Systems Manager hardening](07-aws-ec2-iam-ssm-hardening/) | Cloud IAM, secure administration, security architecture | Existing lab documentation and evidence |
| [Active Directory password spray detection](10-password-spray-detection/) | Splunk correlation, scheduled alert, incident investigation | Existing controlled lab exercise |
| [Healthcare Zero Trust IAM](umgc-modernized/CST610-P01-zero-trust-iam.md) | Identity trust boundaries, least privilege, NIST control mapping | Modernized design; reference checks; live pending |
| [Secure cloud SDLC](umgc-modernized/CST620-P04-secure-cloud-sdlc.md) | Secure delivery, security gates and assurance | Modernized design; reference checks; live pending |
| [Hybrid architecture, cloud and AI engineering showcase](engineering-showcase/README.md) | Data flows, AWS/Azure IaC examples, Python policy checks, AI tool authorization | 33 local reference tests; live pending |

## Evidence at a glance

- [Integrated CyberLab project roadmap](ROADMAP.md): 25 distinct packages (10 preserved evidence packages and 15 prioritized work packages); all 50 legacy IDs and 31 graduate case-study IDs are traceable within the canonical register.
- [Ten existing lab project folders](#existing-cyberlab-implementations) with documentation and evidence as recorded in each project, covering 11 completed legacy outcomes.
- [31 modernized UMGC case studies](umgc-modernized/README.md) from six graduate courses, linked to the same roadmap through a [crosswalk](umgc-modernized/PORTFOLIO-CROSSWALK.md); not 31 additional completed labs.
- [UMGC reference validation report](umgc-modernized/VALIDATION-STATUS-2026-12-26.md): 94/94 offline fixture checks; 0/31 live UMGC acceptances verified in that run.
- [Engineering showcase](engineering-showcase/README.md): 33/33 additional unit tests on synthetic policy inputs. Terraform snippets are review-only and not provider-validated or deployed. These checks are not production control effectiveness.

## Portfolio domains

| Domain | Representative work |
|---|---|
| Security architecture & Zero Trust | [Healthcare IAM](umgc-modernized/CST610-P01-zero-trust-iam.md), [segmentation](umgc-modernized/CST630-P01-network-security-assessment.md), [post-merger security](umgc-modernized/CST630-P03-post-merger-security.md) |
| Cloud security & IAM | [AWS IAM/SSM](07-aws-ec2-iam-ssm-hardening/), [CloudTrail/CloudWatch](08-aws-cloudtrail-cloudwatch-alerting/), [AWS/Azure design](engineering-showcase/ARCHITECTURE.md) |
| SOC / detection engineering | [Splunk](03-splunk-siem-detection-engineering/), [Wazuh](05-wazuh-siem-endpoint-monitoring/), [network detection](umgc-modernized/CST620-P02-network-detection.md) |
| DevSecOps & supply chain | [Secure cloud SDLC](umgc-modernized/CST620-P04-secure-cloud-sdlc.md), [vendor security](umgc-modernized/CST620-P05-vendor-supply-chain.md), [reference code and tests](engineering-showcase/README.md) |
| Vulnerability & incident management | [Remediation pipeline](umgc-modernized/CST610-P03-risk-remediation.md), [incident response](umgc-modernized/CST630-P02-byod-incident-response.md) |
| Digital forensics & resilience | [Evidence imaging](umgc-modernized/CST640-P02-evidence-imaging.md), [business continuity](umgc-modernized/CYB670-P03-continuity-secure-devops.md) |
| Governance & leadership | [Security strategy](umgc-modernized/CBR600-P02-security-strategy-research.md), [executive crisis risk](umgc-modernized/CYB670-P04-executive-crisis-risk.md) |
| AI security | [Tool-mediation architecture and offline authorization tests](engineering-showcase/ARCHITECTURE.md) |

## Existing CyberLab implementations

1. [Active Directory security](01-active-directory-security/)
2. [Windows security logging](02-windows-security-logging/)
3. [Splunk SIEM and detection engineering](03-splunk-siem-detection-engineering/)
4. [Account lockout detection](04-account-lockout-detection/)
5. [Wazuh SIEM and endpoint monitoring](05-wazuh-siem-endpoint-monitoring/)
6. [Failed logon detection](06-failed-logon-detection/)
7. [AWS EC2 IAM/SSM hardening](07-aws-ec2-iam-ssm-hardening/)
8. [AWS CloudTrail/CloudWatch alerting](08-aws-cloudtrail-cloudwatch-alerting/)
9. [Active Directory account monitoring](09-active-directory-account-monitoring/)
10. [Password spray detection](10-password-spray-detection/)

Lab technologies: VMware Workstation, Windows Server 2025 / AD DS, Windows 11, Splunk Enterprise, Wazuh, Ubuntu, isolated Kali/Metasploitable test VMs and an AI Security VM. See each project for the recorded evidence and limitations.

### Detection examples

- Account lockout: existing Splunk correlation of Kerberos authentication failures (4771) and account lockouts (4740).
- Password spray: a documented controlled exercise with six test accounts, Event ID 4625 correlation and a scheduled high-severity alert.
- Upcoming work (tracked in the roadmap; [CST 640 digital forensics pilot](ROADMAP.md#wp01) is the first implementation priority): network reconnaissance detection, vulnerable service investigation, PowerShell activity detection, and incident response/remediation.

## Graduate cybersecurity modernization

Explore the [31 UMGC graduate case studies](umgc-modernized/README.md) for independent, updated designs across foundations, attack prevention, exploitation mitigation, digital forensics, leadership and the cybersecurity capstone. Original submissions remain private. The [validation register](umgc-modernized/validation-register.csv) and [validation report](umgc-modernized/VALIDATION-STATUS-2026-12-26.md) distinguish live and offline evidence. The graduate case-study count is not a count of independently implemented controls.

## Reproduce and review

- [Engineering showcase reference tests and architecture diagrams](engineering-showcase/README.md)
- [Implementation and evidence acceptance plan](engineering-showcase/VALIDATION.md)
- [CyberLab roadmap](ROADMAP.md)

The live lab and cloud accounts were not accessible during the December 26 reference modernization. Do not infer a deployed architecture or live control effectiveness from the fixture results. Use authorized isolated environments, synthetic data and redacted evidence only; no client or employer configurations, real identities, credentials or logs. Reassess each project's status when evidence supports it.

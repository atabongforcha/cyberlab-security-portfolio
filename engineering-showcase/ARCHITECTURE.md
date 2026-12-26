# Senior security architecture showcase: hybrid evidence and controlled AI

**Status:** proposed logical architecture, not an observed network topology. No private VM addresses, employer systems, real cloud accounts or real identities are included. Supplements existing roadmap work; does not increment project counts.

## 1. Hybrid CyberLab and cloud assurance

Business objective: demonstrate traceable identity, telemetry and evidence handling without exposing the lab or sending private event data to public infrastructure.

```mermaid
flowchart LR
  subgraph ID["Identity boundary — authorized CyberLab"]
    D["DC01 / AD DS"]
    W["Windows test endpoint"]
    W -->|"Test identity authentication"| D
  end
  subgraph SOC["Monitoring boundary — access controlled"]
    S["Splunk / correlation"]
    Z["Wazuh / endpoint findings"]
    E["Sanitized evidence review"]
  end
  W -->|"Approved event collection"| S
  D -->|"AD audit events"| S
  W -->|"Endpoint telemetry"| Z
  S --> E
  Z --> E
  subgraph CI["CI review boundary — no cloud credentials"]
    PR["Proposed change"]
    G["Python reference policy gate"]
    PR --> G
  end
  subgraph AWS["Optional AWS sandbox"]
    K["KMS / separate key custodian"]
    B["Private evidence bucket"]
    K --> B
  end
  subgraph AZ["Optional Azure sandbox"]
    A["Entra ID / least privilege"]
    P["Private endpoint + DNS"]
    T["Storage / HTTPS only"]
    A --> P --> T
  end
  G -.->|"Reviewed plan; not automatic apply"| AWS
  G -.->|"Reviewed plan; not automatic apply"| AZ
  E -.->|"Only synthetic or approved redacted artifacts"| B
  E -.->|"Only synthetic or approved redacted artifacts"| T
```

### Trust boundaries and decisions

| Boundary | Decision | Rejected alternative | Verification |
|---|---|---|---|
| Identity → workloads | Test-only role matrix; separated admin identities; deny by default | Shared administrator credentials | Approved role succeeds; unmatched role fails; disabled account loses access |
| Workload → SIEM | Centrally collect approved audit events; restricted service identities | Broad interactive access to log servers | Positive event receipt, time correlation, heartbeat and collection-loss test |
| CI → cloud | Review change plan, gated workflow, no deployment credentials | Unreviewed automated apply | Positive / negative policy fixtures, approved plan, reviewer record |
| Evidence → storage | Redact before export; no public access; role-based retrieval | Publishing raw logs | Inspect actual access, read-only authorized test and unauthorized denial |
| Key governance | Scoped key usage, separation of key administration from data access | Broad key administration by application account | IAM/key policy review, access-denial test and audit record |
| Recovery | Explicit backup, versioning/restore process, measured RTO/RPO | Assuming enabled versioning proves recovery | Recovery rehearsal with timestamps and an independent review |

### Operational data flow

1. Synthetic AD/endpoint events flow into approved local collectors; not raw exports to GitHub.
2. Detection review produces sanitized metrics (event type, UTC time, test ID, expected/observed decision). Retain originals privately.
3. Change proposals run the isolated policy tests in CI. Cloud plans can contain secrets: use only synthetic fixtures in public CI.
4. Cloud deployment, actual private networking, IAM, logs, TLS, key permissions, restore, and teardown require separate scoped authorization and cost review.
5. Track evidence, exception expiry and remediation against the existing [roadmap](../ROADMAP.md).

## 2. AI security: least-privilege tool mediation

Business objective: let an isolated assistant query synthetic telemetry without treating text retrieved from logs or model output as authorization.

```mermaid
flowchart LR
  U["Authenticated lab user"] --> I["Server-derived identity / role"]
  U --> M["Model + untrusted input"]
  R["Synthetic documents / telemetry"] --> M
  M -->|"Proposed tool, not authorization"| G["Independent policy mediator"]
  I --> G
  H["Operation-specific approval"] --> G
  G -->|"Allowlisted read"| Q["Read synthetic telemetry"]
  G -->|"Approved mock write"| C["Mock incident queue"]
  G -->|"Deny unknown, external or sensitive action"| B["Blocked result"]
  Q --> L["Minimal audit record"]
  C --> L
  B --> L
```

| Threat | Design control | Acceptance evidence |
|---|---|---|
| Indirect instruction in retrieved text | Treat model/retrieval as untrusted; independent tool gate | Denial of untrusted/unknown context |
| Excessive tool permissions | Role-specific allowlist; no shell/network tools | Unknown tool and cross-role denial |
| Data exfiltration | Synthetic/public classification only; destination allowlist | External and restricted-data denial |
| Unapproved side effects | Bound approval for request and operation; no actual side effects in demo | Missing / wrong request / wrong operation approval denial |
| Incomplete audit | Log test ID, policy decision and minimal metadata; strip input content | Redacted audit review and documented retention |

The Python demo models a small deterministic decision point, not LLM prompt-injection resistance. Production must independently authenticate and derive metadata server-side, bind approval cryptographically to canonical request content and scope, enforce expiry and one-time consumption, minimize output, isolate tools and test bypasses. No AI system was deployed or security-tested live.

## 3. Live validation and decision record

| Gate | Current state | Required evidence |
|---|---|---|
| Actual lab isolation and baseline | Pending | Reviewed network topology and read-only node baselines |
| AWS / Azure plan and diagnostics | Proposed | Provider-validated plan, reviewer decision, native control configuration and live tests |
| AI runtime boundary | Offline reference only | Isolated VM test, trusted identity source, approval lifecycle, denial logs |
| Secure CI | Local tests only until GitHub run verified | Workflow run and artifact/log review |
| Governance | Pending | Independent review, risk owner, residual risk and disposition |

Architecture owner decision record: document context, options, selected design, consequences, owner, evidence, rollback and review date before changing any real environment. Never include employer or customer information.

# Proposed architecture diagrams
Editable Mermaid diagrams for the fictional project scenarios. Each diagram is conceptual and has not been deployed. Arrows describe data or control flows, not implicit authorization.

## Project 1 – Enterprise key management
```mermaid
flowchart LR
  U[Patient or claims user] -->|TLS| E[WAF and authenticated edge]
  E --> A[Private eFi application]
  A -->|Workload role| D[(Encrypted database / storage)]
  A -->|Authorized generate or decrypt DEK| K[AWS KMS / KEK]
  K -.->|Wrapped DEK| A
  D -.-> B[(Encrypted backups)]
  I[Privileged identity provider] -->|Time-bound admin| K
  K -->|CloudTrail| L[Restricted audit archive]
  A -->|Sanitized events| L
  L --> S[SOC / SIEM]
```
Key administrators do not automatically have data-decrypt privileges; application users do not have key administration privileges. The data boundary includes backups and their recoverable key dependencies.

## Project 2 – Bank detection and response
```mermaid
flowchart LR
  C[Online banking client] --> W[CDN / WAF / DDoS protection]
  W --> F[Firewall and monitored network]
  F --> A[Private banking application]
  A --> D[(Bank data zone)]
  W -->|Rate and health events| S[Central SIEM]
  F -->|Flow / IDS metadata| S
  A -->|Application and Wazuh FIM events| S
  D -->|Audit events| S
  S --> O[SOC triage]
  O --> P[Authorized incident commander and owners]
  P --> R[Recover and verify service / file integrity]
```

## Project 3 – Mobile appointment app
```mermaid
flowchart LR
  subgraph Device[Untrusted mobile client]
    M[CareConnect app]
    K[Keychain / Keystore-backed storage]
    M <--> K
  end
  M <-->|F1 OIDC authorization code + PKCE| I[Identity provider]
  M -->|F2 TLS + scoped token| G[API gateway]
  G -->|F3 Validated identity| A[Appointment service]
  A -->|F4 Object authorization / private connection| D[(Encrypted records)]
  A -->|F5 Minimal notification| N[Notification provider]
  G -->|F7 Redacted events| S[SOC audit archive]
  A -->|F7 Redacted events| S
```
Authorization remains at the service for each object. Storage F6 is on the client. External interfaces cross distinct trust boundaries.

## Project 4 – Secure HR cloud delivery
```mermaid
flowchart LR
  D[Developer] --> M[Protected merge review]
  M --> T[SAST / SCA / secrets / IaC tests]
  T --> B[Isolated trusted build]
  B --> V[Image scan / SBOM / provenance / signature]
  V --> S[Authorized staging]
  S --> Q[DAST / authz / restore tests]
  Q --> P[Independent production approval]
  P -->|Verify digest + short-lived OIDC role| R[Private cloud runtime]
  R --> H[(Encrypted HR data)]
  R --> L[Audit and drift monitoring]
  L --> X[Remediate / rollback known-good build]
```

## Project 5 – Vendor assurance lifecycle
```mermaid
flowchart TD
  R[Define security requirements VR-01 to VR-14] --> E[Obtain supplier evidence]
  E --> V[Verify scope, product version, SBOM, signature, tests]
  V --> D{Mandatory criteria pass and score at least 80?}
  D -->|No| B[Block award or remediate gap]
  B --> E
  D -->|Yes| A[Risk owner and procurement approval]
  A --> O[Monitor patches, incidents, updates and metrics]
  O --> N[Re-evaluate annually or after material change]
  N --> E
  O --> X[Offboard and verify data return / deletion]
```

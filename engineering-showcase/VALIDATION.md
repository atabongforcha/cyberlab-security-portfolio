# Implementation and acceptance plan

This register bridges the existing lab implementations, new reference controls and the pending UMGC acceptance criteria. Review the [UMGC live-status report](../umgc-modernized/VALIDATION-STATUS-2026-12-26.md); do not overwrite prior evidence.

| Priority | Work item | Acceptance criterion | Evidence | State |
|---|---|---|---|---|
| 1 | Lab inventory and isolation | Authorized scope, stable node baseline, collector reachability, time synchronization verified | Reviewed topology and sanitized baseline JSON | Pending |
| 2 | Identity & Zero Trust | Approved account can reach scoped resource, denied/disabled account cannot; resulting logs visible | Redacted test manifest and timestamped audit records | Pending |
| 3 | Detection engineering | Controlled synthetic positive/negative events delivered, correct alert and triage observed; telemetry-loss scenario tracked | Test ID, expected vs observed outcome, precision/recall only for labeled test cases, latency | Pending |
| 4 | Vulnerability management | Baseline findings prioritized, authorized remediation applied, retest validates resolution and records residual risk | Before/after counts, scope, exception owner | Pending |
| 5 | DevSecOps | Reference test suite executed on change; prohibited fixture fails; secretless CI | Local test transcript (33/33); GitHub run pending verification | Local reference passed |
| 6 | AWS optional sandbox | Provider-valid plan; least-privileged test identity; encryption, public access, TLS, audit, restore and denial verified | Sanitized plan summary, test outputs and reviewer decision | Pending |
| 7 | Azure optional sandbox | Provider-valid plan; private endpoint/DNS, Entra RBAC, storage HTTPS, denied public route and diagnostics | Redacted configuration and positive/negative tests | Pending |
| 8 | AI Security VM | Trusted authorization attributes, tool allowlist, approval bound to request; unauthorized tool and external destination denied | Runtime isolation, audit metadata and adversarial test outcomes | Offline reference passed; runtime pending |
| 9 | Digital forensics | Synthetic original and copy hashes match; altered copy fails; custody and UTC timeline reviewed | Hash manifest and redacted reviewer record | Pending |
| 10 | Governance and crisis | Decision owner, risk exception expiration, tabletop actions, recovery objectives reviewed | Independent review and closure criteria | Pending |

## Evidence record

For every case: stable roadmap/UMGC ID, UTC date, environment type, tool version, test objective, approved scope, expected result, observed result, pass/fail, sanitized evidence path, unresolved risks and reviewer. Explicitly distinguish synthetic evidence, live controlled lab, and independently reviewed design. Record metrics only for the verified sample/scope.

## Safe sequence

Inventory and preserve current state before any changes; prefer offline tests and read-only inspection. Take approved checkpoints and establish app-specific rollback before scoped deployment. For cloud, use dedicated sandbox accounts, a cost budget, teardown and access review. Do not alter production or publicly expose the lab. Never commit secrets, real identities, private topology, full logs, plan/state files or employer data. Publish only sanitized outcomes.

## Score target

A hiring-portfolio quality score is a subjective review, not a GitHub metric. A target of 95 requires strong representative architecture, repeatable code, reviewed controlled-live evidence, operational results and an honest presentation. A passed fixture alone cannot meet the live-evidence gate.

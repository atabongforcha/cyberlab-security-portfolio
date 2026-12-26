# Mobile Application and API Threat Modeling
CST 620 – Project 3 | Atabong Romanus Forcha | Modernized portfolio edition, December 2026

## Executive recommendation
A mobile application company's management requests a threat model before releasing its mobile product. Select a fictional patient appointment app, CareConnect, linking a mobile device to authenticated scheduling APIs. The original assignment permits a hypothetical app; this is a new design assumption, not a claim about the original implementation. Recommend a controlled pilot only after server-side authorization, token lifecycle, secure storage and privacy tests pass.

The app supports viewing appointments and submitting appointment requests. It does not collect clinical notes, payment details, contacts or precise location. Users may authenticate using device-supported authentication; the server still verifies identity and authorization for every relevant request. Android and iOS versions must be supported and patched under the organization’s documented lifecycle policy. Use synthetic users and records throughout.

## Architecture and data flows
| Flow / trust boundary | Assets and safeguards |
|---|---|
| F1 Device → identity provider | OAuth 2.0 authorization code with PKCE, OpenID Connect, system browser and validated redirect URI; no embedded client secret. |
| F2 Device → API gateway | TLS, validated server certificate, short-lived scoped access token; Wi-Fi or cellular treated as untrusted transport. |
| F3 Gateway → appointment service | Validate issuer, audience, expiration and signatures; enforce per-user object authorization at the service. |
| F4 Service → private database | Workload identity, parameterized queries, least-privilege account, encrypted storage; no public DB endpoint. |
| F5 Service → notification provider | Minimal notification content (no appointment details on lock screen by default); provider token restricted and rotated. |
| F6 Device local storage | Tokens in Android Keystore-backed storage or iOS Keychain where appropriate; minimum offline cache; no sensitive logs or backups. |
| F7 Services → SOC | Security metadata only; redact access tokens, session secrets and sensitive appointment data. |

Device hardware and platform services: biometric authentication can unlock a locally protected credential but is not by itself proof of remote authorization. Disable unnecessary permissions; review deep links, intents, inter-app sharing, clipboard behavior and OS backup policies. Do not rely on root/jailbreak checks as a sole security boundary. For managed enterprise devices, conditional access/MDM can supplement—not replace—server controls.

## STRIDE threat register
Rate likelihood and impact from 1 (low) to 3 (high). Score = L × I; 6–9 high, 3–4 medium, 1–2 low. Values are initial analyst estimates, not measured risks. Re-rate after controls are validated.

| Threat / actor / asset | Inherent → target score | Mitigation and owner |
|---|---|---|
| Spoofing: stolen token, external actor, session | 3×3=9 → 1×3=3 | Short token TTL, PKCE, revocation and risk-based reauth; IAM lead. |
| Tampering: modified appointment request, malicious client, record | 3×3=9 → 1×3=3 | Server-side ownership check, input schema, change audit; API owner. |
| Repudiation: disputed update, authenticated user, audit trail | 2×2=4 → 1×2=2 | Correlation ID, authenticated actor and UTC action log; SOC lead. |
| Information disclosure: unsafe local cache, lost device, medical metadata | 3×3=9 → 1×3=3 | Minimize stored data, secure platform storage, redact logs and backups; mobile lead. |
| Denial of service: excessive requests, external actor, availability | 2×3=6 → 1×3=3 | API quotas, per-user rate limits, health monitoring and recovery; SRE. |
| Elevation: broken object authorization, authenticated user, other users’ data | 3×3=9 → 1×3=3 | Deny by default; test every object access; no client-side role trust; API owner. |
| Information disclosure: insecure deep link or TLS, network actor, tokens | 2×3=6 → 1×3=3 | Verified links, redirect allowlist, TLS verification and no token in URL; mobile/IAM lead. |

## Security requirements and standards alignment
| ID | Release requirement | Mapping |
|---|---|---|
| MOB-01 | Application uses OS-backed secure storage; access tokens and private data are not logged, copied to plaintext cache or included in backups. | MASVS-STORAGE, MASVS-PRIVACY; SC-28. |
| MOB-02 | All service requests use TLS and certificate verification; invalid or untrusted certificates fail closed. | MASVS-NETWORK; SC-8. |
| MOB-03 | Every endpoint checks object ownership and privilege server-side; UI restrictions never authorize requests. | OWASP API1:2023, MASVS-AUTH; AC-3/AC-6. |
| MOB-04 | OIDC/PKCE, restricted redirects, short-lived tokens, refresh-token controls and logout/session revocation are tested. | MASVS-AUTH; IA-2, AC-12. |
| MOB-05 | App requests only needed permissions and uses verified links; notification payload contains no sensitive details. | MASVS-PLATFORM, MASVS-PRIVACY. |
| MOB-06 | Release build is signed; dependencies scanned; debug settings disabled; tampering risks assessed. | MASVS-CODE, MASVS-RESILIENCE; SI-7. |

Use OWASP MASVS as requirements and MASTG v2 test procedures as verification guidance; OWASP API Security Top 10 is an awareness/risk reference, not a complete testing standard. NIST SP 800-207 informs resource-centric identity and authorization; SP 800-53 mappings are illustrative controls. For a real healthcare deployment, privacy and legal teams must establish regulatory scope and data retention.

## Authorized validation plan
On the Windows 11 workstation, use Android Studio emulator and a locally hosted mock appointment API; use an iOS simulator only if a suitable Mac or authorized testing environment is available. MobSF can review an owned demo APK. Use a test identity provider, synthetic accounts A and B, isolated network and nonproduction certificates. Do not test third-party production apps or disable safeguards outside the test environment.

| Test ID | Procedure | Expected acceptance evidence |
|---|---|---|
| P3-T01 | Sign in as A and request A's appointment, then request B's synthetic appointment via sanctioned API test. | A allowed; B denied (403/404); no record fields leaked. |
| P3-T02 | Present expired token and revoke a test session. | Requests denied after expiry/revocation window; auditable events. |
| P3-T03 | Inspect approved debug build storage and logs after using synthetic records. | No plaintext tokens, personal record content or unsafe backup artifacts. |
| P3-T04 | Present an untrusted certificate in the controlled test environment. | TLS connection fails; no sensitive request transmitted. |
| P3-T05 | Inspect declared permissions, deep links and notification content. | Only approved permissions and routes; no sensitive notification payload. |
| P3-T06 | Review release configuration, signing and dependency report. | Signed build, debug disabled, no unresolved critical findings. |

Release decision: no critical or high unresolved authorization/storage/network findings; exceptions require written justification, owner, expiry and compensating controls. 100% of cross-user denial tests must pass. Record platform/OS/build and MASTG test identifier, observed result, screenshot/log, residual risk and retest. Android findings cannot automatically validate iOS. All tests and residual ratings remain unverified.

## References
- OWASP. Mobile Application Security Verification Standard (MASVS). https://mas.owasp.org/MASVS/02-Frontispiece/
- OWASP. (2026). MASTG v2.0.0 release. https://mas.owasp.org/news/2026/07/04/mastg-v200-release/
- OWASP. (2023). API1: Broken Object Level Authorization. https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/
- NIST. (2020). SP 800-207, Zero Trust Architecture. https://csrc.nist.gov/pubs/sp/800/207/final
- NIST. SP 800-53 Rev. 5. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

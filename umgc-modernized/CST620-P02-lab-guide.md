# CST 620 Project 2 – implementation and validation kit
Atabong Romanus Forcha | December 2026

## Status and scope
This package implements reproducible, labeled synthetic detection fixtures plus reference tests in Python. The workspace cannot access your private VMware VMs. No live Splunk search, Wazuh configuration, service restart, account logon attempt, flood, traffic-generation operation or real bank activity was performed. All six formal lab tests remain pending. The added edge-flow threshold of 200 connections is a provisional synthetic-lab criterion to make explicit the two-signal D-02 design. Do not use as a production threshold. D-03 uses a synthetic case identifier and a simple five-minute sequence; actual Windows event normalization differs. D-04 uses synthetic checkpoints, not real collector downtime.

## Step 1 – Confirm the existing lab
Start DC01, WIN11-CLIENT01, SPLUNK01 and SIEM01 in VMware Workstation (do not start Kali or Metasploitable for this exercise). Confirm the VMs share your authorized private lab network and have synchronized clocks. Never expose management dashboards or SSH to the Internet or share passwords, API keys or unredacted configuration files.

On **WIN11-CLIENT01 and DC01**, open PowerShell and run these read-only commands; no need to change account settings:
```powershell
hostname
Get-Date -Format o
Get-NetIPAddress -AddressFamily IPv4 | Where-Object {$_.IPAddress -notlike '127.*'} | Select-Object InterfaceAlias,IPAddress,PrefixLength
Get-Service -Name WazuhSvc,SplunkForwarder -ErrorAction SilentlyContinue | Select-Object Name,Status
```
On **SPLUNK01** and **SIEM01**, run:
```bash
hostname
date -Is
ip -br -4 address
systemctl is-active splunk Splunkd wazuh-manager wazuh-indexer wazuh-dashboard filebeat
```
A service may have a different name or legitimately be absent on a given VM. Record outputs or screenshots; redact private non-lab data. Confirm Splunk Web works on the existing URL and Wazuh shows the Windows agent active. If you have changed names, IPs, versions, or agents, reconcile before proceeding.

## Step 2 – Project tests P2-T01 and P2-T02: Wazuh file integrity
1. On WIN11-CLIENT01, use an elevated PowerShell session only for the agent configuration. Create a dedicated harmless baseline:
```powershell
New-Item -ItemType Directory -Path C:\CST620-Lab\FIM -Force
Set-Content -LiteralPath C:\CST620-Lab\FIM\transaction-demo.txt -Value 'CST620 synthetic baseline'
Get-FileHash -LiteralPath C:\CST620-Lab\FIM\transaction-demo.txt -Algorithm SHA256
```
2. Verify the agent is installed and connected. Review the existing syscheck/central group configuration, then back up the agent config before edits:
```powershell
$cfg = 'C:\Program Files (x86)\ossec-agent\ossec.conf'
Copy-Item -LiteralPath $cfg -Destination ($cfg + '.cst620-' + (Get-Date -Format yyyyMMdd-HHmmss) + '.bak')
Select-String -LiteralPath $cfg -Pattern '<syscheck>','</syscheck>','<disabled>','<directories'
```
3. Use an elevated editor to add only the directories element in wazuh/fim-snippet.xml to the existing active syscheck block (no duplicated blocks, no disabling other monitoring). If centralized config governs FIM, use a dedicated lab group/approved scoped edit instead. Check XML structure and review the diff. Restart **only WIN11-CLIENT01's Wazuh agent** during a planned test. If it stops reporting, restore the verified backup and restart.
```powershell
Restart-Service -Name WazuhSvc
Get-Service -Name WazuhSvc
Select-String -Path 'C:\Program Files (x86)\ossec-agent\ossec.log' -Pattern '(6016)','(6009)','(6012)' -SimpleMatch | Select-Object -Last 15
```
4. Ensure the baseline scan finishes after configuration. Record the baseline SHA-256, then simulate an unapproved change inside the test directory (P2-T01):
```powershell
Get-Date -Format o
Add-Content -LiteralPath C:\CST620-Lab\FIM\transaction-demo.txt -Value 'P2-T01 unapproved simulated edit'
Get-FileHash -LiteralPath C:\CST620-Lab\FIM\transaction-demo.txt -Algorithm SHA256
```
5. In Wazuh, open Endpoint Security → File Integrity Monitoring, filter to WIN11-CLIENT01 and the test file, and export the finding (exact labels may differ by version). Capture time, agent, alert/rule ID, path and before/after checksums if supplied. Compare the actual hashes. Basic realtime FIM may not include actor/process; who-data needs additional configuration. Do not claim attribution without supporting telemetry.
6. For P2-T02 first record an approved lab change ticket CHG-P2-T02 with the exact path, owner, time window and intended change. Record timestamp, append 'P2-T02 approved simulated edit' to the same file, hash, and verify the FIM alert. Triage the approved change as benign; do not suppress FIM globally. Verify the change matches the ticket. Evidence: ticket, event, disposition, hashes and actual alert delay.

## Step 3 – SPLUNK01: synthetic P2-T03 / P2-T04
1. On Splunk Web open Settings → Indexes. Create an isolated event index named bank_lab only if it does not already exist and you are authorized. Never change existing indexes or configure public inputs.
2. Open Add Data → Upload. Choose fixtures/synthetic_events.jsonl. Select a JSON source type (e.g., _json), preview one JSON record per event, check timestamp and extracted fields. Set index bank_lab. Upload **once**. Do not import ground_truth.csv as telemetry; it is the independent test key. JSON file timestamps are fixed UTC on 2026-12-26; use an appropriate absolute or All time search range.
3. Confirm ingestion using Search & Reporting:
```spl
index=bank_lab run_id="P2-20261226-A" synthetic=true
| stats count by kind
```
Compare total counts to evidence/offline_summary.json and breakouts in the offline CSV/fixture; if duplicated, stop and use a unique run ID or a separate test index (do not delete unrelated data). Check run_id, case_id, status, latency_ms, edge_connections and minute_epoch extraction; adjust source type if required.
4. Paste splunk/D02_availability.spl into Search. Export the complete twenty-row output. A01–A10 should alert; A11–A20 should not. Compare against fixtures/ground_truth.csv. This logic requires both service degradation and an edge-flow signal, not merely high traffic. A19–A20 indicate app degradation without corroborating edge flow, which should be routed to a separate application-health investigation, not ignored.
5. Once a query has been verified, save it as a dedicated report named CST620 D02 Availability (Synthetic). For a future real detection, normalize actual sources, baseline seasonality and schedule a separate alert only after verifying collection delay and duplicate suppression. Do not deploy the synthetic fixture query as a production alert.

## Step 4 – Auth context P2-T05
First validate synthetic query splunk/D03_synthetic_auth.spl in the same index. It should report L01–L03 positive and L04–L06 negative without any real password attempts. Then use your existing Splunk dashboard and previously collected DC01 Security events 4625 and 4740 (no forced lockouts). Inspect actual event fields for TargetUserName, CallerComputerName, source IP if present, timestamps and domain. Correlate same normalized account/domain and 4625 events preceding 4740 within the selected window. Export only sanitized events. A lockout alone does not establish credential attack; stale service credentials are another plausible cause. If no relevant historical evidence is present, record the synthetic test result separately and leave live correlation pending.

## Step 5 – Visibility gap P2-T06
Validate splunk/D04_synthetic_gap.spl: H03–H05 alert; H01, H02, H06 do not. H02 is exactly 300 s, which is not greater than five minutes. Confirm a missing heartbeat is flagged even when no heartbeat event exists. Recovery H06 demonstrates expected healthy checkpoint. Never stop an existing SOC collector or the lab's Wazuh manager/Splunk service. In the live lab, create a dedicated disposable test heartbeat source and prove gap detection/recovery with scoped maintenance, then remove the temporary input. Confirm normal telemetry remained intact. Until that exercise has been executed, P2-T06 remains pending.

## Step 6 – Record and submit evidence
Use evidence/live_validation_register.csv. For each test, include actual UTC test and alert times, versions, sanitized screenshots or query export, observed vs expected result and corrective actions. Do not report the five-minute detection SLA as met from fixture timestamps or Python execution. Use observed event arrival and alert issuance. Precision = TP/(TP+FP); recall = TP/(TP+FN), computed on the actual exported test outputs by comparing case IDs to ground_truth.csv. Targets are >=90% each. One scripted test set does not establish effectiveness against real-world attacks.

## Source documentation
- Wazuh FIM basic settings: https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/basic-settings.html
- Wazuh FIM proof of concept: https://documentation.wazuh.com/current/proof-of-concept-guide/poc-file-integrity-monitoring.html
- Wazuh local config: https://documentation.wazuh.com/current/user-manual/reference/ossec-conf/
- Splunk upload: https://help.splunk.com/en/splunk-enterprise/get-started/get-data-in/9.4/how-to-get-data-into-your-splunk-deployment/upload-data
- Splunk stats syntax: https://help.splunk.com/en/splunk-enterprise/search/spl-search-reference/9.3/search-commands/stats

# Command: `sentinel-ctl sbom status`

## 1. Description & Architectural Duty
`sentinel-ctl sbom status` audits the active state of the **Live-SBOM Runtime Memory Integrity Engine**, checking for `live_sbom.json` on disk (`/etc/sentinel/live_sbom.json` or SSFS `Config/live_sbom.json`), `sys_enter_mprotect` tracepoint attachment, TPM 2.0 attestation, W^X `SIGKILL` enforcement mode, and memory page transition statistics.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo sbom status`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl sbom status
# Via aryo umbrella:
aryo sbom status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sbom status` | Yes | Displays Live-SBOM manifest status, eBPF tracepoint state, reaction SLA, and drift counters. |

---

## 4. Practical Examples

### Example 1: Inspect Live-SBOM Runtime Status
```bash
sentinel-ctl sbom status
```
**Verified Empirical Output:**
```text
========================================================================================================
                 ARYORITHM LIVE-SBOM: RUNTIME MEMORY INTEGRITY STATUS
========================================================================================================
  Manifest Status     : ACTIVE ON DISK (/etc/sentinel/live_sbom.json)
  In-Kernel Engine    : ATTACHED (sys_enter_mprotect tracepoint)
  Hardware Attestation: TPM 2.0 Silicon Root Anchored
  W^X Enforcement     : STRICT (SIGKILL on unauthorized PROT_EXEC)
  Reaction SLA        : < 1.0 µs
--------------------------------------------------------------------------------------------------------
  • Total Memory Page Transitions Intercepted : 1,428
  • Fileless Shellcode Injections Prevented   : 0
  • Active Protected Memory Regions           : 100% Invariant Compliant
========================================================================================================
```

---

## 5. Real-World Operational Scenario
**Continuous Host Integrity Auditing (`23_airgapped_cwpp_host_integrity`):** SOC operators verify that in-kernel W^X protection remains attached and 100% invariant-compliant across mission-critical edge nodes.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/09_sbom_status.sh`
* **Backed Live Scenario:** `23_airgapped_cwpp_host_integrity`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/09_sbom_status.sh --verbose
```

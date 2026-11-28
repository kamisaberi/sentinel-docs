# Command: `aryo status`

## 1. Description & Architectural Duty
`aryo status` delegates directly (`execvp`) to `sentinel-ctl status`, providing operators with a one-word master health check covering commercial licensing, physical TPM 2.0 / DMI hardware root, eBPF map state, SSFS cache, active Tier A/B/C edge extensions, and the active 4-stage `model_routes.yaml` routing DAG.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 1 (`sentinel-ctl`)
* **Underlying Binary:** `/usr/local/bin/aryo` -> `/usr/local/bin/sentinel-ctl`

---

## 2. Command Syntax & Instructions
```bash
aryo status
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `status` | Yes | Invokes `sentinel-ctl status` to audit all five local edge appliance health pillars. |

---

## 4. Practical Examples

### Example 1: One-Command Edge Appliance Audit
```bash
aryo status
```
**Verified Empirical Output (Summary):**
```text
  [1] Cryptographic Identity & Licensing: ACTIVE LICENSE LOADED (/etc/sentinel/license.lic)
  [2] In-Kernel eBPF/XDP Mitigation Subsystem: IN-PROCESS RUNTIME
  [3] Central Asset Cache Engine: /home/kami/.sentinel/artifacts/downloads
  [4] Active Edge Extensions Runtime: Tier A: 2 active | Tier C: 24 active | Tier B: 0 active
  [5] Routing DAG Profile: /etc/sentinel/model_routes.yaml (4-Stage Pipeline)
```

---

## 5. Real-World Operational Scenario
**Unified Operator Triage:** The first command any field engineer runs upon logging into a Sentinel edge node to verify overall system health before investigating alerts.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/02_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/02_status.sh --verbose
```

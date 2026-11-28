# Command: `sentinel-ctl 5g status`

## 1. Description & Architectural Duty
`sentinel-ctl 5g status` displays real-time **3GPP 5G/6G N3 GTP-U (`UDP :2152`) network slicing telemetry**, enumerating provisioned Tunnel Endpoint Identifiers (TEIDs), slice types (`URLLC` SST `2:1` vs. `eMBB` SST `1:1`), allowed OT/IT destination ports, isolation posture, and in-kernel violation drop counters (`< 0.84 µs` SLA).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo 5g status`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl 5g status
# Via aryo umbrella:
aryo 5g status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `5g status` | Yes | Prints the active 5G/6G GTP-U slice isolation table and in-kernel drop metrics. |

---

## 4. Practical Examples

### Example 1: Inspect Active 5G Slice Telemetry
```bash
sentinel-ctl 5g status
```
**Verified Empirical Output:**
```text
========================================================================================================
                       ARYORITHM BLACKBOX SENTINEL: 5G/6G SLICE TELEMETRY
========================================================================================================
TEID            SLICE TYPE  SST:SD    ALLOWED PORTS           ISOLATION         STATUS
--------------------------------------------------------------------------------------------------------
0x00000100      URLLC       2:1       502, 102, 2404          Strict (Air-Gap)  PASS (< 0.84 µs)
0x00000200      eMBB        1:1       80, 443, 8554           Strict            PASS (PLC Blocked)
--------------------------------------------------------------------------------------------------------
  • In-Kernel Slice Violations Dropped : 0 packets
  • Unmapped Rogue TEIDs Dropped      : 0 packets
========================================================================================================
```

### Example 2: Audit Slices After Running a Synthetic Slice-Hopping Drill
```bash
aryo 5g blast-test lo && sentinel-ctl 5g status
```

---

## 5. Real-World Operational Scenario
**Private 5G Industrial UPF Monitoring (`21_5g_upf_slicing_governor`):** Telecom and OT operators verify that URLLC PLC traffic (`502`, `102`, `2404`) remains strictly isolated from eMBB camera/web slices (`80`, `443`, `8554`).

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/05_5g_status.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/05_5g_status.sh --verbose
```

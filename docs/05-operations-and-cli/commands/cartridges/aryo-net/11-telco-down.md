# Command: `aryo net telco-down`

## 1. Description & Architectural Duty
`aryo net telco-down` cleanly dismantles the running **`telco_5g_fintech_grid`** Docker Compose project, stopping and removing all 11 containers, deleting `matrix_telco_5g_fintech_grid_telco-fintech-net`, and purging its SSFS workspace.

* **Architectural Tier:** Tier 2 (`net-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`

---

## 2. Command Syntax & Instructions
```bash
aryo net telco-down
# Direct binary invocation:
aryo-net telco-down
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `telco-down` | Yes | Stops and removes all `telco_5g_fintech_grid` containers and bridge networks. |

---

## 4. Practical Examples

### Example 1: Dismantle Running 5G/FinTech Mesh
```bash
aryo net telco-down
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_telco_5g_fintech_grid...
[+] Scenario 'telco_5g_fintech_grid' dismantled successfully.
```

### Example 2: Confirm Clean Port Release
```bash
aryo net telco-down && aryo net telco-status
```

---

## 5. Real-World Operational Scenario
**Post-Demo Range Cleanup:** Releases host ports `:50051`, `:9443`, and `:9444` after concluding a telecom or financial risk demo so another cartridge twin can launch cleanly.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/11_telco_down.sh`
* **Backed Live Scenario:** `telco_5g_fintech_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/11_telco_down.sh --verbose
```

# Command: `aryo scenario up`

## 1. Description & Architectural Duty
`aryo scenario up <slug>` is the primary high-level operator shortcut for launching any provisioned digital twin from the SSFS Scenario Catalog. It delegates directly to `python3 /home/kami/sentinel-matrix/tools/scenario_engine.py load <slug>`, compiling `scenario.yaml` + `pack://` URIs into an isolated SSFS workspace and booting all containers (`matrix-nexus`, edge nodes, devices, apparatus) in detached mode.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 3 (`sentinel-matrix/tools/scenario_engine.py`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo scenario up <slug>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<slug>` | Yes | Provisioned scenario slug in `~/.sentinel/scenarios/catalog/` (e.g., `05_drinking_water_dosing_guard`). |

---

## 4. Practical Examples

### Example 1: Launch Municipal Water Dosing Digital Twin
```bash
aryo scenario up 05_drinking_water_dosing_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```
**Verified Empirical Output:**
```text
[+] Scenario '05_drinking_water_dosing_guard' is LIVE across custom networks & volumes!
```

### Example 2: Launch 5G UPF Slicing Twin
```bash
aryo scenario up 21_5g_upf_slicing_governor
```

---

## 5. Real-World Operational Scenario
**One-Command Live Digital Twin Boot:** Launches any of the 50 pre-provisioned industry scenarios in ~6 seconds without needing to remember `scenario.yaml` paths or Docker Compose flags.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/05_scenario_up_down.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/05_scenario_up_down.sh --verbose
```

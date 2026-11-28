# Command: `aryo scenario down`

## 1. Description & Architectural Duty
`aryo scenario down <slug>` is the high-level operator shortcut for dismantling an active digital twin scenario. It delegates directly to `python3 /home/kami/sentinel-matrix/tools/scenario_engine.py down --name <slug>`, stopping and removing all containers, deleting the isolated Docker bridge subnet, and purging the temporary SSFS workspace.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 3 (`sentinel-matrix/tools/scenario_engine.py`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo scenario down <slug>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<slug>` | Yes | Running scenario slug to dismantle cleanly. |

---

## 4. Practical Examples

### Example 1: Tear Down Active Water Dosing Scenario
```bash
aryo scenario down 05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_05_drinking_water_dosing_guard...
[+] Scenario '05_drinking_water_dosing_guard' dismantled successfully.
```

---

## 5. Real-World Operational Scenario
**Clean Scenario Switching:** Releases host C2/telemetry ports (`:50051`, `:9443`, `:9444`, `:15701+`) immediately after concluding a scenario demonstration so the next scenario can boot cleanly.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/05_scenario_up_down.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/05_scenario_up_down.sh --verbose
```

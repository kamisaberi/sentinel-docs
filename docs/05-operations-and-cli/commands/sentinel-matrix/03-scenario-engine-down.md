# Command: `scenario_engine.py down`

## 1. Description & Architectural Duty
`scenario_engine.py down` cleanly dismantles a specific running SSFS scenario project (`docker compose -p matrix_<name> down --remove-orphans`), removes its isolated Docker bridge network, and safely purges its temporary SSFS workspace directory (even if prior runs left root-owned files). When `--name` is omitted, it dismantles **every** active scenario workspace under `~/.sentinel/scenarios/workspaces/`.

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/scenario_engine.py`
* **Umbrella Equivalent:** `aryo scenario down <slug>` or `aryo matrix scenario down [--name <slug>]`

---

## 2. Command Syntax & Instructions
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py down [--name <slug>]
# Via aryo umbrella:
aryo scenario down <slug>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--name <slug>` | Optional | Target scenario slug to tear down. Omit to cleanly dismantle all active scenario workspaces. |

---

## 4. Practical Examples

### Example 1: Dismantle a Specific Running Scenario
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py down --name 05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_05_drinking_water_dosing_guard...
[+] Scenario '05_drinking_water_dosing_guard' dismantled successfully.
```

### Example 2: Global Cleanup of All Active Scenario Workspaces
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py down
```

---

## 5. Real-World Operational Scenario
**Clean Subnet & Port Reclamation:** Guarantees zero orphaned Docker bridges, containers, or root-owned workspace files remain on the host between consecutive scenario evaluations.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/03_scenario_engine_down.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/03_scenario_engine_down.sh --verbose
```

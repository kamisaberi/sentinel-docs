# Command: `scenario_engine.py status`

## 1. Description & Architectural Duty
`scenario_engine.py status` inspects all active containers belonging to a specific compiled SSFS scenario workspace (via `docker compose -p matrix_<name> ps`) or lists all running `matrix-*` containers across the host when `--name` is omitted.

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/scenario_engine.py`
* **Umbrella Equivalent:** `aryo matrix scenario status [--name <slug>]`

---

## 2. Command Syntax & Instructions
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py status [--name <slug>]
# Via aryo umbrella:
aryo matrix scenario status --name <slug>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--name <slug>` | Optional | Filters output to the specific SSFS scenario workspace `docker-compose.<slug>.yml`. |

---

## 4. Practical Examples

### Example 1: Inspect a Specific Running Scenario
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py status --name 05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
NAME                                              SERVICE        STATUS                   PORTS
matrix-apparatus-05_drinking_water_dosing_guard   apparatus-01   Up 6 seconds             0.0.0.0:18205->8090/tcp
matrix-device-01-05_drinking_water_dosing_guard   device-01      Up 5 seconds             0.0.0.0:15701->502/tcp
matrix-edge-01-05_drinking_water_dosing_guard     edge-01        Up 1 second
matrix-nexus                                      nexus          Up 5 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
```

### Example 2: Inspect All Running `matrix-*` Containers Globally
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py status
```

---

## 5. Real-World Operational Scenario
**Live Digital Twin Telemetry Verification:** Used to verify exact host port mappings (`15701`–`15703` Modbus, `18205` Apparatus control, `9443` Nexus REST) before querying live metrics or injecting attacks.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/02_scenario_engine_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/02_scenario_engine_status.sh --verbose
```

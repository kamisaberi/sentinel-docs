# Command: `aryo matrix scenario status`

## 1. Description & Architectural Duty
`aryo matrix scenario status` delegates directly to `python3 /home/kami/sentinel-matrix/tools/scenario_engine.py status`, displaying live Docker container states, health checks, and host port bindings for an active sovereign digital twin scenario.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 3 (`sentinel-matrix/tools/scenario_engine.py`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo matrix scenario status [--name <slug>]
```

---

## 3. Arguments & Options
| Flag | Required | Description |
| :--- | :---: | :--- |
| `--name <slug>` | Optional | Targets a specific SSFS scenario workspace; omit to list all active `matrix-*` containers globally. |

---

## 4. Practical Examples

### Example 1: Inspect Running Water Dosing Twin via `aryo matrix`
```bash
aryo matrix scenario status --name 05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
NAME                                              SERVICE        STATUS                   PORTS
matrix-apparatus-05_drinking_water_dosing_guard   apparatus-01   Up 6 seconds             0.0.0.0:18205->8090/tcp
matrix-device-01-05_drinking_water_dosing_guard   device-01      Up 5 seconds             0.0.0.0:15701->502/tcp
matrix-edge-01-05_drinking_water_dosing_guard     edge-01        Up 1 second
matrix-nexus                                      nexus          Up 5 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
```

---

## 5. Real-World Operational Scenario
**Unified Cyber-Range Monitoring:** Allows operators to inspect running scenario containers, health status, and dynamically mapped OT ports (`15701`–`15703`, `18205`) without leaving the `aryo` interface.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/10_matrix_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/10_matrix_status.sh --verbose
```

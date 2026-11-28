# Command: `make -C sentinel-matrix scenario-status`

## 1. Description & Architectural Duty
`make -C /home/kami/sentinel-matrix scenario-status` is the Makefile orchestration wrapper around `python3 tools/scenario_engine.py status`, enabling consistent Make-driven cyber-range lifecycle control alongside `scenario-up`, `scenario-down`, `scenario-restart`, and `scenario-pack`.

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying File:** `/home/kami/sentinel-matrix/Makefile`
* **Umbrella Equivalent:** `aryo matrix scenario-status`

---

## 2. Command Syntax & Instructions
```bash
make -C /home/kami/sentinel-matrix scenario-status [NAME=<slug>]
```

---

## 3. Arguments & Options
| Variable | Required | Description |
| :--- | :---: | :--- |
| `NAME=<slug>` | Optional | Passes `--name <slug>` to `scenario_engine.py status` to inspect a specific scenario project. |

---

## 4. Practical Examples

### Example 1: Inspect Active Water Dosing Scenario via Make
```bash
make -C /home/kami/sentinel-matrix scenario-status NAME=05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
NAME                                              SERVICE        STATUS                   PORTS
matrix-apparatus-05_drinking_water_dosing_guard   apparatus-01   Up 6 seconds             0.0.0.0:18205->8090/tcp
matrix-edge-01-05_drinking_water_dosing_guard     edge-01        Up 1 second
matrix-nexus                                      nexus          Up 5 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
```

### Example 2: Inspect All Matrix Containers via Make
```bash
make -C /home/kami/sentinel-matrix scenario-status
```

---

## 5. Real-World Operational Scenario
**Makefile-Driven Lab & CI Automation:** Provides a uniform Make target interface for launching (`scenario-up`), auditing (`scenario-status`), and dismantling (`scenario-down`) digital twins from automation pipelines.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/07_makefile_scenario_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/07_makefile_scenario_status.sh --verbose
```

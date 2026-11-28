# Command: `aryo motion cobot-up`

## 1. Description & Architectural Duty
`aryo motion cobot-up` compiles and launches the **8-container `robotics_can_ethercat_grid` digital twin** (`10.240.70.0/24`) via `scenario_engine.py`, booting `matrix-nexus`, three edge Sentinel guards (`edge-cobot-01`, `edge-mining-02`, `edge-amr-03`), three motion apparatus generators (`apparatus-cobot`, `apparatus-canfd`, `apparatus-amr`), and `matrix-motion-wire-gen`.

* **Architectural Tier:** Tier 2 (`motion-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`

---

## 2. Command Syntax & Instructions
```bash
aryo motion cobot-up
# Direct binary invocation:
aryo-motion cobot-up
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `cobot-up` | Yes | Launches the `robotics_can_ethercat_grid` multi-container simulation mesh in detached mode. |

---

## 4. Practical Examples

### Example 1: Deploy Robotics Digital Twin
```bash
aryo motion cobot-up
aryo motion cobot-status
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: robotics_can_ethercat_grid
================================================================================
[*] Resolved Topology : /home/kami/motion-guard/scenarios/robotics_can_ethercat_grid/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/robotics_can_ethercat_grid/docker-compose.robotics_can_ethercat_grid.yml

[+] Scenario 'robotics_can_ethercat_grid' is LIVE across custom networks & volumes!
```

### Example 2: Full Motion Verification Drill
```bash
aryo motion cobot-up && aryo motion bench && aryo motion verify-ethercat && aryo motion verify-can && aryo motion cobot-down
```

---

## 5. Real-World Operational Scenario
**Robotics OEM & Mining Fleet Demonstration:** Spins up an integrated EtherCAT cobot, CAN-FD mining truck, and ShmRing AMR range in seconds to validate deterministic safety clamping under live attack playback.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/09_cobot_up.sh`
* **Backed Live Scenario:** `robotics_can_ethercat_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/09_cobot_up.sh --verbose
```

# Command: `aryo aerospace sim-swarm`

## 1. Description & Architectural Duty
`aryo aerospace sim-swarm` compiles and launches the **Autonomous UAV Swarm Tactical Defense Twin** (`uav_swarm_tactical_defense` on `10.240.52.0/24`) via `scenario_engine.py`. It boots `matrix-nexus`, `matrix-uav-alpha`, `matrix-uav-gcs` (Ground Control Station), and `matrix-ew-spoofer` (Electronic Warfare GPS/telecommand spoofer).

* **Architectural Tier:** Tier 2 (`ccsds-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace sim-swarm
# Direct binary invocation:
aryo-aerospace sim-swarm
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sim-swarm` | Yes | Launches the `uav_swarm_tactical_defense` multi-container simulation mesh in detached mode. |

---

## 4. Practical Examples

### Example 1: Deploy UAV Swarm Digital Twin
```bash
aryo aerospace sim-swarm
aryo aerospace sim-swarm-status
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: uav_swarm_tactical_defense
================================================================================
[*] Resolved Topology : /home/kami/ccsds-guard/scenarios/uav_swarm_tactical_defense/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/uav_swarm_tactical_defense/docker-compose.uav_swarm_tactical_defense.yml

[+] Scenario 'uav_swarm_tactical_defense' is LIVE across custom networks & volumes!
```

### Example 2: Complete Aerospace Drill Lifecycle
```bash
aryo aerospace sim-swarm && aryo aerospace verify-stanag && aryo aerospace verify-ccsds && aryo aerospace sim-swarm-down
```

---

## 5. Real-World Operational Scenario
**Defense Customer Live Demo & Anti-Spoof Validation:** Spins up an isolated UAV swarm EW range in seconds to demonstrate live STANAG 4586 anti-replay, 3D kinematic teleportation detection, and Nexus C2 telemetry.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/07_sim_swarm.sh`
* **Backed Live Scenario:** `uav_swarm_tactical_defense`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/07_sim_swarm.sh --verbose
```

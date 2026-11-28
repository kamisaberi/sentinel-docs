# Command: `aryo aerospace sim-swarm-down`

## 1. Description & Architectural Duty
`aryo aerospace sim-swarm-down` cleanly dismantles the running **Autonomous UAV Swarm Tactical Defense Twin** (`matrix_uav_swarm_tactical_defense`), removing all containers, its isolated Docker bridge network (`uav-tactical-net`), and its temporary SSFS workspace.

* **Architectural Tier:** Tier 2 (`ccsds-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace sim-swarm-down
# Direct binary invocation:
aryo-aerospace sim-swarm-down
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sim-swarm-down` | Yes | Stops and removes all `uav_swarm_tactical_defense` containers and networks. |

---

## 4. Practical Examples

### Example 1: Dismantle Running Swarm Mesh
```bash
aryo aerospace sim-swarm-down
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_uav_swarm_tactical_defense...
[+] Scenario 'uav_swarm_tactical_defense' dismantled successfully.
[aryo-aerospace] Tearing down Tactical UAV Swarm Simulation Mesh...
```

### Example 2: Verify Clean Host Port Release
```bash
aryo aerospace sim-swarm-down && aryo aerospace sim-swarm-status
```

---

## 5. Real-World Operational Scenario
**Post-Exercise Range Reset:** Releases host C2 ports (`:50051`, `:9443`, `:9444`) and Docker bridge subnets after completing a UAV swarm anti-spoofing test so other cartridge twins can be launched without port collisions.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/08_sim_swarm_down.sh`
* **Backed Live Scenario:** `uav_swarm_tactical_defense`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/08_sim_swarm_down.sh --verbose
```

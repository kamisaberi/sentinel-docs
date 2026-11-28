# Command: `aryo aerospace sim-swarm-status`

## 1. Description & Architectural Duty
`aryo aerospace sim-swarm-status` inspects the live Docker container table, health states, ports, and subnets for the active Autonomous UAV Swarm simulation mesh (`uav_swarm_tactical_defense` or any running aerospace `matrix-*` scenario).

* **Architectural Tier:** Tier 2 (`ccsds-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace sim-swarm-status
# Direct binary invocation:
aryo-aerospace sim-swarm-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sim-swarm-status` | Yes | Displays running `matrix-*` UAV swarm and GCS containers, health, and port mappings. |

---

## 4. Practical Examples

### Example 1: Inspect Active UAV Swarm Containers
```bash
aryo aerospace sim-swarm-status
```
**Verified Empirical Output (while `16_nato_stanag_4586_filter` is live):**
```text
NAMES                                         STATUS                    PORTS
matrix-edge-01-16_nato_stanag_4586_filter     Up 5 seconds
matrix-nexus                                  Up 10 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
matrix-device-01-16_nato_stanag_4586_filter   Up 10 seconds             0.0.0.0:15701->502/tcp
```

### Example 2: Scripted Health Check Before Running GPS Spoofing Drill
```bash
aryo aerospace sim-swarm-status | grep -q "healthy" && aryo lab uav-gps-spoof
```

---

## 5. Real-World Operational Scenario
**Tactical EW Range Monitoring:** Confirms `matrix-uav-alpha`, `matrix-uav-gcs`, `matrix-ew-spoofer`, and `matrix-nexus` are healthy before initiating electronic warfare replay drills.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/06_sim_swarm_status.sh`
* **Backed Live Scenario:** `16_nato_stanag_4586_filter`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/06_sim_swarm_status.sh --verbose
```

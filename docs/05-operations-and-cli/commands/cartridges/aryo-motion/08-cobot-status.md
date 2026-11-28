# Command: `aryo motion cobot-status`

## 1. Description & Architectural Duty
`aryo motion cobot-status` inspects the live Docker container table, health states, exposed ports, and bridge networks of the active robotics simulation mesh (`robotics_can_ethercat_grid` or any running `matrix-*` motion scenario).

* **Architectural Tier:** Tier 2 (`motion-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`

---

## 2. Command Syntax & Instructions
```bash
aryo motion cobot-status
# Direct binary invocation:
aryo-motion cobot-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `cobot-status` | Yes | Lists running `matrix-*` cobot, CAN-FD mining truck, AMR, and Nexus containers. |

---

## 4. Practical Examples

### Example 1: Inspect Active Cobot Twin Containers
```bash
aryo motion cobot-status
```
**Verified Empirical Output (while `28_cobot_iso13849_governor` is live):**
```text
NAMES                                         STATUS                    PORTS
matrix-edge-01-28_cobot_iso13849_governor     Up 5 seconds
matrix-nexus                                  Up 10 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
matrix-device-01-28_cobot_iso13849_governor   Up 10 seconds             0.0.0.0:15701->502/tcp
```

---

## 5. Real-World Operational Scenario
**Robotics Cyber-Range Health Audit:** Confirms `matrix-edge-cobot-01`, `matrix-edge-mining-02`, `matrix-edge-amr-03`, and `matrix-nexus` are healthy before executing EtherCAT or CAN-FD injection drills.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/08_cobot_status.sh`
* **Backed Live Scenario:** `28_cobot_iso13849_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/08_cobot_status.sh --verbose
```

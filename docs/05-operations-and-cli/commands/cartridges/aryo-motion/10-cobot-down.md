# Command: `aryo motion cobot-down`

## 1. Description & Architectural Duty
`aryo motion cobot-down` cleanly dismantles the running **`robotics_can_ethercat_grid`** Docker Compose project, stops and removes all 8 containers, deletes `matrix_robotics_can_ethercat_grid_motion-bus-net`, and purges its temporary SSFS workspace.

* **Architectural Tier:** Tier 2 (`motion-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`

---

## 2. Command Syntax & Instructions
```bash
aryo motion cobot-down
# Direct binary invocation:
aryo-motion cobot-down
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `cobot-down` | Yes | Stops and removes all `robotics_can_ethercat_grid` containers and bridge networks. |

---

## 4. Practical Examples

### Example 1: Dismantle Running Robotics Mesh
```bash
aryo motion cobot-down
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_robotics_can_ethercat_grid...
[+] Scenario 'robotics_can_ethercat_grid' dismantled successfully.
```

### Example 2: Confirm Clean Port Release
```bash
aryo motion cobot-down && aryo motion cobot-status
```

---

## 5. Real-World Operational Scenario
**Post-Exercise Range Teardown:** Releases host ports `:50051`, `:9443`, and `:9444` after finishing a robotics or autonomous vehicle demonstration so another cartridge twin can launch cleanly.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/10_cobot_down.sh`
* **Backed Live Scenario:** `robotics_can_ethercat_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/10_cobot_down.sh --verbose
```

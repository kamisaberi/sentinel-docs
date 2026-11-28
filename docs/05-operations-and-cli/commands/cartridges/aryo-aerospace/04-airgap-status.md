# Command: `aryo aerospace airgap-status`

## 1. Description & Architectural Duty
`aryo aerospace airgap-status` inspects the real-time state of the **Aerospace Actuator Air-Gap Tripwire Latch**. When an unauthorized AOCS thruster firing, kinematic teleportation anomaly, or Burckhardt planetary rover rollover violation occurs, the air-gap latch isolates physical actuators until explicitly cleared.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace airgap-status
# Direct binary invocation:
aryo-aerospace airgap-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `airgap-status` | Yes | Displays whether the aerospace actuator tripwire latch is `NO (ARMED)` or `YES (TRIPPED)`. |

---

## 4. Practical Examples

### Example 1: Inspect Nominal Armed Latch State
```bash
aryo aerospace airgap-status
```
**Verified Empirical Output:**
```text
[aryo-aerospace] Actuator Air-Gap Tripped: NO (ARMED)
```

### Example 2: Pre-Flight Readiness Assertion
```bash
aryo aerospace airgap-status | grep -q "ARMED" && echo "[OK] Flight Actuator Air-Gap Armed"
```

---

## 5. Real-World Operational Scenario
**Pre-Launch Mission Assurance Check (`16_nato_stanag_4586_filter`):** Mission controllers verify that the sub-15 ns actuator air-gap latch is armed and untripped prior to authorizing UAV swarm takeoff.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/04_airgap_status.sh`
* **Backed Live Scenario:** `16_nato_stanag_4586_filter`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/04_airgap_status.sh --verbose
```

# Command: `aryo motion airgap-status`

## 1. Description & Architectural Duty
`aryo motion airgap-status` inspects the real-time state of the **Motion & Robotics Actuator Air-Gap Latch** inside `motion-guard`, indicating whether an emergency Safe Torque Off (STO) / actuator tripwire condition is currently active.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`

---

## 2. Command Syntax & Instructions
```bash
aryo motion airgap-status
# Direct binary invocation:
aryo-motion airgap-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `airgap-status` | Yes | Displays whether the `motion-guard` actuator air-gap latch is currently tripped (`YES` / `NO`). |

---

## 4. Practical Examples

### Example 1: Inspect Nominal Motion Air-Gap State
```bash
aryo motion airgap-status
```
**Verified Empirical Output:**
```text
[aryo-motion] Motion Air-Gap Tripped: NO
```

### Example 2: Pre-Shift Robotic Cell Safety Check
```bash
aryo motion airgap-status | grep -q "NO" && echo "[OK] Motion Air-Gap Nominal"
```

---

## 5. Real-World Operational Scenario
**Robotic Manufacturing Shift Startup (`28_cobot_iso13849_governor`):** Cell supervisors confirm that no Safe Torque Off (STO) air-gap latches remain tripped prior to authorizing automated production cycles.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/06_airgap_status.sh`
* **Backed Live Scenario:** `28_cobot_iso13849_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/06_airgap_status.sh --verbose
```

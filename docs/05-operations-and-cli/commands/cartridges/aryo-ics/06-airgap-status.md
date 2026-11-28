# Command: `aryo ics airgap-status`

## 1. Description & Architectural Duty
`aryo ics airgap-status` inspects the real-time state of the **ICS Actuator Air-Gap Tripwire Latch**. When an irrecoverable safety violation or multi-vector SCADA attack trips the hardware/software actuator air-gap, this command reports whether physical actuation is currently latched in `TRIPPED` (isolated) or `ARMED` (nominal monitoring) state.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`

---

## 2. Command Syntax & Instructions
```bash
aryo ics airgap-status
# Direct binary invocation:
aryo-ics airgap-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `airgap-status` | Yes | Queries and prints the current actuator air-gap tripwire latch state. |

---

## 4. Practical Examples

### Example 1: Inspect Nominal Armed Latch State
```bash
aryo ics airgap-status
```
**Verified Empirical Output:**
```text
[aryo-ics] Actuator Air-Gap Tripped: NO (ARMED)
```

### Example 2: Continuous Monitoring During Live Substation Drill
```bash
watch -n 2 "aryo ics airgap-status"
```

### Example 3: Automated Pre-Shift Health Gate
```bash
aryo ics airgap-status | grep -q "ARMED" && echo "[OK] Actuator Air-Gap Armed & Nominal"
```

---

## 5. Real-World Operational Scenario
**Post-Incident Shift Handover Audit (`01_substation_busbar_trip`):** OT security operators verify that no emergency actuator isolation latches remain tripped after resolving a substation intrusion drill before returning control loops to automated SCADA supervision.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/06_airgap_status.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/06_airgap_status.sh --verbose
```

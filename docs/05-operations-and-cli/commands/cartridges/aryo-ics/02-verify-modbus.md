# Command: `aryo ics verify-modbus`

## 1. Description & Architectural Duty
`aryo ics verify-modbus` validates the deterministic **Modbus TCP (Port 502) read/write interlock gate** inside `ics-guard`. It feeds both a legitimate `FC03` (Read Holding Registers) frame and an unauthorized `FC05` (Write Single Coil) actuation frame through the Tier-1 C++20 dissector to verify that benign telemetry passes while unauthorized physical coil writes are deterministically rejected.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`
* **Standards:** IEC 62443-4-2, Modbus Application Protocol Specification v1.1b3

---

## 2. Command Syntax & Instructions
```bash
aryo ics verify-modbus
# Direct binary invocation:
aryo-ics verify-modbus
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-modbus` | Yes | Runs deterministic Modbus TCP `FC03` allow and `FC05` unauthorized-write rejection vectors. |

---

## 4. Practical Examples

### Example 1: Standard Modbus Interlock Verification
```bash
aryo ics verify-modbus
```
**Verified Empirical Output:**
```text
[aryo-ics] Modbus FC03 Read  : PASS
[aryo-ics] Modbus FC05 Write : REJECT_MODBUS_UNAUTHORIZED_WRITE
```

### Example 2: Verify Against Live Municipal Water Dosing Twin
```bash
aryo scenario up 05_drinking_water_dosing_guard
aryo ics verify-modbus
aryo scenario down 05_drinking_water_dosing_guard
```

### Example 3: Scripted CI/CD Gate Assertion
```bash
aryo ics verify-modbus | grep -q "REJECT_MODBUS_UNAUTHORIZED_WRITE" && echo "[OK] Modbus Write-Lock Enforced"
```

---

## 5. Real-World Operational Scenario
**Municipal Drinking Water Chemical Dosing Protection (`05_drinking_water_dosing_guard`):** In a water treatment facility (modeled after the Oldsmar NaOH/chlorine dosing incident), SCADA HMIs legitimately poll tank levels via `FC03`, whereas an adversary attempting to force dosing pumps open via `FC05` must be deterministically intercepted before reaching the PLC coil bus.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/02_verify_modbus.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/02_verify_modbus.sh --verbose
```

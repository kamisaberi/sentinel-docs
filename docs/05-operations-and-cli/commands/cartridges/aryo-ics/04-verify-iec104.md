# Command: `aryo ics verify-iec104`

## 1. Description & Architectural Duty
`aryo ics verify-iec104` validates deterministic interception of **IEC 60870-5-104 (Port 2404) spurious breaker trip commands** (ASDU Cause of Transmission `COT=6` Activation). This defends high-voltage transmission substations against Industroyer / Industroyer2 automated circuit-breaker de-energization attacks.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`
* **Target Protocol:** IEC 60870-5-104 Telecontrol (`TCP :2404`)

---

## 2. Command Syntax & Instructions
```bash
aryo ics verify-iec104
# Direct binary invocation:
aryo-ics verify-iec104
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-iec104` | Yes | Evaluates an unauthorized IEC-104 `COT=6` single/double command breaker trip frame. |

---

## 4. Practical Examples

### Example 1: Standard IEC-104 Breaker Trip Verification
```bash
aryo ics verify-iec104
```
**Verified Empirical Output:**
```text
[aryo-ics] IEC-104 Breaker Trip (COT=6): REJECT_IEC104_SPURIOUS_TRIP
```

### Example 2: Verify Against Live 110–330 kV Substation Busbar Twin
```bash
aryo scenario up 01_substation_busbar_trip
aryo ics verify-iec104
aryo scenario down 01_substation_busbar_trip
```

### Example 3: Paired Verification with Lab Industroyer2 Harness
```bash
aryo ics verify-iec104 && aryo lab ics-iec104-trip
```

---

## 5. Real-World Operational Scenario
**High-Voltage Transmission Substation Protection (`01_substation_busbar_trip`):** Grid operators validate that unauthorized IEC-104 `COT=6` activation frames targeting busbar differential protection relays are deterministically blocked in sub-120 ns before cascading regional blackouts can be triggered.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/04_verify_iec104.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/04_verify_iec104.sh --verbose
```

# Command: `aryo ics verify-s7`

## 1. Description & Architectural Duty
`aryo ics verify-s7` validates deterministic interception of **Siemens S7Comm (ISO-TSAP / Port 102) unauthorized `CPU STOP` (`0x29`) commands**. It proves that `ics-guard` parses TPKT/COTP/S7 headers in constant time and blocks remote PLC halting payloads characteristic of Stuxnet-class industrial sabotage.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`
* **Target Protocol:** Siemens S7Comm / S7-300, S7-400, S7-1500 (`TCP :102`)

---

## 2. Command Syntax & Instructions
```bash
aryo ics verify-s7
# Direct binary invocation:
aryo-ics verify-s7
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-s7` | Yes | Injects a crafted S7Comm `0x29` CPU STOP frame into the Tier-1 gate and verifies rejection. |

---

## 4. Practical Examples

### Example 1: Standard S7Comm CPU STOP Verification
```bash
aryo ics verify-s7
```
**Verified Empirical Output:**
```text
[aryo-ics] S7Comm CPU STOP (0x29): REJECT_S7_CPU_STOP
```

### Example 2: Verify Against Live Smart Factory S7-1500 Twin
```bash
aryo scenario up 09_smart_factory_profinet_guard
aryo ics verify-s7
aryo scenario down 09_smart_factory_profinet_guard
```

### Example 3: Automated Compliance Assertion
```bash
aryo ics verify-s7 | grep -q "REJECT_S7_CPU_STOP" && echo "[OK] S7Comm PLC Halt Protection Active"
```

---

## 5. Real-World Operational Scenario
**Automotive / Smart Factory Assembly Line (`09_smart_factory_profinet_guard`):** Prevents compromised engineering workstations on an OT floor from issuing remote `0x29` CPU STOP frames to Siemens S7-1500 controllers governing high-speed robotic welding cells and conveyor drives.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/03_verify_s7.sh`
* **Backed Live Scenario:** `09_smart_factory_profinet_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/03_verify_s7.sh --verbose
```

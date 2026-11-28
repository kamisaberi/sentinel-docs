# Command: `sentinel-artifact test`

## 1. Description & Architectural Duty
`sentinel-artifact test` executes an **in-sandbox pre-flight threat assertion** against the raw binary threat packet (`preflight_frame.bin`) embedded inside a `.spkg` container. It validates mitigation across **8 built-in protocol threat classes**: `0xDEADBEEF` scaffold vectors, IEC-104 ASDU (`0x2D`/`0x2E`), S7Comm CPU STOP (`0x29`), Modbus Write Coil (`0x05`/`0x0F`), DNP3 Direct Operate (`0x05`/`0x06`/`0x0E`), BACnet/IP, Log4j (`${jndi:`), and Triton SIS (`0xFD`/`0xFE`).

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact test <file.spkg>` or `aryo package test <file.spkg>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact test <file.spkg>
# Via aryo umbrella:
aryo artifact test <file.spkg>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file.spkg>` | Yes | Path to the sealed `.spkg` container with an embedded `test_vector_len > 0` pre-flight packet. |

---

## 4. Practical Examples

### Example 1: Execute Pre-Flight Threat Assertion
```bash
sentinel-artifact test preflight_rule/preflight_rule.spkg
```
**Verified Empirical Output:**
```text
[*] Executing sandbox pre-flight on preflight_rule/preflight_rule.spkg (8-byte frame)...
[PRE-FLIGHT PASS] Artifact correctly enforced KERNEL_DROP on embedded threat vector!
                  Latency assertion satisfied. Approved for production deployment.
```

### Example 2: Automated Pre-Publish Safety Gate
```bash
aryo artifact pack my_modbus_guard && \
  aryo artifact test my_modbus_guard/my_modbus_guard.spkg && \
  aryo publish my_modbus_guard/my_modbus_guard.spkg
```

---

## 5. Real-World Operational Scenario
**Zero-Regression Rule Qualification:** Guarantees that newly authored or honeynet-synthesized `.spkg` reflex filters deterministically trigger `KERNEL_DROP` on their target exploit frame before being pushed across a production OT fleet.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/10_test_preflight.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/10_test_preflight.sh --verbose
```

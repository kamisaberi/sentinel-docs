# Command: `sentinel-artifact synthesize-vaccine`

## 1. Description & Architectural Duty
`sentinel-artifact synthesize-vaccine` executes the **Autonomous Honeynet Immunization Pipeline**. Given a captured exploit JSON file (or a spool directory containing `exploit_*.json` files), it parses the target protocol (`MODBUS`, `S7COMM`, `IEC104`), malicious function code, and raw hex payload; automatically generates a **Tier C LuaJIT FFI reflex filter** (`350 ns` SLA), `manifest.json`, and `tests/preflight_frame.bin`; mints an Ed25519 keypair; seals a `.spkg` vaccine; and passes the in-sandbox pre-flight `KERNEL_DROP` test—all in a single command.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact synthesize-vaccine <exploit.json|dir> [out_dir]` (also orchestrated automatically by `aryo matrix honeynet-autohunt`)

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact synthesize-vaccine <exploit.json|spool_dir> [out_dir]
# Via aryo umbrella:
aryo artifact synthesize-vaccine <exploit.json|spool_dir> [out_dir]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<exploit.json\|spool_dir>` | Yes | Path to a single exploit JSON capture or a directory (auto-selects newest `exploit_*.json`). |
| `[out_dir]` | Optional | Output staging directory (defaults to SSFS `ObjectClass::SpkgStaging`). |

---

## 4. Practical Examples

### Example 1: Synthesize a Modbus FC05 Vaccine from Exploit JSON
```bash
sentinel-artifact synthesize-vaccine exploit_1700000005.json /tmp/vaccines
```
**Verified Empirical Output:**
```text
[*] [Vaccine Synthesizer] Ingesting Honeynet Exploit: exploit_1700000005.json
[+] Packing and signing synthesized vaccine into: /tmp/vaccines/vaccine_modbus_1700000005/vaccine_modbus_1700000005.spkg
[PRE-FLIGHT PASS] Artifact correctly enforced KERNEL_DROP on embedded threat vector!
[+] VACCINE SYNTHESIS COMPLETE: /tmp/vaccines/vaccine_modbus_1700000005/vaccine_modbus_1700000005.spkg
    Ready for sub-50ms fleet broadcast via sentinel-nexus!
```

### Example 2: Harvest Newest Exploit from Live Decoy Spool & Broadcast Fleet-Wide
```bash
aryo artifact synthesize-vaccine /var/run/sentinel/honeynet_spool /tmp/honeynet_vaccines
aryo threat vaccine-share /tmp/honeynet_vaccines/vaccine_*/vaccine_*.spkg
```

---

## 5. Real-World Operational Scenario
**Zero-Touch Collective OT Defense (`05_drinking_water_dosing_guard`):** When an attacker probes a decoy PLC (`mock_plc`) with an unauthorized Modbus FC05 chlorine-dosing coil write, the honeynet writes `exploit_*.json`, `synthesize-vaccine` compiles and preflight-verifies an Ed25519-signed LuaJIT vaccine in milliseconds, and `sentinel-nexus` broadcasts immunity to all sibling facilities in `< 50 ms`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/14_synthesize_vaccine.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/14_synthesize_vaccine.sh --verbose
```

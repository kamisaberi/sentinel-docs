# Command: `sentinel-artifact new <name> lua`

## 1. Description & Architectural Duty
`sentinel-artifact new <name> lua` scaffolds a complete **Tier C LuaJIT FFI (`< 450 ns` SLA)** edge extension project directory. It generates `manifest.json` (with IEC 62443 / CMMC compliance metadata), `tests/preflight_frame.bin` (default `0xDEADBEEF` threat vector), and `<name>.lua` containing a zero-copy FFI `Rule.inspect(pkt)` skeleton.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact new <name> lua` or `aryo package new <name> lua`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact new <name> lua
# Via aryo umbrella:
aryo artifact new <name> lua
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<name>` | Yes | Project directory name, package slug, and Lua script stem (`<name>.lua`). Fails if directory already exists. |
| `lua` | Yes | Selects Tier C LuaJIT FFI (`latency_sla_ns: 450`). |

---

## 4. Practical Examples

### Example 1: Scaffold a Water Dosing Modbus LuaJIT Rule
```bash
sentinel-artifact new water_dosing_lua lua
ls -la water_dosing_lua/
```
**Verified Empirical Output:**
```text
[+] Successfully scaffolded artifact project in ./water_dosing_lua/
```

### Example 2: Full Scaffold-to-Sealed-Package Workflow
```bash
aryo artifact new modbus_coil_guard lua
aryo artifact pack modbus_coil_guard
aryo artifact test modbus_coil_guard/modbus_coil_guard.spkg
```

---

## 5. Real-World Operational Scenario
**Rapid Zero-Day OT Mitigation (`05_drinking_water_dosing_guard`):** When an OT SOC analyst discovers a novel Modbus TCP exploit payload, Tier C LuaJIT rules require zero C++/Rust compilation—allowing a new reflex filter to be scaffolded, packed, preflight-tested, and broadcast fleet-wide in under 60 seconds.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/02_new_lua.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/02_new_lua.sh --verbose
```

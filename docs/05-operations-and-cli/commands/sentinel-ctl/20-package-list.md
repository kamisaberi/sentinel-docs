# Command: `sentinel-ctl package list`

## 1. Description & Architectural Duty
`sentinel-ctl package list` audits both (1) cached `.spkg` package archives inside `<cache_root>/packages` and (2) every actively deployed edge extension across all three execution tiers (`plugins.d/*.so` Tier A Native C++20, `wasm.d/*.wasm` Tier B Rust Wasm3, `rules.d/*.lua` Tier C LuaJIT FFI) in both user-space SSFS (`SpkgInstalled`) and `/etc/sentinel/`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo package list` or `aryo artifact list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl package list
# Via aryo umbrella:
aryo package list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `package list` | Yes | Displays cached `.spkg` containers and all active Tier A/B/C runtime plugins. |

---

## 4. Practical Examples

### Example 1: Audit Active Runtime Extensions
```bash
sentinel-ctl package list
```
**Verified Empirical Output (Excerpt):**
```text
Active Deployed Extensions in Runtime:
  [ACTIVE] [Tier A - Native C++20] libsentinel_modbus_guard.so
  [ACTIVE] [Tier A - Native C++20] sentinel_modbus_guard.so
  [ACTIVE] [Tier C - LuaJIT FFI]   modbus_safety_filter.lua
  [ACTIVE] [Tier C - LuaJIT FFI]   modbus_rate_limiter.lua
  [ACTIVE] [Tier C - LuaJIT FFI]   100_threat_log4j_jndi.lua
  [ACTIVE] [Tier C - LuaJIT FFI]   200_threat_modbus_burst.lua
```

---

## 5. Real-World Operational Scenario
**Post-Deployment Extension Audit:** Confirms that newly installed `.spkg` reflex filters or honeynet vaccines are actively loaded in the correct runtime tier directory.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/20_package_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/20_package_list.sh --verbose
```

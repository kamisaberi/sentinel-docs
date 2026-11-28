# Command: `aryo-ics --plugin-desc`

## 1. Description & Architectural Duty
`aryo-ics --plugin-desc` emits the single-line canonical plugin descriptor consumed by the master `aryo` CLI's dynamic extension discovery engine (`discover_aryo_plugins()` in `common.hpp`). Whenever an operator runs `aryo --help`, `aryo` scans `/usr/local/bin`, `/usr/bin`, and `/etc/sentinel/plugins` for `aryo-*` binaries and invokes each with `--plugin-desc`.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`

---

## 2. Command Syntax & Instructions
```bash
aryo-ics --plugin-desc
# Also reachable through aryo umbrella:
aryo ics --plugin-desc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--plugin-desc` | Yes | Prints the single-line summary string registered in `aryo --help`. |

---

## 4. Practical Examples

### Example 1: Query Plugin Metadata Directly
```bash
aryo-ics --plugin-desc
```
**Verified Empirical Output:**
```text
[ext. ics]              aryo ics (bench, verify-modbus, verify-s7, verify-iec104, grid-up) [Industrial SCADA & OT Guard]
```

### Example 2: Verify Registration Inside `aryo --help`
```bash
aryo --help | grep "ext. ics"
```

---

## 5. Real-World Operational Scenario
**Post-Installation Cartridge Registration Audit:** Following a 7-phase `sentinel-stack` installation or cartridge upgrade, engineers run `aryo-ics --plugin-desc` to confirm that the compiled `aryo-ics` binary is executable, dynamically linked without missing `.so` libraries, and properly discoverable by `aryo`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/07_plugin_desc.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/07_plugin_desc.sh --verbose
```

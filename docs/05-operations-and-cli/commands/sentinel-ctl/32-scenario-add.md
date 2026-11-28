# Command: `sentinel-ctl scenario add`

## 1. Description & Architectural Duty
`sentinel-ctl scenario add` resolves a `.spkg`, `.onnx`, `.pcap`, or `.slab` dependency (checking direct paths -> SSFS stores -> active `/etc/sentinel` runtime -> local download cache) and registers it inside the scenario's `manifest.json` `dependencies` array. When `--embed` is supplied, it also copies the binary directly into the scenario's `packages/`, `models/`, or `pcaps/` subdirectory for offline portability.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo scenario add <dir|slug> <asset> [--embed]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl scenario add <dir|slug> <asset_path_or_slug> [--embed]
# Via aryo umbrella:
aryo scenario add <dir|slug> <asset> [--embed]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<dir\|slug>` | Yes | Path to scenario folder or catalog slug inside SSFS `ScenarioCatalog`. |
| `<asset>` | Yes | Local file path or asset slug (auto-detects `package`, `model`, `pcap`, or `dataset`). |
| `--embed` | Optional | Copies the physical binary into the scenario directory; omit for lightweight declarative Hub references. |

---

## 4. Practical Examples

### Example 1: Embed an INT8 ONNX Model into a Scenario
```bash
sentinel-ctl scenario add water_add_twin pump_ae_int8.onnx --embed
```
**Verified Empirical Output:**
```text
[*] [Scenario Add] Resolved asset 'pump_ae_int8' as [model]
    ├── [EMBEDDED] Copied binary -> .../scenarios/catalog/water_add_twin/models/pump_ae_int8.onnx
    └── [UPDATED] Synchronized .../scenarios/catalog/water_add_twin/manifest.json
```

### Example 2: Register a Lightweight Declarative Hub Reference
```bash
aryo scenario add water_add_twin modbus_safety_filter
```

---

## 5. Real-World Operational Scenario
**Self-Contained Air-Gapped Twin Assembly:** Bundles calibrated neural detectors and custom LuaJIT rules into a scenario before packing an offline `.tar.gz` archive for isolated customer demonstrations.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/32_scenario_add.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/32_scenario_add.sh --verbose
```

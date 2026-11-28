# Command: `sentinel-ctl scenario new`

## 1. Description & Architectural Duty
`sentinel-ctl scenario new` scaffolds a complete turnkey digital twin scenario project inside the authoritative SSFS Scenario Catalog (`ObjectClass::ScenarioCatalog`, i.e., `~/.sentinel/scenarios/catalog/<name>` or `/var/lib/sentinel/scenarios/catalog/<name>`). It creates `manifest.json` (auto-enrolled with your 64-char hex `author_public_key`), a sovereign `scenario.yaml` topology, starter `configs/plc_register_map.json`, empty `packages/`, `models/`, `pcaps/` directories, and an executable 1-click `run_demo.sh` launcher.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo scenario new <name> [--sector <s>]` (alias: `create`)

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl scenario new <name> [--sector <sector_name>]
# Via aryo umbrella:
aryo scenario new <name> [--sector <sector_name>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<name>` | Yes | Unique scenario slug and directory name inside SSFS `ScenarioCatalog`. Fails if already present. |
| `--sector <name>` | Optional | Target industry sector tag stamped into `manifest.json` (defaults to `CRITICAL_INFRASTRUCTURE`). |

---

## 4. Practical Examples

### Example 1: Scaffold a Water Utility Digital Twin Scenario
```bash
sentinel-ctl scenario new water_test_twin --sector WATER_UTILITY
```
**Verified Empirical Output:**
```text
[+] Successfully scaffolded scenario: /home/kami/.sentinel/scenarios/catalog/water_test_twin
    ├── manifest.json   (Auto-enrolled author identity)
    ├── scenario.yaml   (Sovereign multi-network topology)
    ├── packages/       (Ready for .spkg rules)
    ├── models/         (Ready for .onnx models)
    ├── configs/        (Pre-populated register maps)
    └── run_demo.sh     (1-Click orchestration script)
```

### Example 2: Full Custom Scenario Authoring Workflow
```bash
aryo scenario new refinery_sis_demo --sector OIL_AND_GAS
aryo scenario add refinery_sis_demo detector_int8.onnx --embed
aryo scenario pack refinery_sis_demo
```

---

## 5. Real-World Operational Scenario
**Custom Customer Proof-of-Concept Authoring:** Field engineers rapidly scaffold bespoke digital twin topologies mirroring a client's exact PLC subnets and Modbus register maps in one command.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/31_scenario_new.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/31_scenario_new.sh --verbose
```

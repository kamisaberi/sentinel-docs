# Command: `sentinel-ctl blueprint from-scenario`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint from-scenario` is the **Digital Twin-to-Bare-Metal Production Converter**. Given any validated scenario directory or SSFS catalog slug (e.g., `05_drinking_water_dosing_guard`), it automatically migrates all `.spkg` packages, `.onnx` neural models, and `configs/`; synthesizes bare-metal `blueprint.yaml` (NIC, AF_XDP mode, RSS queues, CPU affinity, TPM root) and 4-stage `model_routes.yaml`; stamps `manifest.json` and `deploy.sh`; and auto-packs a ready-to-deploy `.blueprint` archive.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint from-scenario <slug> [options]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint from-scenario <path_or_slug> \
  [--site <site_id>] [--interface <nic>] [--af-xdp <ZEROCOPY|SKB>] [--arch <x86_64|arm64>] [--no-pack]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<path_or_slug>` | Yes | Source scenario folder path or SSFS catalog slug (e.g., `05_drinking_water_dosing_guard`). |
| `--site <id>` | Optional | Physical site identifier (default: `Site-<slug>`). |
| `--interface <nic>` | Optional | Target physical NIC (default: `ens160`). |
| `--af-xdp <mode>` | Optional | AF_XDP UMEM mode: `ZEROCOPY` (bare-metal NIC, default) or `SKB` (virtualized). |
| `--arch <arch>` | Optional | Target CPU architecture (default: `x86_64`). |
| `--no-pack` | Optional | Skips automatic `.blueprint` archive creation after scaffolding the directory. |

---

## 4. Practical Examples

### Example 1: Convert Live Water Dosing Digital Twin into Bare-Metal Blueprint
```bash
sentinel-ctl blueprint from-scenario 05_drinking_water_dosing_guard \
  --site WaterPlant-Live --interface ens160 --af-xdp ZEROCOPY
```
**Verified Empirical Output:**
```text
================================================================================
        CONVERTING SCENARIO TWIN -> PRODUCTION HARDWARE BLUEPRINT
================================================================================
Source Scenario   : /home/kami/.sentinel/scenarios/catalog/05_drinking_water_dosing_guard
Target Blueprint  : .../bp_05_drinking_water_dosing_guard
Site Identifier   : WaterPlant-Live
Physical Interface: ens160 (ZEROCOPY)
    ├── Migrated 0 reflex packages (.spkg)
    ├── Migrated 2 neural models (.onnx)
    ├── Synthesized hardware binding -> .../blueprint.yaml
    ├── Synthesized 4-stage ModelRouter DAG -> .../model_routes.yaml
    └── Archive File : .../blueprint_bp_05_drinking_water_dosing_guard.blueprint (5439 bytes)
[SUCCESS] Scenario Twin successfully converted into Production Blueprint!
```

---

## 5. Real-World Operational Scenario
**Twin-to-Production Promotion:** Bridges cyber-range validation directly into bare-metal production deployment without manual YAML rewriting—promoting a tested water, grid, 5G, robotics, or vision scenario into a substation appliance in one command.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/40_blueprint_from_scenario.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/40_blueprint_from_scenario.sh --verbose
```

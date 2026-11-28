# Command: `sentinel-ctl blueprint add`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint add` attaches a `.spkg` reflex package or `.onnx` neural model dependency to a production site blueprint's `manifest.json` (and copies the physical file into `packages/` or `models/` when `--embed` is specified for air-gapped bare-metal deployment).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint add <dir> <asset> [--embed]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint add <blueprint_dir> <asset_path_or_slug> [--embed]
# Via aryo umbrella:
aryo blueprint add <blueprint_dir> <asset> [--embed]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<blueprint_dir>` | Yes | Target blueprint folder containing `manifest.json`. |
| `<asset>` | Yes | Local file path or slug (auto-detects `.spkg`/`.lua`/`.so` vs. `.onnx`). |
| `--embed` | Optional | Copies the binary directly into `<blueprint_dir>/packages/` or `<blueprint_dir>/models/`. |

---

## 4. Practical Examples

### Example 1: Embed an INT8 Model into a Production Blueprint
```bash
sentinel-ctl blueprint add sub_water_02 water_ae_int8.onnx --embed
```
**Verified Empirical Output:**
```text
[*] [Blueprint Add] Registered asset 'water_ae_int8' as [model]
    ├── [EMBEDDED] Staged -> sub_water_02/models/water_ae_int8.onnx
    └── [UPDATED] Manifest synchronized.
```

---

## 5. Real-World Operational Scenario
**Site-Specific Defense Composition:** Assembles exact site-calibrated ONNX autoencoders and site-approved `.spkg` rules into a single self-contained blueprint prior to `blueprint pack` and `sudo blueprint deploy`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/36_blueprint_add.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/36_blueprint_add.sh --verbose
```

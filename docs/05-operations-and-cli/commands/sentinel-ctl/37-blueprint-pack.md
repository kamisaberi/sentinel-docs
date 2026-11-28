# Command: `sentinel-ctl blueprint pack`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint pack` packages a production blueprint directory into a `.blueprint` compressed archive inside `<cache_root>/blueprints/` alongside a companion `<archive>.manifest.json`. Supports both lightweight declarative packing (default) and `--embed` standalone air-gapped packing.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint pack <dir> [out.blueprint] [--embed]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint pack <blueprint_dir> [out.blueprint] [--embed]
# Via aryo umbrella:
aryo blueprint pack <blueprint_dir> [--embed]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<blueprint_dir>` | Yes | Source blueprint folder to archive. |
| `[out.blueprint]` | Optional | Custom output path (defaults to `<cache_root>/blueprints/blueprint_<name>.blueprint`). |
| `--embed` | Optional | Includes `.spkg` and `.onnx` payloads inside the `.blueprint` archive. |

---

## 4. Practical Examples

### Example 1: Pack a Standalone Air-Gapped Production Blueprint
```bash
sentinel-ctl blueprint pack sub_pack_01 --embed
```
**Verified Empirical Output:**
```text
================================================================================
        PACKING PRODUCTION BLUEPRINT [STANDALONE EMBEDDED]
================================================================================
[+] Successfully packed blueprint!
    ├── Archive File : .../blueprints/blueprint_sub_pack_01.blueprint (1303 bytes)
    └── Deploy with  : sudo aryo blueprint deploy .../blueprint_sub_pack_01.blueprint
```

---

## 5. Real-World Operational Scenario
**Immutable Site Release Packaging:** Produces a single `.blueprint` artifact ready for `aryo blueprint publish` or atomic bare-metal installation via `sudo aryo blueprint deploy`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/37_blueprint_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/37_blueprint_pack.sh --verbose
```

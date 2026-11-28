# Command: `sentinel-ctl scenario pack`

## 1. Description & Architectural Duty
`sentinel-ctl scenario pack` archives a digital twin scenario directory into a distributable `.tar.gz` bundle inside `<cache_root>/scenarios/` alongside a companion `<archive>.manifest.json`. By default it builds a lightweight **Declarative Referenced** bundle (~1–15 KB, excluding `packages/*.spkg` and `models/*.onnx`); with `--embed` (or `--standalone`) it bundles every binary for fully offline execution.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo scenario pack <dir|slug> [out.tar.gz] [--embed]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl scenario pack <dir|slug> [out.tar.gz] [--embed|--standalone]
# Via aryo umbrella:
aryo scenario pack <dir|slug> [--embed]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<dir\|slug>` | Yes | Path to scenario folder or catalog slug inside SSFS `ScenarioCatalog`. |
| `[out.tar.gz]` | Optional | Custom output archive path (defaults to `<cache_root>/scenarios/scenario_<slug>.tar.gz`). |
| `--embed` \| `--standalone` | Optional | Includes `.spkg` and `.onnx` binaries inside the archive for air-gapped transfer. |

---

## 4. Practical Examples

### Example 1: Pack Declarative Hub-Optimized Scenario Bundle
```bash
sentinel-ctl scenario pack water_pack_twin
```
**Verified Empirical Output:**
```text
================================================================================
        PACKING SCENARIO BUNDLE [DECLARATIVE REFERENCED]
================================================================================
[+] Successfully packed scenario bundle!
    ├── Mode    : DECLARATIVE (Hub-Optimized)
    ├── Size    : 1206 bytes
    └── Publish : aryo publish .../scenarios/scenario_water_pack_twin.tar.gz
```

### Example 2: Pack Standalone Air-Gapped Bundle
```bash
aryo scenario pack water_pack_twin --embed
```

---

## 5. Real-World Operational Scenario
**Hub Scenario Publishing & Offline Sharing:** Packages validated digital twin topologies for one-command publishing via `aryo publish` or direct transfer to engineering laptops.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/33_scenario_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/33_scenario_pack.sh --verbose
```

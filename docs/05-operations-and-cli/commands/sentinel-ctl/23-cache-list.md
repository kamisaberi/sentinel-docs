# Command: `sentinel-ctl cache list`

## 1. Description & Architectural Duty
`sentinel-ctl cache list` recursively enumerates every asset stored inside the local Sentinel Content-Addressable Asset Cache (`SENTINEL_CACHE_DIR` or SSFS `ObjectClass::ArtifactDownload`), displaying category, filename, individual byte size, total file count, and aggregate kilobyte footprint.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo cache list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl cache list
# Override cache root explicitly:
SENTINEL_CACHE_DIR=/path/to/cache sentinel-ctl cache list
```

---

## 3. Arguments & Options
| Argument / Env Var | Required | Description |
| :--- | :---: | :--- |
| `cache list` | Yes | Recursively lists all cached packages, models, datasets, PCAPs, scenarios, and blueprints. |
| `SENTINEL_CACHE_DIR` | Optional | Overrides the default SSFS `ArtifactDownload` cache directory. |

---

## 4. Practical Examples

### Example 1: List All Cached Assets
```bash
SENTINEL_CACHE_DIR=/tmp/demo_cache sentinel-ctl cache list
```
**Verified Empirical Output:**
```text
================================================================================
        SENTINEL CONTENT-ADDRESSABLE CACHE: /tmp/demo_cache
================================================================================
  [models] water_ae_int8.onnx                   (16 bytes)
--------------------------------------------------------------------------------
Total Cached Assets: 1 files | 0 KB
================================================================================
```

---

## 5. Real-World Operational Scenario
**Pre-Sneakernet Cache Audit:** Confirms that all required `.spkg` rules and `.onnx` models are present in local cache before exporting an offline USB bundle for an air-gapped substation.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/23_cache_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/23_cache_list.sh --verbose
```

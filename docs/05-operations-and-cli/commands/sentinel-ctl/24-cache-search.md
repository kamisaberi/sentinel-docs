# Command: `sentinel-ctl cache search`

## 1. Description & Architectural Duty
`sentinel-ctl cache search` performs fast offline substring filtering across the local SSFS asset cache, optionally scoped to a specific asset category (`packages`, `models`, `datasets`, `pcaps`, `scenarios`, `blueprints`).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo cache search <query> [--type <cat>]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl cache search <query> [--type <category>]
# Via aryo umbrella:
aryo cache search <query> [--type <category>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<query>` | Yes | Case-sensitive filename substring to match. |
| `--type <category>` | Optional | Restricts search to a cache subdirectory (e.g., `models`, `packages`, `pcaps`, `scenarios`, `blueprints`). |

---

## 4. Practical Examples

### Example 1: Search Cached ONNX Models Matching `water`
```bash
SENTINEL_CACHE_DIR=/tmp/demo_cache sentinel-ctl cache search water --type models
```
**Verified Empirical Output:**
```text
================================================================================
        SEARCHING LOCAL CACHE: "water" (Type: models)
================================================================================
  [FOUND] [    models] water_ae_int8.onnx                   (16 bytes)
--------------------------------------------------------------------------------
Matches: 1 cached file(s).
================================================================================
```

### Example 2: Search All Cached Categories for `modbus`
```bash
aryo cache search modbus
```

---

## 5. Real-World Operational Scenario
**Offline Incident Response Lookup:** Allows field engineers at air-gapped sites to immediately verify whether a specific Modbus `.spkg` filter or ONNX detector is already cached locally with zero network queries.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/24_cache_search.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/24_cache_search.sh --verbose
```

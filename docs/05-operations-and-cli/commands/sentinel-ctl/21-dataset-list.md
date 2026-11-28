# Command: `sentinel-ctl dataset list`

## 1. Description & Architectural Duty
`sentinel-ctl dataset list` enumerates all zero-copy binary `.slab` telemetry datasets (and companion Forge CSV/manifest files) stored inside the local SSFS downloads cache (`<cache_root>/datasets`) alongside actively staged `.slab` files in `/etc/sentinel/datasets`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo dataset list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl dataset list
# Via aryo umbrella:
aryo dataset list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `dataset list` | Yes | Lists all cached and staged `.slab` binary datasets and their byte footprints. |

---

## 4. Practical Examples

### Example 1: List Cached & Active SLAB Datasets
```bash
sentinel-ctl dataset list
```
**Verified Empirical Output (Excerpt):**
```text
================================================================================
        LOCAL ASSET REPOSITORY: datasets
================================================================================
Cached in /home/kami/.sentinel/artifacts/downloads/datasets:
  • ds_1793700561_246.slab               (288 bytes)
  • active_drift.slab                    (31 bytes)
  • forge_dataset_1795122554728.csv      (817386 bytes)

Active Staged in /etc/sentinel/datasets:
  [ACTIVE] ds_1793700561_246.slab
================================================================================
```

---

## 5. Real-World Operational Scenario
**Continual Learning Data Inventory:** Confirms which harvested telemetry datasets are cached locally before launching `aryo forge finetune` or `sentinel-ctl slab stream`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/21_dataset_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/21_dataset_list.sh --verbose
```

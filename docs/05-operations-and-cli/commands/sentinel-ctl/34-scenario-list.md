# Command: `sentinel-ctl scenario list`

## 1. Description & Architectural Duty
`sentinel-ctl scenario list` enumerates both (1) compressed `.tar.gz` scenario archives cached in `<cache_root>/scenarios` and (2) every staged digital twin directory and YAML topology inside the authoritative SSFS Scenario Catalog (`~/.sentinel/scenarios/catalog/` or `/var/lib/sentinel/scenarios/catalog/`).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo scenario list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl scenario list
# Via aryo umbrella:
aryo scenario list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `scenario list` | Yes | Displays all cached scenario tarballs and all ready-to-launch SSFS catalog entries. |

---

## 4. Practical Examples

### Example 1: List All Staged Digital Twin Scenarios
```bash
sentinel-ctl scenario list
```
**Verified Empirical Output (Excerpt — 104 Catalog Entries Including All 50 Provisioned Recipes):**
```text
Staged Scenarios in SSFS Catalog (/home/kami/.sentinel/scenarios/catalog):
  [READY] 01_substation_busbar_trip
  [READY] 05_drinking_water_dosing_guard
  [READY] 21_5g_upf_slicing_governor
  [READY] 28_cobot_iso13849_governor
  [READY] 38_hipaa_patient_fall_eye
  [READY] production_master_grid
```

---

## 5. Real-World Operational Scenario
**Pre-Launch Catalog Discovery:** Quickly confirms exact catalog slug names before invoking `aryo scenario up <slug>` or `sentinel-ctl blueprint from-scenario <slug>`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/34_scenario_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/34_scenario_list.sh --verbose
```

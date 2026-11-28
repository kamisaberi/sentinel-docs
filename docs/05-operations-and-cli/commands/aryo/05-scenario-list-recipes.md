# Command: `aryo scenario list-recipes`

## 1. Description & Architectural Duty
`aryo scenario list-recipes` enumerates all **50 turnkey real-world scenario provisioning scripts** (`01_substation_busbar_trip.sh` through `50_subway_platform_crowd_eye.sh`) resolved dynamically from `$HOME/sentinel-stack/scenarios/scripts` or `/opt/sentinel-stack/scenarios/scripts`.

* **Architectural Tier:** Tier 4 — Master Umbrella Dispatcher (`sentinel-stack`)
* **Underlying Binary:** `/usr/local/bin/aryo` (`resolve_scenarios_scripts_dir()`)

---

## 2. Command Syntax & Instructions
```bash
aryo scenario list-recipes
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `scenario list-recipes` | Yes | Lists all 50 sorted `.sh` scenario provisioning recipes across ICS, Aerospace, 5G/FinTech, Robotics, and Vision. |

---

## 4. Practical Examples

### Example 1: List All 50 Real-World Scenario Recipes
```bash
aryo scenario list-recipes
```
**Verified Empirical Output (Excerpt — 50/50 Recipes):**
```text
01_substation_busbar_trip.sh
05_drinking_water_dosing_guard.sh
14_leo_satcom_downlink_guard.sh
21_5g_upf_slicing_governor.sh
28_cobot_iso13849_governor.sh
38_hipaa_patient_fall_eye.sh
50_subway_platform_crowd_eye.sh
```

### Example 2: Filter Recipes by Sector Keyword
```bash
aryo scenario list-recipes | grep -E "water|grid|5g|cobot"
```

---

## 5. Real-World Operational Scenario
**Customer Demo & Benchmark Selection:** Allows solutions architects to instantly locate the exact recipe name before running `aryo scenario provision <recipe> --up`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/04_scenario_list_recipes.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/04_scenario_list_recipes.sh --verbose
```

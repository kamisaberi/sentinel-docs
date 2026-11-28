# Command: `sentinel-ctl blueprint list`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint list` enumerates all cached `.blueprint` archives inside `<cache_root>/blueprints` and reports whether an active production routing profile (`/etc/sentinel/model_routes.yaml`) is currently deployed in runtime.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint list
# Via aryo umbrella:
aryo blueprint list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `blueprint list` | Yes | Lists all cached `.blueprint` archives and checks active `/etc/sentinel/model_routes.yaml`. |

---

## 4. Practical Examples

### Example 1: List Cached & Active Site Blueprints
```bash
sentinel-ctl blueprint list
```
**Verified Empirical Output (Excerpt):**
```text
Cached Blueprints (/home/kami/.sentinel/artifacts/downloads/blueprints):
  • blueprint_bp_raw_dag_1793815648_572.blueprint (1300 bytes)
  • blueprint_bp_1793700561_708.blueprint (1305 bytes)

Active Hardware Profile:
  [ACTIVE IN RUNTIME] /etc/sentinel/model_routes.yaml
```

---

## 5. Real-World Operational Scenario
**Fleet Provisioning Audit:** Confirms which site blueprints are staged locally on an appliance and verifies that an active production ModelRouter DAG is installed.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/39_blueprint_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/39_blueprint_list.sh --verbose
```

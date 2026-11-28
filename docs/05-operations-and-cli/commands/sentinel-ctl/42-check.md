# Command: `sentinel-ctl check`

## 1. Description & Architectural Duty
`sentinel-ctl check` executes a **read-only cache-first dependency audit** against a 4-stage `model_routes.yaml` DAG specification. It extracts every declared `package_id` (`.spkg`) and `model_id` (`.onnx`), verifies that each resolves locally from SSFS cache or installed runtime stores without mutating system directories, and returns exit `0` if 100% of dependencies are satisfied (or exit `1` if missing assets require `sentinel-ctl sync`).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo appliance check [routes.yaml]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl check [routes.yaml]
# Via aryo umbrella:
aryo appliance check [routes.yaml]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `[routes.yaml]` | Optional | Path to routing specification YAML (defaults to `configs/model_routes.yaml`, falling back to `../configs/` and `/etc/sentinel/`). |

---

## 4. Practical Examples

### Example 1: Audit a ModelRouter Routing YAML
```bash
sentinel-ctl check minimal_routes.yaml
```
**Verified Empirical Output:**
```text
================================================================================
        SENTINEL CACHE-FIRST DEPENDENCY AUDIT: minimal_routes.yaml
================================================================================
[*] Discovered Requirements from minimal_routes.yaml:
    ├── Packages (.spkg): 0
    └── Models (ONNX)   : 0

[SUCCESS] All packages and AI models resolved from cache! Ready to launch.
Launch command: sudo ./build/sentinel --routes minimal_routes.yaml
```

### Example 2: Gate Air-Gapped Edge Startup
```bash
aryo appliance check /etc/sentinel/model_routes.yaml && sudo aryo service start sentinel
```

---

## 5. Real-World Operational Scenario
**Zero-Downtime Air-Gapped Pre-Flight Check:** Confirms every `.spkg` dissector and `.onnx` model referenced by a site's routing DAG is present locally before restarting the production Sentinel daemon.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/42_check_routes.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/42_check_routes.sh --verbose
```

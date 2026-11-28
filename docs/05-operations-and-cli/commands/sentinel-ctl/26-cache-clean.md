# Command: `sentinel-ctl cache clean`

## 1. Description & Architectural Duty
`sentinel-ctl cache clean` recursively deletes the local Sentinel asset cache directory (`SENTINEL_CACHE_DIR` or SSFS `ObjectClass::ArtifactDownload`) to reclaim disk space or force fresh registry re-synchronization.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo cache clean`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl cache clean
# Safe sandboxed clean:
SENTINEL_CACHE_DIR=/tmp/demo_cache sentinel-ctl cache clean
```

---

## 3. Arguments & Options
| Argument / Env Var | Required | Description |
| :--- | :---: | :--- |
| `cache clean` | Yes | Removes the entire cache root directory cleanly (`fs::remove_all`). |
| `SENTINEL_CACHE_DIR` | Optional | Targets an explicit cache path rather than the default SSFS downloads store. |

---

## 4. Practical Examples

### Example 1: Purge an Isolated Cache Directory
```bash
SENTINEL_CACHE_DIR=/tmp/demo_cache sentinel-ctl cache clean
```
**Verified Empirical Output:**
```text
[+] Cleared cache directory: /tmp/demo_cache
```

---

## 5. Real-World Operational Scenario
**Decommissioning & Cache Reset:** Used when wiping stale cached models/PCAPs on a staging appliance before importing a fresh certified sneakernet bundle.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/26_cache_clean.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/26_cache_clean.sh --verbose
```

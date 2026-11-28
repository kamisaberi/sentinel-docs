# Command: `sentinel-ctl cache import`

## 1. Description & Architectural Duty
`sentinel-ctl cache import` extracts an offline USB sneakernet `.tar.gz` bundle (created via `cache export`) directly into the local Sentinel asset cache root, immediately satisfying subsequent `sentinel-ctl check`, `sync`, and `launch` runs with zero network traffic.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo cache import <in.tar.gz>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl cache import <in.tar.gz>
# Via aryo umbrella:
aryo cache import <in.tar.gz>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<in.tar.gz>` | Yes | Path to the offline cache archive to unpack into the local cache directory. |

---

## 4. Practical Examples

### Example 1: Import Offline USB Cache Bundle
```bash
SENTINEL_CACHE_DIR=/tmp/dst_cache sentinel-ctl cache import /tmp/usb_bundle.tar.gz
```
**Verified Empirical Output:**
```text
[+] Successfully imported offline cache bundle into: /tmp/dst_cache
```

### Example 2: Import Then Verify Zero-Network Dependency Resolution
```bash
aryo cache import /media/usb/offline_cache.tar.gz && \
  aryo appliance check /etc/sentinel/model_routes.yaml
```

---

## 5. Real-World Operational Scenario
**Air-Gapped Facility Hydration:** Hydrates an isolated nuclear, water, or substation appliance with signed `.spkg` packages and calibrated `.onnx` weights delivered on physical media.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/27_cache_import.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/27_cache_import.sh --verbose
```

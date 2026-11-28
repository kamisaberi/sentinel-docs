# Command: `sentinel-ctl cache export`

## 1. Description & Architectural Duty
`sentinel-ctl cache export` compresses the entire local SSFS asset cache into a single portable `.tar.gz` archive designed for **air-gapped USB Sneakernet transfer** into physically isolated critical infrastructure facilities.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo cache export <out.tar.gz>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl cache export <out.tar.gz>
# Via aryo umbrella:
aryo cache export <out.tar.gz>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<out.tar.gz>` | Yes | Destination path for the exported compressed cache tarball. |

---

## 4. Practical Examples

### Example 1: Export Local Cache for USB Sneakernet Transfer
```bash
sentinel-ctl cache export /tmp/usb_cache.tar.gz
```
**Verified Empirical Output:**
```text
[+] Successfully exported air-gapped cache bundle: /tmp/usb_cache.tar.gz
    Ready for USB Sneakernet transfer to isolated facilities.
```

---

## 5. Real-World Operational Scenario
**Air-Gapped Substation Provisioning:** On an internet-connected staging workstation, engineers pull all required `.spkg` rules, `.onnx` models, and `.blueprint` archives, then run `aryo cache export` to produce a single verified USB transfer bundle.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/25_cache_export.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/25_cache_export.sh --verbose
```

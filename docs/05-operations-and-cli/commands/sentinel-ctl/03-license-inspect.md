# Command: `sentinel-ctl license inspect`

## 1. Description & Architectural Duty
`sentinel-ctl license inspect` reads and displays the file size and raw commercial entitlement metadata inside a Sentinel `.lic` file without installing or modifying system configuration.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo license inspect <file.lic>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl license inspect <file.lic>
# Via aryo umbrella:
aryo license inspect <file.lic>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file.lic>` | Yes | Path to the commercial Sentinel license file to inspect. |

---

## 4. Practical Examples

### Example 1: Inspect an Enterprise License File
```bash
sentinel-ctl license inspect /tmp/test_ent.lic
```
**Verified Empirical Output:**
```text
================================================================================
                 SENTINEL COMMERCIAL LICENSE INSPECTION
================================================================================
License File : /tmp/test_ent.lic
File Size    : 61 bytes
--------------------------------------------------------------------------------
ENTITLEMENT DATA:
{"tier":"ENTERPRISE","max_nodes":100,"expires":"2030-12-31"}
================================================================================
```

### Example 2: Audit Currently Installed System License
```bash
aryo license inspect /etc/sentinel/license.lic
```

---

## 5. Real-World Operational Scenario
**Procurement & Renewal Verification:** Allows enterprise IT administrators to verify node quotas, enabled cartridge tiers, and expiration dates before applying a newly issued license to production appliances.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/03_license_inspect.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/03_license_inspect.sh --verbose
```

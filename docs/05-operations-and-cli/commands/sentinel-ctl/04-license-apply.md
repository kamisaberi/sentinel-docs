# Command: `sentinel-ctl license apply`

## 1. Description & Architectural Duty
`sentinel-ctl license apply` installs a commercial `.lic` file into the privilege-aware Sentinel configuration directory: `/etc/sentinel/license.lic` when executed as root (`UID == 0`), or SSFS `ObjectClass::Config` (`~/.sentinel/config/license.lic` or `$SENTINEL_ROOT/config/license.lic`) when executed as a non-root user.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo license apply <file.lic>`

---

## 2. Command Syntax & Instructions
```bash
# Production system-wide installation:
sudo sentinel-ctl license apply <file.lic>
# Non-root / sandboxed SSFS installation:
sentinel-ctl license apply <file.lic>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file.lic>` | Yes | Path to the commercial license file to install. Overwrites any existing `license.lic`. |

---

## 4. Practical Examples

### Example 1: Apply License into Isolated SSFS Root
```bash
SENTINEL_ROOT=/tmp/ssfs_demo sentinel-ctl license apply enterprise.lic
```
**Verified Empirical Output:**
```text
[+] Successfully applied commercial license to /tmp/ssfs_demo/config/license.lic
```

### Example 2: Apply Production License & Verify via `aryo status`
```bash
sudo aryo license apply /media/usb/aryorithm_enterprise.lic && aryo status
```

---

## 5. Real-World Operational Scenario
**Air-Gapped Commercial Activation:** Transitions a freshly provisioned edge appliance from `COMMUNITY EVALUATION` mode to full commercial enterprise entitlements with zero internet connectivity.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/04_license_apply.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/04_license_apply.sh --verbose
```

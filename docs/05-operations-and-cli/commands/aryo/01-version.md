# Command: `aryo --version`

## 1. Description & Architectural Duty
`aryo --version` prints the Aryorithm ASCII banner, active Master CLI version (`v2.5.0`), corporate portal URL (`https://aryorithm.com`), and default Registry Hub backend URL (`https://backend.aryorithm.com`).

* **Architectural Tier:** Tier 4 — Master Umbrella Dispatcher (`sentinel-stack`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo --version
# Accepted aliases:
aryo -v
aryo version
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--version` \| `-v` \| `version` | Yes | Displays version banner and corporate/Hub endpoints. |

---

## 4. Practical Examples

### Example 1: Display Master CLI Version Banner
```bash
aryo --version
```
**Verified Empirical Output:**
```text
   ____  ______  __ ____
  / __ \/ __ \ \/ // __ \
 / /_/ / /_/ /\  // /_/ /
/_/\__,_/\____/ /_/ \____/
Aryorithm Unified Active Defense & Research Master CLI (v2.5.0)
Corporate: https://aryorithm.com | Hub: https://backend.aryorithm.com
```

---

## 5. Real-World Operational Scenario
**Support & Release Verification:** Confirms the exact installed version of the `aryo` master binary on an edge appliance or research workstation before filing support tickets or running compatibility suites.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/01_version_help.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/01_version_help.sh --verbose
```

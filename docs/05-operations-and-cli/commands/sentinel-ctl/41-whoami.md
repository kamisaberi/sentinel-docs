# Command: `sentinel-ctl whoami`

## 1. Description & Architectural Duty
`sentinel-ctl whoami` inspects the currently authenticated Registry Hub session stored inside SSFS `ObjectClass::Config` (`~/.sentinel/config/credentials.json` or `/var/lib/sentinel/config/credentials.json`), displaying the active credentials file path, truncated API key prefix, enrolled 64-character hex Ed25519 `author_public_key`, and active Hub backend URL.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo whoami`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl whoami
# Via aryo umbrella:
aryo whoami
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `whoami` | Yes | Displays saved Registry Hub credentials metadata. Exits `1` if not authenticated. |

---

## 4. Practical Examples

### Example 1: Inspect Active Registry Identity
```bash
sentinel-ctl whoami
```
**Verified Empirical Output:**
```text
================================================================================
                 AUTHENTICATED REGISTRY IDENTITY
================================================================================
Credentials File   : /home/kami/.sentinel/config/credentials.json
Active API Key     : ary_hub_live_a9c...
Enrolled Author Key: d9af7532a37ea3c9c6726adc47720910c44c5f827b408127ec3206c8fc99506c
Registry Hub URL   : http://localhost:8000/api/v1
================================================================================
```

### Example 2: Verify Session Before Publishing
```bash
aryo whoami && aryo publish my_rule.spkg
```

---

## 5. Real-World Operational Scenario
**Pre-Publish Identity Verification:** Confirms which Hub instance (`localhost:8000` staging vs. `backend.aryorithm.com` production) and Ed25519 author identity are active before uploading signed packages or rotating visibility.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/41_whoami.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/41_whoami.sh --verbose
```

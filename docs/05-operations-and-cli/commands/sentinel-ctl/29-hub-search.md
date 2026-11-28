# Command: `sentinel-ctl hub search`

## 1. Description & Architectural Duty
`sentinel-ctl hub search` queries the live Aryorithm Cloud Registry (`GET /api/v1/hub/search?q=<query>&type=<type>`) across packages, models, datasets, PCAPs, and scenarios, displaying asset identifier, type, protocol, latency SLA, cryptographic audit badge, and target sector. In air-gapped environments, it gracefully falls back to a built-in verified reference catalog.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo hub search [query] [--type <t>]` (alias: `hub list`)

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl hub search [query] [--type <package|model|dataset|pcap|scenario>]
# Via aryo umbrella:
aryo hub search [query] [--type <t>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `[query]` | Optional | Keyword filter matched against asset ID and protocol. |
| `--type <t>` | Optional | Restricts results to `package`, `model`, `dataset`, `pcap`, `scenario`, or `all`. |

---

## 4. Practical Examples

### Example 1: Search Hub for Modbus Protection Packages
```bash
sentinel-ctl hub search modbus --type package
```
**Verified Empirical Output:**
```text
ASSET IDENTIFIER                  TYPE        PROTOCOL    LATENCY SLA   SECURITY AUDIT  TARGET SECTOR
--------------------------------------------------------------------------------------------------------
org.aryorithm.package.modbus_guard package    MODBUS      < 120 ns      Ed25519 Sealed  Power & Substations
[+] Found 1 verified asset(s). Pull via: aryo <type> pull <slug>
```

---

## 5. Real-World Operational Scenario
**Defense Asset Discovery:** Operators discover certified OT dissectors, INT8 models, and malware PCAPs on `hub.aryorithm.com` before pulling them into local appliance caches.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/29_hub_search.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/29_hub_search.sh --verbose
```

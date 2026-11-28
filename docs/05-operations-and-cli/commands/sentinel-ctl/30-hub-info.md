# Command: `sentinel-ctl hub info`

## 1. Description & Architectural Duty
`sentinel-ctl hub info` previews a Hub asset's canonical API endpoint URL, cryptographic root of trust (`Ed25519 Merkle-Sealed`), regulatory compliance certifications (`IEC-62443-4-2 / EU NIS2`), air-gap egress invariant, and exact `aryo <type> pull <slug>` installation command without downloading the artifact payload.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo hub info <type> <slug>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl hub info <type> <slug>
# Via aryo umbrella:
aryo hub info <type> <slug>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<type>` | Optional | Asset type (`package`, `model`, `dataset`, `pcap`, `scenario`; defaults to `package` if only `<slug>` is provided). |
| `<slug>` | Yes | Target Hub asset slug. |

---

## 4. Practical Examples

### Example 1: Preview `modbus_guard` Package Metadata
```bash
sentinel-ctl hub info package modbus_guard
```
**Verified Empirical Output:**
```text
================================================================================
        CLOUD ASSET INSPECTION: modbus_guard (package)
================================================================================
Endpoint URL      : http://localhost:8000/api/v1/hub/assets/package/modbus_guard
Cryptographic Root: Ed25519 Merkle-Sealed
Compliance Status : IEC-62443-4-2 / EU NIS2 Certified
Air-Gap Invariant : $0.00 Cloud Egress Guaranteed
--------------------------------------------------------------------------------
Pull and deploy locally via: aryo package pull modbus_guard
================================================================================
```

---

## 5. Real-World Operational Scenario
**Pre-Download Asset Verification:** Allows security architects to confirm compliance posture and endpoint provenance before authorizing a Hub pull onto production gateways.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/30_hub_info.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/30_hub_info.sh --verbose
```

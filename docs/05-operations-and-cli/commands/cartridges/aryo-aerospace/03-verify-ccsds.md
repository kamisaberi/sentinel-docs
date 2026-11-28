# Command: `aryo aerospace verify-ccsds`

## 1. Description & Architectural Duty
`aryo aerospace verify-ccsds` validates **CCSDS 132.0-B / 133.0-B-2 Space Packet Protocol** telecommand frame parsing, APID authorization, and Space Data Link Security (SDLS) integrity checks inside `ccsds-guard`.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`
* **Standards:** CCSDS 132.0-B, CCSDS 133.0-B-2, CCSDS 355.0-B-1 (SDLS)

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace verify-ccsds
# Direct binary invocation:
aryo-aerospace verify-ccsds
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-ccsds` | Yes | Validates a CCSDS 132/133 space telecommand frame and prints verdict and latency. |

---

## 4. Practical Examples

### Example 1: Standard CCSDS 132/133 Verification
```bash
aryo aerospace verify-ccsds
```
**Verified Empirical Output:**
```text
[aryo-aerospace] CCSDS 132/133 Frame Result: PASS
[aryo-aerospace] Latency: 6815.38 ns
```

### Example 2: Verify Against Live LEO Satcom Downlink Twin
```bash
aryo scenario up 14_leo_satcom_downlink_guard
aryo aerospace verify-ccsds
aryo scenario down 14_leo_satcom_downlink_guard
```

### Example 3: Pair with Lab CCSDS SPI/CRC Security Audit
```bash
aryo aerospace verify-ccsds && aryo lab uav-ccsds-sec
```

---

## 5. Real-World Operational Scenario
**LEO Satellite Ground Station Uplink Guard (`14_leo_satcom_downlink_guard`):** Validates that every CCSDS 133 telecommand destined for Attitude and Orbit Control System (AOCS) thrusters passes strict APID, sequence counter, and SDLS validation prior to RF uplink transmission.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/03_verify_ccsds.sh`
* **Backed Live Scenario:** `14_leo_satcom_downlink_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/03_verify_ccsds.sh --verbose
```

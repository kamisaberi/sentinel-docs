# Command: `aryo space status`

## 1. Description & Architectural Duty
`aryo space status` invokes `ccsds-guard status` to inspect orbital and space-link telemetry security rules, displaying authorized **CCSDS 133.0-B-2 Application Process Identifiers (APIDs)** (`0x000` Time Sync, `0x010` AOCS Thruster Actuation, `0x020` Electrical Power EPS, `0x050` Optical/Radar Payload), directionality (Downlink TM vs. Uplink TC), anti-replay windows, mission clock drift, and PQC `ML-DSA-44` telecommand signature enforcement.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 2 (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo` -> `ccsds-guard status`

---

## 2. Command Syntax & Instructions
```bash
aryo space status
# Alias:
aryo space ccsds
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `space status` | Yes | Displays spacecraft APID ACL table, replay protection mode, and `< 120 ns` verdict SLAs. |

---

## 4. Practical Examples

### Example 1: Inspect Orbital CCSDS 133.0-B-2 APID Policy Table
```bash
aryo space status
```
**Verified Empirical Output:**
```text
APID        SPACECRAFT SUBSYSTEM        DIRECTION       REPLAY PROTECTION       VERDICT SLA
--------------------------------------------------------------------------------------------------------
0x000       TIME_SYNCHRONIZATION        Downlink (TM)   14-bit Monotonic        < 120 ns
0x010       AOCS_THRUSTER_ACTUATION     Uplink (TC)     PQC / Anti-Replay       AIR-GAPPED DROP
0x020       ELECTRICAL_POWER_EPS        Downlink (TM)   Sliding Window 64       < 120 ns
0x050       OPTICAL_RADAR_PAYLOAD       Downlink (TM)   Line-Rate Monotonic     < 120 ns
  • Mission Clock Drift   : 0.000 ms (Anchored to Spacecraft Atomic Time Epoch)
  • Telecommand Security  : PQC ML-DSA-44 Signature Assertion Active
```

---

## 5. Real-World Operational Scenario
**LEO Satellite Ground Station Pass Verification (`14_leo_satcom_downlink_guard`):** Verifies that AOCS thruster uplink APIDs (`0x010`) remain locked under PQC anti-replay enforcement prior to acquiring a satellite contact pass.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/08_space_status.sh`
* **Backed Live Scenario:** `14_leo_satcom_downlink_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/08_space_status.sh --verbose
```

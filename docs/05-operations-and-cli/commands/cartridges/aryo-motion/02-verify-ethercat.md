# Command: `aryo motion verify-ethercat`

## 1. Description & Architectural Duty
`aryo motion verify-ethercat` validates **Non-IP Layer-2 EtherCAT (`EtherType 0x88A4`) collaborative robot joint-velocity and acceleration surge clamping** inside `motion-guard`. It proves that unauthorized servo commands exceeding ISO 13849 Performance Level e (PL-e) human-collaboration limits are deterministically rejected before reaching physical motor drives.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`
* **Standards:** ISO 13849-1 PL-e, IEC 61158 EtherCAT (`0x88A4`, Bus A `AF_PACKET`)

---

## 2. Command Syntax & Instructions
```bash
aryo motion verify-ethercat
# Direct binary invocation:
aryo-motion verify-ethercat
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-ethercat` | Yes | Evaluates a malicious EtherCAT `0x88A4` joint-acceleration surge frame and verifies deterministic rejection. |

---

## 4. Practical Examples

### Example 1: Standard EtherCAT Joint Surge Verification
```bash
aryo motion verify-ethercat
```
**Verified Empirical Output:**
```text
[aryo-motion] EtherCAT Joint Surge: REJECT_ETHERCAT_JOINT_SURGE
```

### Example 2: Verify Against Live Cobot ISO 13849 Twin
```bash
aryo scenario up 28_cobot_iso13849_governor
aryo motion verify-ethercat
aryo scenario down 28_cobot_iso13849_governor
```

### Example 3: Pair with Lab EtherCAT Surge Harness
```bash
aryo motion verify-ethercat && aryo lab motion-ethercat-surge
```

---

## 5. Real-World Operational Scenario
**Human-Robot Collaborative Assembly Cell (`28_cobot_iso13849_governor`):** Protects factory workers sharing a workspace with 6-DOF industrial cobots by intercepting spoofed EtherCAT PDO frames attempting to command lethal joint torque or velocity spikes.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/02_verify_ethercat.sh`
* **Backed Live Scenario:** `28_cobot_iso13849_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/02_verify_ethercat.sh --verbose
```

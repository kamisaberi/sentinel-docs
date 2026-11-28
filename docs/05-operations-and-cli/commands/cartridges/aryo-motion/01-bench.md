# Command: `aryo motion bench`

## 1. Description & Architectural Duty
`aryo motion bench` executes a deterministic **100,000-sample Non-IP L2 EtherCAT (`0x88A4`) / CAN-FD motion safety benchmark** inside the Tier-2 Robotics & Autonomous Motion cartridge (`motion-guard` / `/usr/local/bin/aryo-motion`), verifying sub-120 nanosecond hard real-time compliance for ISO 13849 PL-e cobots and surgical robotics.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion` (linked to `libsentinelfs.so`)

---

## 2. Command Syntax & Instructions
```bash
aryo motion bench
# Direct binary invocation:
aryo-motion bench
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `bench` | Yes | Runs 100,000 deterministic EtherCAT/CAN-FD verification cycles and prints mean nanosecond latency. |

---

## 4. Practical Examples

### Example 1: Standard 100k EtherCAT Motion Benchmark
```bash
aryo motion bench
```
**Verified Empirical Output:**
```text
[aryo-motion] Mean Latency (100k EtherCAT frames): 14.0192 ns
```

### Example 2: Benchmark Alongside Live Cobot ISO 13849 Twin
```bash
aryo scenario up 28_cobot_iso13849_governor
aryo motion bench
aryo scenario down 28_cobot_iso13849_governor
```

---

## 5. Real-World Operational Scenario
**Robotic Cell Real-Time Cycle Certification (`28_cobot_iso13849_governor`):** Validates that deterministic joint-velocity and torque clamping adds ~14 ns per 1 kHz–10 kHz EtherCAT control cycle, preserving TSN `802.1Qbv` jitter budgets (< 500 µs).

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/01_bench.sh`
* **Backed Live Scenario:** `28_cobot_iso13849_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/01_bench.sh --verbose
```

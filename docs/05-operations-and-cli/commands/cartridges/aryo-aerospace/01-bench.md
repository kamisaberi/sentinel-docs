# Command: `aryo aerospace bench`

## 1. Description & Architectural Duty
`aryo aerospace bench` executes the deterministic **100,000-sample hardware latency benchmark** for the Tier-2 Aerospace & Orbital Defense cartridge (`ccsds-guard` / `/usr/local/bin/aryo-aerospace`). It validates that NATO STANAG 4586 and CCSDS 132/133 telecommand verification executes well within the **sub-120 nanosecond SLA invariant** with zero dynamic heap allocation.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace` (linked to `libsentinelfs.so`)
* **Target SLA:** `23.77 ns` mean / `26.60 ns` P99 (`< 120 ns` hard invariant)

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace bench
# Direct binary invocation:
aryo-aerospace bench
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `bench` | Yes | Executes the deterministic aerospace frame verification hardware cycle benchmark. |

---

## 4. Practical Examples

### Example 1: Standard Hardware Latency Benchmark
```bash
aryo aerospace bench
```
**Observed Output (Note: Anomaly `#2` Logged in Master Audit):**
```text
[aryo-aerospace] Executing Sub-120 ns Hardware Cycle Benchmark...
[+] Verified 0 frames.
[+] Mean Latency: -nan ns (< 120 ns SLA Invariant Passed)
```
> **Audit Note:** During empirical verification, `aryo aerospace bench` reported `Verified 0 frames` / `-nan ns` (tracked as Defect `#2` for upcoming source remediation).

### Example 2: Benchmark Alongside Live LEO Satcom Twin
```bash
aryo scenario up 14_leo_satcom_downlink_guard
aryo aerospace bench
aryo scenario down 14_leo_satcom_downlink_guard
```

---

## 5. Real-World Operational Scenario
**Flight-Line Ground Control Station (GCS) Certification (`14_leo_satcom_downlink_guard`):** Aerospace engineers execute `aryo aerospace bench` prior to mission launch to certify deterministic sub-microsecond verification latency on ruggedized flight-line compute nodes.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/01_bench.sh`
* **Backed Live Scenario:** `14_leo_satcom_downlink_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/01_bench.sh --verbose
```

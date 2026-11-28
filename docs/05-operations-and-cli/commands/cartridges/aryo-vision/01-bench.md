# Command: `aryo vision bench`

## 1. Description & Architectural Duty
`aryo vision bench` runs a deterministic **100,000-sample ShmVision (`VIS1`) frame verification benchmark** inside the Tier-2 Air-Gapped Edge Vision & Privacy cartridge (`vision-guard` / `/usr/local/bin/aryo-vision`), proving sub-120 nanosecond metadata/privacy gate enforcement at 60–200 FPS with `$0.00` cloud egress and zero disk retention.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision` (linked to `libsentinelfs.so`)

---

## 2. Command Syntax & Instructions
```bash
aryo vision bench
# Direct binary invocation:
aryo-vision bench
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `bench` | Yes | Runs 100,000 ShmVision frame verification cycles and prints mean nanosecond latency. |

---

## 4. Practical Examples

### Example 1: Standard 100k ShmVision Benchmark
```bash
aryo vision bench
```
**Verified Empirical Output:**
```text
[aryo-vision] Mean Latency (100k ShmVision frames): 16.3595 ns
```

### Example 2: Benchmark Alongside Live HIPAA Patient Fall Twin
```bash
aryo scenario up 38_hipaa_patient_fall_eye
aryo vision bench
aryo scenario down 38_hipaa_patient_fall_eye
```

---

## 5. Real-World Operational Scenario
**Hospital & Industrial Vision Appliance Qualification (`38_hipaa_patient_fall_eye`):** Verifies that zero-retention RAM-only (`VIS1`) privacy enforcement adds ~16 ns per frame, easily sustaining 200 FPS GigE Vision and 8-stream 4K RTSP workloads on edge silicon.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/01_bench.sh`
* **Backed Live Scenario:** `38_hipaa_patient_fall_eye`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/01_bench.sh --verbose
```

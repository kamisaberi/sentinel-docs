# Command: `aryo ics bench`

## 1. Description & Architectural Duty
`aryo ics bench` executes a deterministic **100,000-sample hardware latency benchmark** against the Tier-2 Industrial Control Systems cartridge (`ics-guard` / `/usr/local/bin/aryo-ics`). It empirically proves that the native C++20 Modbus TCP / SCADA verification fast-path satisfies the strict **sub-120 nanosecond SLA invariant** with **0 bytes of runtime heap allocation**.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics` (dynamically linked against `libsentinelfs.so`)
* **Dispatched Via:** `aryo` dynamic plugin router (`find_and_exec_plugin`)

---

## 2. Command Syntax & Instructions
```bash
aryo ics bench
# Direct binary invocation:
aryo-ics bench
```

### Prerequisites
* `aryo-ics` installed in `/usr/local/bin/` and dynamically linked to `libics_guard.so` and `libsentinelfs.so`.
* No root privileges required.

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `bench` | Yes | Executes the built-in 100,000-frame deterministic hardware cycle benchmark. |

---

## 4. Practical Examples

### Example 1: Standard Hardware Latency Benchmark
```bash
aryo ics bench
```
**Verified Empirical Output:**
```text
[aryo-ics] Executing Sub-120 ns Hardware Cycle Benchmark...
[+] Verified 100000 Modbus frames.
[+] Mean Latency: 12.4034 ns (< 120 ns SLA Invariant Passed)
```

### Example 2: Benchmark Under Live Digital Twin Load
```bash
aryo scenario up 01_substation_busbar_trip
aryo ics bench
aryo scenario down 01_substation_busbar_trip
```

### Example 3: Repeated Statistical Stability Check (5 Consecutive Runs)
```bash
for i in {1..5}; do
    echo "--- Run #$i ---"
    aryo ics bench
done
```

---

## 5. Real-World Operational Scenario
**Pre-Deployment Substation Acceptance Test (FAT/SAT):** Before deploying a bare-metal IPC running Blackbox Sentinel into a 110–330 kV electrical substation (`01_substation_busbar_trip`), field engineers run `aryo ics bench` to certify that CPU frequency scaling, BIOS C-states, and hypervisor jitter do not push Tier-1 deterministic inspection latency above the 120 ns hard real-time envelope.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/01_bench.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip` (9-container digital twin + `ics_guard_dissector_plugin.so` mount verification)
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/01_bench.sh --verbose
```

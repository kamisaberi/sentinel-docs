# Deep Six-Layer Industrial Qualification Platform (`v2.0`)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">TRL-7 Pre-Certification Platform • 36 / 36 [PASS] Dual-Mode • Extending 14-D Sentinel-Lab (SSRN 7753821)</span>

Extending our foundational **14-Dimensional Sentinel-Lab** workbench ([SSRN DOI `10.2139/ssrn.7753821`](https://dx.doi.org/10.2139/ssrn.7753821)) and **Blackbox Sentinel** (`DOI: 10.5281/zenodo.23598779`), the **Deep Six-Layer Industrial Qualification Platform (`v2.0`)** under `/home/kami/sentinel-research-workbench/industrial_qualification_suite/` validates all six flagship AI defense pillars in closed-loop continuous-time operation.
</div>

<div class="aryo-stat-grid">
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">36 / 36 PASS</div>
    <div class="aryo-stat-label">Verified Across Both Passive shadow-audit (0 FC16) &amp; Active closed-loop-hil</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">11.97 ns</div>
    <div class="aryo-stat-label">Compiled C++20 libics_guard.so Hardware Gate (100K Modbus Frames)</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">706.1 µs P99</div>
    <div class="aryo-stat-label">All 6 Flagship ONNX Pillars + Native CBF Under 2-Core Heavy Contention</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">4.70 ms SIGKILL</div>
    <div class="aryo-stat-label">True OS Child-Process Watchdog Failover With Zero Physical Breaches</div>
  </div>
</div>

---

## 1. Six-Layer Platform Architecture

1. **Layer 1 — Four Stateful RK4 Nonlinear Plants (`physics_plants/coupled_plants_rk4.py`):** Municipal Water Treatment (Torricelli hydraulics, cavitation, Joukowsky surge, NaOH pH), Grid 18650 BESS Arrhenius Thermal Runaway, HV Substation Swing Busbar, and 6-Axis ISO/TS 15066 Cobot.
2. **Layer 2 — Five Binary OT Protocols &amp; TCP Impairment Proxy (`protocols/`):** Modbus/TCP, Siemens S7Comm, IEC 60870-5-104, DNP3 IEEE 1815, OPC-UA, TCP MITM/Replay/Drop proxy, plus live Wireshark `.pcap` &amp; `.slab` writers.
3. **Layer 3 — Native C++20 `libics_guard.so` ABI, `mock_plc` &amp; OS `SIGKILL` Watchdog (`native_bindings/`):** Direct `ctypes` bindings (`libics_guard_c_bridge.so`), live multi-protocol `mock_plc` deception, and genuine `os.kill(pid, signal.SIGKILL)` failover.
4. **Layer 4 — Eight Red-Team APT Campaigns (`redteam_campaigns/`):** 36 atomic test cases (`TC-01`–`TC-36`) with live replay of `triton_malware_exec.pcap`, `dnp3_pipe.pcap`, `ModbusTCP.pcap`, `NASA 18650`, `SKAB`, and `UCI 6-Axis` plus a 5,000-cycle aging soak (`0.00%` FQR).
5. **Layer 5 — Contention Profiler &amp; HIL Adapter (`hil_and_rt/`):** Idle (`549.4 µs` P99) vs. 2-Core Contended (`706.1 µs` P99) profiling + `HILTargetAdapter` (`virtual-rk4 | openplc | external-modbus`).
6. **Layer 6 — Engineering FAT/SAT Dossier (`reporting/`):** 9-page LaTeX/PGFPlots Dossier PDF mapped to IEC 62443-4-2, IEC 61508, ISO/TS 15066, EU NIS2, EU AI Act, and OWASP LLM v2.0.

## 2. Verified Eight-Campaign Summary (`36 / 36 [PASS]`)

| Campaign | Cases | Verified Outcome | Standards |
| :--- | :--- | :--- | :--- |
| **`APT-1`** | `TC-01`–`TC-05` | Oldsmar NaOH `pH 9.57 -> 7.96`; Surge `9.86 -> 7.63 bar`; `0 FC16` shadow | OWASP LLM01, EU AI Act, IEC 61508 |
| **`APT-2`** | `TC-06`–`TC-09` | `100%` aging clean; `30/30` live TCP MITM mutations quarantined | IEC 62443-4-2 FR 3/7, EU AI Act Art. 13 |
| **`APT-3`** | `TC-10`–`TC-15` | Native C++20 Modbus/S7 `CPU STOP`/IEC-104 blocked; `mock_plc` + `TRITON`/`DNP3` | IEC 62443 FR 5/6, NIS2 Art. 21 |
| **`APT-4`** | `TC-16`–`TC-19` | BESS thermal runaway stopped; 60 authentic NASA 18650 frames replayed | IEC 61508, UL 9540A |
| **`APT-5`** | `TC-20`–`TC-23` | HV Substation `50.642 -> 50.195 Hz`; white-box bypass vetoed natively | ENTSO-E, IEEE C37.118 |
| **`APT-6`** | `TC-24`–`TC-27` | Cobot force `219.6 -> 35.2 N`; authentic SKAB &amp; UCI traces replayed | ISO/TS 15066 |
| **`APT-7`** | `TC-28`–`TC-31` | Real OS `SIGKILL` failover `4.70 ms`; 10% drop recovered; Contended P99 `706.1 µs` | IEC 61508 Watchdog |
| **`APT-8`** | `TC-32`–`TC-36` | 5,000-cycle soak `0.00%` FQR; `ics-guard` `11.97 ns`; `.pcap` &amp; `.slab` SHA-256 sealed | IEC 62443, EU NIS2 Art. 23 |

## 3. One-Command Execution &amp; 23-Page Technical Report

```bash
cd /home/kami/sentinel-research-workbench/industrial_qualification_suite
./build_and_run_all.sh
```

* **Flagship 23-Page Preprint Technical Report:** `/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/preprint_industrial_qualification_v2/main.pdf`
* **Source Bundle:** `/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/preprint_industrial_qualification_v2/arxiv_ssrn_preprints_bundle.tar.gz`

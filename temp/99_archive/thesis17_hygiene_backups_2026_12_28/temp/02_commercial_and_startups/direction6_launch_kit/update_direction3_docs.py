#!/usr/bin/env python3
"""Synchronize Direction 3: 21_enhanced_live_docker_twins.md & workbench README.md."""
from pathlib import Path

DOCS_FILE = Path("/home/kami/sentinel-docs/docs/09-ai-research/21_enhanced_live_docker_twins.md")
WB_README = Path("/home/kami/sentinel-research-workbench/README.md")

NEW_DOCS_MD = """# Enhanced Live Docker Digital-Twin Validations (13 Twins Across All 5 Cartridges)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">100% 5-Cartridge Live Container Validation • Scenarios 51–63 • Zero Base-Code Modifications</span>

To bridge theoretical Deep Learning benchmarks with live containerized cyber-physical operations, thirteen flagship propositions and multi-domain scenarios from our workbench are validated inside **live multi-container Docker digital twins** (`matrix-nexus`, `matrix-edge-*`, `matrix-device-*`, and `matrix-apparatus`). Each twin boots an isolated `/24` bridge subnet (`10.240.151–163.0/24`), executes live C++20 verification probes across all **five production domain cartridges** (`ics-guard`, `ccsds-guard`, `motion-guard`, `vision-guard`, and `net-guard`), harvests real binary `.slab` (`0x534C4142`) and `.pcap`/`.pcapng` streams, and compiles non-parametric Wilcoxon statistical proofs.
</div>

<div class="aryo-stat-grid">
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">13 Live Twins</div>
    <div class="aryo-stat-label">Scenarios 51–63 Executing Multi-Container Meshes on Subnets 10.240.151–163.0/24</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">5 / 5 Cartridges</div>
    <div class="aryo-stat-label">100% Live Coverage Across ics, ccsds, motion, vision, and net-guard</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">11.90–26.73 ns</div>
    <div class="aryo-stat-label">Live C++20 RDTSCP Cartridge Gate Latencies Harvested During Twin Runs</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">3 Q1 Pillars</div>
    <div class="aryo-stat-label">Prop #17, Prop #05, and Prop #04 Master's Monographs + Elsevier / MDPI Manuscripts</div>
  </div>
</div>

---

## 1. 5-Cartridge Live Digital-Twin Architecture Schematic

```mermaid
flowchart TD
    subgraph SCEN["13 Dedicated Live Docker Digital Twins (Scenarios 51–63)"]
        S51["S51: Substation (Prop 01)"]
        S52["S52: Water Drift (Prop 02)"]
        S53["S53: 9-Node PMU (Prop 06)"]
        S54["S54: UAV Swarm (Prop 10)"]
        S55["S55: Surgical 4-Bus (Prop 09)"]
        S56["S56: 5G UPF JIT (Prop 20)"]
        S57["S57: 570-Ch XAI & Quarantine (Prop 04)"]
        S58["S58: Shannon OOD HoneyNet (Prop 05)"]
        S59["S59–S63: Survival TTB Suite (Prop 17)"]
    end

    subgraph CARTS["All 5 Production C++20 Domain Cartridges"]
        ICS["ics-guard (12.05 ns)"]
        CCSDS["ccsds-guard (26.73 ns)"]
        MOT["motion-guard (14.02 ns)"]
        VIS["vision-guard (16.36 ns)"]
        NET["net-guard (11.90 ns + ML-KEM)"]
    end

    S51 & S52 & S53 & S57 & S58 --> ICS
    S54 --> CCSDS
    S55 --> MOT & VIS
    S56 --> NET
    S59 --> ICS & CCSDS & MOT & VIS & NET

    ICS & CCSDS & MOT & VIS & NET -->|"Live Telemetry + .slab (0x534C4142)"| NEX["matrix-nexus (:50051 / :9443) & Wilcoxon Proofs"]
```

---

## 2. Unified 13-Twin Comparison Matrix

| Parent Proposition | Enhanced Twin Module | Live Scenario & Subnet | Bound Cartridge(s) | Verified Empirical Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **Prop 01 (Track 07)** | `prop01_neuro_symbolic_substation` | `51_dl_neuro_symbolic_substation (10.240.151.0/24)` | `ics-guard (12.05 ns)` | `1.0000` F1, `1.0000` AUROC, `0` breaches ($p = 1.95\\times 10^{-3}$) |
| **Prop 02 (Track 08)** | `prop02_continual_drift_water` | `52_dl_continual_drift_water (10.240.152.0/24)` | `ics-guard` | `0.9832` Mean F1 vs. `0.5299` Static, `100.0%` Golden Recall |
| **Prop 06 (Track 13)** | `prop06_gnn_9node_synchrophasor` | `53_dl_gnn_9node_synchrophasor (10.240.153.0/24)` | `ics-guard + nexus` | `1.0000` F1 vs. `0.5395` Node-MLP, `0.00%` FPR95 ($p = 3.91\\times 10^{-3}$) |
| **Prop 10 (Track 25)** | `prop10_saferl_uav_swarm_shield` | `54_dl_saferl_uav_swarm (10.240.154.0/24)` | `ccsds-guard (26.73 ns)` | `0` Violations / `3,000` steps vs. `2,178` Lagrangian ($p = 2.74\\times 10^{-10}$) |
| **Prop 09 (Track 71)** | `prop09_crossbus_surgical_vision` | `55_dl_crossbus_surgical_vision (10.240.155.0/24)` | `motion-guard + vision-guard` | `0.9956` F1 (`1.0000` AUROC) vs. `0.4549` Bus-A ($\\Delta\\text{sim} = 0.687$) |
| **Prop 20 (Track 40)** | `prop20_ebpf_vaccine_5g_slicing` | `56_dl_ebpf_vaccine_5g_upf (10.240.156.0/24)` | `net-guard (11.90 ns) + xdp_drop.o` | `1.0000` Distilled F1 (`99.53%` fidelity), `41.84M EPS` (`0.84 µs`) |
| **Prop 04 (Track 17)** | `prop04_xai_570_sensor_water` | `57` (`10.240.157.0/24`, **Stages 0–8**) | `ics-guard (12.05 ns)` | `96.33%` (`16-Ch`, `9.97 µs`) & `85.00%` (`570-Ch`, `54.48 µs`, `4,809.3×` vs. K-SHAP) Top-1; `97.33%` Surgical Quarantine (`0%` breaches) |
| **Prop 05 (Track 23)** | `prop05_shannon_ood_honeynet_scada` | `58` (`10.240.158.0/24`, **Stages 0–8**) | `ics-guard (12.05 ns) + mock_plc` | `8.79 µs` ONNX (`ECE = 0.0000`); `99.97%` HoneyNet (`0` breaches); `1.0000` SKAB; `0.9994` AUROC & `100.0%` `TRITON` (`896` `pcapng` pkts) |
| **Prop 17 (Scenarios 59–63)** | `prop17_*` Multi-Scenario Suite | `59–63` (`10.240.159–163.0/24`) | All 5 Cartridges Unified | `3.88–9.94 ms` MAE, `0.9916–0.9979` C-Index, `-84.8%` jerk, `74,018` real hardware windows |

---

## 3. Detailed Live Digital-Twin Empirical Reports

### Scenarios 51–56 (Core 5-Cartridge Baseline Twins)
* **Scenario 51 (`prop01_neuro_symbolic_substation`):** `ics-guard` (`12.05 ns`) + INT8 AE (`7.6 µs`) achieves `1.0000` F1, `1.0000` AUROC, and `0` unmitigated breaches ($p = 1.953 \\times 10^{-3}$).
* **Scenario 52 (`prop02_continual_drift_water`):** `xinfer-forge` gated continual adaptation achieves `0.9832` Mean Drifted F1 vs. `0.5299` static (`100.0%` Golden Recall, `BWT = +0.0000`).
* **Scenario 53 (`prop06_gnn_9node_synchrophasor`):** `ST-Graph-Sentinel` achieves `1.0000` F1 and `0.00%` FPR95 vs. `0.5395` Node-MLP ($p = 3.906 \\times 10^{-3}$).
* **Scenario 54 (`prop10_saferl_uav_swarm_shield`):** `ccsds-guard` (`26.73 ns`) enforces `0` safety violations across `3,000` steps vs. `2,178` Lagrangian violations ($p = 2.741 \\times 10^{-10}$).
* **Scenario 55 (`prop09_crossbus_surgical_vision`):** 4-Bus InfoNCE hypersphere (`motion-guard` `14.02 ns` + `vision-guard` `16.36 ns`) achieves `0.9956` F1 and `1.0000` AUROC ($\\Delta\\text{sim} = 0.687$).
* **Scenario 56 (`prop20_ebpf_vaccine_5g_slicing`):** Neural-to-eBPF `.spkg` synthesis (`3.47 ms`) achieves `1.0000` F1 (`99.53%` fidelity) at `41,840,000 EPS` (`0.84 µs` XDP drop, `11.90 ns` `net-guard`).

---

### Scenario 57: Proposition #04 Upgraded Stages 0–8 (`prop04_xai_570_sensor_water`)

**Live Subnet:** `10.240.157.0/24` | **Cartridge:** `ics-guard` (`12.05 ns`) | **Baseline SIMD Gate:** `97.67%` Top-1, `100.0%` Top-3 at `68.4 ns` (`7,755×` vs. KernelSHAP)

1. **Stage 5 — Trained Dual-Head `AmortizedNeuralShapleyXAINet` ($D=16$ & $D=570$):**
   * **16-Ch Coupled Water (`30,264` params, `126.4 KB` ONNX):** **`96.33%` Top-1**, **`100.00%` Top-3**, `0.9811` MRR, `0.1200` SSR (vs. `43.00%` Raw AE / KernelSHAP), streaming at **`9.972 µs`** ONNX (`100,283.8 fps`).
   * **570-Sensor Full Plant (`271,066` params, `1.10 MB` ONNX):** **`85.00%` Top-1**, **`91.67%` Top-3**, `0.8864` MRR, `16.81 µs` batch (**`4,809.3×` faster** than `KernelSHAP-320`'s `80.84 ms` / `30.00%` Top-1), streaming at **`54.483 µs`** ONNX (`18,354.3 fps`).
2. **Stage 6 — Coupled-Physics Stress & Closed-Loop Surgical Sensor Quarantine:**
   * Across 5 stress regimes: `Coupled_Cascade` `97.33%`, `Bottleneck_Canceling_k3` `94.67%`, `Stealthy_1.4Sigma_Drift` `91.00%` (vs. `7.00%` K-SHAP), `20 dB` EMI `96.67%`, `10 dB` EMI `85.67%` (all $p = 1.953 \\times 10^{-3}$).
   * **Surgical Sensor Quarantine:** **`97.33%` continuous plant operation**, **`0.00%` physical breaches** (`8.85 µs` + `12.05 ns` `ics-guard`) vs. `0.00%` continuity under binary whole-plant trips.
3. **Stage 7 — Fine-Tuned Temporal XAI on 3 Real Corpora:**
   * **Real SKAB Physical Loops:** **`100.00%` Top-1**, **`100.00%` Top-3**, `0.0285` SSR, `36.330 µs` ONNX.
   * **Real UCI 6-Axis Robot Force/Torque:** **`88.44%` Top-1**, **`100.00%` Top-3**, `0.9422` MRR, `0.1102` SSR, `47.997 µs` ONNX.
   * **Real Wire `TRITON+DNP3` (`896` `pcapng` pkts):** **`100.00%` Top-1**, **`100.00%` Top-3**, `0.1309` SSR, `39.219 µs` ONNX.

**Reproducible Live-Twin Execution:**
```bash
bash /home/kami/sentinel-research-workbench/enhanced_docker_propositions/prop04_xai_570_sensor_water/run_enhanced_prop04.sh
```

---

### Scenario 58: Proposition #05 Upgraded Stages 0–8 (`prop05_shannon_ood_honeynet_scada`)

**Live Subnet:** `10.240.158.0/24` | **Cartridge:** `ics-guard` (`12.05 ns`) + `mock_plc`

1. **Stage 5 — Exact Calibration & ONNX Streaming (`CalibratedDualHeadOODNet`):**
   * `15,348` params (`65 KB` ONNX), strict 80/20 ID train/calibration split, NLL Temperature Scaling ($T^* = 0.250$, unscaled $\\mathrm{ECE} = 0.0000$, $\\mathrm{Brier} = 0.0000$), Split-Conformal thresholds ($\\alpha \\in \\{0.01, 0.02, 0.05\\}$), streaming at **`8.786 µs`** mean (`28.608 µs` p99, `113,811.9 fps`).
2. **Stage 6 — Hard Near-OOD Stress & Closed-Loop Shadow-Honeynet Deception:**
   * Across 5 non-saturated regimes: `Stealthy_Coil_Mimicry` `1.0000`, `Low_Amplitude_Sensor_Drift` `1.0000`, `Protocol_Replay_With_Jitter` `0.9996`, `20 dB` EMI `1.0000`, `10 dB` EMI `1.0000` (all $p = 1.953 \\times 10^{-3}$).
   * **Closed-Loop Isolation:** **`3,185/3,186` (`99.97%`)** at $\\alpha = 0.02$, **`0` physical breaches**.
3. **Stage 7 — Real SKAB Cross-Faults & Dual `pcapng`/`libpcap` Wire `TRITON` Validation:**
   * **Real SKAB Cross-Faults (Valve-2 + Rotor unseen):** **`1.0000` AUROC**, **`0.00%` FPR95**, `100.0%` recall at `0.38%` false redirect ($\\alpha=0.02$), `31.795 µs` ONNX.
   * **Real Port-Agnostic Wire (`triton_malware_exec.pcap` `896` `pcapng` pkts + `dnp3_pipe.pcap` vs. `20k` Modbus pkts):** **`0.9994` AUROC**, **`0.11%` FPR95**, **`100.0%` Triton capture** at `0.23%` false redirect ($\\alpha=0.02$), `31.498 µs` ONNX (`31,748.4 fps`).

**Reproducible Live-Twin Execution:**
```bash
bash /home/kami/sentinel-research-workbench/enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada/run_enhanced_prop05.sh
```

---

### Scenarios 59–63: Proposition #17 Multi-Scenario Survival TTB Suite
* **Subnets `10.240.159–163.0/24` (All 5 Cartridges Unified):** `3.88–9.94 ms` Survival TTB MAE, `0.9916–0.9979` C-Index, **`-84.8%`** peak control jerk reduction, `0.0%` false recovery trips, validated across `74,018` real hardware windows (UCI 6-Axis Robot, SKAB Valves/Rotors, NASA 18650).

---

## 4. Tri-Pillar Master's Thesis & Q1 Journal Portfolio (`/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/`)

| Academic Pillar | Monograph | Bilingual Form No. 2 Proposals | Q1 Journal & MDPI Manuscripts |
| :--- | :--- | :--- | :--- |
| **Pillar 1: Prop #17 (Survival TTB & CBF)** | `thesis_prop17_integrated_5scenarios/main.pdf` (**102 pp**) + 5 standalone theses (~87 pp each) | English & Persian (`XePersian`) | `journal_prop17/archive_v1_elsevier/main.pdf` (**10 pp**, *Reliability Engineering & System Safety*) |
| **Pillar 2: Prop #05 (Entropy XDR & HoneyNet)** | `thesis_prop05_ood_honeynet/main.pdf` (**91 pp**, `0` undefined refs) | `proposal_prop05_english.pdf` (`7 pp`) & `persian.pdf` (`7 pp`) | `journal_prop05/elsevier/main.pdf` (*Computers & Security*) + `journal_prop05/mdpi/main.pdf` (**11 pp**, MDPI *Sensors*) |
| **Pillar 3: Prop #04 (Amortized XAI & Quarantine)** | `thesis_prop04_xai_water/main.pdf` (**90+ pp**, formal proofs & SHA-256 audit) | `proposal_prop04_english.pdf` (`7 pp`) & `persian.pdf` (`6 pp`) | `journal_prop04/elsevier/main.pdf` (*Engineering Applications of AI*) + `journal_prop04/mdpi/main.pdf` (MDPI *Sensors*) |
"""


def main():
    DOCS_FILE.write_text(NEW_DOCS_MD, encoding="utf-8")
    print(f"[PASS] Updated {DOCS_FILE}")

    rm = WB_README.read_text(encoding="utf-8")
    replacements = [
        (
            "CERN / Zenodo Permanent DOI `10.5281/zenodo.23598779` • M.Sc. Cybersecurity Thesis Monograph (102 Pages, December 2026)",
            "CERN / Zenodo Permanent DOI `10.5281/zenodo.23598779` • Tri-Pillar Master's Thesis & Q1 Journal Portfolio (December 2026)",
        ),
        (
            "with 11 live multi-container Docker digital twins",
            "with 13 live multi-container Docker digital twins (`Scenarios 51–63`)",
        ),
        (
            "* **Live Multi-Container Docker Digital Twins:** `11` verified scenarios (`Scenarios 51–63`)",
            "* **Live Multi-Container Docker Digital Twins:** `13` verified scenarios (`Scenarios 51–63`, including full **Stages 0–8** for `prop04` and `prop05`)",
        ),
        (
            "`.slab` (`0x534C4142`) Tensor Vaults:** `82` baseline + `11` digital-twin vaults",
            "`.slab` (`0x534C4142`) Tensor Vaults:** `82` baseline + `13` digital-twin vaults",
        ),
        (
            "`.pcap` Forensic Captures:** `82` baseline + `11` digital-twin captures",
            "`.pcap` Forensic Captures:** `82` baseline + `13` digital-twin captures (`+896` `pcapng` `TRITON` packets)",
        ),
        (
            "* **Master's Thesis Monograph:** 102 pages (`thesis_prop17_integrated_5scenarios/main.pdf`), 20 LaTeX tables, 16 TikZ figures\n"
            "* **Companion Q1 Journal Manuscript:** 10 pages, camera-ready double-column format for *Reliability Engineering & System Safety* (`elsarticle.cls`)",
            "* **Tri-Pillar Master's Thesis Monographs:** Prop #17 (`102 pp`) + Prop #05 (`91 pp`) + Prop #04 (`90+ pp`)\n"
            "* **Companion Q1 & MDPI Manuscripts:** Elsevier *RESS* (`10 pp`), Elsevier *Computers & Security*, Elsevier *EAAI*, and MDPI *Sensors* (`prop05` & `prop04`)",
        ),
        (
            "## 4. The 11 Live Docker Digital Twins (`enhanced_docker_propositions/`)",
            "## 4. The 13 Live Docker Digital Twins (`enhanced_docker_propositions/`)",
        ),
        (
            "├── prop04_xai_570_sensor_water/         # Scenario 57 (10.240.157.0/24, ics-guard, 68.4 ns XAI)",
            "├── prop04_xai_570_sensor_water/         # Scenario 57 (10.240.157.0/24, Stages 0–8: 570-Ch 54.48 µs ONNX, 97.33% Surgical Quarantine)",
        ),
        (
            "├── prop05_shannon_ood_honeynet_scada/   # Scenario 58 (10.240.158.0/24, ics-guard, HoneyNet triage)",
            "├── prop05_shannon_ood_honeynet_scada/   # Scenario 58 (10.240.158.0/24, Stages 0–8: 8.79 µs ONNX, 99.97% HoneyNet, 100% TRITON)",
        ),
    ]
    for old, new in replacements:
        assert old in rm, f"Pattern not found in README.md: {old}"
        rm = rm.replace(old, new, 1)
    WB_README.write_text(rm, encoding="utf-8")
    print(f"[PASS] Updated {WB_README}")


if __name__ == "__main__":
    main()
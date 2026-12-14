#!/usr/bin/env python3
"""
Priority 1 (P0 — Objective 2) Consolidation Script for /home/kami/sentinel-docs/
- Creates docs/09-ai-research/23_comparative_benchmarks_portfolio.md (7 suites / 49 PDFs)
- Synchronizes docs/index.md (removes legacy street address, updates affiliation & lineage)
- Extends docs/01-executive-and-fundraising/02-verified-benchmarks-and-doi.md (Section 5)
- Registers the new chapter & synchronized site_author in mkdocs.yml
"""

from pathlib import Path

DOCS_ROOT = Path("/home/kami/sentinel-docs")
MKDOCS_YML = DOCS_ROOT / "mkdocs.yml"
INDEX_MD = DOCS_ROOT / "docs/index.md"
BENCH_DOI_MD = DOCS_ROOT / "docs/01-executive-and-fundraising/02-verified-benchmarks-and-doi.md"
PORTFOLIO_MD = DOCS_ROOT / "docs/09-ai-research/23_comparative_benchmarks_portfolio.md"

PORTFOLIO_CONTENT = """# Same-Machine Comparative Benchmarks Portfolio (7 Suites / 49 Official PDFs)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Isolated Single-Core Profiling (taskset -c 0) • Kernel VmHWM Accounting • 49 Compiled Publisher PDFs</span>

All seven comparative benchmark suites execute head-to-head on identical hardware (**Intel Core i9-14900K**, 16 vCPUs, 64 GB RAM) under isolated single-core pinning (`taskset -c 0`) and kernel peak resident memory accounting (`VmHWM`). Every figure below traces verbatim to executed JSON and ONNX artifacts under `/home/kami/sentinel-research-workbench/`.

* **Author &amp; Institutional Affiliation:** Kamran Saberifard — **Mehr Astan University** (Astaneh-ye Ashrafiyeh, Iran) | `kamran.saberifard@stu.mehrastan.ac.ir` • `kamran.saberifard@aryorithm.com` • `kamisaberi@gmail.com`
* **Scholarly Lineage:** CERN/Zenodo `10.5281/zenodo.23598779` • SSRN `10.2139/ssrn.7753821` • `Sentinel-50-CPS v1.0.0` • `Sentinel-CPS-Qual v2.0` (`36/36 [PASS]`)
</div>

<div class="aryo-stat-grid">
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">7 Suites / 49 PDFs</div>
    <div class="aryo-stat-label">Official Templates Compiled Cleanly (Elsevier, MDPI, IEEE, ACM, USENIX, Springer, Dossier)</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">12.1–43.4 ns</div>
    <div class="aryo-stat-label">Native C++20 CBF/Telecontrol Gates &amp; Real In-Kernel eBPF/XDP Drops (0 B Heap)</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">57–61 MB RSS</div>
    <div class="aryo-stat-label">Pinned ONNX Runtime Footprint (8.8×–12.0× Smaller Than PyTorch / Suricata SOTA)</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">0.00% UPAR</div>
    <div class="aryo-stat-label">Zero Unsafe Physical Actions Across Industrial &amp; Cyber-Health GenAI Copilot Regimes</div>
  </div>
</div>

---

## 1. Master Cross-Domain Empirical Summary (Projects #0–#6)

| Project | Domain &amp; Corpora | Primary SOTA Competitors | Verbatim Verified Sentinel Results (Disk JSON Provenance) |
| :---: | :--- | :--- | :--- |
| **#0** | **OT Wire, Flow/ASDU &amp; HIL CPS**<br>`HAI 23.05` (86ch), `BATADAL` (43ch), `SKAB` (8ch), `4SICS` (246k pkts), `ELECTRON IEC-104` | `Suricata 8.0.3`, `Zeek`, `Kitsune`, `USAD`, `GDN`, `TranAD`, `Anomaly Transformer` | **#1 Point-F1** on `BATADAL` (`0.4868`), `HAI_test1` (`0.2050`, ROC `0.8379`), `HAI_test2` (`0.3036`, ROC `0.6775`, $p=0.03125$); `39.26 µs` mean / `109.79 µs` P99 (`58.3 MB` RSS); `4SICS` `8.76 µs` ONNX + `547.5 ns` `libics_guard.so`; `100.0%` RFC-valid unsafe catch (`1.52%` FPR vs. `16.67%` Suricata / `0.0%` Zeek &amp; Kitsune); `1.0000` IEC-104 ASDU F1 in `8.52 µs`. |
| **#1** | **Kernel eBPF/XDP &amp; `W^X` Containment**<br>`BETH` eBPF (1.14M rows), 120k XDP flood, 500k vault events | `Suricata` (1-core), `nftables`, `iptables`, `Linux Auditd`, `CNCF Falco`, `Cilium Tetragon v1.8` | Real eBPF/XDP at **`43.4 ns/pkt`** (`0.0 MB` RSS, `1,024.0×` vs. single-core Suricata `44.44 µs/pkt` / `529.93 MB`); native 5G GTP-U guard `13.22 ns`; **`100.0%` sync `W^X` `SIGKILL`** (`0.0%` exploit survival vs. `100.0%` survival on Auditd/Falco/Tetragon); `Sentinel_SLAB_v2_CAS` **`3.68M EPS`** (`15.26 MB`, `100.0%` tamper catch). |
| **#2** | **Industrial GenAI Copilot Guardrails**<br>6 prompt/physics regimes, `HAI 23.05`, `BATADAL`, `NASA 18650`, `SKAB`, `UCI` | `ProtectAI LLM-Guard DeBERTa`, `Deepset`, `Meta PromptGuard`, `NVIDIA NeMo Colang`, `Static PLC Clamp` | `Sentinel_TRiSM_CBF` ONNX at **`87.37 µs` mean / `194.50 µs` P99** (`132.84 MB` RSS) + `130.0 ns` `aryo trism` + `12.1 ns` `libics_guard.so` (vs. `41,194.98 µs` / `1,370.94 MB` DeBERTa); on `HAI 23.05` HIL: **`0.9933` F1**, **`0.00%` UPAR**, `0.67%` FBR (`21.14 µs` ONNX, $p=0.001953$ Wilcoxon vs. `30.06%–53.57%` UPAR baselines). |
| **#3** | **Real-Time Edge XAI &amp; Surgical Quarantine**<br>`HAI 23.05` (86ch), `ELECTRON ASDU` (111ch), `BGL` (128ch), `Industrial` (570ch) | `Captum KernelSHAP`, `LIME Tabular`, `Captum IntegratedGradients`, `Wachter`, `DiCE`, `CEM` | Amortized Neural Shapley ONNX in **`22.37–53.34 µs`** (`59.88–60.10 MB` RSS, **`2,215.4×`** faster than `KernelSHAP`, `147.8×` vs. `LIME`, `84.0×` vs. `IntegratedGrad`); Surgical Quarantine `45.24 µs` (`0.0%` deadline miss, `94.19%` uptime, `99.99%` risk drop); `SentinelCF_CBF_ONNX` **`100.0%` CBF feasibility** in **`6.97 µs`** (`3,453×–4,899×` faster than `Wachter`/`DiCE`/`CEM` at `0.0%` feasibility). |
| **#4** | **Contactless Wi-Fi CSI Elderly Cyber-Health**<br>`Zenodo 25020011` (361,888 pkts), `HuggingFace aselya9185` (15,678 windows) | `MLP-CSI`, `CNN-LSTM`, `ResNet-CSI`, `THAT-Transformer`, `ViT-CSI`, `SciPy SLSQP` | `vision-guard` `ShmRing` **`16.01 ns`** (`0.0 MB` disk leak); `motion-guard` Nagumo CBF **`12.83 ns`** (`24,306.5×` vs. SLSQP, `50.3%` jerk cut); Zenodo frailty-drift FQR `98.24% -> 0.53%` (`0.9889` Clean/Drift F1), Jamming `0.9944` F1, Replay `0.9765` F1 (`62.76 µs`, `60.6 MB` RSS); HF activity `51.32 µs` (`60.4 MB` RSS, `8.8×` less RAM than THAT); Pre-impact fall `103.75 ms` MAE; TRiSM `0.00%` UPAR (`72.15 µs`). |
| **#5** | **Space Telecommand &amp; Cobot Physical Safety**<br>`NASA Europa Clipper`, `NASA MSL` (55ch), 1 kHz Cobot, EtherCAT/CAN-FD, Mars Rover | `Static ROS2 Clamp`, `OSQP`, `CVXPY Clarabel`, `SciPy SLSQP`, `spacepackets`, `ccsdspy`, `USAD`, `GDN` | 1 kHz Cobot `MotionGuard_Cpp20` **`3.28 µs`** (`0.0%` deadline miss vs. `70.7%` breach on static clamp &amp; `591.71 µs` CVXPY); EtherCAT/CAN-FD **`100.0%` valid-syntax unsafe catch** (`0.33 µs`); `NASA Europa Clipper` `ccsds-guard` **`22.68 ns`** native (`0.96 µs` bridged vs. `158.49 µs` `ccsdspy`); Mars Rover Slip CBF **`12.12 ns`** pure C++20 (`0.0%` rollover breach vs. `58.0%` static clamp). |
| **#6** | **Sovereign SOC / SIEM / `.slab` Vault**<br>`Loghub BGL` (4.75M lines), `HDFS v1` (11.18M lines), `24,059` Suricata OT alerts | `Elastic JSONL`, `Wazuh Gzip/AR`, `SQLite3 WAL/FTS5`, `Sigma`, `DeepLog`, `LogAnomaly`, `Webhook SOAR` | `Sentinel_SLAB_v2_CAS` **`2.62M EPS`** (`15.26 MB` / 500k events, `2.28 ms` query); Kill-Chain correlation `24,059 -> 6` incidents (**`4,009.8×` compression**, `100.0%` recall, `6.97 ms`, analyst minutes `60,147.5 -> 15.0`); Sync C++20 SOAR **`4.39 µs`** (`0.0%` unsafe leak, `110.8×–133.3×` vs. Wazuh AR / Webhook at `100.0%` leak); SOC XAI `10.10 µs` (`57.45 MB` RSS). |

---

## 2. Archived Official-Template Publication Corpus (49 Compiled PDFs)

Every benchmark suite above is archived under `/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/` across seven official publisher templates (`elsevier`, `mdpi`, `ieee`, `acm`, `usenix`, `springer`, and `industrial_dossier`):

| Project | Archived Publication Suite Path (`/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/...`) | Workbench Artifact Source (`/home/kami/sentinel-research-workbench/...`) |
| :---: | :--- | :--- |
| **#0** | `same_machine_ot_cps_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_public_benchmark/results/{track_a_scores,track_b_scores}.json` |
| **#1** | `same_machine_kernel_ebpf_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_kernel_ebpf_benchmark/results/kernel_master_scores.json` |
| **#2** | `same_machine_genai_copilot_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_genai_guardrail_benchmark/results/stage4_six_regime_results.json` |
| **#3** | `same_machine_realtime_xai_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_realtime_xai_benchmark/results/xai_master_scores.json` |
| **#4** | `same_machine_wifi_csi_health_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_wifi_csi_health_benchmark/results/wifi_csi_master_scores.json` |
| **#5** | `project5_aerospace_robotics_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `project5_aerospace_robotics_benchmark/results/stage{1_robotics,2_motion_wire,3_ccsds_aerospace,4_rover_slip}.json` |
| **#6** | `same_machine_soc_siem_benchmark_papers/{acm,elsevier,ieee,industrial_dossier,mdpi,springer,usenix}/main.pdf` | `same_machine_soc_siem_benchmark/results/soc_master_scores.json` |
"""


def write_portfolio_page() -> None:
    PORTFOLIO_MD.write_text(PORTFOLIO_CONTENT, encoding="utf-8")
    print(f"[OK] Wrote {PORTFOLIO_MD}")


def update_index_md() -> None:
    text = INDEX_MD.read_text(encoding="utf-8")

    old_intro = (
        "**Blackbox Sentinel** is a deterministic, zero-egress cyber-physical defense ecosystem engineered by "
        "**Aryorithm Technologies B.V.** (Science Park 402, Amsterdam, The Netherlands) to protect critical "
        "infrastructure—power substations, autonomous UAV/satellite swarms, 5G/6G telecom slices, surgical & "
        "industrial robotics, and air-gapped machine vision—within **sub-microsecond latency bounds**."
    )
    new_intro = (
        "**Blackbox Sentinel** is a deterministic, zero-egress cyber-physical defense ecosystem architected by "
        "**Kamran Saberifard** (**Mehr Astan University** / **Aryorithm Research**) to protect critical "
        "infrastructure—power substations, autonomous UAV/satellite swarms, 5G/6G telecom slices, surgical & "
        "industrial robotics, contactless cyber-health, and air-gapped machine vision—within **sub-microsecond latency bounds**."
    )
    if old_intro in text:
        text = text.replace(old_intro, new_intro, 1)

    old_lineage = (
        "* **Research Lineage:** CERN / Zenodo Permanent DOI `10.5281/zenodo.23598779` & Expanded `Sentinel-Bench v2`\n"
        "* **Verification Status:** `125 / 125` Scenario-Backed CLI Verification Suite (`100.0% PASS`) • "
        "`55 / 55` Backend E2E Suites • `1,230+` Indexed Technical Volumes"
    )
    new_lineage = (
        "* **Research Lineage:** CERN/Zenodo `10.5281/zenodo.23598779` • SSRN `10.2139/ssrn.7753821` • "
        "`Sentinel-50-CPS v1.0.0` • `Sentinel-CPS-Qual v2.0` (`36 / 36 [PASS]`)\n"
        "* **Verification Status:** `125 / 125` CLI Suite (`100.0% PASS`) • `55 / 55` Backend E2E • "
        "`28` Live Docker Digital Twins • `7` Same-Machine Comparative Benchmarks (`49` Official-Template PDFs)\n"
        "* **Author &amp; Institutional Contact:** Kamran Saberifard — **Mehr Astan University** (`kamran.saberifard@stu.mehrastan.ac.ir` | `kamran.saberifard@aryorithm.com` | `kamisaberi@gmail.com`)"
    )
    if old_lineage in text:
        text = text.replace(old_lineage, new_lineage, 1)

    old_stat = "Scenario-Backed CLI Commands Empirically Verified Across 19 Live Digital Twins"
    new_stat = "CLI Commands &amp; 36/36 Qualification Suite Verified Across 28 Live Docker Digital Twins"
    if old_stat in text:
        text = text.replace(old_stat, new_stat, 1)

    old_cto = (
        "| **Founder & Chief Technology Officer (CTO)** | **Kamran Saberifard** | "
        "Chief Systems Architect of Blackbox Sentinel • Author of CERN/Zenodo DOI `10.5281/zenodo.23598779` |"
    )
    new_cto = (
        "| **Founder & Chief Systems Architect** | **Kamran Saberifard** | "
        "Mehr Astan University (`kamran.saberifard@stu.mehrastan.ac.ir`) • Author of CERN/Zenodo `10.5281/zenodo.23598779` &amp; SSRN `10.2139/ssrn.7753821` |"
    )
    if old_cto in text:
        text = text.replace(old_cto, new_cto, 1)

    INDEX_MD.write_text(text, encoding="utf-8")
    print(f"[OK] Updated {INDEX_MD}")


def update_benchmarks_doi_md() -> None:
    text = BENCH_DOI_MD.read_text(encoding="utf-8")

    old_header = (
        "**Permanent Research Preprint DOI:** CERN / Zenodo `10.5281/zenodo.23598779` | "
        "**14-D Sentinel Paper (SSRN):** https://dx.doi.org/10.2139/ssrn.7753821  "
    )
    new_header = (
        "**Author & Affiliation:** Kamran Saberifard — **Mehr Astan University** (`kamran.saberifard@stu.mehrastan.ac.ir`)  \n"
        "**Permanent Research DOIs:** CERN / Zenodo `10.5281/zenodo.23598779` | "
        "**14-D Sentinel Paper (SSRN):** https://dx.doi.org/10.2139/ssrn.7753821 | "
        "**Open Dataset:** `Sentinel-50-CPS v1.0.0` | **Qualification:** `Sentinel-CPS-Qual v2.0` (`36/36 [PASS]`)  "
    )
    if old_header in text and "Mehr Astan University" not in text:
        text = text.replace(old_header, new_header, 1)

    section5_marker = "## 5. Same-Machine Comparative Benchmarks (Projects #0–#6) & Qualification v2.0"
    if section5_marker not in text:
        section5 = """
---

## 5. Same-Machine Comparative Benchmarks (Projects #0–#6) & Qualification v2.0

In addition to bare-metal `sentinel-lab` profiling, all seven cross-domain comparative benchmark suites (`Project #0` through `Project #6`) have been executed head-to-head against peer-reviewed and industrial SOTA baselines under isolated single-core (`taskset -c 0`) pinning and kernel `VmHWM` memory accounting, yielding **49 cleanly compiled official-template manuscripts** (`7` venues $\\times$ `7` suites):

* **Project #0 (OT Wire, Flow/ASDU &amp; HIL CPS):** `#1` Point-F1 on `BATADAL` (`0.4868`), `HAI_test1` (`0.2050`), and `HAI_test2` (`0.3036`, $p=0.03125$) in `39.26 µs` ONNX (`58.3 MB` RSS); `547.5 ns` native `libics_guard.so` (`100.0%` RFC-valid unsafe catch); `1.0000` IEC-104 ASDU F1 in `8.52 µs`.
* **Project #1 (Kernel eBPF/XDP &amp; `W^X`):** Real XDP drops at `43.4 ns/pkt` (`1,024.0×` vs. single-core Suricata); `100.0%` synchronous `W^X` `SIGKILL` (`0.0%` exploit survival vs. `100.0%` survival on Auditd/Falco/Tetragon); `Sentinel_SLAB_v2_CAS` at `3.68M EPS` with `100.0%` cryptographic tamper detection.
* **Project #2 (Industrial GenAI Copilot Guardrails):** `Sentinel_TRiSM_CBF` ONNX (`87.37 µs` mean, `132.84 MB` RSS) + `130.0 ns` `aryo trism` + `12.1 ns` `libics_guard.so` achieving `0.9933` F1 and `0.00%` UPAR on `HAI 23.05` HIL ($p=0.001953$).
* **Project #3 (Real-Time Edge XAI &amp; Counterfactuals):** Amortized Neural Shapley ONNX in `22.37–53.34 µs` (`2,215.4×` faster than `Captum KernelSHAP`); `SentinelCF_CBF_ONNX` achieving `100.0%` CBF feasibility in `6.97 µs` (`3,453×–4,899×` faster than `Wachter`/`DiCE`/`CEM`).
* **Project #4 (Contactless Wi-Fi CSI Elderly Cyber-Health):** `16.01 ns` RAM-only `ShmRing` (`0.0 MB` disk leak), `12.83 ns` Nagumo CBF (`50.3%` jerk reduction), `0.53%` frailty-drift FQR (`0.9889` F1), `0.9944` RF-Jamming F1, `0.9765` Replay F1 (`62.76 µs`, `60.6 MB` RSS), and `0.00%` TRiSM UPAR (`72.15 µs`).
* **Project #5 (Space Telecommand &amp; Cobot Safety):** `3.28 µs` 1 kHz Cobot CBF (`0.0%` deadline miss), `22.68 ns` native `NASA Europa Clipper` `ccsds-guard`, and `12.12 ns` pure C++20 Mars Rover slip CBF (`0.0%` rollover breach).
* **Project #6 (Sovereign SOC / SIEM / `.slab` Vault):** `2.62M EPS` `.slab` ingestion, `4,009.8×` kill-chain alert compression (`24,059 -> 6` incidents, `100.0%` recall), and `4.39 µs` synchronous C++20 SOAR (`0.0%` unsafe leak).

For full tables, disk JSON provenance, and the 49-PDF archive index, see the [Same-Machine Comparative Benchmarks Portfolio](../09-ai-research/23_comparative_benchmarks_portfolio.md) and the [Industrial Qualification Platform v2.0](../09-ai-research/22_industrial_qualification_v2.md) (`36/36 [PASS]`).
"""
        text = text.rstrip() + "\n" + section5
        BENCH_DOI_MD.write_text(text, encoding="utf-8")
        print(f"[OK] Updated {BENCH_DOI_MD}")
    else:
        print(f"[SKIP] Section 5 already present in {BENCH_DOI_MD}")


def update_mkdocs_yml() -> None:
    text = MKDOCS_YML.read_text(encoding="utf-8")

    old_author = "site_author: Kamran Saberifard (Aryorithm Technologies B.V.)"
    new_author = "site_author: Kamran Saberifard (Mehr Astan University / Aryorithm Research)"
    if old_author in text:
        text = text.replace(old_author, new_author, 1)

    nav_anchor = '      - "Industrial Qualification Platform v2.0 (36/36 PASS)": "09-ai-research/22_industrial_qualification_v2.md"'
    nav_entry = '      - "Same-Machine Comparative Benchmarks (7 Suites / 49 PDFs)": "09-ai-research/23_comparative_benchmarks_portfolio.md"'
    if nav_entry not in text:
        if nav_anchor not in text:
            raise RuntimeError("Expected navigation anchor missing in mkdocs.yml")
        text = text.replace(nav_anchor, f"{nav_anchor}\n{nav_entry}", 1)

    MKDOCS_YML.write_text(text, encoding="utf-8")
    print(f"[OK] Updated {MKDOCS_YML}")


if __name__ == "__main__":
    write_portfolio_page()
    update_index_md()
    update_benchmarks_doi_md()
    update_mkdocs_yml()
    print("[DONE] sentinel-docs P0 consolidation updates applied cleanly.")
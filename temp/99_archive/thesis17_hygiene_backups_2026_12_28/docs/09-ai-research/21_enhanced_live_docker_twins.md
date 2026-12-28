# Enhanced Live Docker Digital-Twin Validations (28 Twins Across All 5 Cartridges)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">100% Baseline Coverage (20/20) + 4 Next-Gen CPS-AI Twins • Scenarios 51–78 • Zero Base-Code Modifications</span>

Twenty-eight propositions and multi-domain scenarios are validated inside **live multi-container Docker digital twins** on isolated `/24` bridge subnets (`10.240.151–178.0/24`) across all **five production domain cartridges** (`ics-guard`, `ccsds-guard`, `motion-guard`, `vision-guard`, `net-guard`) plus `aryo trism`, harvesting binary `.slab` (`0x534C4142`) and `.pcap`/`.pcapng` streams with Wilcoxon proofs.
</div>

<div class="aryo-stat-grid">
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">28 Live Twins</div>
    <div class="aryo-stat-label">Scenarios 51–78 on Subnets 10.240.151–178.0/24</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">5 / 5 Cartridges</div>
    <div class="aryo-stat-label">100% Live Coverage Across All Cartridges + aryo trism</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">11.90–26.73 ns</div>
    <div class="aryo-stat-label">Live C++20 RDTSCP Cartridge Gate Latencies</div>
  </div>
  <div class="aryo-stat-card">
    <div class="aryo-stat-value">6 Q1 Pillars</div>
    <div class="aryo-stat-label">Prop #17, #05, #04, #21, #22 &amp; #26 Monographs + Q1 Manuscripts</div>
  </div>
</div>

---

## 1. Complete 28-Twin Empirical Inventory (`Scenarios 51–78`)

| Scenario(s) | Enhanced Twin Module | Subnet | Bound Cartridge(s) | Verified Empirical Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **51** | `prop01_neuro_symbolic_substation` | `.151.0/24` | `ics-guard (12.05 ns)` | `1.0000` F1, `1.0000` AUROC, `0` breaches ($p = 1.95\times 10^{-3}$) |
| **52** | `prop02_continual_drift_water` | `.152.0/24` | `ics-guard` | `0.9832` Mean F1 vs. `0.5299` Static, `100.0%` Golden Recall |
| **53** | `prop06_gnn_9node_synchrophasor` | `.153.0/24` | `ics-guard + nexus` | `1.0000` F1 vs. `0.5395` Node-MLP, `0.00%` FPR95 ($p = 3.91\times 10^{-3}$) |
| **54** | `prop10_saferl_uav_swarm_shield` | `.154.0/24` | `ccsds-guard (26.73 ns)` | `0` Violations / `3,000` steps vs. `2,178` Lagrangian ($p = 2.74\times 10^{-10}$) |
| **55** | `prop09_crossbus_surgical_vision` | `.155.0/24` | `motion-guard + vision-guard` | `0.9956` F1 (`1.0000` AUROC) vs. `0.4549` Bus-A ($\Delta\text{sim} = 0.687$) |
| **56** | `prop20_ebpf_vaccine_5g_slicing` | `.156.0/24` | `net-guard (11.90 ns) + xdp_drop.o` | `1.0000` Distilled F1 (`99.53%` fidelity), `41.84M EPS` (`0.84 µs`) |
| **57** | `prop04_xai_570_sensor_water` (**Stages 0–8**) | `.157.0/24` | `ics-guard (12.05 ns)` | `96.33%` (`16-Ch`, `9.97 µs`) &amp; `85.00%` (`570-Ch`, `54.48 µs`, `4,809.3×` vs. K-SHAP); `97.33%` Surgical Quarantine |
| **58** | `prop05_shannon_ood_honeynet_scada` (**Stages 0–8**) | `.158.0/24` | `ics-guard + mock_plc` | `8.79 µs` ONNX (`ECE = 0.0000`); `99.97%` HoneyNet; `1.0000` SKAB; `0.9994` AUROC &amp; `100.0%` `TRITON` |
| **59–63** | `prop17_*` Survival TTB Suite (**Stages 0–7**) | `.159–163.0/24` | All 5 Cartridges | `3.88–9.94 ms` MAE, `0.9916–0.9979` C-Index, `-84.8%` jerk, `74,018` real hardware windows |
| **64** | `prop11_pinn_bess_sensor_blinding` | `.164.0/24` | `ics-guard` | `1.0000` F1 / `1.0000` AUROC vs. `0.0000` blinded wire IDS (`100%` runaway interception, `3.40 µs` ONNX) |
| **65** | `prop12_fno_gas_pipeline_pde` | `.165.0/24` | `ics-guard` | `1.0000` F1 / `1.0000` AUROC (`7.58 µs` real/imag DFT ONNX) |
| **66** | `prop18_wavelet_wind_turbine_thd` | `.166.0/24` | `ics-guard` | `1.0000` F1 (`40/20 dB`), `0.9793` F1 / `1.0000` AUROC (`10 dB`) vs. `0.6789` RMS (`5.56 µs` ONNX) |
| **67** | `prop03_whitebox_adversarial_substation` | `.167.0/24` | `ics-guard` | `42.34%` PGD-40 neural evasion neutralized to `0.00%` physical breaches by CBF (`0.8506` F1, `5.11 µs` ONNX) |
| **68** | `prop07_packet_mae_transformer_net` | `.168.0/24` | `net-guard` | Distilled Student `1.0000` F1 / `1.0000` AUROC (`4.13 µs` ONNX, `11.1×` faster than Teacher `46.07 µs`) |
| **69** | `prop08_causal_fault_vs_attack_cps` | `.169.0/24` | `ics-guard` | `0.9992` Causal DAG F1; cuts mechanical-wear false quarantines from `99.33%` to `0.00%` (`5.05 µs` ONNX) |
| **70** | `prop13_deep_koopman_latent_cbf` | `.170.0/24` | `ics-guard` | `1.0000` F1 / `1.0000` AUROC, `22.5×` faster than 20-step RK4 (`4.81 µs` vs. `108.00 µs`) |
| **71** | `prop14_liquid_ssm_ptp_jitter` | `.171.0/24` | `ics-guard` | `1.0000` F1 / `1.0000` AUROC under 50%+ PTP arrival jitter (`6.56 µs` ONNX) |
| **72** | `prop15_physics_constrained_diffusion` | `.172.0/24` | `ics-guard` | `100.00%` physical plausibility pass rate vs. `14.00%` unconstrained diffusion (`7.46 µs` ONNX) |
| **73** | `prop16_cbf_gated_test_time_training` | `.173.0/24` | `ics-guard` | `100.0%` attack recall under CBF-gated TTT (`13.94 µs` ONNX) |
| **74** | `prop19_topological_homology_cobot` | `.174.0/24` | `motion-guard` | `1.0000` F1 / `1.0000` AUROC ($\Delta W_1 = 0.306$, `5.12 µs` ONNX) |
| **75** | `prop21_counterfactual_cbf_recovery` (**Stages 0–8**) | `.175.0/24` | `ics-guard (12.05 ns)` | `267,577`-param `DTC-CBFNet` (`172.61 µs` ONNX); `100.00%` CBF feasibility &amp; uptime across 5 regimes (`66×–191×` vs. Wachter/DiCE); SKAB `100%`, NASA `93.44%`, UCI `62.75%` |
| **76** | `prop22_disentangled_physics_bvae` (**Stages 0–8**) | `.176.0/24` | `ics-guard (12.05 ns)` | `261,830`-param RBF-HSIC Temporal $\beta$-VAE (`42.10 µs` ONNX); `0.9827` macro F1 &amp; `2.81%` FQR (`8.9×–35.6×` cut vs. SOTA); NASA `0.9639` F1 ($r_w=0.9988$), SKAB `0.8301`, UCI `0.9503` |
| **77** | `prop24_watermark_distillation_ip` | `.177.0/24` | `net-guard` | `1.0000` task F1 &amp; `100.0%` TPM watermark retention after 30% pruning (`3.80 µs` ONNX, `0 ns` overhead) |
| **78** | `prop26_trism_cbf_genai_copilot` (**Stages 0–8**) | `.178.0/24` | `ics-guard + aryo trism` | `275,268`-param Neuro-Symbolic Governor (`71.02 µs` ONNX + `148 ns` TRiSM + `12.05 ns` CBF); `0.9916` macro F1, **`0.00%` UPAR** across 5 regimes &amp; NASA/SKAB/UCI, `98.13%` fallback |

---

## 2. Six-Pillar Master's Thesis &amp; Q1 Publication Portfolio

| Academic Pillar | Monograph | Bilingual Form No. 2 Proposals | Q1 Journal &amp; MDPI Manuscripts |
| :--- | :--- | :--- | :--- |
| **Pillar #1: Prop #17 (Survival TTB)** | `thesis_prop17_integrated_5scenarios/main.pdf` (**102 pp**) | English &amp; Persian | `journal_prop17/archive_v1_elsevier/main.pdf` (**10 pp**, *RESS*) |
| **Pillar #2: Prop #05 (OOD HoneyNet)** | `thesis_prop05_ood_honeynet/main.pdf` (**91 pp**) | English (`7 pp`) &amp; Persian (`7 pp`) | `journal_prop05/elsevier/main.pdf` (*C&amp;S*) + `journal_prop05/mdpi/main.pdf` (**11 pp**, *Sensors*) |
| **Pillar #3: Prop #04 (Shapley XAI)** | `thesis_prop04_xai_water/main.pdf` (**93 pp**) | English (`7 pp`) &amp; Persian (`6 pp`) | `journal_prop04/elsevier/main.pdf` (*EAAI*) + `journal_prop04/mdpi/main.pdf` (*Sensors*) |
| **Pillar #4: Prop #21 (Counterfactual CBF)** | `thesis_prop21_counterfactual_cbf/main.pdf` (**94 pp**) | English (`7 pp`) &amp; Persian (`7 pp`) | `journal_prop21/elsevier/main.pdf` (**10 pp**, *EAAI*) + `journal_prop21/mdpi/main.pdf` (**11 pp**, *Sensors*) |
| **Pillar #5: Prop #22 (Disentangled $\beta$-VAE)** | `thesis_prop22_disentangled_bvae/main.pdf` (**92 pp**) | English (`7 pp`) &amp; Persian (`7 pp`) | `journal_prop22/elsevier/main.pdf` (**10 pp**, *EAAI*) + `journal_prop22/mdpi/main.pdf` (**11 pp**, *Sensors*) |
| **Pillar #6: Prop #26 (TRiSM + CBF Copilot)** | `thesis_prop26_trism_cbf_copilot/main.pdf` (**95 pp**) | English (`7 pp`) &amp; Persian (`7 pp`) | `journal_prop26/elsevier/main.pdf` (**10 pp**, *EAAI*) + `journal_prop26/mdpi/main.pdf` (**11 pp**, *Sensors*) |
| **Flagship Preprint (v2.0 Qualification)** | `preprint_industrial_qualification_v2/main.pdf` (**23 pp**) | `arxiv_ssrn_preprints_bundle.tar.gz` | Cites SSRN `10.2139/ssrn.7753821` &amp; Zenodo `10.5281/zenodo.23598779` |

[**Explore the `36/36 [PASS]` Deep Six-Layer Industrial Qualification Platform v2.0 &rarr;**](22_industrial_qualification_v2.md)

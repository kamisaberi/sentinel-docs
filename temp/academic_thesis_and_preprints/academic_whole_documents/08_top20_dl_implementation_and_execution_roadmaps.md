# Proposition-by-Proposition Engineering, Refinement & Execution Roadmaps for the Top 20 Deep Learning & Cybersecurity Thesis Tracks
**100% Zero-Hardware / Virtualized Linux Testbed Execution Plan**  
**Candidate:** Kamran Saberifard (Founder & CTO, Aryorithm Technologies B.V.)

---

## How Each Proposition Maps to Our Existing Verified Codebase & Experimental Scripts

Every single one of the Top 20 Deep Learning & Cybersecurity Propositions builds directly upon our verified 15-component stack (`libxinfer.so`, `xinfer-forge`, `blackbox-sentinel`, `libblackbox.so`, `libsentinelfs.so`, the 5 Domain Cartridges, `sentinel-matrix` 50 Digital Twins, and `sentinel-lab` 51 Harnesses).

| Prop # | Track | Evaluation / Refinement Script to Run | Core Ecosystem Binaries Used | Key Thesis / Paper Figures & Tables Produced |
| :--- | :--- | :--- | :--- | :--- |
| **Prop 01** | Track 07 | `bench_prop01_neuro_symbolic_ablation.py` | `libxinfer.so`, `aryo-ics/aerospace/net/motion/vision`, `ModelRouter` | $3\times 2$ Factorial Table (CBF vs. DNN vs. Hybrid $\times$ FP32/INT8) + Phase-Portrait Safety Plot |
| **Prop 02** | Track 08 | `eval_prop02_continual_drift.py` | `forge-cli` (`xinfer-forge`), `sentinel-artifact slab`, `sfs` | 10-Epoch Backward/Forward Transfer ($\text{BWT}=0.0\%$) Curve + $0\text{–}20\%$ Poisoning Bar Chart |
| **Prop 03** | Track 98 | `eval_prop03_whitebox_pgd_cw.py` | `sentinel-lab`, `libxinfer.so` (26 ONNX models), `verify-cbf` | Adversarial Futility Theorem Proof + 100k White-Box FGSM/PGD/CW Contour ($0.00\%$ Breach) |
| **Prop 04** | Track 17 | `eval_prop04_xai_residual_vs_shap.py` | `libxinfer.so` (`<80 ns` residual), `sensor_ctl.py` (570 sensors) | Top-1/Top-3 Localization Table ($>10^6\times$ speedup over KernelSHAP) + 64-Channel XAI Heatmap |
| **Prop 05** | Track 23 | `eval_prop05_shannon_entropy_ood.py` | `libxinfer.so` (Shannon entropy), `mock_plc`, `synthesize-vaccine` | Open-Set 35-vs-15 Zero-Day Split (FPR95, ECE, Brier) + Entropy Triage Histogram |
| **Prop 06** | Track 13 | `eval_prop06_spatiotemporal_gnn.py` | `sentinel-matrix` (9-node twins), `matrix-nexus` (`:50051` gRPC) | Node-MLP vs. GCN vs. ST-GAT Table + Multi-Substation Attention Topology Graph |
| **Prop 07** | Track 14 | `eval_prop07_packet_mae_distillation.py` | `sentinel-ctl slab stream`, `forge-cli`, `libxinfer.so` | $3\times 3$ Teacher-Student Distillation Table + Latency vs. Zero-Day Recall Pareto Frontier |
| **Prop 08** | Track 36 | `eval_prop08_causal_fault_vs_attack.py` | `sensor_ctl.py` (`:8088`), `sentinel-lab` conservation laws | 500 Mechanical Faults vs. 500 FDIA Attacks Table ($0.0\%$ False Quarantine) + Counterfactual Plot |
| **Prop 09** | Track 71 | `eval_prop09_crossbus_infonce.py` | `blackbox-sentinel` (4-Bus `IngressManager`), `xinfer-forge` | Hypersphere UMAP/t-SNE Alignment Plot + Single-Bus MitM Cosine Similarity Table |
| **Prop 10** | Track 25 | `eval_prop10_safe_rl_cbf_shield.py` | `ics-guard`, `ccsds-guard`, `motion-guard`, `sentinel-lab` | 3D Surgical Artery Keep-Out-Zone Shield Trajectory + Safe RL Violation Table ($0$ vs. $1,420$) |
| **Prop 11** | Track 16 | `eval_prop11_pinn_sensor_blinding.py` | `ics-guard` (RK4 ODE), `libxinfer.so`, Scenarios `03, 04, 11` | Stuxnet-Class Dual Sensor-Replay Timeline + Blinded-Sensor State Reconstruction $L_2$ Table |
| **Prop 12** | Track 47 | `eval_prop12_fourier_neural_operator.py` | `libxinfer.so` (FNO ONNX), `ics-guard`, Scenarios `07, 08, 10` | 3D Acoustic Water-Hammer Wavefront Surface Plot + $>1,400\times$ PDE Speedup Table |
| **Prop 13** | Track 61 | `eval_prop13_deep_koopman_cbf.py` | `libxinfer.so` (SIMD $\mathbf{K}^k$), `ics/ccsds/motion-guard` | $\mathcal{O}(1)$ Koopman Look-Ahead Latency Scaling Graph (`<20 ns`) + Momentum-Trap Veto Table |
| **Prop 14** | Track 35 | `eval_prop14_liquid_ssm_irregular.py` | `sentinel-ctl slab stream` (PTP $\Delta t_i$), `libxinfer.so` | $4\times 4$ Jitter ($0\text{–}50\%$) F1 Retention Curve + $\mathcal{O}(L)$ vs. $\mathcal{O}(L^2)$ Scaling Plot |
| **Prop 15** | Track 26 | `eval_prop15_physics_diffusion_aug.py` | `sentinel-lab` (51 harnesses), `xinfer-forge` Golden Gate | Physical Conservation Pass Rate Table ($100\%$ vs. $14\%$ SMOTE) + Boundary Manifold Plot |
| **Prop 16** | Track 53 | `eval_prop16_cbf_gated_ttt.py` | `libxinfer.so`, `xinfer-forge`, Tier-1 CBF interior gate | 5-Stage Multi-Regime Plant Transition Timeline ($0.0\%$ False Alarms) + Poisoning Table |
| **Prop 17** | Track 54 | `eval_prop17_ttb_survival_hazard.py` | `ics/ccsds/motion-guard` (multi-step RK4), `libxinfer.so` | Countdown Hazard $\text{TTB}(t)$ Curve + Harrell's C-Index ($>0.96$) & Jerk Reduction Table |
| **Prop 18** | Track 63 | `eval_prop18_wavelet_spectral_ae.py` | `aryo lab ics-pmu-harmonics`, Scenario `02`, `libxinfer.so` | Wavelet Time-Frequency Scalogram ($<4.2\text{ ms}$ detection) + $10\text{–}40\text{ dB}$ SNR F1 Table |
| **Prop 19** | Track 65 | `eval_prop19_topological_homology_ae.py` | Periodic Twins (`01, 02, 06, 31, 32`), `libxinfer.so` | Takens Limit-Cycle Attractor & Betti ($H_0, H_1$) Barcode Plot + Wasserstein Distance Table |
| **Prop 20** | Track 40 | `eval_prop20_neural_to_ebpf_distill.py` | `libxinfer.so`, `sentinel-artifact synthesize-vaccine`, `xdp_drop.o` | Throughput Step-Response (`55k EPS` $\to$ `41.84M EPS` in `44.2 ms`) + Microsecond Breakdown Table |

---

## Step-by-Step Execution Workflow for Any Chosen Proposition

1. **Step 1 — Literature & Gap Matrix (Week 1):** Run the proposition's exact PRISMA 2020 Boolean query (documented in `07_top20_dl_full_research_methodologies.md`) and populate the Chapter 2 PRISMA Flow Diagram and 35-paper Gap Matrix.
2. **Step 2 — Automated Experimental Harness Execution (Weeks 2–3):** Run the proposition's Python/C++ evaluation harness against our live `sentinel-matrix` digital twins and `sentinel-lab` physics harnesses to output deterministic CSV/JSON benchmark tables and high-resolution matplotlib/TikZ figures.
3. **Step 3 — Companion Paper Preprint Publication (Week 4):** Compile the companion Overleaf LaTeX manuscript with the generated tables, figures, and Wilcoxon statistical significance proofs ($p < 0.001$), and upload to Zenodo / TechRxiv / Preprints.org for immediate Google Scholar indexing prior to startup incorporation.
4. **Step 4 — Master's Thesis Monograph Assembly (Weeks 5–12):** Expand the 5-section paper into the 6-chapter Master's Thesis monograph, defended live using the corresponding digital twin playbook from Section 7 of `sentinel-docs`.

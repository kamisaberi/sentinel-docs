# Master Research Methodology Manual: PRISMA 2020, DSRM, CRISP-ML(Q) & Empirical Ablation Protocols
**For All 100 Research Tracks & The Top 20 Deep Learning + Cybersecurity Propositions**  
**Candidate:** Kamran Saberifard (M.Sc. in Cybersecurity Candidate)  
**Testbed Environment:** 100% Virtualized Linux Testbed (`sentinel-matrix` 50 Digital Twins, `sentinel-lab` 51 Harnesses, `libxinfer.so`, `xinfer-forge` — Zero External Physical Hardware Required)

---

## 1. The 5-Pillar Standardized Academic Research Architecture

To satisfy the strictest academic requirements of Computer Science, Deep Learning, and Cybersecurity thesis committees, every thesis track and companion paper in our catalog is structured around five internationally recognized methodological standards:

### Phase I: PRISMA 2020 Systematic Literature Review (Thesis Chapter 2)
Following **Page et al. (2021), *The PRISMA 2020 Statement*** and **Kitchenham & Charters (2007), *Guidelines for Performing Systematic Literature Reviews in Software Engineering***:
1. **Digital Libraries Queried:** IEEE Xplore, ACM Digital Library, USENIX Security Proceedings, SpringerLink, and Scopus/Web of Science (2020–2026 window).
2. **4-Stage PRISMA Filtering Pipeline:**
   * **Stage 1 — Identification ($N \approx 850\text{–}1,200$ initial records):** Automated Boolean keyword search combining Domain terms (`"Cyber-Physical Systems" OR "SCADA" OR "5G" OR "Robotics"`), Deep Learning terms (`"Deep Autoencoder" OR "Continual Learning" OR "Masked Autoencoder" OR "Contrastive"`), and Systems/Safety terms (`"Control Barrier Function" OR "eBPF" OR "XDP" OR "Zero-Copy"`).
   * **Stage 2 — Screening ($n \approx 320$ after duplicate removal & title/abstract screening):** Exclude purely theoretical control papers without cybersecurity threat models and pure IT network IDS papers lacking physical dynamics.
   * **Stage 3 — Eligibility ($n \approx 95$ full-text assessment against Inclusion/Exclusion Criteria):**
     * *Inclusion Criteria (IC1–IC4):* Peer-reviewed Q1/Q2 journal or Tier-1 conference; evaluates quantitative latency or anomaly detection metrics; addresses adversarial manipulation; provides reproducible mathematical formulation.
     * *Exclusion Criteria (EC1–EC3):* Non-English, grey literature/whitepapers without empirical data, or cloud-only architectures incompatible with air-gapped critical infrastructure.
   * **Stage 4 — Included Synthesis ($n \approx 35\text{–}45$ core comparative baseline studies):** Synthesized into a formal **Gap Analysis Matrix** comparing prior studies across 6 dimensions: *(1) Kernel Fast-Path (`< 1 us`), (2) Physical ODE/CBF Safety Guarantee (`< 25 ns`), (3) Zero-Copy Deep Learning (`libxinfer.so`), (4) Forgetting-Free Continual Adaptation (`xinfer-forge`), (5) Multi-Bus Coverage (Buses A/B/C/D), and (6) Zero Cloud Egress (`$0.00`)*.

### Phase II: Design Science Research Methodology — DSRM (Thesis Chapter 3)
Following **Peffers et al. (2007)** and **Hevner et al. (2004)**:
1. **Problem Identification & Motivation:** Quantify the Determinism Gap between millisecond user-space AI firewalls and microsecond physical actuator damage thresholds.
2. **Definition of Solution Objectives:** Enforce hard SLA invariants ($t_{\text{XDP}} < 1.0\,\mu\text{s}$, $t_{\text{CBF}} < 120\text{ ns}$, $0\text{ B}$ heap allocation, $100.0\%$ Golden Attack recall).
3. **Design & Development of Artifacts:** Architect the 2-Tier `ModelRouter`, `.slab` (`0x534C4142`) binary tensor pipeline, C++20 domain cartridges, and `xinfer-forge` continual learning engine.
4. **Demonstration:** Deploy artifacts inside 50 isolated multi-container digital twins (`sentinel-matrix`).
5. **Evaluation:** Execute controlled factorial ablation and `125/125` automated CLI verification tests.
6. **Communication:** Publish peer-reviewed manuscripts and open-access `.slab` benchmark corpora (`Sentinel-50-CPS`).

### Phase III: CRISP-ML(Q) Deep Learning Lifecycle with Quality Assurance (Thesis Chapter 4)
Following **Studer et al. (2021), *Towards CRISP-ML(Q)***:
1. **Data & Tensor Engineering:** Convert multi-bus telemetry into page-aligned binary `.slab` tensors (`sentinel-artifact slab convert/verify`) stored in Tier-0 SHA-256 Content-Addressable Storage (`libsentinelfs.so`).
2. **Model Engineering & Self-Supervised Loss Optimization:** Train deep reconstruction autoencoders, Tabular Masked Autoencoders (MAE), and InfoNCE contrastive embeddings.
3. **Quality Assurance & Safety Regression Gating:** Validate candidate models against the **Golden Attack Safety Regression Gate** ($100.0\%$ recall on historical attack vectors) and Expected Calibration Error (ECE) bounds on Shannon softmax entropy $H(\mathbf{p})$.
4. **Hardware-Aware Quantization & Deployment:** Perform calibrated INT8 Post-Training Quantization (PTQ) and hot-swap into `libxinfer.so` in $< 50\text{ ms}$.

### Phase IV: Formal Threat Modeling — STRIDE + MITRE ATT&CK for ICS + White-Box Adversarial ML (Thesis Chapter 4/5)
1. **Network & Protocol Adversary (Dolev-Yao / MITRE ATT&CK for ICS):** Capable of intercepting, replaying, spoofing, and mutating packets across Bus A (Modbus, S7Comm, IEC-104, GOOSE, STANAG 4586, CCSDS, 5G GTP-U, ITCH 5.0), Bus B (`vcan` CAN-FD), Bus C (`/dev/shm` rings), and Bus D (`V4L2` video).
2. **White-Box Gradient Adversary (PGD / Carlini-Wagner):** Possesses full readout access to neural network architecture and weights $\theta$, crafting bounded perturbations $\boldsymbol{\delta}$ ($\|\boldsymbol{\delta}\|_p \le \epsilon$) via Projected Gradient Descent (PGD) to minimize neural reconstruction error while attempting to violate physical plant boundaries $h(\mathbf{x}) < 0$.
3. **Continual-Learning Poisoning Adversary:** Injects $5\%\text{–}20\%$ stealthy boundary-shifting samples into unlabelled operational drift buffers to induce catastrophic forgetting or threshold inflation.

### Phase V: Controlled Factorial Ablation, Statistical Hypothesis Testing & Threats to Validity (Thesis Chapter 5)
1. **Cycle-Accurate Hardware Timing:** Measure execution latency across $N = 100,000$ consecutive frames using `RDTSC`/`RDTSCP` processor registers, reporting Mean, Standard Deviation, Median (P50), P99, and P99.99 tail latency.
2. **Classification & Calibration Metrics:** Report Area Under the ROC Curve (AUROC), Area Under Precision-Recall Curve (AUPR), Macro-F1, False Positive Rate at 95% TPR (FPR95), Expected Calibration Error (ECE), Backward Transfer (BWT), and Forward Transfer (FWT).
3. **Non-Parametric Statistical Significance:** Apply the **Wilcoxon Signed-Rank Test** (for paired two-model comparisons) and **Friedman Test with Nemenyi Post-Hoc Correction** (for multi-model comparisons across the 50 digital twins) at significance level $\alpha = 0.001$, alongside $95\%$ bootstrap confidence intervals ($10,000$ resamples).
4. **Threats to Validity Analysis (Wohlin et al.):** Explicitly address *Internal Validity* (CPU core isolation, deterministic seeding), *External Validity* (generalization across 5 distinct physical domains and 50 digital twins), *Construct Validity* (alignment of Nagumo CBF $h(\mathbf{x}) \ge 0$ with physical equipment survival), and *Conclusion Validity* (non-parametric statistical power across $10^5$ samples).

---

## 2. Detailed Methodological Blueprints for the Top 20 Deep Learning & Cybersecurity Propositions

| Prop # (Track) | Deep Learning Core | PRISMA Search Focus | Experimental Ablation Design | Primary Statistical & Security Metrics |
| :--- | :--- | :--- | :--- | :--- |
| **01 (Track 07)** | Neuro-Symbolic INT8 Autoencoder + Nagumo CBF | Neuro-Symbolic CPS & Physics-Guided Anomaly Detection | $3 \times 2$ Factorial: (CBF-Only vs. DNN-Only vs. 2-Tier Neuro-Symbolic) $\times$ (FP32 vs. INT8) across 50 Twins | `RDTSCP` P50/P99 Latency (`11.9–25.0 ns`), AUROC, Macro-F1, Physical Breach Rate ($0.00\%$), Wilcoxon $p < 0.001$ |
| **02 (Track 08)** | Self-Supervised Tabular MAE + Contrastive InfoNCE | Continual Learning, Concept Drift & Catastrophic Forgetting in IDS | 4 Regimes: (Static vs. Naive Fine-Tune vs. MAE-Only vs. MAE+InfoNCE+Golden Gate) under $0\text{–}20\%$ Poisoning | Backward Transfer ($\text{BWT} = 0.0\%$), Forward Transfer (FWT), Golden Recall ($100.0\%$), Hot-Swap ($<50\text{ ms}$) |
| **03 (Track 98)** | White-Box Adversarial ML (PGD / CW) vs. CBF Shield | Adversarial Evasion & Certified Robustness in CPS/OT | Mathematical Futility Proof + White-Box FGSM, 40-Step PGD & CW ($L_2/L_\infty$) across 26 Models in `sentinel-lab` | Adversarial Evasion Rate on Raw DNN vs. Physical Damage Success Rate ($0.00\%$) on CBF-Shielded Pipeline |
| **04 (Track 17)** | Sub-80 ns Isometric Residual Explainable AI (XAI) | Real-Time Explainable AI & Root-Cause Attribution in SOCs | Compare Single-Pass Residual $\mathbf{r}_t = (\mathbf{x}_t-\hat{\mathbf{x}}_t)\odot\boldsymbol{\sigma}^{-1}$ vs. KernelSHAP, LIME & Integrated Gradients across 570 Sensors | Top-1 / Top-3 Sensor Attribution Accuracy (%), Mean Reciprocal Rank (MRR), Execution Speedup ($>10^6\times$, `< 80 ns`) |
| **05 (Track 23)** | Normalized Shannon Softmax Entropy OOD Triage | Epistemic Uncertainty, Open-Set OOD & Deception Routing | Open-Set Split (35 Known Twin Classes vs. 15 Unseen Zero-Day Twins): Softmax vs. MC-Dropout vs. Energy vs. Shannon Entropy | FPR95, AUPR-OOD, Expected Calibration Error (ECE), Brier Score, `mock_plc` Vaccine Capture Rate |
| **06 (Track 13)** | Spatio-Temporal Graph Deep Learning (ST-GCN / GAT) | Graph Neural Networks for Distributed Smart Grid & Fleet IDS | Single-Node MLP Autoencoder vs. Spatial GCN vs. Spatio-Temporal GAT across 9-to-12 Container Topologies (`:50051` gRPC) | Graph AUROC, Multi-Node Cascade Lead-Time ($\Delta t_{\text{lead}}$), Lateral Movement Recall, Bandwidth Overhead |
| **07 (Track 14)** | Byte-Level Sequence Transformers & `Packet-MAE` Distillation | Self-Supervised Protocol Representation & Knowledge Distillation | $3 \times 3$ Ablation: (1D-CNN vs. GRU-AE vs. Tiny-Transformer) $\times$ (FP32 Teacher vs. FP32 Student vs. INT8 Student) | Cross-Protocol Zero-Day F1 (Modbus, IEC-104, STANAG, GTP-U), Compression Ratio, INT8 `RDTSCP` Latency |
| **08 (Track 36)** | Causal Deep Learning & Counterfactual Disentanglement | Structural Causal Models (SCMs) for Fault vs. Attack Diagnosis | 500 Benign Mechanical Degradation Profiles vs. 500 Adversarial FDIA Attacks via `sensor_ctl.py` (Correlation AE vs. Causal-DAG AE) | Fault-vs-Attack Disentanglement Accuracy (%), False Quarantine Rate on Benign Wear, Counterfactual MSE |
| **09 (Track 71)** | Cross-Modal Contrastive InfoNCE Across 4 Physical Buses | Multimodal Contrastive Learning & Sensor-Network Alignment | Single-Bus MitM Lies (Bus A Spoofed vs. Honest Bus B/C/D Feedback): Unimodal AE vs. Cross-Bus InfoNCE Hypersphere | Cosine Similarity Separation Margin ($\Delta \text{sim}$), Cross-Modal Spoofing Recall (%), Alignment Latency |
| **10 (Track 25)** | Safety-Shielded Deep Reinforcement Learning (Safe RL) | Constrained MDPs, Simplex RL & Control Barrier Shields | Unshielded PPO/SAC Agent vs. Soft-Reward-Penalty RL vs. Nanosecond C++20 Nagumo CBF Action-Projection Shield | Cumulative Safety Violations ($0$ vs. $>10^3$), Episode Return Retention, Projection Latency (`11.9–25.0 ns`) |
| **11 (Track 16)** | Physics-Informed Neural Networks (PINNs) Under Sensor Blinding | PINNs & Hybrid State Estimation for Stuxnet-Class Replay | Covert Sensor-Replay + Actuator-Sabotage in BESS (`03`), Nuclear (`04`), and $H_2$ (`11`): Blinded CBF vs. PINN+CBF Fusion | State Reconstruction $L_2$ Error under $1\text{–}3$ Blinded Sensors, Runaway Prevention Rate ($100\%$) |
| **12 (Track 47)** | Fourier Neural Operators (FNOs) for Spatio-Temporal PDEs | Neural Operators for Fluid, Acoustic & Thermal PDEs | Spectral FNO in `libxinfer.so` + `12.37 ns` Boundary CBF vs. Finite-Element Solver & MLP on Scenarios `07, 08, 10` | Relative $L_2$ PDE Wavefront Error, Zero-Shot Spatial Mesh Generalization, Solver Speedup ($>10^3\times$) |
| **13 (Track 61)** | Deep Koopman Operator Linearization & Latent CBFs | Koopman Spectral Linearization for Nonlinear Dynamical Systems | $k$-Step Look-Ahead ($k \in \{1, 5, 10, 20\}$): Iterative Nonlinear RK4 vs. Lifted Linear Matrix Multiply $\mathbf{K}^k\psi_\theta(\mathbf{x}_t)$ | Multi-Horizon Prediction $R^2$, Invariant Subspace Linearity Error, SIMD Look-Ahead Latency (`< 20 ns`) |
| **14 (Track 35)** | Continuous-Time Liquid Neural Networks & Mamba SSMs | Continuous-Time & State-Space Sequence Models on Irregular Streams | Variable-Rate `.slab` Streams with PTP $\Delta t_i$ under $0\text{–}50\%$ Arrival Jitter: CNN vs. Transformer vs. Liquid/SSM | Complexity Scaling $\mathcal{O}(L)$, F1-Score Retention under $50\%$ Timing Jitter, Memory Footprint |
| **15 (Track 26)** | Physics-Constrained Generative Diffusion / VAEs | Generative Tabular Synthesis & Class Imbalance in OT IDS | Downstream Tier-2 Recall Trained with: No Aug vs. SMOTE vs. Unconstrained VAE vs. `sentinel-lab` Physics-Filtered Diffusion | Physical Plausibility Pass Rate (%) in 51 Harnesses, Wasserstein Distance, Rare Zero-Day Recall Gain ($\Delta \text{Recall}$) |
| **16 (Track 53)** | Safety-Gated Test-Time Training (TTT) & Online Calibration | Test-Time Adaptation Under Non-Stationary Regime Switches | Startup $\rightarrow$ Load-Step $\rightarrow$ Steady-State $\rightarrow$ Shutdown Transients: Static vs. Ungated TTT vs. CBF-Interior-Gated TTT | False Alarm Rate During Benign Mode Switches ($0.0\%$), Test-Time Poisoning Rejection, Calibration Speed |
| **17 (Track 54)** | Deep Survival Analysis & Time-to-Barrier-Breach ($\text{TTB}$) | Deep Hazard / Time-to-Event Forecasting in Safety-Critical CPS | Binary Last-Millisecond Trip vs. 3-Stage $\text{TTB}$-Graded Mitigation (Warning $\rightarrow$ Clamping $\rightarrow$ XDP Drop) | Harrell's Concordance Index (C-Index), Mean Absolute $\text{TTB}$ Error (ms), Actuator Mechanical Jerk Reduction (%) |
| **18 (Track 63)** | Spectral & Fast-Wavelet Deep Autoencoders | Frequency-Domain Deep Learning for Harmonic & Resonance Attacks | Time-Domain MLP vs. FFT-AE vs. Multi-Resolution Wavelet+Time AE on `ics-pmu-harmonics` & Scenario `02` | Sub-Cycle Harmonic Detection Lead-Time (ms), F1 across $10\text{–}40\text{ dB}$ SNR, IEEE C37.118 TVE Compliance |
| **19 (Track 65)** | Topological Deep Learning & Persistent Homology | Algebraic Topology & Persistent Homology on Phase-Space Manifolds | Takens Phase-Space Embeddings on Periodic Twins (`01, 02, 06, 31, 32`): Standard MSE AE vs. Betti ($\beta_0,\beta_1$) Topological AE | Wasserstein Persistence Distance, Manifold Continuity/Trustworthiness, AUROC on Phase-Coherent Limit-Cycle Drift |
| **20 (Track 40)** | Neural-to-eBPF JIT Distillation & `.spkg` Vaccine Synthesis | Symbolic Rule Distillation from Deep Latents to Kernel eBPF | Closed-Loop Profiling: Tier-2 Neural Residual ($<80\text{ ns}$) $\rightarrow$ `synthesize-vaccine` ($<50\text{ ms}$) $\rightarrow$ Kernel `xdp_drop.o` ($<0.84\,\mu\text{s}$) | Rule Distillation Fidelity (%) vs. Full DNN, End-to-End Immunization Time ($<50\text{ ms}$), Throughput Jump to $41.84\text{M EPS}$ |

---

## 3. Universal Methodological Mapping Across All 100 Catalog Tracks

Every track in `01_100_thesis_and_paper_tracks_catalog.md` (Tracks 01–100) inherits the **Phase I PRISMA 2020 Systematic Review** and **Phase V Wilcoxon/Bootstrap Statistical Validation**, and executes under one of five domain-specific methodological protocols:
* **Protocol Family I (Neuro-Symbolic & Differential Control Barrier Tracks — 39 Tracks):** Tracks `02, 05, 07, 16, 20, 25, 27–30, 34, 38, 39, 41, 43, 51, 52, 56, 58, 62, 64, 66, 67, 69, 70, 72, 76–79, 83, 85, 87–90, 93, 94, 96, 97, 99, 100`.
* **Protocol Family II (Self-Supervised, Continual, Graph & Operator Deep Learning Tracks — 23 Tracks):** Tracks `03, 08, 10, 13–15, 17, 23, 24, 26, 35, 36, 44, 47, 53, 54, 61, 63, 65, 71, 80, 82, 86, 91`.
* **Protocol Family III (Zero-Copy Kernel eBPF/AF_XDP & High-Throughput Systems AI Tracks — 19 Tracks):** Tracks `01, 06, 09, 18, 19, 21, 31–33, 40, 42, 48, 60, 68, 74, 75, 81, 84, 92, 95`.
* **Protocol Family IV (Formal Verification, Adversarial ML & Post-Quantum Cryptographic Tracks — 8 Tracks):** Tracks `04, 12, 37, 45, 49, 55, 57, 98`.
* **Protocol Family V (Digital Twin Chaos Engineering, Deception & Actuarial Risk Tracks — 11 Tracks):** Tracks `11, 22, 46, 50, 59, 73` (plus cross-cutting validation across all 50 scenarios).

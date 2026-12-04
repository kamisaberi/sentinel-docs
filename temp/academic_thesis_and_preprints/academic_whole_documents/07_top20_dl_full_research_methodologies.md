# Complete 5-Stage Research Methodologies for the Top 20 Deep Learning & Cybersecurity Thesis Propositions
**Integrating PRISMA 2020, Design Science (DSRM), CRISP-ML(Q), Formal Threat Modeling, and Wilcoxon Factorial Ablation**  
**Candidate:** Kamran Saberifard (M.Sc. in Cybersecurity Candidate)  
**Testbed Environment:** 100% Virtualized Linux Testbed (`sentinel-matrix` 50 Digital Twins, `sentinel-lab` 51 Harnesses, `libxinfer.so`, `xinfer-forge` — Zero External Physical Hardware Required)

---

## Standardized 5-Stage Methodological Protocol Applied to Every Proposition
1. **Stage 1 — PRISMA 2020 Systematic Literature Review (Chapter 2):** Automated Boolean search across IEEE Xplore, ACM DL, USENIX, and Scopus (2020–2026) following *Identification -> Screening -> Eligibility -> Inclusion* to establish the formal Research Gap Matrix.
2. **Stage 2 — Design Science Research Methodology / DSRM (Chapter 3):** Formal mathematical formulation and C++20 / ONNX / eBPF artifact architecture (`libxinfer.so`, `xinfer-forge`, `blackbox-sentinel`, and the 5 domain cartridges).
3. **Stage 3 — CRISP-ML(Q) Deep Learning Lifecycle & Quality Assurance (Chapter 4):** Binary `.slab` (`0x534C4142`) 1D/4D tensor engineering, mathematical loss optimization, Golden Attack Safety Regression Gating ($100.0\%$ historical recall), and calibrated INT8 Post-Training Quantization (PTQ).
4. **Stage 4 — Formal Threat Model (Chapter 4/5):** Network/bus protocol adversaries (MITRE ATT&CK for ICS via `sensor_ctl.py` `:8088` chaos hooks across 570 virtual sensors) and adaptive white-box gradient adversaries (FGSM, 40-step PGD, Carlini-Wagner).
5. **Stage 5 — Controlled Factorial Ablation & Statistical Hypothesis Testing (Chapter 5):** Hardware `RDTSCP` cycle-accurate latency percentiles (P50, P99, P99.9 across $10^5$ frames), AUROC, Macro-F1, FPR95, ECE, BWT/FWT, and non-parametric **Wilcoxon Signed-Rank / Friedman** significance tests ($p < 0.001$) with Threats to Validity (Internal, External, Construct, Conclusion).

---

## Proposition 01 (Track 07): Neuro-Symbolic Deep Autoencoders & Nanosecond Control Barrier Functions
* **Master's Thesis Title:** *Neuro-Symbolic Cyber-Physical Intrusion Prevention: Fusing Zero-Copy INT8 Deep Autoencoders with Nanosecond Control Barrier Functions Across Multi-Bus Critical Infrastructure*
* **Companion Paper Title:** *Neuro-Symbolic Defense at Wire Speed: Coupling Deep Reconstruction Autoencoders with Differential Control Barrier Envelopes for Zero-False-Positive SCADA Protection*
* **Stage 1 (PRISMA 2020):** Query `("Cyber-Physical Systems" OR "SCADA" OR "ICS") AND ("Deep Autoencoder" OR "Anomaly Detection") AND ("Control Barrier Function" OR "Physics-Informed" OR "eBPF")`. Proves prior DL models lack physical safety guarantees while pure CBFs lack zero-day neural correlation.
* **Stage 2 (DSRM & Math Core):** Two-Tier `ModelRouter` gate $D(\mathbf{x}_t,\mathbf{u}_t) = \mathbb{I}(\nabla h(\mathbf{x}_t)\cdot(f(\mathbf{x}_t)+g(\mathbf{x}_t)\mathbf{u}_t) + \alpha(h(\mathbf{x}_t)) \ge 0) \wedge \mathbb{I}(\|\mathbf{x}_t - g_\phi(f_\theta(\mathbf{x}_t))\|_2^2 \le \tau_{\text{AE}})$.
* **Stage 3 (CRISP-ML(Q)):** Train reconstruction autoencoders on 1D/4D `.slab` tensors; quantize FP32 -> INT8 PTQ in `xinfer-forge`; validate $100\%$ Golden Attack recall.
* **Stage 4 (Threat Model):** MITRE ATT&CK ICS T0855 (Unauthorized Command), T0836 (Modify Parameter), and T0831 (Manipulation of Control) across 50 `sentinel-matrix` digital twins.
* **Stage 5 (Ablation & Statistics):** $3 \times 2$ Factorial Ablation (CBF-Only vs. DNN-Only vs. Hybrid Neuro-Symbolic $\times$ FP32 vs. INT8); `RDTSCP` P50/P99 latency (`11.90–25.02 ns`), AUROC, Macro-F1, $0.00\%$ physical breach rate, Wilcoxon $p < 0.001$.

---

## Proposition 02 (Track 08): Self-Supervised Continual Deep Learning via Tabular MAE & Contrastive InfoNCE
* **Master's Thesis Title:** *Self-Supervised Continual Deep Learning for Air-Gapped Cyber-Physical Systems: Mitigating Concept Drift and Catastrophic Forgetting via Tabular Masked Autoencoders and Contrastive InfoNCE*
* **Companion Paper Title:** *Tabular MAE and InfoNCE at the Edge: Forgetting-Free Continual Deep Learning and Golden-Attack Regression Gating for Industrial Intrusion Detection*
* **Stage 1 (PRISMA 2020):** Query `("Continual Learning" OR "Catastrophic Forgetting" OR "Concept Drift") AND ("Intrusion Detection" OR "Cyber-Physical") AND ("Self-Supervised" OR "Masked Autoencoder" OR "Contrastive")`.
* **Stage 2 (DSRM & Math Core):** Entropy-triggered (`H(p) >= tau`) adaptation in `xinfer-forge` (`forge-cli`) minimizing $\mathcal{L}_{\text{Forge}} = \lambda_1 \|\mathbf{m}\odot(\mathbf{x}-\hat{\mathbf{x}})\|_2^2 - \lambda_2 \ln \frac{\exp(\text{sim}(\mathbf{z}_i,\mathbf{z}_j^+)/\tau)}{\sum_{k\neq i}\exp(\text{sim}(\mathbf{z}_i,\mathbf{z}_k)/\tau)}$.
* **Stage 3 (CRISP-ML(Q)):** Mandatory **Golden Attack Safety Regression Gate** ($100.0\%$ recall on canonical attacks) and SHA-256 CAS (`sentinel-fs`) atomic rollback if regression occurs.
* **Stage 4 (Threat Model):** Unlabelled drift poisoning ($0\%, 5\%, 10\%, 20\%$ adversarial poisoning samples injected during online adaptation).
* **Stage 5 (Ablation & Statistics):** 4-Regime Longitudinal Ablation (Static vs. Naive Fine-Tuning vs. MAE-Only vs. MAE+InfoNCE+Golden Gate); Backward Transfer ($\text{BWT} = 0.0\%$ forgetting), Forward Transfer (FWT), `< 50 ms` hot-swap latency, Friedman test.

---

## Proposition 03 (Track 98): White-Box Adversarial ML (PGD / Carlini-Wagner) & The Adversarial Futility Proof
* **Master's Thesis Title:** *Evaluating and Certifying the Adversarial Robustness of Hybrid Control-Barrier and Deep Autoencoder Defenses Against Physics-Constrained White-Box Gradient Evasion Attacks*
* **Companion Paper Title:** *The Adversarial Futility Theorem in Physics-Shielded AI: Why White-Box PGD and Carlini-Wagner Evasion Cannot Induce Physical Damage Through a 12 ns Nagumo CBF*
* **Stage 1 (PRISMA 2020):** Query `("Adversarial Machine Learning" OR "PGD" OR "Carlini-Wagner") AND ("Industrial Control" OR "Cyber-Physical") AND ("Certified Robustness" OR "Control Barrier")`.
* **Stage 2 (DSRM & Math Core):** Deductive proof that $\min_{\boldsymbol{\delta}} \mathcal{L}_{\text{AE}}(\mathbf{x}+\boldsymbol{\delta})$ subject to $\dot{h}(\mathbf{x}+\boldsymbol{\delta},\mathbf{u}) < -\alpha(h(\mathbf{x}))$ has an empty feasible set ($\emptyset$) under the weight-free Tier-1 RK4/Nagumo CBF dominator gate.
* **Stage 3 (CRISP-ML(Q)):** Evaluate all 26 production ONNX models (`sentinel-ctl models list`) across FP32 and INT8 PTQ.
* **Stage 4 (Threat Model):** Carlini et al. (2019) white-box checklist: adaptive adversary with full readout of $\theta$, running FGSM, 40-step PGD, and Carlini-Wagner ($L_2/L_\infty$, $\epsilon \in [0.01, 0.50]$).
* **Stage 5 (Ablation & Statistics):** Standalone DNN vs. CBF-Shielded Neuro-Symbolic Pipeline across $100,000$ white-box adversarial samples in `sentinel-lab`; Neural Evasion Rate vs. Physical Safety Breach Rate ($0.00\%$).

---

## Proposition 04 (Track 17): Sub-80 ns Explainable Deep Learning (XAI) via Isometric Residual Attribution
* **Master's Thesis Title:** *Sub-100 Nanosecond Explainable Deep Learning (XAI) for Cyber-Physical Security: Deterministic Per-Sensor Residual Attribution Across 570 Industrial and Avionics Channels*
* **Companion Paper Title:** *80-Nanosecond Explainable AI for OT Security: Replacing Post-Hoc SHAP and LIME with Direct Zero-Copy Autoencoder Residual Attribution*
* **Stage 1 (PRISMA 2020):** Query `("Explainable AI" OR "XAI" OR "SHAP" OR "LIME") AND ("Intrusion Detection" OR "Cyber-Physical" OR "SCADA") AND ("Real-Time" OR "Low-Latency")`.
* **Stage 2 (DSRM & Math Core):** Single-pass variance-normalized directional residual vector $\mathbf{r}_t = (\mathbf{x}_t - g_\phi(f_\theta(\mathbf{x}_t))) \odot \boldsymbol{\sigma}_{\text{baseline}}^{-1}$ executed in `< 80 ns` inside `libxinfer.so`.
* **Stage 3 (CRISP-ML(Q)):** Calibrate per-sensor baseline variance across the 570-sensor catalog and bind Top-$k$ attribution vectors to `nexus-ctl report cmmc/scada`.
* **Stage 4 (Threat Model):** Targeted 1-, 2-, 3-, and 5-sensor spoofing injected programmatically via `sensor_ctl.py` (`:8088` chaos hooks) across 20 digital twins.
* **Stage 5 (Ablation & Statistics):** 4-Method XAI Ablation (KernelSHAP vs. LIME vs. Integrated Gradients vs. Proposed `< 80 ns` Residual XAI); Top-1/Top-3 Localization Accuracy (%), Mean Reciprocal Rank (MRR), Deletion Faithfulness AUC, and $>10^6\times$ `RDTSCP` speedup.

---

## Proposition 05 (Track 23): Information-Theoretic Deep Uncertainty (Shannon Entropy) & OOD Zero-Day Triage
* **Master's Thesis Title:** *Information-Theoretic Uncertainty Quantification in Deep Cyber-Physical Intrusion Detection: Sub-Microsecond Shannon Entropy Routing Between Reflex Gates and Autonomous HoneyNet Decoys*
* **Companion Paper Title:** *Entropy-Gated XDR: Normalized Shannon Softmax Uncertainty for Real-Time Zero-Day Triage, HoneyNet Redirection (`mock_plc`), and Active Continual Learning*
* **Stage 1 (PRISMA 2020):** Query `("Out-of-Distribution" OR "Epistemic Uncertainty" OR "Shannon Entropy") AND ("Zero-Day" OR "Intrusion Detection") AND ("Deep Learning" OR "Honeypot")`.
* **Stage 2 (DSRM & Math Core):** Normalized Shannon softmax entropy $H(\mathbf{p}_t) = -\frac{1}{\ln K}\sum_{k=1}^K p_{t,k}\ln p_{t,k} \in [0, 1]$ inside `libxinfer.so`, routing high-entropy OOD flows ($H \ge \tau_{\text{OOD}}$) to `mock_plc` for `.spkg` vaccine synthesis.
* **Stage 3 (CRISP-ML(Q)):** Softmax temperature calibration and INT8 quantization entropy preservation across `.slab` datasets.
* **Stage 4 (Threat Model):** Hendrycks & Gimpel Open-Set protocol: train on 35 In-Distribution twin scenario classes, test on 15 held-out unseen zero-day scenario classes.
* **Stage 5 (Ablation & Statistics):** 4-Scoring Ablation (Max-Softmax vs. 10-Pass MC-Dropout vs. Energy Score vs. Proposed Single-Pass Normalized Shannon Entropy); FPR95, AUPR-OOD, Expected Calibration Error (ECE), Brier Score.

---

## Proposition 06 (Track 13): Spatio-Temporal Graph Deep Learning (GNNs) for Multi-Node Fleet Correlation
* **Master's Thesis Title:** *Spatio-Temporal Graph Deep Learning for Distributed Cyber-Physical Intrusion Detection: Correlating Multi-Node Telemetry Across Substations, 5G Slices, and Autonomous Swarms*
* **Companion Paper Title:** *Graph-Sentinel: Spatio-Temporal Graph Deep Autoencoders for Detecting Coordinated False Data Injection Across Multi-Container Industrial Digital Twins*
* **Stage 1 (PRISMA 2020):** Query `("Graph Neural Network" OR "Spatio-Temporal Graph" OR "GNN") AND ("Cyber-Physical" OR "Smart Grid" OR "SCADA") AND ("Intrusion Detection" OR "False Data Injection")`.
* **Stage 2 (DSRM & Math Core):** Dynamic graph $\mathcal{G}_t = (\mathcal{V}, \mathcal{E}, \mathbf{X}_t)$ over 9-to-12 container topologies (`matrix-edge-01..03`, `matrix-device-01..03`, `matrix-nexus` `:50051` gRPC) with ST-GCN/GAT message passing $\mathbf{H}_t^{(l+1)} = \sigma(\tilde{\mathbf{D}}^{-1/2}\tilde{\mathbf{A}}\tilde{\mathbf{D}}^{-1/2}\mathbf{H}_t^{(l)}\mathbf{W}_s^{(l)} + \text{GRU}(\mathbf{H}_{t-1}^{(l+1)}))$.
* **Stage 3 (CRISP-ML(Q)):** Synchronized multi-node `.slab` tensor ingestion and Frobenius graph reconstruction optimization $\mathcal{L}_{\text{Graph}} = \|\mathbf{X}_t - \hat{\mathbf{X}}_t\|_F^2$.
* **Stage 4 (Threat Model):** Coordinated low-amplitude lateral movement and multi-node FDIA across Scenarios `01` (Substation), `02` (PMU Grid), `05` (Water), and `12` (UAV Swarm).
* **Stage 5 (Ablation & Statistics):** 3-Topology Ablation (Single-Node Isolated MLP vs. Static Spatial GCN vs. Spatio-Temporal Graph Autoencoder); Graph AUROC, Cascade Lead-Time ($\Delta t_{\text{lead}}$), False Alarm Reduction (%).

---

## Proposition 07 (Track 14): Byte-Level Sequence Transformers, `Packet-MAE` & Knowledge Distillation
* **Master's Thesis Title:** *Quantized Sequence Transformers and Deep Byte-Level Masked Autoencoders for Wire-Speed Protocol Dissection Across Heterogeneous Industrial and Avionics Buses*
* **Companion Paper Title:** *Packet-MAE: Self-Supervised Byte-Level Sequence Deep Learning for Zero-Day Exploit Detection Across Modbus, IEC-104, STANAG 4586, and 5G GTP-U*
* **Stage 1 (PRISMA 2020):** Query `("Transformer" OR "Masked Autoencoder" OR "Sequence Deep Learning") AND ("Industrial Protocol" OR "Binary Payload") AND ("Knowledge Distillation" OR "Quantization")`.
* **Stage 2 (DSRM & Math Core):** Self-supervised byte/feature-sequence encoder (`Packet-MAE`) over 4D `.slab` tensors distilled via $\mathcal{L}_{\text{KD}} = \alpha\mathcal{L}_{\text{MSE}} + (1-\alpha)\tau^2 D_{\text{KL}}(P_T\|P_S)$ into an INT8 ONNX student in `libxinfer.so`.
* **Stage 3 (CRISP-ML(Q)):** Multi-protocol `.slab` corpus assembly across 30 dissector plugins and INT8 PTQ calibration in `xinfer-forge`.
* **Stage 4 (Threat Model):** State-machine sequence exploits (out-of-order IEC-104 select-before-operate, S7Comm parameter tampering, CCSDS replay, 5G GTP-U TEID hopping).
* **Stage 5 (Ablation & Statistics):** $3 \times 3$ Factorial Ablation (1D-CNN vs. Bi-GRU vs. Tiny-Transformer $\times$ FP32 Teacher vs. FP32 Student vs. INT8 Student); Cross-Protocol Macro-F1, Compression Ratio, `RDTSCP` latency.

---

## Proposition 08 (Track 36): Causal Deep Representation Learning & Counterfactual Fault-vs-Attack Disentanglement
* **Master's Thesis Title:** *Causal Deep Representation Learning and Counterfactual Intervention Analysis for Distinguishing Malicious Cyber Attacks from Benign Physical Equipment Faults*
* **Companion Paper Title:** *Attack or Mechanical Wear? Causal Deep Autoencoders and Lie-Derivative Barrier Analysis for Zero-False-Alarm SCADA Diagnostics*
* **Stage 1 (PRISMA 2020):** Query `("Causal Deep Learning" OR "Structural Causal Model" OR "Counterfactual") AND ("Cyber-Physical" OR "SCADA" OR "Fault Diagnosis") AND ("Intrusion Detection")`.
* **Stage 2 (DSRM & Math Core):** Physics-DAG-masked causal autoencoder $\hat{\mathbf{x}}_j = f_{\theta,j}(\mathbf{M}_{\text{DAG},j}\odot\mathbf{x}_{\text{pa}(j)})$ evaluating Pearl's interventional invariance $P(\mathbf{x}_{\text{child}}\mid\text{do}(\mathbf{x}_{\text{parent}}))$ derived from `sentinel-lab` conservation laws.
* **Stage 3 (CRISP-ML(Q)):** Structural adjacency mask training on `.slab` datasets across 15 digital twins.
* **Stage 4 (Threat Model):** 500 benign mechanical degradation faults (valve friction, sensor noise, thermal fouling) vs. 500 adversarial protocol FDIA spoofs injected via `sensor_ctl.py`.
* **Stage 5 (Ablation & Statistics):** 3-Model Ablation (Correlation Dense AE vs. Disentangled $\beta$-VAE vs. Proposed Physics-DAG Causal AE); Fault-vs-Attack Disentanglement Accuracy (%), False Quarantine Rate on Benign Wear ($0.0\%$).

---

## Proposition 09 (Track 71): Cross-Modal Contrastive Deep Learning (InfoNCE) Across Heterogeneous Physical Buses
* **Master's Thesis Title:** *Cross-Modal Contrastive Deep Learning (InfoNCE) Across Heterogeneous Physical Buses: Detecting Cyber-Physical Spoofing by Aligning Network Commands with Mechanical and Optical Feedback*
* **Companion Paper Title:** *When the Network Lies, the Physics Speaks: Multimodal Deep Contrastive Verification Across Ethernet L2, SocketCAN, Shared Memory, and Video Buses*
* **Stage 1 (PRISMA 2020):** Query `("Contrastive Learning" OR "InfoNCE" OR "Multimodal Deep Learning") AND ("Cyber-Physical" OR "Sensor Fusion" OR "CAN Bus") AND ("Spoofing")`.
* **Stage 2 (DSRM & Math Core):** Cross-bus hyperspherical InfoNCE projection encoders $f_A, f_B, f_C, f_D$ across the 4-Bus `IngressManager` (`blackbox-sentinel`) detecting single-bus state lies when $\text{sim}(\mathbf{z}_{\text{BusA}}, \mathbf{z}_{\text{BusC}}) < \tau_{\text{align}}$.
* **Stage 3 (CRISP-ML(Q)):** Hardware PTP timestamp alignment across Bus A (`AF_PACKET`), Bus B (`vcan`), Bus C (`/dev/shm` `MOT1`/`VIS1`), and Bus D (`V4L2`).
* **Stage 4 (Threat Model):** Single-bus Man-in-the-Middle deception (Bus A reports fake stationary state while Bus B/C/D reflects physical movement).
* **Stage 5 (Ablation & Statistics):** Unimodal Bus-A Autoencoder vs. Concatenated MLP vs. Cross-Bus InfoNCE Hypersphere; Cosine Similarity Separation Margin ($\Delta\text{sim}$), Cross-Modal Recall ($100\%$).

---

## Proposition 10 (Track 25): Safety-Shielded Deep Reinforcement Learning ("Safe RL") via Nanosecond Control Barrier Projections
* **Master's Thesis Title:** *Safety-Shielded Deep Reinforcement Learning for Autonomous Cyber-Physical Control: Enforcing Sub-25 Nanosecond Nagumo Control Barrier Invariants Over Untrusted Neural Policies*
* **Companion Paper Title:** *Nanosecond Safety Shields for Deep Reinforcement Learning: Projecting Unsafe Neural Actions onto Forward-Invariant Control Barrier Sets*
* **Stage 1 (PRISMA 2020):** Query `("Safe Reinforcement Learning" OR "Shielded RL" OR "Simplex Architecture") AND ("Control Barrier Function") AND ("Adversarial" OR "Cyber-Physical")`.
* **Stage 2 (DSRM & Math Core):** Closed-form quadratic action projection $\mathbf{u}^*_t = \arg\min_{\mathbf{u}} \|\mathbf{u}-\pi_\theta(\mathbf{s}_t)\|_2^2$ s.t. $\nabla h(\mathbf{x}_t)\cdot(f(\mathbf{x}_t)+g(\mathbf{x}_t)\mathbf{u})+\alpha(h(\mathbf{x}_t))\ge 0$ executed in `11.90–25.02 ns` (`ics-guard`, `ccsds-guard`, `motion-guard`).
* **Stage 3 (CRISP-ML(Q)):** Train PPO/SAC policies in `sentinel-lab` and wrap ONNX inference (`libxinfer.so`) inside the C++20 CBF shield.
* **Stage 4 (Threat Model):** Adversarial observation perturbations ($\mathbf{s}_t + \boldsymbol{\delta}$) and neural policy backdoor triggers commanding catastrophic actuator states.
* **Stage 5 (Ablation & Statistics):** Unshielded DRL vs. Lagrangian Soft-Penalty Safe RL vs. Proposed Nanosecond C++20 CBF-Shielded DRL; Cumulative Safety Violations ($0$ vs. $>10^3$), Task Return Retention (%), `RDTSCP` projection latency.

---

## Proposition 11 (Track 16): Physics-Informed Neural Networks (PINNs) & Deep State Reconstruction Under Sensor Blinding
* **Master's Thesis Title:** *Physics-Informed Deep Residual Forecasting and Runge-Kutta Control Barrier Interlocks for Preventing Thermal and Chemical Runaway Under Covert Sensor-Blinding Attacks*
* **Companion Paper Title:** *Defeating Stuxnet-Class Sensor Replay in BESS, Nuclear, and Hydrogen Plants: Coupling Deep State Reconstruction with 12 ns Nagumo CBF Interlocks*
* **Stage 1 (PRISMA 2020):** Query `("Physics-Informed Neural Network" OR "PINN") AND ("SCADA" OR "State Estimation" OR "False Data Injection") AND ("Safety" OR "Runaway")`.
* **Stage 2 (DSRM & Math Core):** PINN loss $\mathcal{L}_{\text{PINN}} = \|\mathbf{x}_t-\hat{\mathbf{x}}_t\|_2^2 + \lambda_{\text{RK4}}\|\hat{\mathbf{x}}_{t+\Delta t} - \text{RK4}(\hat{\mathbf{x}}_t,\mathbf{u}_t)\|_2^2$, substituting PINN-reconstructed state $\hat{\mathbf{x}}_t$ into the Tier-1 Nagumo CBF whenever wire sensors are spoofed.
* **Stage 3 (CRISP-ML(Q)):** Train PINN reconstructors on `.slab` data from Scenarios `03` (BESS), `04` (Nuclear Rod), and `11` (PEM Electrolyzer).
* **Stage 4 (Threat Model):** Stuxnet-class dual attack: replaying healthy historical sensor values on $1\text{–}3$ channels while injecting destructive actuator commands.
* **Stage 5 (Ablation & Statistics):** Standalone CBF (blinded by replayed sensor) vs. Data-Only AE vs. Proposed PINN State-Reconstructor + RK4 CBF Fusion; Blinded State $L_2$ Error, Runaway Prevention Rate ($100\%$).

---

## Proposition 12 (Track 47): Fourier Neural Operators (FNOs) for Spatio-Temporal PDEs in Pipelines & Thermal Grids
* **Master's Thesis Title:** *Fourier Neural Operators and Nanosecond Runge-Kutta Control Barrier Functions for Real-Time Partial Differential Equation (PDE) Safety Enforcement in Pipelines and Thermal Grids*
* **Companion Paper Title:** *FNO-Sentinel: Coupling Quantized Fourier Neural Operators with 12 ns Control Barrier Interlocks for Subsea Gas Pipeline and Metallurgy Breakout Protection*
* **Stage 1 (PRISMA 2020):** Query `("Fourier Neural Operator" OR "Neural Operator" OR "DeepONet") AND ("Partial Differential Equation" OR "Pipeline" OR "Thermal") AND ("Safety" OR "Anomaly")`.
* **Stage 2 (DSRM & Math Core):** Spectral Fourier integral layers $v_{l+1}(x) = \sigma(Wv_l(x) + \mathcal{F}^{-1}(R_\phi\cdot(\mathcal{F}v_l))(x))$ in `libxinfer.so` paired with `12.37 ns` boundary CBFs (`ics-guard`).
* **Stage 3 (CRISP-ML(Q)):** 4D spatio-temporal `.slab` field training across Scenarios `07` (BOP), `08` (Gas Pipeline), and `10` (Steel Casting Breakout).
* **Stage 4 (Threat Model):** Acoustic water-hammer valve slamming and continuous-caster withdrawal-speed surges with boundary gauge spoofing.
* **Stage 5 (Ablation & Statistics):** Finite-Difference Numerical PDE Solver vs. Dense MLP AE vs. Proposed Spectral FNO + Boundary CBF; Relative $L_2$ Wavefront Error, Zero-Shot Super-Resolution Generalization, $>10^3\times$ speedup.

---

## Proposition 13 (Track 61): Deep Koopman Operator Linearization & Sub-20 ns Latent Control Barrier Functions
* **Master's Thesis Title:** *Deep Koopman Operator Linearization and Sub-20 Nanosecond Latent Control Barrier Functions for Intrusion Prevention in Highly Nonlinear Cyber-Physical Systems*
* **Companion Paper Title:** *Koopman-CBF: Lifting Nonlinear SCADA and Avionics Dynamics into Linear Deep Autoencoder Embeddings for Sub-20 ns Multi-Step Safety Verification*
* **Stage 1 (PRISMA 2020):** Query `("Koopman Operator" OR "Deep Koopman") AND ("Control Barrier Function" OR "Model Predictive Control") AND ("Cyber-Physical" OR "Safety")`.
* **Stage 2 (DSRM & Math Core):** Lift nonlinear dynamics via $\mathbf{z}_t = \psi_\theta(\mathbf{x}_t)$ into linear evolution $\mathbf{z}_{t+k} = \mathbf{K}^k\psi_\theta(\mathbf{x}_t) + \sum \mathbf{K}^{k-1-j}\mathbf{B}\mathbf{u}_{t+j}$, evaluating $k$-step safety via a single SIMD matrix-vector multiply in `< 20 ns`.
* **Stage 3 (CRISP-ML(Q)):** Joint reconstruction + linear latent transition training ($\mathcal{L}_{\text{Koopman}}$) in `xinfer-forge` and `libxinfer.so`.
* **Stage 4 (Threat Model):** Multi-step momentum traps (commands safe at $t+1$ that build irreversible momentum to breach safety at $t+10$).
* **Stage 5 (Ablation & Statistics):** Horizon Ablation ($k \in \{1, 5, 10, 20\}$): 1-Step Myopic CBF vs. $k$-Step Iterative Nonlinear RK4 vs. Lifted Linear Koopman-CBF; Multi-Horizon $R^2$, Momentum-Trap Veto Rate ($100\%$), $\mathcal{O}(1)$ `RDTSCP` scaling.

---

## Proposition 14 (Track 35): Continuous-Time Liquid Neural Networks & Selective State-Space Models (Mamba)
* **Master's Thesis Title:** *Continuous-Time Liquid Neural Networks and Selective State-Space Models for Sub-Millisecond Anomaly Detection on Irregularly Sampled Multi-Bus Cyber-Physical Telemetry*
* **Companion Paper Title:** *Liquid-Sentinel: Linear-Complexity State-Space Deep Autoencoders for Asynchronous Multi-Bus Telemetry Across Ethernet L2, SocketCAN, and Shared Memory*
* **Stage 1 (PRISMA 2020):** Query `("Liquid Neural Network" OR "State Space Model" OR "Mamba" OR "Continuous-Time") AND ("Time Series" OR "Intrusion Detection" OR "Telemetry")`.
* **Stage 2 (DSRM & Math Core):** Continuous-time state-space update $\mathbf{z}(t_i) = \exp(-\Delta t_i\boldsymbol{\Lambda}_\theta(\mathbf{x}_i))\odot\mathbf{z}(t_{i-1}) + (\mathbf{I}-\exp(-\Delta t_i\boldsymbol{\Lambda}_\theta(\mathbf{x}_i)))\odot\mathbf{B}_\theta(\mathbf{x}_i)$ using exact PTP hardware nanosecond deltas $\Delta t_i$ from `SlabRecordHeader`.
* **Stage 3 (CRISP-ML(Q)):** Train linear-complexity $\mathcal{O}(L)$ sequence encoders over asynchronous 4-Bus `.slab` streams and export to ONNX (`libxinfer.so`).
* **Stage 4 (Threat Model):** Timing-stretch evasion and $10\%\text{–}50\%$ synthetic packet arrival jitter (`sensor_ctl.py`).
* **Stage 5 (Ablation & Statistics):** $4 \times 4$ Factorial Design (1D-CNN vs. LSTM vs. Transformer $\mathcal{O}(L^2)$ vs. Liquid/SSM $\mathcal{O}(L)$ $\times$ $0\%, 10\%, 25\%, 50\%$ Timing Jitter); F1 Retention under Jitter, Latency & Memory Scaling.

---

## Proposition 15 (Track 26): Physics-Constrained Generative Deep Learning (Tabular Diffusion / VAEs) for Zero-Day Synthesis
* **Master's Thesis Title:** *Physics-Constrained Generative Deep Learning for Cyber-Physical Security: Synthesizing Rare Zero-Day Attack Trajectories Across 570 Industrial and Avionics Sensors*
* **Companion Paper Title:** *Overcoming Extreme Class Imbalance in Industrial Intrusion Detection via Differential-Equation-Guided Tabular Diffusion and Masked Autoencoders*
* **Stage 1 (PRISMA 2020):** Query `("Diffusion Model" OR "Variational Autoencoder" OR "Generative Deep Learning") AND ("Intrusion Detection" OR "Cyber-Physical") AND ("Class Imbalance" OR "Physics")`.
* **Stage 2 (DSRM & Math Core):** Reverse denoising diffusion $\mathbf{x}_{s-1} = \boldsymbol{\mu}_\theta(\mathbf{x}_s, s) - \eta\Sigma_s\nabla_{\mathbf{x}}\mathcal{E}_{\text{physics}}(\mathbf{x}_s)$ guided by `sentinel-lab` 14-D conservation and barrier gradients $\nabla_{\mathbf{x}}h(\mathbf{x})$.
* **Stage 3 (CRISP-ML(Q)):** Synthesize physics-verified `.slab` zero-day attack trajectories to augment the `xinfer-forge` Golden Attack suite and Tier-2 training sets.
* **Stage 4 (Threat Model):** Held-out boundary-skimming zero-day attack classes across 20 digital twins.
* **Stage 5 (Ablation & Statistics):** 4-Augmentation Ablation (No Augmentation vs. SMOTE vs. Unconstrained Tabular VAE vs. Physics-Constrained Diffusion); Physical Conservation Pass Rate (%) in 51 `sentinel-lab` harnesses, Wasserstein Distance, Zero-Day Recall Gain ($\Delta\text{Recall}$).

---

## Proposition 16 (Track 53): Safety-Bounded Test-Time Training (TTT) & Online Layer Calibration for Multi-Regime Plants
* **Master's Thesis Title:** *Safety-Bounded Test-Time Deep Learning Adaptation on High-Frequency Cyber-Physical Streams: Coping with Abrupt Operational Mode Switches Without False Positives*
* **Companion Paper Title:** *Regime-Aware Edge XDR: CBF-Gated Test-Time Neural Calibration and Background InfoNCE Consolidation (`xinfer-forge`) for Multi-Regime Industrial Plants*
* **Stage 1 (PRISMA 2020):** Query `("Test-Time Adaptation" OR "Test-Time Training" OR "Online Normalization") AND ("Anomaly Detection" OR "Industrial Control" OR "Concept Shift")`.
* **Stage 2 (DSRM & Math Core):** Test-time moment calibration $\boldsymbol{\mu}_{t+1} = (1-\eta g_{\text{safe}})\boldsymbol{\mu}_t + \eta g_{\text{safe}}\mathbf{x}_t$ gated strictly by the Tier-1 Nagumo safe-interior indicator $g_{\text{safe}}(\mathbf{x}_t) = \mathbb{I}(h(\mathbf{x}_t) \ge \delta_{\text{margin}} \wedge \dot{h}(\mathbf{x}_t) \ge 0)$.
* **Stage 3 (CRISP-ML(Q)):** Dual-timescale adaptation: sub-microsecond CBF-gated moment calibration in `libxinfer.so` + background Tabular MAE/InfoNCE consolidation in `xinfer-forge`.
* **Stage 4 (Threat Model):** Mode-transition camouflage & test-time poisoning during plant startup, load-step, and grade-change transients.
* **Stage 5 (Ablation & Statistics):** Static Normalization vs. Ungated Online TTT vs. Proposed CBF-Interior-Gated TTT across 10 multi-regime digital twins; False Alarm Rate on Benign Mode Switches ($0.0\%$), Poisoning Rejection ($100\%$).

---

## Proposition 17 (Track 54): Deep Survival Analysis & Time-to-Barrier-Breach ($\text{TTB}$) Hazard Forecasting
* **Master's Thesis Title:** *Deep Cyber-Physical Survival Analysis and Time-to-Barrier-Breach ($\text{TTB}$) Forecasting: Proactive Multi-Step Interception of Stealthy Drift Attacks*
* **Companion Paper Title:** *Predicting the Exact Millisecond of Physical Safety Violation: Coupling Deep Latent Velocity Forecasting with Runge-Kutta Trajectory Integration*
* **Stage 1 (PRISMA 2020):** Query `("Survival Analysis" OR "Time-to-Event" OR "Hazard Forecasting") AND ("Deep Learning" OR "Control Barrier Function") AND ("Cyber-Physical")`.
* **Stage 2 (DSRM & Math Core):** Continuous hazard prediction of remaining safe operating time $\text{TTB}(\mathbf{x}_t) = \inf\{\tau > 0 : h(\hat{\mathbf{x}}_{t+\tau}) < 0\}$ coupling deep latent velocity $\hat{\mathbf{v}}_\theta(\mathbf{x}_{t-W:t})$ with $k$-step RK4 integration to drive 3-stage graded mitigation.
* **Stage 3 (CRISP-ML(Q)):** Train deep trajectory hazard networks on `.slab` ramp-to-breach datasets across `ics-guard`, `ccsds-guard`, and `motion-guard`.
* **Stage 4 (Threat Model):** Variable-slope creep and sudden acceleration attacks across Scenarios `01`, `03`, `05`, `12`, and `31`.
* **Stage 5 (Ablation & Statistics):** Abrupt Binary Last-Millisecond Trip vs. Linear Extrapolation $\text{TTB}$ vs. Proposed Deep Latent Velocity + RK4 $\text{TTB}$; Harrell's Concordance Index (C-Index), Mean Absolute $\text{TTB}$ Error (ms), Mechanical Jerk Reduction (%).

---

## Proposition 18 (Track 63): Spectral & Fast-Wavelet Deep Autoencoders for Sub-Cycle Harmonic & Resonance Attacks
* **Master's Thesis Title:** *Spectral and Fast-Wavelet Deep Autoencoders for Detecting Sub-Cycle Harmonic Distortion, Mechanical Resonance, and Acoustic Spoofing in Cyber-Physical Systems*
* **Companion Paper Title:** *Wavelet-Sentinel: Detecting Sub-Cycle IEEE C37.118 Synchrophasor THD Spoofing and Turbine Resonance Sabotage via Spectral Deep Autoencoders*
* **Stage 1 (PRISMA 2020):** Query `("Wavelet" OR "Spectral Deep Learning" OR "Frequency Domain") AND ("Synchrophasor" OR "PMU" OR "Smart Grid" OR "Resonance") AND ("Anomaly Detection")`.
* **Stage 2 (DSRM & Math Core):** Dual-branch time-frequency deep autoencoder in `libxinfer.so` minimizing $\mathcal{L}_{\text{Spectral}} = \|\mathbf{x}_t-\hat{\mathbf{x}}_t\|_2^2 + \beta_1\||\mathcal{F}(\mathbf{x}_t)|-|\mathcal{F}(\hat{\mathbf{x}}_t)|\|_1 + \beta_2\|\mathcal{W}(\mathbf{x}_t)-\mathcal{W}(\hat{\mathbf{x}}_t)\|_2^2$.
* **Stage 3 (CRISP-ML(Q)):** Multi-resolution Discrete Wavelet Transform ($\mathcal{W}$) + FFT `.slab` tensor engineering and INT8 PTQ.
* **Stage 4 (Threat Model):** 3rd/5th/7th harmonic Total Harmonic Distortion ($\text{THD} > 5\%$) and sub-synchronous torsional resonance in `aryo lab ics-pmu-harmonics` and `02_synchrophasor_grid_stability`.
* **Stage 5 (Ablation & Statistics):** Time-Domain MLP AE vs. FFT-Only AE vs. Joint Time + Multi-Resolution Wavelet AE across $10\text{–}40\text{ dB}$ SNR; Sub-Cycle Lead-Time ($<8.3\text{ ms}$), Macro-F1, IEEE C37.118 TVE compliance.

---

## Proposition 19 (Track 65): Topological Deep Learning & Persistent Homology on Phase-Space Attractor Manifolds
* **Master's Thesis Title:** *Topological Deep Learning for Cyber-Physical Intrusion Detection: Preserving Phase-Space Attractor Homology in Quantized Edge Autoencoders*
* **Companion Paper Title:** *Topological-Sentinel: Detecting Limit-Cycle Phase-Space Deformations in Power Grids and Robotic Loops via Persistent Homology Autoencoders*
* **Stage 1 (PRISMA 2020):** Query `("Topological Data Analysis" OR "Persistent Homology" OR "Topological Deep Learning") AND ("Dynamical Systems" OR "Cyber-Physical" OR "Anomaly Detection")`.
* **Stage 2 (DSRM & Math Core):** Takens time-delay phase-space embedding $\mathcal{X}_t = [\mathbf{x}_t, \mathbf{x}_{t-\tau}, \dots, \mathbf{x}_{t-(m-1)\tau}]$ with Vietoris-Rips persistent homology regularization $\mathcal{L}_{\text{TDA}} = \|\mathcal{X}_t - g_\phi(\mathbf{Z}_t)\|_F^2 + \lambda_{\text{topo}}\|\mathbf{D}_{\mathcal{X}_t}[\boldsymbol{\pi}_{\mathcal{X}_t}] - \mathbf{D}_{\mathbf{Z}_t}[\boldsymbol{\pi}_{\mathbf{Z}_t}]\|_2^2$ preserving Betti numbers $(\beta_0, \beta_1)$.
* **Stage 3 (CRISP-ML(Q)):** Train topology-regularized encoders on periodic `.slab` datasets (`01, 02, 06, 31, 32`) and deploy with zero runtime TDA overhead in `libxinfer.so`.
* **Stage 4 (Threat Model):** Phase-coherent limit-cycle deformation attacks that stay within individual sensor min/max bounds while warping the phase-space attractor loop.
* **Stage 5 (Ablation & Statistics):** Standard Euclidean MSE AE vs. PCA/Isomap vs. Persistent-Homology Topological AE; Wasserstein Persistence Distance, Manifold Trustworthiness/Continuity, AUROC on Limit-Cycle Drift.

---

## Proposition 20 (Track 40): Neural-to-eBPF JIT Distillation — Translating Deep Autoencoder Residuals into Kernel Filters
* **Master's Thesis Title:** *Distilling Deep Neural Anomaly Detectors into Verifier-Safe In-Kernel eBPF/XDP Filters and `.spkg` Vaccines for Sub-Microsecond Wire-Speed Intrusion Mitigation*
* **Companion Paper Title:** *From Deep Autoencoder Residual to In-Kernel eBPF Filter in 50 Milliseconds: Autonomous Neural-to-Kernel Distillation for Zero-Day Cyber-Physical Defense*
* **Stage 1 (PRISMA 2020):** Query `("Knowledge Distillation" OR "Rule Extraction") AND ("Deep Learning" OR "Autoencoder") AND ("eBPF" OR "XDP" OR "Packet Filtering")`.
* **Stage 2 (DSRM & Math Core):** Sparse hyper-rectangle predicate distillation $\mathcal{P}_{\text{vaccine}} = \bigwedge_{j\in\mathcal{S}_{\text{crit}}}\mathbb{I}(x_{t,j}\in[x_{t,j}-\delta_j, x_{t,j}+\delta_j])$ from `< 80 ns` neural residuals $|r_{t,j}| > \tau_{\text{crit}}$ into an Ed25519-signed `.spkg` vaccine (`sentinel-artifact synthesize-vaccine`) and in-kernel `xdp_drop.o` BPF map entry in `< 50 ms`.
* **Stage 3 (CRISP-ML(Q)):** Preflight sandbox instruction-quota verification (`sentinel-artifact test`) and Golden Attack safety regression gating prior to hot-swap.
* **Stage 4 (Threat Model):** Multi-million-packet-per-second zero-day exploit flood attempting to saturate user-space neural inference cores.
* **Stage 5 (Ablation & Statistics):** Continuous User-Space Neural Inference on Every Packet vs. Proposed First-Packet Neural Detection + `< 50 ms` Kernel eBPF Promotion; Distillation Fidelity (%), Second-Packet Drop Latency (`< 0.84 us`), Throughput Jump to `41.84M EPS` (`< 8%` CPU).

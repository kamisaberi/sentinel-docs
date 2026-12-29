# #12: Entropy-Gated XDR: Conformalized Single-Pass Shannon Uncertainty for Zero-Day ICS Triage, Autonomous HoneyNet Redirection, and Kernel Containment

**Wave / Tier:** Wave 3 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Computers & Security / JISA (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Deep intrusion detection systems (IDS) protecting safety-critical Industrial Control Systems (ICS) routinely fail under open-world operational deployment. When confronted with unseen zero-day exploits such as TRITON/TriStation safety-controller subversion or previously unobserved mechanical cross-faults, closed-world softmax classifiers exhibit severe overconfidence (79.18% FPR95 on five-domain telemetry; 0.1011--0.5464 AUROC on real industrial traces). Conversely, sampling-based Bayesian uncertainty (e.g., 10-pass Monte-Carlo Dropout) violates microsecond wire-rate budgets, while statically exposed industrial honeypots risk diverting legitimate control traffic without finite-sample false-redirection bounds. This paper presents Entropy-Gated XDR, a single-pass, information-theoretic out-of-distribution (OOD) routing framework deployed inside the five-tier Blackbox Sentinel Ecosystem (libxinfer.so, eBPF/XDP <0.84 drops, deterministic ics-guard CBF gates, and mock_plc). Our router fuses negative-log-likelihood (NLL) calibrated Normalized Shannon Softmax Entropy H( _t; T^*) [0, 1], isometric autoencoder reconstruction surprise, and tied-covariance latent Mahalanobis distance into a tri-modal epistemic score _OOD, governed by distribution-free Split-Conformal thresholds ( \0.01, 0.02, 0.05\). We evaluate the framework across four empirical tiers: (i) a five-domain baseline benchmark (0.9961 OOD AUROC, 1.40% FPR95 vs.\ 79.18% Max-S...

## Key Results & Empirical Highlights
* Architecture and Evaluation Tiers Our nine-stage automated experimental harness executes deterministically across four complementary tiers: Tier 1 (Five-Domain Workbench): Hendrycks-Gimpel open-set evaluation across all five Sentinel domains (ics, aerospace, n...
* Tier 2 (Live Docker Twin Scenario 58): Multi-container substation mesh (58_dl_shannon_ood_honeynet on 10.240.158.0/24, ics-guard 12.05 ns) anchored via live Modbus registers at 64.20 ^ , 50.00 Hz, and 220.4 kV (8,000 ID train/cal frames, 4,000 open-set test fr...
* Tier 3 (Real Physical SKAB Cross-Faults ): Authentic hydraulic and mechanical traces (valve1, actuator_drift, valve2, rotor_imbalance) using ground-truth anomaly labels (W=12, 772 train / 264 cal / 264 ID test), holding out Valve-2 and Rotor Imbalance faults (...
* Tier 4 (Real Wire TRITON & DNP3 PCAPs): Port-agnostic L4/L7 payload-entropy and timing windows (W=16, 8 features excluding TCP/UDP ports) trained on 20,000 authentic Modbus packets (modbus.pcap, ModbusTCP.pcap; 2,641 train / 888 cal / 872 ID test) and evaluate...
* Specifically: Mamba-SSM Domain Split: While Selective-SSM (Mamba) reaches 0.9933 AUROC on wire PCAPs, it collapses to 0.5289 AUROC (56.82% FPR95) on unseen SKAB physical faults.

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

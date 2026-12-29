# #13: Amortized Input-to-State Stable Conformal Counterfactual Recourse for Zero-Trip Cyber-Physical Recovery

**Wave / Tier:** Wave 3 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Automatica / Control Eng. Practice / MSSP (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Explainable Artificial Intelligence (XAI) in Industrial Control Systems (ICS) has predominantly focused on post-hoc feature attribution, leaving plant operators with a binary choice between tolerating stealthy physical sabotage or triggering emergency shutdowns that collapse operational continuity. Conversely, conventional counterfactual recourse algorithms (Wachter, DiCE, REVISE, C-CHVAE) rely on slow iterative test-time optimization that violates 10 ms programmable logic controller (PLC) scan cycles and ignores coupled plant dynamics, actuator saturation, and multiplicative actuator degradation. We introduce DTC-CBFNet---a 267,577-parameter multi-scale dilated Temporal Convolutional Network (TCN) and Transformer incorporating a differentiable two-step Input-to-State Stable (ISS) Projected Nagumo Control Barrier Function (CBF) layer calibrated via finite-sample Split-Conformal prediction. Deployed inside a live containerized digital twin (75_dl_counterfactual_cbf) alongside our 12.05 ns C++20 ics-guard interlock, our 375.09 KB ONNX binary streams in 172.61 us (5,793.5 fps) on single-threaded CPU---delivering 66.0x--191.4x speedups over iterative SOTA baselines. Across five non-saturated stress regimes on a 64-sensor, 8-actuator coupled plant---including 30% actuator degradation and 10 dB EMI---our model achieves 100.00% physical CBF feasibility and 100.00% uptime at 1.98x lower L_1 control cost than Wachter (p=1.95x 10^-3). O...

## Key Results & Empirical Highlights
* All models were trained on a strict 60%/20%/20% split (3,240 train, 1,080 calibration, 1,080 test) and exported to opset 18 ONNX (375.09 KB, parity error 6.26e-07).
* Regimes and Actuation Energy Efficiency Table [ref] reports physical CBF feasibility and L_1 control cost across five hard stress regimes.
* Under Actuator_30pct_Degraded, Wachter drops to 89.34% and DiCE drops to 88.79% despite consuming nearly twice the actuation effort (L_1=17.47).
* In contrast, our ISS-Conformal architecture achieves 100.00% physical CBF feasibility and 100.00% operational uptime across all five stress regimes at L_1=8.831 (Wilcoxon p=1.95x 10^-3 under 30% degradation and 10 dB EMI).
* -Threaded Streaming Speedup Analysis Table [ref] and Figure [ref] confirm that Wachter (11.398 ms), REVISE (12.802 ms), and DiCE (33.033 ms) all violate a 10 ms PLC scan deadline.

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

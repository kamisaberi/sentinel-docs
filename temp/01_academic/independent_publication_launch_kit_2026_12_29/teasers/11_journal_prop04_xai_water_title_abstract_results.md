# #11: Sub-Microsecond Explainable AI for High-Dimensional Cyber-Physical Systems: Amortized Neural Shapley Attribution, Cross-Sensor De-Smearing, and Surgical Quarantine

**Wave / Tier:** Wave 3 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier (USD 0 Subscription -- NOT both Elsevier & MDPI)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Deep neural anomaly detectors protecting high-dimensional Industrial Control Systems (ICS)---spanning 570-sensor municipal water treatment facilities, robotic manufacturing cells, and electrical substations---routinely suffer from two operational bottlenecks when localizing compromised sensors: (i) iterative post-hoc explainers such as KernelSHAP, LIME, and Integrated Gradients require 40--320 forward/backward passes (194.66 us to 80.84 ms per frame), violating microsecond PLC scan budgets; and (ii) in physically coupled plants, an attack on a primary sensor cascades through the physical Jacobian ( + ) while shared autoencoder bottlenecks smear reconstruction residuals across healthy neighbors, collapsing Top-1 localization of Raw_AE_Residual and KernelSHAP to 35.67%--43.00% (7.00%--9.67% under 1.4 stealthy drift). This paper introduces a Dual-Head Amortized Neural Shapley and Jacobian De-Smearing XAI framework deployed inside the five-tier Blackbox Sentinel Ecosystem (libxinfer.so, 68.4 ns SIMD top-k attribution gates, and 12.05 ns ics-guard Control Barrier Functions). By coupling a residual autoencoder f_ with a sub-basin folded de-smearing neural explainer head g_ trained under root-cause supervision, axiomatic Shapley completeness, and off-target _1 smearing suppression, our network inverts cross-sensor physical coupling in a single forward pass. We validate the architecture across four empirical tiers: (i) a five-domain b...

## Key Results & Empirical Highlights
* 1 Baseline & Tier 2 Live Scenario 57 (16-Ch and 570-Sensor Scaling) On the uncoupled five-domain baseline workbench (prop04), where isolated single-channel spikes are injected without cross-channel coupling, Proposed_Residual_XAI, IG-40, and KernelSHAP-320 all...
* Once realistic physical coupling ( + ) is enforced in Stage 5 ( :stage5_scales), unamortized methods collapse: 16-Channel Coupled Water (30,264 params, 126.4 KB ONNX): Raw_Isometric_AE_Residual (43.00% Top-1, =0.7214), Grad_x_Input (46.67%), IG-40 (37.67%, 329...
* Proposed Amortized Neural Shapley XAI achieves 96.33% Top-1, 100.00% Top-3, 0.9811 MRR, and 0.1200 SSR at 2.647 us batch latency (73.5x faster than KernelSHAP) and 9.972 us single-threaded ONNX streaming (100,283.8 fps).
* 570-Sensor Full Municipal Water Plant (271,066 params, 1.10 MB ONNX): KernelSHAP-320 drops to 30.00% Top-1 at 80,835.8 us (80.84 ms) and LIME-200 drops to 25.00% at 80.14 ms.
* Our sub-basin folded explainer achieves 85.00% Top-1 and 91.67% Top-3 ( =0.8864) in 16.808 us batch ( 4,809.3x faster than KernelSHAP) and 54.483 us single-threaded ONNX streaming (18,354.3 fps).

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

# #04: Same-Machine Empirical Benchmarking of Sovereign C++20 Invariant Guards and Single-Threaded ONNX Detectors Against Industrial DPI and Deep Learning Baselines Across Public OT and HIL CPS Corpora

**Wave / Tier:** Wave 1 | **Tier S**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** IEEE TIFS / Elsevier Computers & Security (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Industrial adoption of deep learning intrusion detectors for Operational Technology (OT) and Cyber-Physical Systems (CPS) remains impeded by synthetic-only validations, inflated Point-Adjusted F1 (PA-F1) metrics, and prohibitive edge compute demands. Extending our prior sovereign verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), we present a strictly isolated, same-machine empirical benchmark comparing Blackbox Sentinel---uniting zero-allocation compiled C++20 protocol and Control Barrier Function (CBF) guards (libics_guard.so) with single-threaded CPU ONNX shift-equivariant dual-physics predictors (xInfer) and finite-sample Split-Conformal calibration---against nine established industrial and peer-reviewed systems (Suricata 8.0.3, Zeek, Kitsune, USAD, GDN, TranAD, Anomaly Transformer, MLP, and 1D-ResNet) across seven public corpora (HAI 23.05, BATADAL, SKAB, 4SICS, ELECTRON IEC-104, cached TRITON/DNP3/Modbus, and stateful-TCP Semantic-Physics payloads). Under isolated taskset -c 0 single-core profiling with kernel VmHWM memory accounting, Blackbox Sentinel ranks #1 in strict non-inflated Point-F1 across BATADAL (0.4868), HAI_23.05_test1 (0.2050, ROC 0.8379), and unseen-regime HAI_23.05_test2 (0.3036, ROC 0.6775; paired Wilcoxon p = 0.03125 vs. USAD, GDN, and Anomaly Transformer), while slashing edge memory by 9.0x--12.0x (57.1--58.3 MB vs...

## Key Results & Empirical Highlights
* B: Multivariate Physical CPS Benchmarks (HAI 23.05, BATADAL, SKAB) Table [ref] consolidates all four strict chronological Track B evaluations, with winning values highlighted in bold and Blackbox Sentinel rows tinted.
* Table [ref] reports the accompanying 10-block paired Wilcoxon p-values.
* [htbp] B Same-Machine Physical CPS Leaderboard Across Four Strict Chronological Benchmarks (Bold = Best; Tinted = Ours; PA-F1* = Legacy Context Only) !
* ->prule Model & Pt-F1 & Ev-F1 & Rng-F1 & PR-AUC & ROC-AUC & FA/Day & Mean (us) & P99 (us) & RSS (MB) & PA-F1* ulticolumn11l(a) HAI 23.05 Test 1 (86 HIL channels, 53,985 windows, 2,981 attack windows) USAD (KDD '20) & 0.0575 & 0.3158 & 0.1395 & 0.1118 & 0.4962...
* (ICLR '22) & 0.0533 & 0.0078 & 0.0680 & 0.0469 & 0.2897 & 6035.67 & 301.75 & 756.9 & 526.8 & 0.3461 Sentinel Pure-ONNX & 0.2050 & 0.3200 & 0.3470 & 0.2986 & 0.8379 & 83.01 & 39.26 & 109.8 & 58.3 & 0.9348 Sentinel Unified (C++20+ONNX) & 0.2050 & 0.3200 & 0.3470...

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

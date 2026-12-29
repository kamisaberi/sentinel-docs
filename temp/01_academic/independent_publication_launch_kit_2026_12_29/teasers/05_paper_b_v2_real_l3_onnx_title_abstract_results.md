# #05: From Synthetic Manifolds to Real Public Telemetry: Calibrated 100-Pillar L3 ONNX Anomaly Detection, Rare-Class Platt Sign Guard, and Edge Pareto Superiority

**Wave / Tier:** Wave 2 | **Tier A+ / Borderline S**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier EAAI / Computers & Security / JISA (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
We replace 23 legacy synthetic ONNX models with 100 calibrated single-file opset-17 [1,32]\!->\![1,32] autoencoders ( 962,600 B total) evaluated zero-leakage across 11 verified public datasets without point-adjust inflation. All 100/100 achieve ORT/OpenVINO parity ( | |<= 1.07x 10^-6), cut mean ECE 3.37x (0.23909-> 0.07102), empirically prove Theorem 1's live Wald sign-consistency guard (rescuing 6/6 _86ch pillars by mean +0.3567 AUROC while preserving genuine _128ch inversions), and achieve 3.4--3.8 us batch-1 ORT latency---19x--1,012x faster than PCA-RE, OneClassSVM, LOF, and Isolation Forest inside 9.4 KB.

## Key Results & Empirical Highlights
* Updated: December 27, 2026
* Model Store: ~/.sentinel/models/calibrated_real_v2/ (legacy ~/.sentinel/models/calibrated/ preserved untouched)
* Pillars Verified: 100 / 100 PASS (0 FAIL, 100 valid metrics, 962600 B total ONNX, 68.37 s wall time, 1169.0 MB peak RSS)
* Maturity Accounting: L3-EMPIRICAL = 31, L3-DOMAIN-PROXY = 69 (11 legacy filename mismatches documented; L4 formal solvers absent locally)
* Datasets: 11 verified real public benchmarks (including ESA OPSSAT-AD and boolean-fixed NASA MSL); gated SWaT/WADI excluded honestly.
* AUROC & Calibration: raw RMSE mean 0.76065, calibrated mean 0.75729 (median 0.84141), empirical-only 0.79149, proxy-only 0.74193, mean PR-AUC 0.60994, mean F1 0.60638, mean ECE 0.23909 -> 0.07102.

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

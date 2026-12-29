# #14: Physics-Disentangled Temporal -Variational Autoencoders with RBF-HSIC Orthogonalization and EMI-Robust Split-Conformal Calibration for Cyber-Physical Wear-Versus-Attack Separation

**Wave / Tier:** Wave 3 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Neural Networks / Pattern Recognition / EAAI (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Deep anomaly detection in Industrial Control Systems (ICS) faces an entrenched operational barrier: conventional reconstruction models (USAD, TranAD, Vanilla Autoencoders) conflate benign physical equipment aging---bearing wear, impeller cavitation, valve stiction, and battery capacity fade---with malicious False Data Injection (FDI) attacks whenever both phenomena excite overlapping physical sensors. This conflation triggers 34.59%--100.00% Benign-Wear False Quarantine Rates (FQR), causing operator alarm fatigue and costly spurious plant shutdowns. Conversely, unsupervised disentanglement VAEs (FactorVAE, -TCVAE) lack physical conservation and temporal smoothness priors, fracturing under accelerated 3x mechanical degradation (26.75%--63.29% FQR). We introduce PhysicsDisentangledTemporalBVAE---a 261,830-parameter multi-scale dilated Temporal Convolutional -VAE partitioning the latent manifold into nominal physics ( _phys ^8), monotonic mechanical wear ( _wear ^4), and cyber injections ( _cyber ^4). Nonlinear independence across 32 overlapping wear-and-cyber sensors is enforced via a differentiable RBF-kernel Hilbert--Schmidt Independence Criterion (HSIC), frame-level physical wear smoothness/monotonicity priors, denoising EMI augmentation, strictly non-negative Softplus severity heads, and EMI-Robust Split-Conformal calibration ( =0.01, _ =0.01183). Exported to a self-contained 589.88 KB ONNX binary (parity 7.15e-07) and integ...

## Key Results & Empirical Highlights
* 0--5 Edge Performance and Numerical Parity Table [ref] details live twin and Stage 5 edge deployment metrics.
* Our self-contained 589.88 KB ONNX binary attains a maximum PyTorch--ONNX discrepancy of 7.15e-07 and streams in 42.10 us (P95 53.27 us, P99 84.99 us, 23,753.1 fps)---consuming under 0.43% of a 10 ms PLC scan cycle---while achieving 0.9982 F1, 1.0000 AUROC, r_w...
* [htbp] 0--5 Architecture, ONNX Parity, and Sovereign Edge Runtime Benchmarks.
* @ll@ ->prule Metric / Specification & Verified On-Disk Value Stage 0--4 Twin (76_dl_disentangled_bvae) & F1 1.0000 / AUROC 1.0000 (4.01 us) Stage 5 Parameters / Input Shape & 261,830 params / (1, 12, 64) Shared Overlap Sensors / Conformal _ & 32 channels / _0....
* Reconstruction baselines fail catastrophically on worn machinery: USAD collapses to 0.2589 macro F1 (34.59% FQR), while TranAD (0.5792 F1) and Vanilla-AE (0.5801 F1) trigger 100.00% FQR across all worn benign windows.

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

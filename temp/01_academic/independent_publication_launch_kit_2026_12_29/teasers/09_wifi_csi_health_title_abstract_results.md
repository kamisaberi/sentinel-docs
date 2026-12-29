# #09: Sovereign Contactless Wi-Fi CSI Elderly Cyber-Health Monitoring: Same-Machine Empirical Benchmarking of RBF-HSIC Disentangled ONNX HyperNets and C++20 CBF Guards Against Deep SOTA Baselines

**Wave / Tier:** Wave 2 | **Tier A (Zero Dual-Use)**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Pervasive & Mobile Computing / IEEE JBHI (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Contactless Wi-Fi Channel State Information (CSI) provides a transformative modality for Ambient Assisted Living (AAL) and elderly fall forecasting without intrusive cameras or wearables. However, practical clinical adoption is hindered by privacy vulnerabilities (RF biometric inversion), severe false alarms under gradual frailty/humidity drift, adversarial RF jamming, and catastrophic Caregiver Copilot prompt injections. Extending our prior sovereign verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), this paper introduces Project #4: an isolated, same-machine empirical benchmark comparing Blackbox Sentinel against five deep learning CSI architectures (MLP-CSI, CNN-LSTM, ResNet-CSI, THAT-Transformer, and ViT-CSI) across two authentic physical corpora (Zenodo 25020011 64-subcarrier captures and HuggingFace aselya9185 multi-antenna activity trials). Operating strictly inside volatile RAM (vision-guard 16.01 ns ShmRing, 0.00 cloud egress) with nanosecond physical safety (motion-guard 12.83 ns C++20 CBF), Sentinel decouples DC carrier attenuation from dynamic Doppler motion via RBF-HSIC orthogonalization. Under isolated taskset -c 0 profiling, Sentinel reduces Benign Frailty-Drift False Quarantines from 98.24% down to 0.53% (0.9889 Clean F1, 0.9889 Drift F1), neutralizes narrowband RF jamming (0.9944 Jam F1 vs. 0.1669--0.5557 for baselines) and...

## Key Results & Empirical Highlights
* VisionGuard RAM-Only ShmRing: 16.0107 ns native (0.0 MB disk leak, 4/4 privacy/freeze/blinding traps vs. 13.55 MB Disk JSONL leak).
* MotionGuard C++20 Nagumo CBF: 12.8349 ns native (100.0% safe, 50.3% jerk reduction, 24306.5x faster than SciPy SLSQP).
* | Model | Clean F1 | Drift F1 | Drift FQR% | RF-Jam F1 | Replay F1 | Mean (us) | RSS (MB) |
* | MLP_CSI | 0.9993 | 0.7206 | 55.38% | 0.1669 | 0.0630 | 34.86 | 524.5 |
* | CNN_LSTM | 0.9999 | 0.2136 | 93.09% | 0.1679 | 0.0412 | 112.61 | 530.3 |
* | ResNet_CSI | 1.0000 | 0.5421 | 5.88% | 0.1669 | 0.0736 | 186.11 | 527.9 |

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

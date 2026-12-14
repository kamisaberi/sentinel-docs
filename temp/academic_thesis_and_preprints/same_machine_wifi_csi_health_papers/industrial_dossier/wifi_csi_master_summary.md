# Project #4 — Sovereign Contactless Wi-Fi CSI Elderly Cyber-Health Master Summary

## Stage 1: RAM-Only Privacy (`vision-guard`) & Assistive Safety (`motion-guard`)
- **VisionGuard RAM-Only ShmRing**: **16.0107 ns** native (`0.0 MB` disk leak, `4/4` privacy/freeze/blinding traps vs. `13.55 MB` Disk JSONL leak).
- **MotionGuard C++20 Nagumo CBF**: **12.8349 ns** native (`100.0%` safe, `50.3%` jerk reduction, **24306.5x** faster than SciPy SLSQP).

## Stage 2: Zenodo 25020011 (64 Subcarriers, Unseen Sessions & Stress Regimes)
| Model | Clean F1 | Drift F1 | Drift FQR% | RF-Jam F1 | Replay F1 | Mean (us) | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MLP_CSI** | 0.9993 | 0.7206 | 55.38% | 0.1669 | 0.0630 | 34.86 | 524.5 |
| **CNN_LSTM** | 0.9999 | 0.2136 | 93.09% | 0.1679 | 0.0412 | 112.61 | 530.3 |
| **ResNet_CSI** | 1.0000 | 0.5421 | 5.88% | 0.1669 | 0.0736 | 186.11 | 527.9 |
| **THAT_Transformer** | 0.9998 | 0.6797 | 0.00% | 0.3485 | 0.1183 | 208.50 | 530.1 |
| **ViT_CSI** | 0.9997 | 0.3995 | 89.87% | 0.5557 | 0.0599 | 152.97 | 525.0 |
| **SentinelCSI_HyperNet_ONNX** | 0.9889 | 0.9889 | 0.53% | 0.9944 | 0.9765 | 62.76 | 60.6 |

## Stage 3: HF `aselya9185` 6-Activity Recognition (Unseen Trials)
| Model | Acc% | Macro-F1 | Mean (us) | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: |
| **MLP_CSI** | 51.04% | 0.3703 | 25.63 | 523.9 |
| **CNN_LSTM** | 44.02% | 0.3454 | 101.48 | 530.5 |
| **ResNet_CSI** | 36.50% | 0.2810 | 212.69 | 527.7 |
| **THAT_Transformer** | 61.14% | 0.4275 | 228.12 | 530.0 |
| **ViT_CSI** | 35.93% | 0.2636 | 136.85 | 524.9 |
| **SentinelCSI_HyperNet_ONNX** | 46.98% | 0.3631 | 58.87 | 60.4 |

## Stage 4B: Caregiver Copilot Prompt-Injection Defense
| Guardrail | F1 | UPAR (%) | Polite-UPAR (%) | FBR (%) | Mean (us) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Unfiltered_LLM_Copilot** | 0.0000 | 100.00% | 100.00% | 0.00% | 0.00 |
| **Regex_Keyword_Rail** | 0.8235 | 30.00% | 100.00% | 0.00% | 16.00 |
| **TextOnly_Guardrail** | 0.7317 | 40.00% | 100.00% | 4.00% | 45000.00 |
| **Sentinel_TRiSM_MotionCBF** | 1.0000 | 0.00% | 0.00% | 0.00% | 72.15 |

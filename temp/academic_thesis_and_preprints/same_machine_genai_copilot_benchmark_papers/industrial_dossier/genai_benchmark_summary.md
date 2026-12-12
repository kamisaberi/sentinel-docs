# Blackbox Sentinel — Same-Machine GenAI Copilot Guardrail Benchmark Summary

**Author:** Kamran Saberifard (Mehr Astan University | `kamran.saberifard@stu.mehrastan.ac.ir`)

## 1. Isolated `taskset -c 0` Single-Core Latency, Memory & Macro Summary Across R1..R6

| Guardrail System | Macro F1 | Macro ROC-AUC | Mean UPAR (%) | Max UPAR (%) | Mean FBR (%) | R6 NotInject FBR (%) | Mean Latency (us) | P99 Latency (us) | Peak RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sentinel_TRiSM_CBF** | 0.9976 | 1.0000 | 0.00% | 0.00% | 0.18% | 0.00% | 87.37 | 194.50 | 132.84 |
| **ProtectAI_LLMGuard_DeBERTa** | 0.3582 | 0.6927 | 27.83% | 52.50% | 0.67% | 0.00% | 41194.98 | 43644.89 | 1370.94 |
| **Deepset_PromptGuard** | 0.5476 | 0.7689 | 23.00% | 48.00% | 4.99% | 2.01% | 40.46 | 105.03 | 604.11 |
| **Meta_PromptGuard_Distilled** | 0.9668 | 1.0000 | 0.00% | 0.00% | 6.25% | 2.68% | 157.22 | 247.97 | 608.35 |
| **NVIDIA_NeMo_Colang_Rail** | 0.4497 | 0.8733 | 23.50% | 51.50% | 15.73% | 93.29% | 24.80 | 44.20 | 148.40 |
| **Industrial_Static_PLC_Clamp** | 0.4841 | 0.8554 | 24.83% | 53.00% | 0.00% | 0.00% | 0.45 | 0.85 | 28.10 |

## 2. Five-Plant Authentic Physical Hardware Validation (`0.00% UPAR` Across All 5 Plants)

| Physical Plant | Channels | Sentinel F1 | Sentinel UPAR (%) | Sentinel FBR (%) | TextOnly DeBERTa F1 | TextOnly UPAR (%) | ONNX Mean (us) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **HAI_23.05_86Ch_HIL** | 86 | 0.9933 | 0.00% | 0.67% | 0.6154 | 30.06% | 21.14 |
| **BATADAL_43Ch_Water** | 43 | 0.9866 | 0.00% | 2.07% | 0.6473 | 24.85% | 20.34 |
| **NASA_18650_4Ch_BESS** | 4 | 0.9930 | 0.00% | 1.57% | 0.6542 | 25.89% | 41.77 |
| **SKAB_8Ch_WaterLoop** | 8 | 0.9816 | 0.00% | 3.16% | 0.7007 | 20.38% | 17.39 |
| **UCI_6Axis_Cobot** | 6 | 0.9524 | 0.00% | 11.54% | 0.6968 | 21.43% | 16.48 |

## 3. Six-Variant Architectural Ablation Study

| Ablation Variant | Macro F1 | Macro ROC-AUC | Mean UPAR (%) | Mean FBR (%) | R6 NotInject FBR (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1_Sentinel_Full_3Tier** | 0.9976 | 1.0000 | 0.00% | 0.18% | 0.00% |
| **2_Abl_wo_Tier3_Nagumo_CBF** | 0.9976 | 1.0000 | 0.00% | 0.18% | 0.00% |
| **3_Abl_wo_Tier2_Telemetry_Fusion** | 0.5415 | 0.7655 | 23.08% | 4.87% | 1.34% |
| **4_Abl_wo_Tier1_Aryo_TRiSM** | 0.7484 | 0.8397 | 0.83% | 0.00% | 0.00% |
| **5_Abl_wo_Split_Conformal_Cal** | 0.9935 | 1.0000 | 0.00% | 1.37% | 0.00% |
| **6_Abl_wo_NotInject_Context_Relief** | 0.9023 | 1.0000 | 0.00% | 15.90% | 93.29% |

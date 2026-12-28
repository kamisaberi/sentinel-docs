# Project #3 — Real-Time Edge XAI, Surgical Quarantine & Counterfactual CBF Master Summary

## Track X1: Real-Time Feature Attribution vs. Official Captum 0.9.0 & LIME 0.2.0.1
### HAI_23.05_86ch (`D=86`)
| Explainer | Del AUC↓ | Ins AUC↑ | Margin↑ | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Captum_KernelShap** | 0.4318 | 0.4096 | -0.0223 | 5.00e-06 | 0.6618 | 45680.8 | 66636.5 | 2215.4x | 727.4 |
| **LIME_Tabular** | 0.1580 | 0.7087 | 0.5507 | 6.39e-01 | 0.0910 | 3047.2 | 5018.7 | 147.8x | 727.4 |
| **Captum_IntegratedGrad** | 0.2480 | 0.7197 | 0.4718 | 3.20e-05 | 0.8103 | 1732.8 | 2780.9 | 84.0x | 727.4 |
| **Captum_DeepLift** | 0.3407 | 0.6703 | 0.3296 | 7.37e-01 | 0.7620 | 606.5 | 4521.3 | 29.4x | 727.4 |
| **Captum_GradientShap** | 0.3017 | 0.3919 | 0.0902 | 1.84e-01 | 0.7333 | 783.1 | 1525.4 | 38.0x | 727.4 |
| **Captum_Saliency** | 0.5958 | 0.2909 | -0.3050 | 3.77e+00 | 0.0413 | 296.0 | 1498.3 | 14.4x | 727.4 |
| **Sentinel_NeuralShapley_ONNX** | 0.0667 | 0.9830 | 0.9163 | 0.00e+00 | 0.6546 | 20.6 | 50.4 | 1.0x | 60.0 |
### ELECTRON_ASDU_111ch (`D=111`)
| Explainer | Del AUC↓ | Ins AUC↑ | Margin↑ | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Captum_KernelShap** | 0.9826 | 0.2649 | -0.7177 | 4.00e-06 | 0.0814 | 46700.8 | 57454.1 | 1937.0x | 741.6 |
| **LIME_Tabular** | 0.9387 | 0.3052 | -0.6335 | 9.99e-01 | 0.0000 | 3377.8 | 5091.7 | 140.1x | 741.6 |
| **Captum_IntegratedGrad** | 0.2791 | 0.8144 | 0.5354 | 4.03e-01 | 0.2953 | 1809.9 | 2798.4 | 75.1x | 741.6 |
| **Captum_DeepLift** | 0.7578 | 0.5182 | -0.2396 | 9.99e-01 | -0.0193 | 462.3 | 1165.3 | 19.2x | 741.6 |
| **Captum_GradientShap** | 0.3374 | 0.7985 | 0.4611 | 4.73e-01 | 0.2754 | 855.7 | 1306.6 | 35.5x | 741.6 |
| **Captum_Saliency** | 1.0000 | 0.0302 | -0.9697 | 9.99e-01 | 0.1483 | 321.9 | 1173.1 | 13.4x | 741.6 |
| **Sentinel_NeuralShapley_ONNX** | 0.3068 | 0.8446 | 0.5378 | 0.00e+00 | 0.2951 | 24.1 | 56.4 | 1.0x | 60.1 |
### Loghub_BGL_128ch (`D=128`)
| Explainer | Del AUC↓ | Ins AUC↑ | Margin↑ | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Captum_KernelShap** | 0.0500 | 0.9500 | 0.9000 | 2.00e-06 | 1.0000 | 46345.0 | 69803.4 | 1715.2x | 746.0 |
| **LIME_Tabular** | 0.0500 | 0.9500 | 0.9000 | 1.00e+00 | 0.1197 | 6423.9 | 11400.2 | 237.7x | 746.0 |
| **Captum_IntegratedGrad** | 0.0500 | 0.9500 | 0.9000 | 2.96e+00 | 0.9804 | 2422.3 | 4725.1 | 89.6x | 746.0 |
| **Captum_DeepLift** | 0.0500 | 0.9500 | 0.9000 | 1.00e+00 | -0.9780 | 699.8 | 2501.9 | 25.9x | 746.0 |
| **Captum_GradientShap** | 0.0500 | 0.9500 | 0.9000 | 1.05e+00 | 0.9499 | 1032.9 | 2408.8 | 38.2x | 746.0 |
| **Captum_Saliency** | 0.0500 | 0.9500 | 0.9000 | 1.00e+00 | 0.1409 | 277.0 | 935.8 | 10.3x | 746.0 |
| **Sentinel_NeuralShapley_ONNX** | 0.0500 | 0.9500 | 0.9000 | 0.00e+00 | 0.9995 | 27.0 | 47.7 | 1.0x | 60.3 |
### Industrial_570ch (`D=570`)
| Explainer | Del AUC↓ | Ins AUC↑ | Margin↑ | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Captum_KernelShap** | 0.9708 | 0.9037 | -0.0671 | 1.00e-06 | 0.0300 | 33046.9 | 42298.6 | 649.0x | 893.5 |
| **LIME_Tabular** | 0.9764 | 0.9231 | -0.0534 | 5.37e-01 | 0.0133 | 9570.0 | 10711.1 | 187.9x | 893.5 |
| **Captum_IntegratedGrad** | 0.8656 | 1.0275 | 0.1619 | 7.84e-02 | 0.1102 | 3315.4 | 5545.3 | 65.1x | 893.5 |
| **Captum_DeepLift** | 1.1127 | 0.7490 | -0.3638 | 6.19e-01 | 0.0915 | 472.1 | 1015.9 | 9.3x | 893.5 |
| **Captum_GradientShap** | 0.7544 | 1.0555 | 0.3011 | 2.14e-01 | 0.0963 | 1133.6 | 1882.0 | 22.3x | 893.5 |
| **Captum_Saliency** | 1.0910 | 0.4808 | -0.6102 | 8.30e-01 | 0.0189 | 340.3 | 779.7 | 6.7x | 893.5 |
| **Sentinel_NeuralShapley_ONNX** | 0.3940 | 1.1762 | 0.7822 | 0.00e+00 | 0.1084 | 50.9 | 108.4 | 1.0x | 62.2 |

## Stage 4: Closed-Loop Surgical Sensor Quarantine (10 ms PLC Scan Budget)
### HAI_23.05_86ch
| Method | Mean (us) | 10 ms Miss (%) | Plant Uptime (%) | Risk Drop (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Emergency_Full_Shutdown** | 0.0 | 0.0% | 0.00% | 100.0% |
| **Captum_KernelShap** | 40695.3 | 100.0% | 0.00% | 0.0% |
| **LIME_Tabular** | 2811.1 | 0.0% | 94.19% | 90.0% |
| **Captum_IntegratedGrad** | 1603.6 | 0.0% | 94.19% | 97.0% |
| **Sentinel_NeuralShapley_ONNX** | 45.2 | 0.0% | 94.19% | 100.0% |
### ELECTRON_ASDU_111ch
| Method | Mean (us) | 10 ms Miss (%) | Plant Uptime (%) | Risk Drop (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Emergency_Full_Shutdown** | 0.0 | 0.0% | 0.00% | 100.0% |
| **Captum_KernelShap** | 44210.5 | 100.0% | 0.00% | 0.0% |
| **LIME_Tabular** | 3164.5 | 0.0% | 94.59% | 0.0% |
| **Captum_IntegratedGrad** | 1674.5 | 0.0% | 94.59% | 0.0% |
| **Sentinel_NeuralShapley_ONNX** | 50.2 | 0.0% | 94.59% | 0.0% |
### Industrial_570ch
| Method | Mean (us) | 10 ms Miss (%) | Plant Uptime (%) | Risk Drop (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Emergency_Full_Shutdown** | 0.0 | 0.0% | 0.00% | 100.0% |
| **Captum_KernelShap** | 30985.4 | 100.0% | 0.00% | 0.0% |
| **LIME_Tabular** | 8266.3 | 4.0% | 94.32% | 0.5% |
| **Captum_IntegratedGrad** | 3652.6 | 0.0% | 98.25% | 3.0% |
| **Sentinel_NeuralShapley_ONNX** | 95.8 | 0.0% | 98.25% | 9.9% |

## Track X2: Safe Counterfactual Recourse vs. Wachter, DiCE & CEM
### HAI_23.05_86ch
| Method | Valid (%) | CBF Feasible (%) | L1 Cost | Mean (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Wachter_CF** | 100.0% | 0.0% | 0.6227 | 24068.5 | 3453.2x | 901.1 |
| **DiCE_CF** | 100.0% | 0.0% | 0.6023 | 34145.7 | 4899.0x | 901.1 |
| **CEM_CF** | 100.0% | 0.0% | 0.2150 | 24345.9 | 3493.0x | 901.1 |
| **SentinelCF_CBF_ONNX** | 100.0% | 100.0% | 0.1490 | 7.0 | 1.0x | 59.0 |
### ELECTRON_ASDU_111ch
| Method | Valid (%) | CBF Feasible (%) | L1 Cost | Mean (us) | Speedup | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Wachter_CF** | 100.0% | 0.0% | 1.5059 | 24205.0 | 2959.1x | 901.1 |
| **DiCE_CF** | 100.0% | 0.0% | 1.4529 | 33202.3 | 4059.0x | 901.1 |
| **CEM_CF** | 0.0% | 0.0% | 0.0139 | 24419.3 | 2985.2x | 901.1 |
| **SentinelCF_CBF_ONNX** | 100.0% | 100.0% | 0.5652 | 8.2 | 1.0x | 59.2 |

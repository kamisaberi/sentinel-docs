# Paper B Expanded v2 Master Summary - Calibrated 100-Pillar Real-Dataset L3 ONNX Suite

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Updated:** December 27, 2026  
**Model Store:** `~/.sentinel/models/calibrated_real_v2/` (legacy `~/.sentinel/models/calibrated/` preserved untouched)

## Stage 0-1 Headline Metrics (Verbatim)
* **Pillars Verified:** `100 / 100` PASS (`0` FAIL, `100` valid metrics, `962600` B total ONNX, `68.37 s` wall time, `1169.0 MB` peak RSS)
* **Maturity Accounting:** `L3-EMPIRICAL = 31`, `L3-DOMAIN-PROXY = 69` (`11` legacy filename mismatches documented; `L4` formal solvers absent locally)
* **Datasets:** `11` verified real public benchmarks (including ESA OPSSAT-AD and boolean-fixed NASA MSL); gated SWaT/WADI excluded honestly.
* **AUROC & Calibration:** raw RMSE mean `0.76065`, calibrated mean `0.75729` (median `0.84141`), empirical-only `0.79149`, proxy-only `0.74193`, mean PR-AUC `0.60994`, mean F1 `0.60638`, mean ECE `0.23909 -> 0.07102`.
* **Unconstrained Negative-Slope Platt Flips:** `15` pillars (analyzed in Stage 5a).

## Stage 5a: Live Theorem 1 Wald Sign-Consistency Guard
* **Rule:** `accept w < 0 iff wald_z < -1.96 AND n1_cal >= 100`

| Pillar | Dataset | n1_cal | Wald z | Allow Flip | Unguarded AUROC | Guarded AUROC | Delta |
| :--- | :--- | ---: | ---: | :---: | ---: | ---: | ---: |
| P01 | `bgl_128ch` | 2493 | -12.04 | Yes | 0.9762 | 0.9762 | +0.0000 |
| P05 | `bgl_128ch` | 2493 | -24.27 | Yes | 0.3936 | 0.3936 | +0.0000 |
| P09 | `bgl_128ch` | 2493 | -24.04 | Yes | 0.3936 | 0.3936 | +0.0000 |
| P10 | `bgl_128ch` | 2493 | -11.92 | Yes | 0.9762 | 0.9762 | +0.0000 |
| P34 | `hai_86ch` | 34 | -0.63 | No | 0.3848 | 0.6152 | +0.2305 |
| P43 | `bgl_128ch` | 2493 | -10.77 | Yes | 0.8206 | 0.8206 | +0.0000 |
| P45 | `bgl_128ch` | 2493 | -19.25 | Yes | 0.3958 | 0.3958 | +0.0000 |
| P52 | `hai_86ch` | 34 | -1.07 | No | 0.3808 | 0.6192 | +0.2384 |
| P55 | `hai_86ch` | 34 | -0.91 | No | 0.2838 | 0.7162 | +0.4324 |
| P64 | `hai_86ch` | 34 | -1.65 | No | 0.3471 | 0.6529 | +0.3057 |
| P70 | `bgl_128ch` | 2493 | -8.19 | Yes | 0.4696 | 0.4696 | +0.0000 |
| P73 | `bgl_128ch` | 2493 | -9.15 | Yes | 0.4724 | 0.4724 | +0.0000 |
| P76 | `hai_86ch` | 34 | -1.02 | No | 0.3025 | 0.6975 | +0.3950 |
| P94 | `hai_86ch` | 34 | -0.33 | No | 0.2308 | 0.7692 | +0.5384 |
| P97 | `bgl_128ch` | 2493 | -1.01 | No | 0.5031 | 0.4969 | -0.0062 |

## Stage 5b: Causal Temporal Rolling-Window NASA MSL Ablation (No Point-Adjust)

| Window | AUROC | PR-AUC | F1 | FPR@95%TPR | Cal Thr (RMSE) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| W=1 | 0.5102 | 0.1311 | 0.1562 | 0.9672 | 0.0166 |
| W=8 | 0.4647 | 0.1265 | 0.1715 | 0.9888 | 0.0156 |
| W=16 | 0.4482 | 0.1329 | 0.1596 | 0.9606 | 0.0215 |
| W=32 | 0.3817 | 0.1463 | 0.1408 | 0.9827 | 0.0237 |

## Stage 6: Extended World ML Baselines (AUROC, Batch-1 p50 us, Serialized KB)

| Pillar | Dataset | L3-AE ORT | OneClassSVM | LOF (novelty) | IsolationForest | PCA-RE | HGBDT (sup.) | RF (sup.) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P02 | `batadal` | 0.8452 (3.5us/9.4K) | 0.7808 (83.8us/31.9K) | 0.8025 (3049.7us/317.1K) | 0.6825 (3471.1us/2269.3K) | 0.8223 (71.7us/2.2K) | n/a | n/a |
| P04 | `beth_ebpf` | 0.8462 (3.5us/9.4K) | 0.7905 (79.7us/33.5K) | 0.8561 (3357.1us/317.1K) | 0.7563 (3408.7us/1120.5K) | 0.8593 (68.5us/2.2K) | 0.5027 (978.4us/168.7K) | 0.8174 (3104.2us/331.9K) |
| P25 | `wifi_csi_64` | nan* (3.8us/9.4K) | nan* (75.8us/23.8K) | nan* (3113.0us/317.1K) | nan* (3432.6us/1456.4K) | nan* (70.0us/2.2K) | nan* (1154.8us/426.4K) | nan* (3135.1us/990.2K) |
| P40 | `opssat_ad` | 0.9582 (3.5us/9.4K) | 0.8896 (78.0us/20.4K) | 0.9685 (3491.4us/202.1K) | 0.7906 (3385.1us/1394.1K) | 0.9714 (67.8us/2.2K) | 0.9946 (1000.2us/305.1K) | 0.9915 (3206.0us/1173.8K) |
| P50 | `genai_coupled` | 0.8416 (3.4us/9.4K) | 0.6715 (77.9us/32.1K) | 0.8061 (3211.6us/317.1K) | 0.8086 (3440.4us/1481.0K) | 0.8243 (70.0us/2.2K) | 0.8786 (1325.8us/375.9K) | 0.8867 (3202.1us/4632.2K) |
| P60 | `hai_86ch` | 0.8859 (3.6us/9.4K) | 0.9290 (80.1us/34.2K) | 0.9259 (3100.7us/317.1K) | 0.8255 (3431.9us/2074.8K) | 0.8172 (67.8us/2.2K) | 0.7027 (1456.7us/417.9K) | 0.9327 (3102.6us/1700.4K) |
| P71 | `hdfs_v1` | 0.9879 (3.5us/9.4K) | 0.9420 (77.7us/31.4K) | 0.9655 (3092.7us/317.1K) | 0.9283 (3357.6us/1922.2K) | 0.9613 (67.9us/2.2K) | 1.0000 (1553.5us/365.4K) | 1.0000 (3125.4us/997.7K) |

*Note: `P25` (`wifi_csi_64`) contiguous 2,500-row prefix contained a single class (`nan*`); full-split Stage 4 AUROC was `0.9995` (AE) vs. `0.5501` (IFo) and `0.6867` (PCA).

## Sealed 7-Venue Publication Manifest

| Venue | Exit | Bib | Pages | Size (KB) | Overfull >10pt (max) |
| :--- | :---: | :---: | ---: | ---: | :---: |
| `elsevier/` | 0 | 0 | 10 | 259.1 | 0 (0.0pt) |
| `ieee/` | 0 | 0 | 8 | 327.3 | 0 (0.0pt) |
| `acm/` | 0 | 0 | 8 | 514.8 | 0 (0.0pt) |
| `usenix/` | 0 | 0 | 10 | 225.7 | 0 (0.0pt) |
| `mdpi/` | 0 | 0 | 13 | 258.2 | 0 (0.0pt) |
| `springer/` | 0 | 0 | 16 | 447.2 | 0 (0.0pt) |
| `industrial_dossier/` | 0 | 0 | 9 | 349.4 | 0 (0.0pt) |

## Included Stage JSON Ledgers
1. `stage0_pillar_and_dataset_ledger.json`
2. `stage1_l3_onnx_training_and_calibration.json`
3. `stage2_stress_drift_and_adversarial.json`
4. `stage3_ablation_l2_only_vs_l2_plus_l3.json`
5. `stage4_external_world_baselines.json`
6. `stage5_monotone_platt_and_window_ablation.json`
7. `stage6_extended_world_ml_baselines.json`

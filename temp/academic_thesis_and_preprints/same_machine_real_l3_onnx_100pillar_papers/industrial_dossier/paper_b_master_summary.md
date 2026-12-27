# Paper B Master Summary — Calibrated 100-Pillar Real-Dataset L3 ONNX Suite

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Date:** December 27, 2026  
**Model Output Store:** `~/.sentinel/models/calibrated_real_v2/` (legacy `~/.sentinel/models/calibrated/` preserved untouched)

## Sealed Headline Metrics (`stage0..stage4` Verbatim)
* **Pillars Verified:** `100 / 100` PASS (`0` FAIL, `100` valid metrics, `962,600` B total ONNX, `68.37 s` wall time, `1,169.0 MB` peak RSS)
* **Maturity Accounting:** `L3-EMPIRICAL = 31`, `L3-DOMAIN-PROXY = 69` (`11` legacy ID mismatches documented)
* **Cross-Runtime Parity:** `max |ORT - OpenVINO CPU| <= 1.07e-6` across all `100 / 100` models
* **AUROC & Calibration:** Raw RMSE mean `0.76065`, calibrated mean `0.75729` (median `0.84141`), empirical-only `0.79149`, proxy-only `0.74193`, mean PR-AUC `0.60994`, mean F1 `0.60638`, mean ECE **`0.23909 -> 0.07102` (`3.37x` reduction)**
* **New Aerospace Benchmark:** ESA OPSSAT-AD (`doi:10.5281/zenodo.12588359`, CC-BY-4.0) mean **`0.94442 [0.93193, 0.96035]`**
* **Fixed Rover Benchmark:** NASA MSL (boolean labels fixed, 7,766 anomalies) mean **`0.61153 [0.58775, 0.63190]`**
* **Latency Finding:** ORT CPU p50 `4.81–20.35 us` vs. OpenVINO CPU p50 `16.49–53.53 us` (`3.0x–3.8x` faster for tiny `[1,32]` batch-1 graphs)
* **Key Discovery:** Unconstrained Platt scaling yielded `neg_slope_cal = 15`: rescuing sparse `bgl_128ch` (`P01`: `0.0238 -> 0.9762`) while inverting ultra-rare `hai_86ch` (`n1_cal = 34`, `0.425%`, `P94`: `0.7692 -> 0.2308`), motivating Theorem 1's finite-sample sign-consistency guard.

## Included Stage JSON Ledgers
1. `stage0_pillar_and_dataset_ledger.json`
2. `stage1_l3_onnx_training_and_calibration.json`
3. `stage2_stress_drift_and_adversarial.json`
4. `stage3_ablation_l2_only_vs_l2_plus_l3.json`
5. `stage4_external_world_baselines.json`

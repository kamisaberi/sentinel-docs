# Blackbox Sentinel — Same-Machine Wire OT & Semantic-Physics Benchmark (Track A)

## 1. 4SICS Geek Lounge Hardware Rack (`246137` packets, `24.52 MB`)

| Engine | Cores | Throughput (kpps) | Throughput (Mbps) | Mean Latency | P99 Latency | Peak Memory (MB) | Flagged / Alerts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Suricata 8.0.3 (ET Open)** | 1 | 18.12 | 14.4 | — | — | 683.96 | 2481 alerts |
| **Suricata 8.0.3 (ET Open)** | 4 | 19.55 | 15.6 | — | — | 710.82 | 2481 alerts |
| **Zeek (Docker 1-Core)** | 1 | 128.67 | 102.5 | — | — | 239.7 | 0 notices |
| **Kitsune (NDSS '18)** | 1 | 10.51 | — | 95.16 us | 261.13 us | 520.7 | 0.22% |
| **Sentinel ONNX (`xInfer-Wire`)** | 1 | 114.21 | — | 8.76 us | 31.24 us | 57.14 | 0.08% |
| **Sentinel C++20 (`libics_guard.so`)** | 1 | 1826.5 | — | 547.5 ns | — | In-Process | Zero-Alloc |

## 2. Semantic-Physics Blind-Spot Audit (Protocol Syntax vs. Physical Safety)

| Engine | Benign FPR (%) | Malformed / Illegal FC Catch (%) | RFC-Compliant Unsafe Physics Catch (%) |
| :--- | :---: | :---: | :---: |
| **Suricata 8.0.3** | 32.58% | 0.0% | 16.67% |
| **Zeek (Built-In ICS)** | 0.0% | 100.0% | 0.0% |
| **Kitsune (NDSS '18)** | 6.82% | 0.0% | 0.0% |
| **Blackbox Sentinel (C++20 + ONNX)** | 1.52% | 100.0% | 100.0% |

## 3. ELECTRON IEC-104 Raw Packet-Header Evaluation

| Scenario | Engine | Point-F1 | Event-F1 | PR-AUC | ROC-AUC | Benign FPR (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| ELECTRON_c_ci_na_1 | **Suricata 8.0.3** | 0.1327 | 0.1452 | 0.9169 | 0.5482 | 0.00% |
| ELECTRON_c_ci_na_1 | **Kitsune** | 0.0000 | 0.0000 | 0.9001 | 0.5225 | 0.00% |
| ELECTRON_c_ci_na_1 | **Sentinel** | 0.0055 | 0.0252 | 0.8900 | 0.4797 | 0.00% |
| ELECTRON_mitm_drop | **Suricata 8.0.3** | 0.0000 | 0.0000 | 0.6513 | 0.3859 | 33.22% |
| ELECTRON_mitm_drop | **Kitsune** | 0.0000 | 0.0000 | 0.5871 | 0.2174 | 4.86% |
| ELECTRON_mitm_drop | **Sentinel** | 0.0000 | 0.0000 | 0.5929 | 0.2378 | 51.02% |

## 4. ELECTRON IEC-104 77-Feature Behavioral Flow Evaluation (Test = Unseen `attacker3`)

| Scenario | Regime | Model | Point-F1 | PR-AUC | ROC-AUC | Benign FPR (%) | Mean (us) | P99 (us) | RSS (MB) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ELECTRON_c_ci_na_1_Flow | Unsup Zero-Day | **Kitsune_Flow** | 0.2097 | 0.8977 | 0.5275 | 8.84% | 88.51 | 148.88 | 521.0 |
| ELECTRON_c_ci_na_1_Flow | Unsup Zero-Day | **USAD_Flow** | 0.2154 | 0.8948 | 0.5190 | 9.14% | 61.81 | 163.74 | 519.7 |
| ELECTRON_c_ci_na_1_Flow | Unsup Zero-Day | **Sentinel_Unsup_ONNX** | 0.2170 | 0.8989 | 0.5260 | 9.24% | 11.21 | 56.52 | 57.4 |
| ELECTRON_c_ci_na_1_Flow | Cross-Capture Sup | **MLP_Flow** | 0.2453 | 0.8958 | 0.5083 | 10.48% | 24.93 | 142.16 | 518.6 |
| ELECTRON_c_ci_na_1_Flow | Cross-Capture Sup | **ResNet1D_Flow** | 0.1990 | 0.8983 | 0.5208 | 8.09% | 45.88 | 116.62 | 522.8 |
| ELECTRON_c_ci_na_1_Flow | Cross-Capture Sup | **Sentinel_Flow_ONNX** | 0.2478 | 0.8966 | 0.5105 | 10.43% | 8.62 | 16.21 | 57.2 |
| ELECTRON_mitm_drop_Flow | Unsup Zero-Day | **Kitsune_Flow** | 0.0732 | 0.6379 | 0.2442 | 3.60% | 98.66 | 316.61 | 521.3 |
| ELECTRON_mitm_drop_Flow | Unsup Zero-Day | **USAD_Flow** | 0.0000 | 0.6118 | 0.2488 | 7.85% | 61.28 | 166.14 | 519.9 |
| ELECTRON_mitm_drop_Flow | Unsup Zero-Day | **Sentinel_Unsup_ONNX** | 0.0351 | 0.6209 | 0.2522 | 2.94% | 11.11 | 51.09 | 57.4 |
| ELECTRON_mitm_drop_Flow | Cross-Capture Sup | **MLP_Flow** | 0.1806 | 0.8903 | 0.7968 | 4.49% | 17.55 | 24.59 | 518.5 |
| ELECTRON_mitm_drop_Flow | Cross-Capture Sup | **ResNet1D_Flow** | 0.1419 | 0.8923 | 0.7999 | 3.06% | 49.04 | 156.81 | 522.9 |
| ELECTRON_mitm_drop_Flow | Cross-Capture Sup | **Sentinel_Flow_ONNX** | 0.1787 | 0.8899 | 0.7964 | 4.49% | 8.27 | 29.21 | 57.2 |

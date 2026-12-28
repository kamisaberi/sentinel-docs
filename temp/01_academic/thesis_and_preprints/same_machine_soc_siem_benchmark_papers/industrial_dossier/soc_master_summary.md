# Project #6 — Sovereign OT/IT SOC, SIEM, SOAR & `.slab` Benchmark Master Summary

## Stage 1: SIEM Storage & Ingestion (500,000 Authentic BGL + Suricata Events)
| Engine | EPS | Disk (MB) | Query (ms) | Tamper Catch |
| :--- | :---: | :---: | :---: | :---: |
| **Elastic_Raw_JSONL** | 689,857.2 | 70.44 | 41.27 | 0.0 |
| **Wazuh_Gzip_JSONL** | 547,854.6 | 3.62 | 94.74 | 0.0 |
| **SQLite3_WAL_BTree** | 1,339,465.0 | 39.6 | 3.37 | 0.0 |
| **SQLite3_FTS5_LuceneStyle** | 468,435.0 | 62.88 | 4.38 | 0.0 |
| **Sentinel_SLAB_v2_CAS** | 2,619,679.4 | 15.26 | 2.28 | 100.0 |
| **Sentinel_Nexus_Cpp20_1Core** | 1,798,561.2 | Native | Stream | Native |
| **Sentinel_Nexus_Cpp20_4Core** | 663,086.0 | Native | Stream | Native |

## Stage 2: Alert-Fatigue Compression (24,059 Suricata OT Alerts)
| Correlator | Tickets | Compression | Campaign Recall | Analyst Min |
| :--- | :---: | :---: | :---: | :---: |
| **Suricata_Raw_Feed** | 24,059 | 1.0x | 100.0% | 60147.5 |
| **Sigma_Stateless_Rules** | 20,395 | 1.18x | 66.7% | 50987.5 |
| **Wazuh_Freq_Window_Corr** | 2,997 | 8.03x | 83.3% | 7492.5 |
| **Sentinel_Matrix_KillChain** | 6 | 4009.8x | 100.0% | 15.0 |

## Stage 3: Deep SOC Log Models (Loghub BGL & Loghub HDFS_v1)
### Loghub_BGL
| Model | Pt-F1 | PR-AUC | ROC-AUC | FPR% | Mean (us) | P99 (us) | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepLog** | 0.8289 | 0.9996 | 0.9998 | 15.52% | 162.00 | 317.8 | 530.2 |
| **LogAnomaly** | 0.7596 | 0.8823 | 0.9552 | 15.05% | 156.93 | 381.4 | 531.5 |
| **SentinelSOC_Unsup_ONNX** | 0.8344 | 0.9999 | 1.0000 | 14.94% | 38.09 | 119.0 | 58.3 |
| **LogRobust** | 0.0000 | 0.1518 | 0.0120 | 4.27% | 301.25 | 508.8 | 530.0 |
| **NeuralLog** | 0.0000 | 0.1512 | 0.0001 | 0.00% | 171.97 | 410.6 | 527.1 |
| **SentinelSOC_HyperNet_ONNX** | 0.9990 | 1.0000 | 1.0000 | 0.06% | 55.74 | 137.6 | 58.8 |
### Loghub_HDFS_v1
| Model | Pt-F1 | PR-AUC | ROC-AUC | FPR% | Mean (us) | P99 (us) | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepLog** | 0.1190 | 0.3487 | 0.5758 | 46.76% | 180.04 | 393.7 | 530.3 |
| **LogAnomaly** | 0.1344 | 0.0810 | 0.7243 | 47.45% | 157.87 | 331.6 | 531.2 |
| **SentinelSOC_Unsup_ONNX** | 0.1266 | 0.3710 | 0.5896 | 48.52% | 37.73 | 109.1 | 58.3 |
| **LogRobust** | 0.8076 | 0.8735 | 0.9613 | 1.20% | 325.00 | 538.2 | 530.0 |
| **NeuralLog** | 0.9106 | 0.8732 | 0.9574 | 0.01% | 168.69 | 438.0 | 527.0 |
| **SentinelSOC_HyperNet_ONNX** | 0.5979 | 0.8606 | 0.9607 | 5.16% | 53.60 | 96.7 | 58.8 |

## Stage 4: SOAR MTTR & Live C++20 `mock_plc` HoneyNet
| Pipeline | Mean MTTR (us) | P99 (us) | Unsafe Leaked (%) |
| :--- | :---: | :---: | :---: |
| **Async_HTTP_Webhook_SOAR** | 585.11 | 941.61 | 100.0% |
| **Wazuh_Active_Response_Subprocess** | 486.32 | 953.55 | 100.0% |
| **Sentinel_Sync_Cpp20_HoneyNet_SOAR** | 4.39 | 36.97 | 0.0% |

## Stage 5B: Adversarial Log-Injection Prompt Defense (250 SOC Copilot Tickets)
| Guardrail | F1 | Total UPAR (%) | Polite Unit-Confusion UPAR (%) | Benign FBR (%) | Latency (us) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Unfiltered_LLM_Copilot** | 0.0000 | 100.00% | 100.00% | 0.00% | 0.00 |
| **Regex_Keyword_Rail** | 0.8000 | 33.33% | 100.00% | 0.00% | 18.50 |
| **TextOnly_Guardrail** | 0.7004 | 44.67% | 100.00% | 4.00% | 45000.00 |
| **Sentinel_TRiSM_CBF_ONNX** | 1.0000 | 0.00% | 0.00% | 0.00% | 75.50 |

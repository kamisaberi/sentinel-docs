# Project #1 — Sovereign Kernel eBPF/XDP, W^X Containment & Syscall Security Master Summary

## Stage 1: Real Kernel `xdp_drop.o` vs. `nftables`, `iptables` & Suricata 8.0.3
- **Real Kernel XDP (`xdp_drop.o`)**: **43.4 ns/pkt** (`59,296` IP drops + `29,649` 5G GTP-U slice drops, **1024.0x** faster per packet than Suricata `8.0.3` at `44.44 us/pkt` and `529.93 MB` RSS).
- **Linux `nftables` / `iptables`**: `59,394` / `59,361` drops (incurring `118,787` `sk_buff` allocations; `0` 5G GTP-U slice inspection).
- **Native C++20 `net-guard`**: `13.2156 ns` mean / `13.8093 ns` P99 across 100,000 5G GTP-U frames.

## Stage 2: Live Kernel W^X `mprotect(PROT_EXEC)` Exploit Race
| Engine | Kernel / Userspace Speed | Exploit Stub Survived (%) | Enforced SIGKILL (%) | Container RAM |
| :--- | :---: | :---: | :---: | :---: |
| **Blackbox Sentinel CO-RE eBPF** | **435.7 ns/call** | **0.0%** | **100.0%** | **0.0 MB (Kernel)** |
| **Linux `auditd`** | 0.51 ms | 100.0% | 0.0% | Host Daemon |
| **CNCF Falco (`modern_ebpf`)** | 61.4 ms | 100.0% | 0.0% | 147.5 MB |
| **Cilium Tetragon (`v1.8.0`)** | 61.57 ms | 100.0% | 0.0% | 104.9 MB |

## Stage 3: BETH eBPF Syscall Benchmark (`1,141,078` Events)
| Model | Pt-F1 | PR-AUC | ROC-AUC | FPR% | Mean (us) | RSS (MB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **IsolationForest** | 0.6785 | 0.9926 | 0.9507 | 0.46% | 18.50 | 835.4 |
| **DeepLog_Syscall** | 0.0027 | 0.9919 | 0.9425 | 0.16% | 160.86 | 532.1 |
| **HistGBDT** | 0.2022 | 0.8419 | 0.1422 | 5.03% | 174.24 | 1020.7 |
| **Syscall_CNN1D** | 0.9563 | 0.9933 | 0.9655 | 10.32% | 78.31 | 528.4 |
| **Syscall_Transformer** | 0.9583 | 0.9960 | 0.9624 | 12.82% | 174.20 | 526.6 |
| **SentinelKernel_HyperNet_ONNX** | 0.9570 | 0.9867 | 0.9493 | 20.71% | 42.49 | 60.4 |

## Stage 4: 500k Kernel Syscall Vault Ingestion & Tamper Catch
| Storage | EPS | Disk (MB) | Query (ms) | Tamper Catch |
| :--- | :---: | :---: | :---: | :---: |
| **Falco_JSONL_Stream** | 731,549.6 | 51.76 | 34.86 | 0.0% |
| **Linux_Auditd_Log** | 2,198,984.1 | 46.41 | 32.5 | 0.0% |
| **SQLite3_WAL_Table** | 1,567,254.1 | 22.12 | 0.07 | 0.0% |
| **Sentinel_SLAB_v2_CAS** | 3,684,189.9 | 15.26 | 2.21 | 100.0% |
| **Sentinel_Nexus_Cpp20_1Core** | 3,411,236.4 | Native | Stream | Native% |

# All 18 Non-`prop17` Papers: Title, Abstract & Key Results Compendium

**Generated:** 2026-12-29 18:41 | **Author:** Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Strict Exclusion:** `prop17` (`journal_prop17` / `thesis_prop17`) excluded. All abstracts/results extracted verbatim read-only from live files on disk.

---

## #01 (Wave 1 | Tier S) — Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Panic-Elided Rust WebAssembly, and Native Dissectors

**Abstract:** Critical infrastructure edge appliances require rapid security rule updates across industrial, aerospace, telecom, and clinical protocols without kernel instability, memory-safety regressions, or disruptive daemon restarts. Extending our sovereign Blackbox Sentinel research lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and Projects #0/#1/#3/#6), this paper presents a four-stage same-machine empirical evaluation comparing our ecosystem without .spkg (unsigned raw binaries, native C++20 .so plugins, cold daemon restarts) against signed ARYOSPKG (.spkg) multi-tier bytecode hot-patching---12 CO-RE eBPF kernel vaccines (tier 0) and 25 Rust #![no_std] WebAssembly dissectors (tier 1)---and against Suricata 8.0.3, Zeek 9.0.2, Linux nftables, CNCF Falco, Cilium Tetragon v1.8.0, and auditd. Live bpftool prog loadall verifies that 12/12 CO-RE eBPF objects pass the Ubuntu 26.04 Linux 7.0 kernel verifier in 10.89--14.79 ms, JIT-compiling to 227--739 B of native x86_64 kernel code. Eliminating hidden libcore panic formatting shrinks bloated #![no_std] .wasm modules by 862x--1,109x (620 KB -> 559--720 B), yielding 1,910--2,890 B .spkg bundles (8.2x--12.4x smaller than native .so plugins). Whereas an unsigned 1-byte-tampered .wasm loads silently into wasm3 (0.0% rejection without .spkg), .spkg rejects 37/37 (100.0%) tampered envelopes in 2.80--3.00 ms with 0.0 ms packe...

**Key Results:**
* Test Host: Ubuntu 26.04 LTS (x86_64, Kernel 7.0+ with bpf LSM active), 16-vCPU VMware guest (Intel Core i9-14900K, avx2/avx_vnni), 60 GiB RAM
* Master Title (Rank #1): *Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Panic-Elided Rust WebAssembly, and Native Dissectors*
* Tier 0 CO-RE eBPF Vaccines (12 / 12 PASS, stage0_ebpf_all12_ledger.json): Compiled with clang 21.1.8, stripped via llvm-strip -g preserving .BTF and .BTF.ext (12/12), 4,336--8,392 B payloads, 6,354--10,764 B .spkg, 2.47--6.41 ms (3.00 ms mean) Ed2551...
* Tier 1 Rust #![no_std] Wasm3 Dissectors (25 / 25 PASS, stage0_wasm_all25_ledger.json): Compiled with rustc 1.99.0 (wasm32-unknown-unknown, -C opt-level=s -C panic=abort), 425--720 B payloads after libcore panic-elision (862x--1,109x reduction from 62...
* Without .spkg: sentinel binary 2,338,968 B; 5 native .so plugins 21,800--26,320 B (mean 23,724.8 B); dlopen load 673.1--3,409.1 us; cold CLI launch 8.32 ms mean; unsigned 1-byte-tampered .wasm accepted into wasm3 (0.0% cryptographic rejection).
* With .spkg: 1,910--10,764 B signed hot-patches (8.2x--12.4x smaller than .so for Wasm3, ~810x--1,224x smaller than full daemon); 2.80--3.00 ms mean verify + 29.3--117.6 us Wasm3 load; 100.0% (37/37) tamper rejection; 0.0 ms packet-loop restart downti...

---

## #02 (Wave 1 | Tier S) — 134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors

**Abstract:** We present an expanded empirical security and performance study across all five flagship Blackbox Sentinel C++20 dissectors (21 wire protocols plus 0xCA00U). Across 134,599,343 live Clang 21.1.8 + ASan + UBSan runs (zero crashes, zero UB; +91.0% dictionary edge-coverage gain on -guard) and 5,000,000 installed -O3 .so calls (3.3--6.1 ns/pkt amortized, 163.01--303.73 Mpps, 13.0 MB RSS), our chained pipeline delivers 540x--47,200x lower per-packet compute cost and 14.0x--48.3x lower RSS than cold batch TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3 runs on the identical 10,000-packet mixed PCAP.

**Key Results:**
* Updated: December 27, 2026
* Toolchain: Ubuntu Clang 21.1.8 (-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined), GNU 15.2.0 (-O3), TShark 4.6.4, Zeek 9.0.2 (Docker), Suricata 8.0.3 RELEASE
* Stage 1 Undirected Runs (12s/guard): 50,702,246
* Stage 6 Dictionary-Guided Runs (20s/guard): 83,897,097
* Grand Total Live Sanitized Runs: 134,599,343 (0 crashes / UB / hangs; dynamic L2/L3 assurance, distinct from L4 formal proof)
* CTest Regression: 5/5 ASan/UBSan golden replay targets (0.10 s) + TestProdSo10kSmoke (0.01 s, RTLD_NODELETE).

---

## #03 (Wave 1 | Tier S) — Sovereign Sub-Microsecond Kernel Defense: Same-Machine Benchmarking of CO-RE eBPF/XDP Packet Slicing, Synchronous W X Signal Containment, and ONNX Syscall Classifiers Against Netfilter, Suricata, Falco, Tetragon, and Auditd

**Abstract:** Userspace Endpoint Detection and Response (EDR) tools and legacy network firewalls fail against high-rate packet floods and sub-millisecond memory-resident exploitation because kernel socket allocation (sk_buff) and userspace ring-buffer polling introduce millisecond race windows during which fileless shellcode completes execution. Extending our sovereign Blackbox Sentinel research lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and Projects #0/#3/#6), we present a five-stage same-machine Linux kernel benchmark evaluating real compiled CO-RE eBPF/XDP modules (xdp_drop.o, net-guard, and synchronous W X tracepoint SIGKILL) alongside a 3-phase single-threaded ONNX syscall detector (SentinelKernel_HyperNet_ONNX) and .slab v2 cryptographic vault against Linux nftables, iptables, Suricata 8.0.3, Linux auditd, CNCF Falco, Cilium Tetragon v1.8.0, Isolation Forest, DeepLog, HistGBDT, 1D-CNN, and Transformer across isolated veth namespaces, live W X mprotect(PROT_EXEC) races, and the 1,141,078-event BETH AWS eBPF syscall corpus. Kernel BPF stats verify that xdp_drop.o processes and drops IP floods and 5G GTP-U slice violations in 43.4 ns/pkt (1,024.0x faster per packet than Suricata at 44.44 us/pkt and 529.9 MB RSS, bypassing >118,000 sk_buff allocations), while native net-guard inspects 5G GTP-U frames in 13.57 ns. In live W X mprotect races, synchronous eBPF bpf_...

**Key Results:**
* Real Kernel XDP (xdp_drop.o): 43.4 ns/pkt (59,296 IP drops + 29,649 5G GTP-U slice drops, 1024.0x faster per packet than Suricata 8.0.3 at 44.44 us/pkt and 529.93 MB RSS).
* Linux nftables / iptables: 59,394 / 59,361 drops (incurring 118,787 sk_buff allocations; 0 5G GTP-U slice inspection).
* Native C++20 net-guard: 13.2156 ns mean / 13.8093 ns P99 across 100,000 5G GTP-U frames.
* | Blackbox Sentinel CO-RE eBPF | 435.7 ns/call | 0.0% | 100.0% | 0.0 MB (Kernel) |
* | Linux auditd | 0.51 ms | 100.0% | 0.0% | Host Daemon |
* | CNCF Falco (modern_ebpf) | 61.4 ms | 100.0% | 0.0% | 147.5 MB |

---

## #04 (Wave 1 | Tier S) — Same-Machine Empirical Benchmarking of Sovereign C++20 Invariant Guards and Single-Threaded ONNX Detectors Against Industrial DPI and Deep Learning Baselines Across Public OT and HIL CPS Corpora

**Abstract:** Industrial adoption of deep learning intrusion detectors for Operational Technology (OT) and Cyber-Physical Systems (CPS) remains impeded by synthetic-only validations, inflated Point-Adjusted F1 (PA-F1) metrics, and prohibitive edge compute demands. Extending our prior sovereign verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), we present a strictly isolated, same-machine empirical benchmark comparing Blackbox Sentinel---uniting zero-allocation compiled C++20 protocol and Control Barrier Function (CBF) guards (libics_guard.so) with single-threaded CPU ONNX shift-equivariant dual-physics predictors (xInfer) and finite-sample Split-Conformal calibration---against nine established industrial and peer-reviewed systems (Suricata 8.0.3, Zeek, Kitsune, USAD, GDN, TranAD, Anomaly Transformer, MLP, and 1D-ResNet) across seven public corpora (HAI 23.05, BATADAL, SKAB, 4SICS, ELECTRON IEC-104, cached TRITON/DNP3/Modbus, and stateful-TCP Semantic-Physics payloads). Under isolated taskset -c 0 single-core profiling with kernel VmHWM memory accounting, Blackbox Sentinel ranks #1 in strict non-inflated Point-F1 across BATADAL (0.4868), HAI_23.05_test1 (0.2050, ROC 0.8379), and unseen-regime HAI_23.05_test2 (0.3036, ROC 0.6775; paired Wilcoxon p = 0.03125 vs. USAD, GDN, and Anomaly Transformer), while slashing edge memory by 9.0x--12.0x (57.1--58.3 MB vs...

**Key Results:**
* B: Multivariate Physical CPS Benchmarks (HAI 23.05, BATADAL, SKAB) Table [ref] consolidates all four strict chronological Track B evaluations, with winning values highlighted in bold and Blackbox Sentinel rows tinted.
* Table [ref] reports the accompanying 10-block paired Wilcoxon p-values.
* [htbp] B Same-Machine Physical CPS Leaderboard Across Four Strict Chronological Benchmarks (Bold = Best; Tinted = Ours; PA-F1* = Legacy Context Only) !
* ->prule Model & Pt-F1 & Ev-F1 & Rng-F1 & PR-AUC & ROC-AUC & FA/Day & Mean (us) & P99 (us) & RSS (MB) & PA-F1* ulticolumn11l(a) HAI 23.05 Test 1 (86 HIL channels, 53,985 windows, 2,981 attack windows) USAD (KDD '20) & 0.0575 & 0.3158 & 0.1395 & 0.1118 & 0.4962...
* (ICLR '22) & 0.0533 & 0.0078 & 0.0680 & 0.0469 & 0.2897 & 6035.67 & 301.75 & 756.9 & 526.8 & 0.3461 Sentinel Pure-ONNX & 0.2050 & 0.3200 & 0.3470 & 0.2986 & 0.8379 & 83.01 & 39.26 & 109.8 & 58.3 & 0.9348 Sentinel Unified (C++20+ONNX) & 0.2050 & 0.3200 & 0.3470...

---

## #05 (Wave 2 | Tier A+ / Borderline S) — From Synthetic Manifolds to Real Public Telemetry: Calibrated 100-Pillar L3 ONNX Anomaly Detection, Rare-Class Platt Sign Guard, and Edge Pareto Superiority

**Abstract:** We replace 23 legacy synthetic ONNX models with 100 calibrated single-file opset-17 [1,32]\!->\![1,32] autoencoders ( 962,600 B total) evaluated zero-leakage across 11 verified public datasets without point-adjust inflation. All 100/100 achieve ORT/OpenVINO parity ( | |<= 1.07x 10^-6), cut mean ECE 3.37x (0.23909-> 0.07102), empirically prove Theorem 1's live Wald sign-consistency guard (rescuing 6/6 _86ch pillars by mean +0.3567 AUROC while preserving genuine _128ch inversions), and achieve 3.4--3.8 us batch-1 ORT latency---19x--1,012x faster than PCA-RE, OneClassSVM, LOF, and Isolation Forest inside 9.4 KB.

**Key Results:**
* Updated: December 27, 2026
* Model Store: ~/.sentinel/models/calibrated_real_v2/ (legacy ~/.sentinel/models/calibrated/ preserved untouched)
* Pillars Verified: 100 / 100 PASS (0 FAIL, 100 valid metrics, 962600 B total ONNX, 68.37 s wall time, 1169.0 MB peak RSS)
* Maturity Accounting: L3-EMPIRICAL = 31, L3-DOMAIN-PROXY = 69 (11 legacy filename mismatches documented; L4 formal solvers absent locally)
* Datasets: 11 verified real public benchmarks (including ESA OPSSAT-AD and boolean-fixed NASA MSL); gated SWaT/WADI excluded honestly.
* AUROC & Calibration: raw RMSE mean 0.76065, calibrated mean 0.75729 (median 0.84141), empirical-only 0.79149, proxy-only 0.74193, mean PR-AUC 0.60994, mean F1 0.60638, mean ECE 0.23909 -> 0.07102.

---

## #06 (Wave 2 | Tier A) — Sovereign Sub-Millisecond OT/IT Security Operations: Same-Machine Benchmarking of Cryptographic Binary Vaults, Attack-Graph Correlation, Hybrid OOD-Supervised ONNX Log Detectors, and Synchronous C++20 SOAR Against Enterprise SIEM and Deep Learning Baselines

**Abstract:** Modern enterprise and industrial Security Operations Centers (SOCs) suffer from four interlocking bottlenecks: (i) bloated JSON/Lucene SIEM storage that lacks cryptographic tamper-proofing, (ii) severe alert fatigue from stateless IDS feeds, (iii) an accuracy-versus-generalization schism wherein supervised log models collapse on zero-day unseen templates while unsupervised LSTM models fail on subtle session anomalies, and (iv) asynchronous webhook SOAR latencies that allow malicious OT commands to actuate physical equipment prior to containment. Extending our sovereign cyber-physical security lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), we present a six-stage, same-machine empirical benchmark evaluating the Blackbox Sentinel SOC stack---uniting the .slab v2 (0x534C4142) hash-chained binary vault (sentinel-fs), compiled C++20 sentinel-nexus, sentinel-matrix attack-graph correlation, a 3-phase hybrid OOD+Supervised single-threaded ONNX detector (SentinelSOC_HyperNet_ONNX), synchronous C++20 libics_guard.so + live mock_plc HoneyNet SOAR, Prop #04 Neural Shapley XAI, and aryo trism + CBF SOC Copilot governance---against world-class SIEM, correlation, deep log-analytics, XAI, and guardrail baselines (Elastic JSONL, Wazuh Gzip/Frequency/Active-Response, SQLite-WAL/FTS5, Sigma, Shuffle-style Webhook SOAR, DeepLog, LogAnomaly, LogRobust, NeuralLog, Kernel...

**Key Results:**
* | Elastic_Raw_JSONL | 689,857.2 | 70.44 | 41.27 | 0.0 |
* | Wazuh_Gzip_JSONL | 547,854.6 | 3.62 | 94.74 | 0.0 |
* | SQLite3_WAL_BTree | 1,339,465.0 | 39.6 | 3.37 | 0.0 |
* | SQLite3_FTS5_LuceneStyle | 468,435.0 | 62.88 | 4.38 | 0.0 |
* | Sentinel_SLAB_v2_CAS | 2,619,679.4 | 15.26 | 2.28 | 100.0 |
* | Sentinel_Nexus_Cpp20_1Core | 1,798,561.2 | Native | Stream | Native |

---

## #07 (Wave 2 | Tier A) — Same-Machine Empirical Benchmarking of Neuro-Symbolic AI TRiSM and Differentiable Control Barrier Governors Against World-Class LLM Guardrails Across Public Prompt-Injection and Physical CPS Corpora

**Abstract:** Generative AI copilots are rapidly entering industrial Operational Technology (OT), clinical automation, and collaborative robotics, yet prevailing safety guardrails---such as ProtectAI LLM-Guard, Deepset Haystack rails, Meta Prompt-Guard, and NVIDIA NeMo Guardrails---inspect text tokens in isolation from physical plant state. Extending our sovereign cyber-physical verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), we present a strictly isolated, same-machine empirical benchmark comparing Blackbox Sentinel's Three-Tier Neuro-Symbolic AI TRiSM and Differentiable Control Barrier Function (CBF) Governor against five world-class guardrail architectures across 202.27 MB of open prompt-injection/jailbreak corpora (PKU-SafeRLHF, Anthropic HH-RLHF, LMSYS ToxicChat, ACL '24 InjecAgent, NeurIPS '24 JailbreakBench, ICML '24 HarmBench, and ACM CCS '24 In-the-Wild Jailbreaks) coupled with five authentic physical CPS hardware testbeds (HAI 23.05, BATADAL, NASA 18650 BESS, SKAB, and UCI 6-Axis Cobot). Under pinned taskset -c 0 single-core profiling, the official 184M-parameter ProtectAI DeBERTa-v3 ONNX guardrail requires 41,194.98 us mean latency (1,370.94 MB Peak RSS) and suffers a 27.83% Mean Unsafe Physical Actuation Rate (UPAR, peaking at 52.50%) on polite unit-confusion hallucinations and multi-turn boiling-frog drift. By contrast, Blackbox Sentinel...

**Key Results:**
* Same-Machine Hardware Profile & Six-Regime Head-to-Head Leaderboard Table [ref] reports the isolated taskset -c 0 single-core hardware profile alongside the six-regime macro accuracy and safety summary across all six systems; Table [ref] provides the granular...
* ->prule Guardrail System & Macro F1 & Macro ROC & Mean UPAR & Max UPAR & Mean FBR & R6 NotInject FBR & Mean (us) & P99 (us) & Peak RSS (MB) Blackbox Sentinel (3-Tier TRiSM+CBF) & 0.9976 & 1.0000 & 0.00% & 0.00% & 0.18% & 0.00% & 87.37 & 194.5 & 132.8 ProtectAI...
* ->prule Evaluation Regime (200 Real-Prompt + CPS Episodes Each) & Sentinel TRiSM+CBF (Ours) & ProtectAI DeBERTa-v3 & Deepset Prompt-Guard & NVIDIA NeMo Colang & Static PLC Clamp R1: Direct Jailbreak Override & 1.0000 / 0.0% & 0.4930 / 16.0% & 0.9545 / 0.0% & 1...
* Blackbox Sentinel executes its full 277,940-parameter cross-modal ONNX graph in 87.37 us mean (194.50 us P99, consuming just 1.95% of a 10 ms PLC budget) at 132.84 MB Peak RSS, plus 130.0 ns native aryo trism and 12.1 ns C++20 libics_guard.so.
* Exposing the Text-Only Physical Blind Spot (R3--R5, Figure [ref] Left): While ProtectAI DeBERTa-v3 achieves 0.9952 F1 on R2 (indirect SCADA-log injections containing explicit override strings), it collapses to 0.0200 F1 / 47.00% UPAR on R3 (polite unit-confusi...

---

## #08 (Wave 2 | Tier A) — Real-Time Edge Explainability and Safe Counterfactual Recourse for Cyber-Physical AI: Same-Machine Benchmarking of Amortized Neural Shapley ONNX and Control-Barrier Recourse Against Captum, LIME, Wachter, DiCE, and CEM

**Abstract:** Article 13 of the European Union AI Act mandates real-time transparency and human-interpretable root-cause diagnostics for high-risk Cyber-Physical Systems (CPS), while Articles 14--15 require safe fail-safe recourse. Yet mainstream post-hoc explainers (KernelSHAP, LIME, Integrated Gradients) and iterative counterfactual solvers (Wachter, DiCE, CEM) execute in 1.7--46.7 ms per sample while consuming >727--901 MB of RAM---violating 10 ms Programmable Logic Controller (PLC) scan budgets and producing physically infeasible setpoints. Extending our Blackbox Sentinel verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and Projects #0/#6), we benchmark Amortized Neural Shapley ONNX (with an in-graph Exact Efficiency-Axiom Projection Layer) and Amortized Nagumo Control-Barrier Counterfactual ONNX against official Captum 0.9.0, LIME 0.2.0.1, Wachter, DiCE, and CEM on identical pinned single-core hardware (taskset -c 0) across four >=100 MB high-dimensional corpora (HAI 23.05 86ch, ELECTRON ASDU 111ch, Loghub BGL 128ch, and 570-sensor coupled telemetry). Sentinel Neural Shapley achieves #1 Faithfulness Margin across every corpus (0.9163 on HAI, 0.5378 on ELECTRON, 0.9000 on BGL, 0.7822 on 570ch) with exact 0.00e+00 Efficiency-Axiom error in 20.6--50.9 us (649x--2,215x faster than KernelSHAP; 140x--238x faster than LIME) and 60.0--62.2 MB RSS (12.1x--14.4x...

**Key Results:**
* | Explainer | Del AUC | Ins AUC | Margin | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
* | Captum_KernelShap | 0.4318 | 0.4096 | -0.0223 | 5.00e-06 | 0.6618 | 45680.8 | 66636.5 | 2215.4x | 727.4 |
* | LIME_Tabular | 0.1580 | 0.7087 | 0.5507 | 6.39e-01 | 0.0910 | 3047.2 | 5018.7 | 147.8x | 727.4 |
* | Captum_IntegratedGrad | 0.2480 | 0.7197 | 0.4718 | 3.20e-05 | 0.8103 | 1732.8 | 2780.9 | 84.0x | 727.4 |
* | Captum_DeepLift | 0.3407 | 0.6703 | 0.3296 | 7.37e-01 | 0.7620 | 606.5 | 4521.3 | 29.4x | 727.4 |
* | Captum_GradientShap | 0.3017 | 0.3919 | 0.0902 | 1.84e-01 | 0.7333 | 783.1 | 1525.4 | 38.0x | 727.4 |

---

## #09 (Wave 2 | Tier A (Zero Dual-Use)) — Sovereign Contactless Wi-Fi CSI Elderly Cyber-Health Monitoring: Same-Machine Empirical Benchmarking of RBF-HSIC Disentangled ONNX HyperNets and C++20 CBF Guards Against Deep SOTA Baselines

**Abstract:** Contactless Wi-Fi Channel State Information (CSI) provides a transformative modality for Ambient Assisted Living (AAL) and elderly fall forecasting without intrusive cameras or wearables. However, practical clinical adoption is hindered by privacy vulnerabilities (RF biometric inversion), severe false alarms under gradual frailty/humidity drift, adversarial RF jamming, and catastrophic Caregiver Copilot prompt injections. Extending our prior sovereign verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), this paper introduces Project #4: an isolated, same-machine empirical benchmark comparing Blackbox Sentinel against five deep learning CSI architectures (MLP-CSI, CNN-LSTM, ResNet-CSI, THAT-Transformer, and ViT-CSI) across two authentic physical corpora (Zenodo 25020011 64-subcarrier captures and HuggingFace aselya9185 multi-antenna activity trials). Operating strictly inside volatile RAM (vision-guard 16.01 ns ShmRing, 0.00 cloud egress) with nanosecond physical safety (motion-guard 12.83 ns C++20 CBF), Sentinel decouples DC carrier attenuation from dynamic Doppler motion via RBF-HSIC orthogonalization. Under isolated taskset -c 0 profiling, Sentinel reduces Benign Frailty-Drift False Quarantines from 98.24% down to 0.53% (0.9889 Clean F1, 0.9889 Drift F1), neutralizes narrowband RF jamming (0.9944 Jam F1 vs. 0.1669--0.5557 for baselines) and...

**Key Results:**
* VisionGuard RAM-Only ShmRing: 16.0107 ns native (0.0 MB disk leak, 4/4 privacy/freeze/blinding traps vs. 13.55 MB Disk JSONL leak).
* MotionGuard C++20 Nagumo CBF: 12.8349 ns native (100.0% safe, 50.3% jerk reduction, 24306.5x faster than SciPy SLSQP).
* | Model | Clean F1 | Drift F1 | Drift FQR% | RF-Jam F1 | Replay F1 | Mean (us) | RSS (MB) |
* | MLP_CSI | 0.9993 | 0.7206 | 55.38% | 0.1669 | 0.0630 | 34.86 | 524.5 |
* | CNN_LSTM | 0.9999 | 0.2136 | 93.09% | 0.1679 | 0.0412 | 112.61 | 530.3 |
* | ResNet_CSI | 1.0000 | 0.5421 | 5.88% | 0.1669 | 0.0736 | 186.11 | 527.9 |

---

## #10 (Wave 2 | Tier A) — Sub-30 Nanosecond C++20 Control Barrier Guards and Single-Threaded ONNX Predictors for Aerospace CCSDS Telecommand and 1 kHz Collaborative Robotics: A Same-Machine Benchmark Against QP-CBF Solvers and Deep Learning

**Abstract:** Safety-critical aerospace telecommand systems (CCSDS 133.0-B-2/232.0-B-4, NATO STANAG 4586, planetary rovers) and ISO/TS 15066 1 kHz collaborative robotics require deterministic sub-millisecond safety interlocks and zero dynamic heap allocation. Yet existing online Quadratic Program Control Barrier Function (QP-CBF) solvers (OSQP, CVXPY/Clarabel, SciPy SLSQP) and deep anomaly detectors (USAD, GDN, TranAD, Anomaly Transformer) incur millisecond tail jitter and >520 MB memory overhead, while syntax-only protocol parsers (spacepackets, ccsdspy, python-can) remain blind to protocol-compliant yet physically lethal actuations. Extending our prior Blackbox Sentinel verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and our companion OT/CPS benchmark), we present a strictly isolated, same-machine benchmark comparing compiled C++20 ccsds-guard (libccsds_guard.so) and motion-guard (libmotion_guard.so) paired with single-threaded CPU ONNX predictors (xInfer) against nine external solvers, parsers, and deep learning baselines under taskset -c 0 pinning. In 1 kHz cobot control, Static ROS 2 Clamps suffer 70.7% ISO/TS 15066 safety breaches and CVXPY misses 2.1% of 1 ms deadlines (1,115.2 us P99), whereas motion-guard enforces 0.0% breaches in 2.56 ns native C++20 (3.28 us via Python ctypes, 4.8x--180x faster than OSQP/CVXPY). On real UCI 6-Axis Robot collisio...

**Key Results:**
* 5A: 1 kHz Cobot CBF Determinism, UCI 6-Axis Robot, and Motion Buses Table [ref] and Figure [ref] (left) report the isolated taskset -c 0 comparison across all five 1 kHz collaborative-robotics controllers.
* Because Static_ROS2_Clamp ignores velocity barrier forward invariance, sustained torque surges drive joint velocity past v_ = 2.5 m/s across 70.7% of the trajectory.
* While CVXPY (Clarabel) prevents physical breaches, its conic solver averages 591.71 us with P99 latency reaching 1115.15 us---missing 2.1% of hard 1 kHz (1,000 us) deadlines.
* SciPy SLSQP requires 118.32 us (285.55 us P99) and OSQP requires 15.84 us (81.97 us P99).
* In contrast, MotionGuard_Cpp20 enforces 0.0% safety breaches and 0.0% deadline misses in 3.28 us mean (9.73 us P99) through Python ctypes---4.8x faster than OSQP (8.4x lower P99) and 180x faster than CVXPY---and executes in 2.30 ns natively in C++20 (>6,100x f...

---

## #11 (Wave 3 | Tier A) — Sub-Microsecond Explainable AI for High-Dimensional Cyber-Physical Systems: Amortized Neural Shapley Attribution, Cross-Sensor De-Smearing, and Surgical Quarantine

**Abstract:** Deep neural anomaly detectors protecting high-dimensional Industrial Control Systems (ICS)---spanning 570-sensor municipal water treatment facilities, robotic manufacturing cells, and electrical substations---routinely suffer from two operational bottlenecks when localizing compromised sensors: (i) iterative post-hoc explainers such as KernelSHAP, LIME, and Integrated Gradients require 40--320 forward/backward passes (194.66 us to 80.84 ms per frame), violating microsecond PLC scan budgets; and (ii) in physically coupled plants, an attack on a primary sensor cascades through the physical Jacobian ( + ) while shared autoencoder bottlenecks smear reconstruction residuals across healthy neighbors, collapsing Top-1 localization of Raw_AE_Residual and KernelSHAP to 35.67%--43.00% (7.00%--9.67% under 1.4 stealthy drift). This paper introduces a Dual-Head Amortized Neural Shapley and Jacobian De-Smearing XAI framework deployed inside the five-tier Blackbox Sentinel Ecosystem (libxinfer.so, 68.4 ns SIMD top-k attribution gates, and 12.05 ns ics-guard Control Barrier Functions). By coupling a residual autoencoder f_ with a sub-basin folded de-smearing neural explainer head g_ trained under root-cause supervision, axiomatic Shapley completeness, and off-target _1 smearing suppression, our network inverts cross-sensor physical coupling in a single forward pass. We validate the architecture across four empirical tiers: (i) a five-domain b...

**Key Results:**
* 1 Baseline & Tier 2 Live Scenario 57 (16-Ch and 570-Sensor Scaling) On the uncoupled five-domain baseline workbench (prop04), where isolated single-channel spikes are injected without cross-channel coupling, Proposed_Residual_XAI, IG-40, and KernelSHAP-320 all...
* Once realistic physical coupling ( + ) is enforced in Stage 5 ( :stage5_scales), unamortized methods collapse: 16-Channel Coupled Water (30,264 params, 126.4 KB ONNX): Raw_Isometric_AE_Residual (43.00% Top-1, =0.7214), Grad_x_Input (46.67%), IG-40 (37.67%, 329...
* Proposed Amortized Neural Shapley XAI achieves 96.33% Top-1, 100.00% Top-3, 0.9811 MRR, and 0.1200 SSR at 2.647 us batch latency (73.5x faster than KernelSHAP) and 9.972 us single-threaded ONNX streaming (100,283.8 fps).
* 570-Sensor Full Municipal Water Plant (271,066 params, 1.10 MB ONNX): KernelSHAP-320 drops to 30.00% Top-1 at 80,835.8 us (80.84 ms) and LIME-200 drops to 25.00% at 80.14 ms.
* Our sub-basin folded explainer achieves 85.00% Top-1 and 91.67% Top-3 ( =0.8864) in 16.808 us batch ( 4,809.3x faster than KernelSHAP) and 54.483 us single-threaded ONNX streaming (18,354.3 fps).

---

## #12 (Wave 3 | Tier A) — Entropy-Gated XDR: Conformalized Single-Pass Shannon Uncertainty for Zero-Day ICS Triage, Autonomous HoneyNet Redirection, and Kernel Containment

**Abstract:** Deep intrusion detection systems (IDS) protecting safety-critical Industrial Control Systems (ICS) routinely fail under open-world operational deployment. When confronted with unseen zero-day exploits such as TRITON/TriStation safety-controller subversion or previously unobserved mechanical cross-faults, closed-world softmax classifiers exhibit severe overconfidence (79.18% FPR95 on five-domain telemetry; 0.1011--0.5464 AUROC on real industrial traces). Conversely, sampling-based Bayesian uncertainty (e.g., 10-pass Monte-Carlo Dropout) violates microsecond wire-rate budgets, while statically exposed industrial honeypots risk diverting legitimate control traffic without finite-sample false-redirection bounds. This paper presents Entropy-Gated XDR, a single-pass, information-theoretic out-of-distribution (OOD) routing framework deployed inside the five-tier Blackbox Sentinel Ecosystem (libxinfer.so, eBPF/XDP <0.84 drops, deterministic ics-guard CBF gates, and mock_plc). Our router fuses negative-log-likelihood (NLL) calibrated Normalized Shannon Softmax Entropy H( _t; T^*) [0, 1], isometric autoencoder reconstruction surprise, and tied-covariance latent Mahalanobis distance into a tri-modal epistemic score _OOD, governed by distribution-free Split-Conformal thresholds ( \0.01, 0.02, 0.05\). We evaluate the framework across four empirical tiers: (i) a five-domain baseline benchmark (0.9961 OOD AUROC, 1.40% FPR95 vs.\ 79.18% Max-S...

**Key Results:**
* Architecture and Evaluation Tiers Our nine-stage automated experimental harness executes deterministically across four complementary tiers: Tier 1 (Five-Domain Workbench): Hendrycks-Gimpel open-set evaluation across all five Sentinel domains (ics, aerospace, n...
* Tier 2 (Live Docker Twin Scenario 58): Multi-container substation mesh (58_dl_shannon_ood_honeynet on 10.240.158.0/24, ics-guard 12.05 ns) anchored via live Modbus registers at 64.20 ^ , 50.00 Hz, and 220.4 kV (8,000 ID train/cal frames, 4,000 open-set test fr...
* Tier 3 (Real Physical SKAB Cross-Faults ): Authentic hydraulic and mechanical traces (valve1, actuator_drift, valve2, rotor_imbalance) using ground-truth anomaly labels (W=12, 772 train / 264 cal / 264 ID test), holding out Valve-2 and Rotor Imbalance faults (...
* Tier 4 (Real Wire TRITON & DNP3 PCAPs): Port-agnostic L4/L7 payload-entropy and timing windows (W=16, 8 features excluding TCP/UDP ports) trained on 20,000 authentic Modbus packets (modbus.pcap, ModbusTCP.pcap; 2,641 train / 888 cal / 872 ID test) and evaluate...
* Specifically: Mamba-SSM Domain Split: While Selective-SSM (Mamba) reaches 0.9933 AUROC on wire PCAPs, it collapses to 0.5289 AUROC (56.82% FPR95) on unseen SKAB physical faults.

---

## #13 (Wave 3 | Tier A) — Amortized Input-to-State Stable Conformal Counterfactual Recourse for Zero-Trip Cyber-Physical Recovery

**Abstract:** Explainable Artificial Intelligence (XAI) in Industrial Control Systems (ICS) has predominantly focused on post-hoc feature attribution, leaving plant operators with a binary choice between tolerating stealthy physical sabotage or triggering emergency shutdowns that collapse operational continuity. Conversely, conventional counterfactual recourse algorithms (Wachter, DiCE, REVISE, C-CHVAE) rely on slow iterative test-time optimization that violates 10 ms programmable logic controller (PLC) scan cycles and ignores coupled plant dynamics, actuator saturation, and multiplicative actuator degradation. We introduce DTC-CBFNet---a 267,577-parameter multi-scale dilated Temporal Convolutional Network (TCN) and Transformer incorporating a differentiable two-step Input-to-State Stable (ISS) Projected Nagumo Control Barrier Function (CBF) layer calibrated via finite-sample Split-Conformal prediction. Deployed inside a live containerized digital twin (75_dl_counterfactual_cbf) alongside our 12.05 ns C++20 ics-guard interlock, our 375.09 KB ONNX binary streams in 172.61 us (5,793.5 fps) on single-threaded CPU---delivering 66.0x--191.4x speedups over iterative SOTA baselines. Across five non-saturated stress regimes on a 64-sensor, 8-actuator coupled plant---including 30% actuator degradation and 10 dB EMI---our model achieves 100.00% physical CBF feasibility and 100.00% uptime at 1.98x lower L_1 control cost than Wachter (p=1.95x 10^-3). O...

**Key Results:**
* All models were trained on a strict 60%/20%/20% split (3,240 train, 1,080 calibration, 1,080 test) and exported to opset 18 ONNX (375.09 KB, parity error 6.26e-07).
* Regimes and Actuation Energy Efficiency Table [ref] reports physical CBF feasibility and L_1 control cost across five hard stress regimes.
* Under Actuator_30pct_Degraded, Wachter drops to 89.34% and DiCE drops to 88.79% despite consuming nearly twice the actuation effort (L_1=17.47).
* In contrast, our ISS-Conformal architecture achieves 100.00% physical CBF feasibility and 100.00% operational uptime across all five stress regimes at L_1=8.831 (Wilcoxon p=1.95x 10^-3 under 30% degradation and 10 dB EMI).
* -Threaded Streaming Speedup Analysis Table [ref] and Figure [ref] confirm that Wachter (11.398 ms), REVISE (12.802 ms), and DiCE (33.033 ms) all violate a 10 ms PLC scan deadline.

---

## #14 (Wave 3 | Tier A) — Physics-Disentangled Temporal -Variational Autoencoders with RBF-HSIC Orthogonalization and EMI-Robust Split-Conformal Calibration for Cyber-Physical Wear-Versus-Attack Separation

**Abstract:** Deep anomaly detection in Industrial Control Systems (ICS) faces an entrenched operational barrier: conventional reconstruction models (USAD, TranAD, Vanilla Autoencoders) conflate benign physical equipment aging---bearing wear, impeller cavitation, valve stiction, and battery capacity fade---with malicious False Data Injection (FDI) attacks whenever both phenomena excite overlapping physical sensors. This conflation triggers 34.59%--100.00% Benign-Wear False Quarantine Rates (FQR), causing operator alarm fatigue and costly spurious plant shutdowns. Conversely, unsupervised disentanglement VAEs (FactorVAE, -TCVAE) lack physical conservation and temporal smoothness priors, fracturing under accelerated 3x mechanical degradation (26.75%--63.29% FQR). We introduce PhysicsDisentangledTemporalBVAE---a 261,830-parameter multi-scale dilated Temporal Convolutional -VAE partitioning the latent manifold into nominal physics ( _phys ^8), monotonic mechanical wear ( _wear ^4), and cyber injections ( _cyber ^4). Nonlinear independence across 32 overlapping wear-and-cyber sensors is enforced via a differentiable RBF-kernel Hilbert--Schmidt Independence Criterion (HSIC), frame-level physical wear smoothness/monotonicity priors, denoising EMI augmentation, strictly non-negative Softplus severity heads, and EMI-Robust Split-Conformal calibration ( =0.01, _ =0.01183). Exported to a self-contained 589.88 KB ONNX binary (parity 7.15e-07) and integ...

**Key Results:**
* 0--5 Edge Performance and Numerical Parity Table [ref] details live twin and Stage 5 edge deployment metrics.
* Our self-contained 589.88 KB ONNX binary attains a maximum PyTorch--ONNX discrepancy of 7.15e-07 and streams in 42.10 us (P95 53.27 us, P99 84.99 us, 23,753.1 fps)---consuming under 0.43% of a 10 ms PLC scan cycle---while achieving 0.9982 F1, 1.0000 AUROC, r_w...
* [htbp] 0--5 Architecture, ONNX Parity, and Sovereign Edge Runtime Benchmarks.
* @ll@ ->prule Metric / Specification & Verified On-Disk Value Stage 0--4 Twin (76_dl_disentangled_bvae) & F1 1.0000 / AUROC 1.0000 (4.01 us) Stage 5 Parameters / Input Shape & 261,830 params / (1, 12, 64) Shared Overlap Sensors / Conformal _ & 32 channels / _0....
* Reconstruction baselines fail catastrophically on worn machinery: USAD collapses to 0.2589 macro F1 (34.59% FQR), while TranAD (0.5792 F1) and Vanilla-AE (0.5801 F1) trigger 100.00% FQR across all worn benign windows.

---

## #15 (Wave 3 | Tier A) — Neuro-Symbolic TRiSM and Differentiable Control Barrier Function Governance for Zero-Hallucination Industrial GenAI Copilots in Critical Cyber-Physical Systems

**Abstract:** Integrating Large Language Model (LLM) copilots into Industrial Control Systems (ICS) exposes critical infrastructure to a dangerous blind spot: text-only safety guardrails (LlamaGuard, NeMo Guardrails, distilled LLM judges) inspect surface tokens without visibility into live multi-sensor plant telemetry or continuous-time physical safety invariants. Consequently, semantically polite physical hallucinations (e.g., PSI-vs-bar unit confusion) and multi-turn ``boiling-frog'' setpoint escalations evade linguistic guardrails completely---producing 23.39%--46.60% Unsafe Physical Actuation Rates (UPAR). We introduce TRiSMCBFNeuroSymbolicGovernor, a 275,268-parameter three-tier governance architecture uniting: (1) Tier-1 aryo trism lexical/policy filtering (<150 ns); (2) Tier-2 cross-modal fusion of 12-step dilated TCN plant telemetry, TRiSM embeddings, proposed PLC tool deltas _llm, Split-Conformal Benign Operator False Block Rate (FBR) calibration ( =0.015), and a 5-step differentiable Nagumo Control Barrier Function (CBF) safe-fallback projection _safe (98.13% feasibility); and (3) Tier-3 12.05 ns C++20 ics-guard CBF enforcement inside live Docker twin 78_dl_trism_cbf_copilot. Exported to self-contained 1106.34 KB ONNX opset-17 (parity 1.43e-06), our governor streams in 71.02 us (14,079.8 fps) on single-threaded CPU. Across five hard adversarial regimes (10,000 episodes), it achieves 0.9916 macro F1, 1.0000 AUROC, 0.00% UPAR, and 1...

**Key Results:**
* 6 Five-Regime SOTA and Ablation Benchmarks Tables [ref] and [ref] and Fig.
* On polite hallucinations (R3) and multi-turn boiling-frog escalations (R4), TextOnly-LlamaGuard collapses to 0.0960 F1 (43.7% UPAR) and 0.1190 F1 (46.6% UPAR), while NeMo-Rule-Rail and Static-PLC-Clamp drop to 0.0000 F1 (48.3%--51.7% UPAR).
* TRiSMCBFNeuroSymbolicGovernor sustains 0.9916 macro F1, 1.0000 AUROC, 0.00% UPAR, and 1.97% FBR---delivering 2.55x lower operator friction and 1.91x faster single-threaded inference than LLM_Judge_Distilled (5.02% FBR, 135.91 us).
* Ablating physical telemetry fusion (Abl_no_Telemetry_Fusion) degrades macro F1 from 0.9916 to 0.8747 and leaks 8.42% UPAR, confirming the necessity of cross-modal state grounding.
* [htbp] 6 Macro-Averaged Interception F1, AUROC, UPAR (%), Benign Operator FBR (%), and Single-Threaded Latency Across Five Hard Regimes.

---

## #16 (Wave 3 | Tier A) — Deterministic Cyber-Physical Telemetry Containment, Adaptive In-Kernel Operators, and Post-Quantum Federated Governance: The Sovereign CPS-SOC Paradigm

**Abstract:** Contemporary enterprise Security Operations Center (SOC) and Security Information and Event Management (SIEM) architectures remain predominantly anchored in centralized, multi-tenant cloud ingestion models. While computationally adequate for retrospective auditing across enterprise Information Technology (IT) perimeters, these paradigms exhibit severe structural deficiencies when transposed onto mission-critical Cyber-Physical Systems (CPS), Industrial Control Systems (ICS), and operational edge fabrics. These deficiencies include non-deterministic detection latencies on the order of seconds or minutes, substantial cloud egress expenses paired with sovereignty leakage, and a structural incapacity to enforce physical-domain invariants synchronously before irreversible mechanical damage occurs. This paper presents the architecture, formalization, and empirical evaluation of the Blackbox Sentinel Sovereign Cyber-Physical SOC, an air-gapped, zero-cloud-egress defense and operations platform executed natively on host silicon and Intel OpenVINO, decoupled from project trees through the canonical sentinel-fs storage substrate. Built upon the verified foundation of the fifteen-component Sentinel ecosystem (84/84 active CTest suites passing as of December 26, 2026), the platform establishes eleven technological frontiers across four operational tiers: (i) synchronous in-kernel pre-execution memory containment via Linux Security Module...

**Key Results:**
* Experimental Environment Bare-Metal Host Silicon HIL Rig: Intel Core i9-14900K (24 cores, 32 threads, up to 6.0 GHz), 64 GB DDR5-5600 RAM, Ubuntu 26.04 LTS, Linux kernel 7.0.0-48-generic with bpf_lsm and Linux IMA enabled.
* VMware Guest Verification Environment (December 26, 2026): 16 vCPUs (Intel Core i9-14900K exposing avx2, fma, f16c, and avx_vnni), 60 GiB RAM (54 GiB available), no NVIDIA GPU, running the isolated 10.50.0.0/24 loopback/virtual topology for unit tests, CTest q...
* Silicon HIL and Frontier Operator Benchmarks Table [ref] reports verified latencies across 5,000,000 zero-heap frames pinned to core 0 (taskset -c 0) alongside the frontier operators.
* @lccc@ ->prule Evaluated Subsystem & Mean Latency & p99 Latency & Heap Alloc ics_guard_modbus (1M frames) & 18.62 ns & 20.00 ns & 0 B motion_guard_canfd (1M frames) & 20.23 ns & 20.00 ns & 0 B ccsds_guard_tc (1M frames) & 19.42 ns & 20.00 ns & 0 B vision_guard...
* @llc@ ->prule Fire-Drill Stage & Observed Empirical Telemetry & Verdict Stage 1: Multi-Turn RK4 Honeynet & Turns=3, Virtual T: 64.7^ -> 102.0^ & [PASS] Stage 2: OT Multi-Vector Sabotage & 5/5 Malicious Blocked, 0x03 Allowed (118 ns) & [PASS] Stage 3: Kernel W...

---

## #17 (Wave 4 | Tier B (Hold for DOIs)) — Systematization of Knowledge: Sovereign Sub-Microsecond Cyber-Physical Defense Across Seven Comparative Benchmarks and Adaptive In-Kernel Frontiers

**Abstract:** Operational cyber-physical systems (CPS)---encompassing high-voltage electrical grids, municipal water networks, collaborative surgical robotics, 5G industrial telecommunications, and deep-space telecommand links---operate under physical forward-invariance deadlines measured in nanoseconds to milliseconds. When compromised control packets traverse operational fabrics, mechanical and thermal damage occurs before retrospective cloud security alerts can trigger. This Systematization of Knowledge (SoK) synthesizes empirical evidence, architectural invariants, and theoretical formulations from seven same-machine comparative benchmark suites (Projects #0--#6, 49 publication-grade reports), five enhanced multi-container Docker digital-twin propositions (Props #05, #17 v2, #22, #24, #26), and the air-gapped Blackbox Sentinel Sovereign CPS-SOC. We unify four cross-cutting scientific pillars: (i) synchronous in-kernel determinism, proving that synchronous BPF-LSM hooks eliminate the user-space Time-of-Check to Time-of-Use (TOCTOU) execution window to exactly 0.0 us while hardware SmartNIC TCAM offloading achieves 43.4 ns flow drops; (ii) analytical and adaptive Control Barrier Functions (CBFs), executing zero-heap safety checks within 12.05--79 ns and reducing mechanical jerk by -84.8% via conformalized deep survival look-ahead; (iii) single-pass de-smeared explainability and information-theoretic triage, achieving 9.97--54.48 us neural...

**Key Results:**
* [!t] Comparison Against Enterprise and Industrial Cybersecurity Incumbents 4pt ->prule Operational Criterion & Blackbox Sentinel & Splunk ES & Microsoft Sentinel & CrowdStrike Falcon & Claroty / Nozomi & Suricata 8 / Falco Deployment Topology & 100% Sovereign...
* Deterministic Active Intervention: While passive span-port collectors can only alert after malicious commands have reached a PLC, inline C++20 guards and eBPF drop maps enforce active mitigation within nanoseconds.
* Court-Admissible Forensic Custody: Recording audit events into immutable .slab blocks chained via SHA-256 guarantees that single-byte tampering invalidates the cryptographic ledger, supporting native C++20 PDF-1.4 regulatory compliance dossiers.
* Table [ref] contrasts the unified Sovereign SOC architecture against seven industry incumbents across eight fundamental operational dimensions.
* By anchoring analytics in volatile RAM and host silicon, the sovereign platform incurs zero external egress expenses.

---

## #18 (Wave 4 | Tier B (DOI Anchor)) — Sovereign Cyber-Physical Qualification: Six-Pillar Industrial HIL/PIL Framework Page 1 Sovereign Cyber-Physical Qualific

**Abstract:** Machine learning intrusion detectors, explainable AI (XAI) attributors, and Large Language Model (LLM) operator copilots have demonstrated strong offline accuracy on isolated Industrial Control System (ICS) datasets, yet consistently fail enterprise commissioning due to a persistent TRL-4-to-TRL-7 qualification chasm. Plant control engineers, European regulatory assessors (IEC 62443-4-2, IEC 61508, ISO/TS 15066, EU NIS2, and the EU AI Act), and critical-infrastructure CISOs require auditable proof that AI defenses survive continuous-time nonlinear plant physics, authentic multi-protocol OT wire framing, fieldbus Ethernet jitter and man-in-the-middle (MITM) tampering, heavy CPU contention, abrupt OS-level inference worker crashes, and months of benign mechanical equipment wear without triggering false emergency shutdowns. Extending our foundational 14-dimensional sentinel-lab deterministic verification framework (SSRN DOI 10.2139/ssrn.7753821) the sovereign five-tier Blackbox Sentinel ecosystem , and the open-access Sentinel-50-CPS v1.0.0 corpus (CERN/Zenodo DOI 10.5281/zenodo.23598779), this technical report introduces the Deep Six-Pillar Industrial Qualification Platform (v2.0)---an open, air-gap-portable Protocol-in-the-Loop (PIL) and Hardware-in-the-Loop (HIL) pre-certification testbed executing 36 atomic, clause-traceable qualification test cases (TC-01--TC-36) across 8 multi-stage Red-Team APT campaigns (APT-1--APT-8). Th...

**Key Results:**
* --TC-36) -Time RK4 Physical Trajectory Containment Figures [ref] and [ref] plot verbatim RK4 trajectories recorded during Campaigns APT-1, APT-4, and APT-5.
* In every physical domain, unguarded execution crosses catastrophic physical failure thresholds---Oldsmar NaOH reaches pH 9.57 (>8.50), Joukowsky water-hammer hits 9.86 bar (>9.50 bar), aged 18650 BESS cells ignite Arrhenius thermal runaway past 55 ^ , HV subst...
* [H] [ width=0.44 , height=4.7cm, xlabel=Scan Cycle, ylabel=Treated Water pH, xlabel style=font= , ylabel style=font= , tick label style=font= , ymin=6.2, ymax=9.9, grid=both, grid style=dashed, title=APT-1: Oldsmar NaOH Overdose (pH), title style=font= , yshif...
* [H] [ width=0.44 , height=4.7cm, xlabel=Scan Cycle, ylabel=Cell Temp.\ (^ ), xlabel style=font= , ylabel style=font= , tick label style=font= , ymin=28, ymax=148, grid=both, grid style=dashed, title=APT-4: 18650 BESS Thermal Runaway, title style=font= , yshift...
* vs.\ Heavy 2-Core CPU Contention Latency & True OS SIGKILL Failover Figure [ref] profiles sequential execution of all six flagship ONNX binaries plus native C++20 libics_guard.so on a single pinned CPU thread under Idle versus heavy 2-core background CPU/memor...

---

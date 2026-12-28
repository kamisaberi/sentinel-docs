# Corporate AI Accelerators & Non-Dilutive Grant Submissions (Dec 2026)

## 1. Intel Liftoff for Startups (Ready for Immediate Submission)
* **Company:** Aryorithm Technologies B.V. | **HQ:** Science Park 402, Amsterdam | **Web:** https://aryorithm.com
* **Product Summary:** Blackbox Sentinel is a sovereign, `$0.00` cloud-egress active defense platform for critical infrastructure (water, energy grids, 5G, robotics). It replaces 15–60s cloud SIEMs with driver-level eBPF/XDP drops (`0.84 µs`, `41.84M EPS`) and sub-30 ns deterministic C++20 physical safety cartridges (`11.90–26.73 ns`).
* **Intel Technology Utilization:** Our universal inference engine (`xinfer-essential` / `xinfer-forge`) executes quantized FP16/INT8 and single-threaded CPU ONNX models via Intel OpenVINO (benchmarked locally on AVX2/FMA/F16C/AVX-VNNI VMware i9-14900K; Xeon AVX-512/AMX profiling requested via Intel Developer Cloud)—delivering `8.786 µs` calibrated OOD detection (`CalibratedDualHeadOODNet`) and `54.483 µs` 570-sensor Neural Shapley attribution (`4,809.3×` faster than KernelSHAP) on industrial Intel IPCs, alongside hardware PMU/RDT cache profiling in `sentinel-lab`.
* **Support Requested:** Intel Developer Cloud (Xeon AMX / Core Ultra NPU) access, OpenVINO NNCF INT8 engineering guidance, and joint industrial OT go-to-market visibility.

## 2. NVIDIA Inception Program (Submit Immediately Upon KvK Issuance)
* **Company:** Aryorithm Technologies B.V. | **Stage:** Seed / TRL 6–7 (90/90 Docker Scenarios, 92 Active CTests, 10 Seven-Venue Suites / 70 PDFs, 7 Elsevier Triads, 6 M.Sc. Theses)
* **NVIDIA Technology Utilization:** We leverage CUDA and TensorRT C++ unified memory pointers inside `libxinfer.so` for high-throughput multi-modal training and edge GPU deployment (Jetson Orin Industrial)—powering Spatio-Temporal GNNs (`prop06`), Deep Survival TTB (`prop17`: `3.88–9.94 ms` MAE across `74,018` hardware windows), and cross-bus optical/motion verification (`prop09`, `vision-guard`).
* **Support Requested:** Jetson Orin Industrial qualification access, DLI TensorRT PTQ credits, and NVentures / OT security ecosystem introductions.

## 3. EU Digital Europe Programme (Deadline: January 14, 2027) & Dutch WBSO 2027
* **EU Digital Europe Framing:** Position Aryorithm under *AI-Powered Cybersecurity for SMEs* & *Dual-Use Cybersecurity Prototypes*, emphasizing NIS2/IEC-62443 automated compliance, `$0.00` cloud egress, and verified `TRITON` (`100%` capture) / `570-sensor` Surgical Quarantine (`97.33%` continuity).
* **Dutch WBSO 2027:** File via RVO eLoket immediately after RSIN assignment (36% R&D wage credit; **50% starter rate** up to €391,020) covering bare-metal eBPF/XDP, ONNX quantization, and Scenarios 64–66 (Offshore Wind THD, BESS PINN, Gas Pipeline FNO).

### Verified December 27–28, 2026 Engineering Proof Addendum
* **Protocol Parser Assurance (`Paper C Expanded v2`):** **134,599,343** live Clang 21.1.8 `libFuzzer+ASan+UBSan` runs (`0` crashes/UB; `+91.0%` dict coverage gain on `ics-guard`); **3.3–6.1 ns/pkt** amortized (`163.01–303.73 Mpps`, `13.0 MB` RSS) across 5 installed `-O3` `.so` plugins vs. TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3.
* **Edge-AI Calibration (`Paper B Expanded v2`):** **100/100** single-file opset-17 ONNX autoencoders (`9.4 KB` each) across 11 real public datasets (incl. ESA OPSSAT-AD, NASA MSL, HAI, BATADAL, BETH); ECE reduced `3.37x` (`0.23909 -> 0.07102`); live Theorem 1 guard rescued `6/6` ultra-rare `hai_86ch` pillars (`+0.3567` mean AUROC); `3.4–3.8 us` batch-1 ORT (`19x–1,012x` faster than PCA/OC-SVM/LOF/IsolationForest).
* **Signed Hot-Patching (`Track 1`):** **37/37** Ed25519/Merkle `.spkg` payloads (`12` CO-RE eBPF passing live Linux 7.0 verifier + `25` panic-elided Rust `#![no_std]` Wasm3, `425–720 B`); `2.5M` live `libm3.a` runs.
* **Offline Sovereign SOC (`INF-03`):** `OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov` (`909,864,660 B`) running CPU-only (`1.45 s` load, `113.7 ms/tok`) inside zero-symlink `sentinel-fs` (`9/9` CTest in `3.51 s`).

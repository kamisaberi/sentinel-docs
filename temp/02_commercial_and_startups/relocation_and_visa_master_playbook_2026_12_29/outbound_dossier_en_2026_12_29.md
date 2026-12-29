# Kamran Saberifard — Defensive Systems Security & Trustworthy Edge-AI Technical Dossier

**Affiliation:** M.Sc. Candidate, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Expected Completion:** `[Month 2027]` | **B.Sc.:** `[Major, University, Year]`  
**Languages:** Persian (Native) | **German: B2** `[CONFIRM cert]` | **English: Near-C1** `[CONFIRM cert]`  
**Contact:** kamran.saberifard@aryorithm.com | kamran.saberifard@stu.mehrastan.ac.ir | https://www.aryorithm.com  
**Mobility Status:** Single; eligible for Germany `Chancenkarte` (`§20a`), EU Blue Card (2027 reduced grad/IT threshold), Austria RWR Shortage Card, Sweden 9-mo Job-Seeker & funded EU doctoral/scholarship tracks.

## Core Focus (Defensive, Civil & Reproducible Systems Engineering)
Sub-microsecond Linux runtime assurance (eBPF/BPF-LSM/XDP), panic-elided `#![no_std]` Rust/Wasm3 sandboxing, sanitizer-verified protocol parsing (Clang libFuzzer + ASan + UBSan), calibrated trustworthy edge AI (ONNX Runtime / OpenVINO), and open industrial benchmarking.

## Technical Stack
* **Languages & Build:** C++20 (`-Werror`, CMake/CTest), Rust (`#![no_std]`, `wasm32-unknown-unknown`), Python (NumPy, SciPy, scikit-learn, PyTorch, ONNX Runtime, OpenVINO), Bash, Docker, LaTeX
* **Kernel & Security:** Linux 7.0+ BPF-LSM/eBPF/XDP (`bpftool v7.7`), Wasm3 (`libm3.a`), Clang 21.1.8 (libFuzzer, ASan, UBSan), OpenSSL 3.5.5 (NIST FIPS 203 ML-KEM & FIPS 204 ML-DSA), TShark 4.6.4, Suricata 8.0.3, Zeek 9.0.2, Cilium Tetragon v1.8.0, CNCF Falco

## Verified Empirical & Reproducible Benchmarks (December 2026)
1. **Memory-Safe Protocol Parsing & Differential Fuzzing (`ProtoProof` / Paper C Expanded v2)**
   * **134,599,343** live Clang 21 libFuzzer+ASan+UBSan executions (50.70M undirected + 83.90M dictionary-guided; **0 crashes, 0 UB, 0 hangs**; +91.0% edge coverage gain on `ics-guard` 189 -> 361).
   * **5,000,000** installed `-O3` `.so` invocations: **3.3–6.1 ns/pkt amortized** (163.01–303.73 Mpps, 13.0 MB RSS; 25.4 ns/pkt 5-guard chained) vs. TShark 4.6.4 (137.28 ms, 182.0 MB), Zeek 9.0.2 (487.97 ms), and Suricata 8.0.3 (12,000.99 ms, 627.3 MB).
   * Caught 8/33 naive OOB/length-lie faults vs. 0 crashes; real AppArmor dotfile & `RTLD_NODELETE` teardown bugs diagnosed and resolved.
2. **Sandboxed Bytecode Hot-Patching (Track 1 — `.spkg` / eBPF / Wasm3)**
   * **37/37** CO-RE eBPF + panic-elided `#![no_std]` Rust Wasm3 `.spkg` payloads (Ed25519 + 4-way SHA-256 Merkle verified).
   * **2,500,000** `libm3.a` runtime invocations + **6 x 100,000** native Tier A benchmarks + 1-byte tamper probe detection.
3. **Calibrated Trustworthy Edge AI (`BoundAI` / Paper B Expanded v2)**
   * **100/100** single-file opset-17 `[1,32]->[1,32]` ONNX models (9.4 KB each, 962,600 B total) across 11 real public datasets (incl. ESA OPSSAT-AD 0.9444 mean AUROC).
   * Max `|ORT - OpenVINO| <= 1.07e-6`; ECE reduced **3.37x** (0.23909 -> 0.07102); Wald sign-consistency guard rescued 6/6 ultra-rare `hai_86ch` pillars (+0.2305 to +0.5384).
   * Batch-1 ORT latency **3.4–3.8 us** (19–21x faster than PCA-RE, 21–24x vs. OC-SVM, 861–997x vs. LOF, 932–1,012x vs. IsolationForest).
   * **Honest Maturity Split:** 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY explicitly documented.
4. **System Verification & Qualification**
   * **92/92** active CTests passing (84/84 core + 2/2 Track 1 + 6/6 Paper C); **90/90** Docker scenarios clean; `sentinel-cps-qual-v3` **50/50 `[PASS]`** (24/24 SHA-256 sealed artifacts).

## Open Publications, Datasets & Academic Portfolio
* **CERN / Zenodo Preprint:** `10.5281/zenodo.23598779` | **Elsevier SSRN Base Paper:** `10.2139/ssrn.7753821`
* **Open Benchmark Dataset:** `Sentinel-50-CPS v1.0.0` (50 `.slab`/`.pcap`/`.csv` captures, 47.31 MB, CC-BY-4.0)
* **Manuscript Suite:** 21 newly compiled multi-venue PDFs (Dec 27–28, 2026: Track 1, Paper B v2, Paper C v2 across Elsevier/IEEE/ACM/USENIX/MDPI/Springer/Industrial Dossier; 0.0 pt overfull), 10 seven-venue suites (70 PDFs), 7 Elsevier submission triads, and 6 M.Sc. thesis monographs (576 pp. + 14-slide defense deck).

## Honest Scope & Environment Disclosure
All reported metrics were verified on Ubuntu 26.04 LTS (Linux 7.0+, 16 vCPU i9-14900K, 60 GiB RAM, GCC 15.2.0, Clang 21.1.8, Rust 1.99.0). Physical TPM 2.0, ARM64 boards, BlueField-3/IPU, TDX/SEV-SNP, Z3/dReal/Lean 4, and standalone zk-STARK provers are not present on the local host and are reported honestly as pending hardware/L4 extensions.

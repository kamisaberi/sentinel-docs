# #01: Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Panic-Elided Rust WebAssembly, and Native Dissectors

**Wave / Tier:** Wave 1 | **Tier S**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Computers & Security (Subscription / USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Critical infrastructure edge appliances require rapid security rule updates across industrial, aerospace, telecom, and clinical protocols without kernel instability, memory-safety regressions, or disruptive daemon restarts. Extending our sovereign Blackbox Sentinel research lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and Projects #0/#1/#3/#6), this paper presents a four-stage same-machine empirical evaluation comparing our ecosystem without .spkg (unsigned raw binaries, native C++20 .so plugins, cold daemon restarts) against signed ARYOSPKG (.spkg) multi-tier bytecode hot-patching---12 CO-RE eBPF kernel vaccines (tier 0) and 25 Rust #![no_std] WebAssembly dissectors (tier 1)---and against Suricata 8.0.3, Zeek 9.0.2, Linux nftables, CNCF Falco, Cilium Tetragon v1.8.0, and auditd. Live bpftool prog loadall verifies that 12/12 CO-RE eBPF objects pass the Ubuntu 26.04 Linux 7.0 kernel verifier in 10.89--14.79 ms, JIT-compiling to 227--739 B of native x86_64 kernel code. Eliminating hidden libcore panic formatting shrinks bloated #![no_std] .wasm modules by 862x--1,109x (620 KB -> 559--720 B), yielding 1,910--2,890 B .spkg bundles (8.2x--12.4x smaller than native .so plugins). Whereas an unsigned 1-byte-tampered .wasm loads silently into wasm3 (0.0% rejection without .spkg), .spkg rejects 37/37 (100.0%) tampered envelopes in 2.80--3.00 ms with 0.0 ms packe...

## Key Results & Empirical Highlights
* Test Host: Ubuntu 26.04 LTS (x86_64, Kernel 7.0+ with bpf LSM active), 16-vCPU VMware guest (Intel Core i9-14900K, avx2/avx_vnni), 60 GiB RAM
* Master Title (Rank #1): *Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Panic-Elided Rust WebAssembly, and Native Dissectors*
* Tier 0 CO-RE eBPF Vaccines (12 / 12 PASS, stage0_ebpf_all12_ledger.json): Compiled with clang 21.1.8, stripped via llvm-strip -g preserving .BTF and .BTF.ext (12/12), 4,336--8,392 B payloads, 6,354--10,764 B .spkg, 2.47--6.41 ms (3.00 ms mean) Ed2551...
* Tier 1 Rust #![no_std] Wasm3 Dissectors (25 / 25 PASS, stage0_wasm_all25_ledger.json): Compiled with rustc 1.99.0 (wasm32-unknown-unknown, -C opt-level=s -C panic=abort), 425--720 B payloads after libcore panic-elision (862x--1,109x reduction from 62...
* Without .spkg: sentinel binary 2,338,968 B; 5 native .so plugins 21,800--26,320 B (mean 23,724.8 B); dlopen load 673.1--3,409.1 us; cold CLI launch 8.32 ms mean; unsigned 1-byte-tampered .wasm accepted into wasm3 (0.0% cryptographic rejection).
* With .spkg: 1,910--10,764 B signed hot-patches (8.2x--12.4x smaller than .so for Wasm3, ~810x--1,224x smaller than full daemon); 2.80--3.00 ms mean verify + 29.3--117.6 us Wasm3 load; 100.0% (37/37) tamper rejection; 0.0 ms packet-loop restart downti...

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

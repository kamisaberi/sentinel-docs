# #02: 134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors

**Wave / Tier:** Wave 1 | **Tier S**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** IEEE TDSC / Elsevier Computers & Security (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
We present an expanded empirical security and performance study across all five flagship Blackbox Sentinel C++20 dissectors (21 wire protocols plus 0xCA00U). Across 134,599,343 live Clang 21.1.8 + ASan + UBSan runs (zero crashes, zero UB; +91.0% dictionary edge-coverage gain on -guard) and 5,000,000 installed -O3 .so calls (3.3--6.1 ns/pkt amortized, 163.01--303.73 Mpps, 13.0 MB RSS), our chained pipeline delivers 540x--47,200x lower per-packet compute cost and 14.0x--48.3x lower RSS than cold batch TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3 runs on the identical 10,000-packet mixed PCAP.

## Key Results & Empirical Highlights
* Updated: December 27, 2026
* Toolchain: Ubuntu Clang 21.1.8 (-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined), GNU 15.2.0 (-O3), TShark 4.6.4, Zeek 9.0.2 (Docker), Suricata 8.0.3 RELEASE
* Stage 1 Undirected Runs (12s/guard): 50,702,246
* Stage 6 Dictionary-Guided Runs (20s/guard): 83,897,097
* Grand Total Live Sanitized Runs: 134,599,343 (0 crashes / UB / hangs; dynamic L2/L3 assurance, distinct from L4 formal proof)
* CTest Regression: 5/5 ASan/UBSan golden replay targets (0.10 s) + TestProdSo10kSmoke (0.01 s, RTLD_NODELETE).

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

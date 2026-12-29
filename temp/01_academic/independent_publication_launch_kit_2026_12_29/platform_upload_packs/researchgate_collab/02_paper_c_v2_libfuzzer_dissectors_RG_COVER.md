# ResearchGate Open Preprint & Collaboration Call (#02)

**Title:** 134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors  
**Author:** Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous review elsewhere)  
**Canonical DOI:** `[INSERT LIVE ZENODO / SSRN DOI]`

## What Is Already Built & Verified
134.60M live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB, +91.0% dict edge gain on ics-guard); 5M -O3 .so calls (3.3-6.1 ns/pkt) vs. TShark/Zeek/Suricata; real AppArmor & RTLD_NODELETE fixes.

## Substantive Next-Stage Extensions (Seeking Co-Authors!)
* **Target Collaborators:** Fuzzing, software testing, program analysis & memory-safety labs (EU / UK / AU / JP / KR).
* **Proposed Joint Extension:** Multi-hour / multi-core fuzz campaigns (AFL++/LibAFL), symbolic/concolic execution, or evaluation on additional production OSS parsers.

## Ethics, Provenance & Honest Limitations
* **Overlap / Relationship Note:** Distinct memory-safety & differential fuzzing scope; cites Zenodo/SSRN baseline.
* **Authorship Rule:** Strictly follows COPE / IEEE / Elsevier guidelines — co-authorship is earned solely through substantive intellectual contribution to the next-stage extension (zero gift/guest authorship).
* **Environment Note:** Baseline experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover locally).

# ResearchGate Open Preprint & Collaboration Call — VISION-GUARD

**Title:** Vision-Guard: A 5.2 ns RTSP/ONVIF/GigE Vision Protocol Hardener and Zero-Disk-Egress RAM-Only Privacy Ring  
**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`)  
**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamisaberi@gmail.com | https://www.aryorithm.com  
**Date:** December 30, 2026  
**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous journal review)  
**Canonical SSRN DOI (Google Scholar-Indexed):** `[INSERT LIVE SSRN DOI AFTER UPLOAD]`  
**Existing Lineage:** `ssrn.7753821` | `ssrn.7761780` | `ssrn.5446575` | Archival standard `zenodo.23598779`

## 1. Already Built & Reproducibly Verified
22,120 B plugin (sha256: fe75399f636c); 24,902,756 live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB; cov 333 -> 338, +5); 1M -O3 calls in 5.23 ms (5.2 ns/pkt, 191.16 Mpps, 13,296 KB RSS, 181,800 drops); L4 formal proofs verified via CBMC 6.6.0 (TestCbmcVisionFormal, 40.27 s) and Z3 4.13.3 (TestZ3VisionFormal, 0.08 s, RAM-only, zeroize, air-gap, YUYV & 64-CSI UNSAT; 11/11 CTests PASS).

## 2. Open Next-Stage Extensions (Substantive Co-Authorship Opportunities)
* **Proposed Extension Scope:** Physical IP camera / ONVIF / GigE Vision sensor benchmarking, Lean 4 / OS-level information-flow proofs for zero-disk-egress guarantees, or GDPR data-minimization case studies.
* **Target Collaborators:** Privacy-by-design edge vision, pervasive computing, IoT camera security, and GDPR engineering groups (EU, UK, AU, JP, KR).
* **Framing Note:** 100% civilian privacy-by-design camera hardening (zero dual-use defense focus).

## 3. Research Integrity, Ethics & Environment Disclosure
* Co-authorship strictly follows COPE / IEEE / ACM / Elsevier intellectual-contribution rules (zero gift authorship; written CRediT role agreement before joint work).
* Local baseline ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, dReal/Lean 4, zk-STARK prover (CBMC 6.6.0 & Z3 4.13.3 now live locally), PLC/cobot/camera/RF rigs).

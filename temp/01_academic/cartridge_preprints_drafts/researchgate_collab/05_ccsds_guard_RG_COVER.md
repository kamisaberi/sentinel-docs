# ResearchGate Open Preprint & Collaboration Call — CCSDS-GUARD

**Title:** CCSDS-Guard: A Deterministic Sub-120 ns Telecommand Validation Engine and Two-Tier Neuro-Symbolic Cascade  
**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`)  
**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamisaberi@gmail.com | https://www.aryorithm.com  
**Date:** December 30, 2026  
**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous journal review)  
**Canonical SSRN DOI (Google Scholar-Indexed):** `[INSERT LIVE SSRN DOI AFTER UPLOAD]`  
**Existing Lineage:** `ssrn.7753821` | `ssrn.7761780` | `ssrn.5446575` | Archival standard `zenodo.23598779`

## 1. Already Built & Reproducibly Verified
26,272 B plugin (sha256: 77ab942daf28); 23,144,514 live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB; 442 edges, 482 FT); 100K calibrated rdtscp cycles (23.36-26.60 ns mean, p99 <= 27.92 ns, 0 B heap); 18-container dual-PCAP digital twin (0.84 us end-to-end fleet SLA); L4 formal proofs verified via CBMC 6.6.0 (TestCbmcCcsdsFormal, 0.27 s, 175 properties) and Z3 4.13.3 (TestZ3CcsdsFormal, 0.11 s, universal 2^64-pair proof); optional Bus E UDP ingress & calibrated softmax verified in blackbox-sentinel (TestUdpIngressAndModelRouter, 11/11 and 7/7 CTests PASS).

## 2. Open Next-Stage Extensions (Substantive Co-Authorship Opportunities)
* **Proposed Extension Scope:** Multi-container live UDP stress campaigns, physical SDR/CubeSat OBC/HIL testing, Lean 4 / dReal proofs over full C++20 paths, or formal PQC SDLS session-rekeying proofs.
* **Target Collaborators:** Civil satellite telemetry, commercial drone-fleet safety, embedded real-time systems, and formal-assurance labs (EU, UK, AU, JP, KR).
* **Framing Note:** Recommended framing for active EU/UK outreach: emphasize civil satellite telemetry reliability and commercial drone-fleet safety.

## 3. Research Integrity, Ethics & Environment Disclosure
* Co-authorship strictly follows COPE / IEEE / ACM / Elsevier intellectual-contribution rules (zero gift authorship; written CRediT role agreement before joint work).
* Local baseline ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, dReal/Lean 4, zk-STARK prover (CBMC 6.6.0 & Z3 4.13.3 now live locally), PLC/cobot/camera/RF rigs).

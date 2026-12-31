# ResearchGate Open Preprint & Collaboration Call — MOTION-GUARD

**Title:** Motion-Guard: A 3.3 ns Zero-Allocation Safety Barrier for Civil Robotics, EtherCAT, CAN-FD, and TSN Control Loops  
**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`)  
**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamisaberi@gmail.com | https://www.aryorithm.com  
**Date:** December 30, 2026  
**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous journal review)  
**Canonical SSRN DOI (Google Scholar-Indexed):** `[INSERT LIVE SSRN DOI AFTER UPLOAD]`  
**Existing Lineage:** `ssrn.7753821` | `ssrn.7761780` | `ssrn.5446575` | Archival standard `zenodo.23598779`

## 1. Already Built & Reproducibly Verified
22,112 B plugin (sha256: 1a7423279634); 30,646,698 live Clang 21 libFuzzer+ASan+UBSan runs (913,571.3 exec/s -- fastest fuzzer; 0 crashes/UB; 246 edges saturated); 1M -O3 calls in 3.29 ms (3.3 ns/pkt, 303.73 Mpps, 13,296 KB RSS, 60,600 drops) -- fastest cartridge; L4 formal proofs verified via CBMC 6.6.0 (TestCbmcMotionFormal, 0.50 s) and Z3 4.13.3 (TestZ3MotionFormal, 0.07 s, symmetric v==0 Nagumo + ISO/TS 15066 SSM UNSAT; 12/12 CTests PASS); apples-to-apples 1M -O3 in-memory SocketCAN <linux/can.h>: 1.74 ns/pkt (574.80 Mpps, 7.4% faster than 1.88 ns minimal decoder, 375,000 vs. 62,500 rejects); Option A MotionCbfGate::evaluate: 3.77 ns/pkt.

## 2. Open Next-Stage Extensions (Substantive Co-Authorship Opportunities)
* **Proposed Extension Scope:** Physical collaborative robot (cobot) / servo-drive / EtherCAT / CAN-FD / TSN-switch testbed validation, IEEE-754 rounding bounds, or Lean 4 / dReal hybrid reachability proofs.
* **Target Collaborators:** Civil robotics safety, real-time fieldbus, TSN networking, and formal-control researchers (EU, UK, AU, JP, KR).
* **Framing Note:** 100% civilian industrial robotics and biomechanical functional safety (zero dual-use defense focus).

## 3. Research Integrity, Ethics & Environment Disclosure
* Co-authorship strictly follows COPE / IEEE / ACM / Elsevier intellectual-contribution rules (zero gift authorship; written CRediT role agreement before joint work).
* Local baseline ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, dReal/Lean 4, zk-STARK prover (CBMC 6.6.0 & Z3 4.13.3 now live locally), PLC/cobot/camera/RF rigs).

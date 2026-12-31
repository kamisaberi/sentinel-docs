# ResearchGate Open Preprint & Collaboration Call — ICS-GUARD

**Title:** ICS-Guard: A Sub-5 ns Deterministic Semantic Safety Gate and Sanitizer-Verified Two-Tier Cascade for OT/SCADA Protocols  
**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`)  
**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamisaberi@gmail.com | https://www.aryorithm.com  
**Date:** December 30, 2026  
**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous journal review)  
**Canonical SSRN DOI (Google Scholar-Indexed):** `[INSERT LIVE SSRN DOI AFTER UPLOAD]`  
**Existing Lineage:** `ssrn.7753821` | `ssrn.7761780` | `ssrn.5446575` | Archival standard `zenodo.23598779`

## 1. Already Built & Reproducibly Verified
21,800 B plugin (sha256: 8f1633a7e247); 30,611,040 live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB; dict edge gain 189 -> 361, +91.0%); 1M -O3 calls in 4.84 ms (4.8 ns/pkt, 206.74 Mpps, 13,168 KB RSS, 242,500 drops); Paper B v2 hai_86ch Wald sign-consistency guard rescued 6/6 rare pillars (+0.2305 to +0.5384 AUROC); L4 formal verification verified via CBMC 6.6.0 (TestCbmcIcsFormal, 0.07 s) and Z3 4.13.3 (TestZ3IcsFormal, 0.04 s) -- Z3 caught & fixed a real cooling-valve u3 Nagumo edge case (12/12 CTests PASS); apples-to-apples 1M -O3 in-memory Modbus TCP: 1.84 ns/pkt (542.18 Mpps, +0.28 ns vs. syntax-only, 437,500 vs. 250,000 rejects); IEC-104: 3.87 ns/pkt (258.50 Mpps).

## 2. Open Next-Stage Extensions (Substantive Co-Authorship Opportunities)
* **Proposed Extension Scope:** Physical PLC / hardware-in-the-loop (HIL) validation, gated industrial dataset cross-validation (SWaT/WADI where licensed), IEC-61850/DNP3 field captures, IEEE-754 boundary rounding proofs, or Lean 4 / dReal formalization.
* **Target Collaborators:** OT/SCADA reliability, industrial safety, fuzzing, and control-barrier researchers (EU, UK, AU, JP, KR).
* **Framing Note:** Strictly defensive, civil industrial fault-prevention and memory-safety verification.

## 3. Research Integrity, Ethics & Environment Disclosure
* Co-authorship strictly follows COPE / IEEE / ACM / Elsevier intellectual-contribution rules (zero gift authorship; written CRediT role agreement before joint work).
* Local baseline ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, dReal/Lean 4, zk-STARK prover (CBMC 6.6.0 & Z3 4.13.3 now live locally), PLC/cobot/camera/RF rigs).

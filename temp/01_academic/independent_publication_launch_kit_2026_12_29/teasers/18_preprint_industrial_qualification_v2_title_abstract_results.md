# #18: Sovereign Cyber-Physical Qualification: Six-Pillar Industrial HIL/PIL Framework Page 1 Sovereign Cyber-Physical Qualific

**Wave / Tier:** Wave 4 | **Tier B (DOI Anchor)**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** CERN / Zenodo + SSRN Open Preprint  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Machine learning intrusion detectors, explainable AI (XAI) attributors, and Large Language Model (LLM) operator copilots have demonstrated strong offline accuracy on isolated Industrial Control System (ICS) datasets, yet consistently fail enterprise commissioning due to a persistent TRL-4-to-TRL-7 qualification chasm. Plant control engineers, European regulatory assessors (IEC 62443-4-2, IEC 61508, ISO/TS 15066, EU NIS2, and the EU AI Act), and critical-infrastructure CISOs require auditable proof that AI defenses survive continuous-time nonlinear plant physics, authentic multi-protocol OT wire framing, fieldbus Ethernet jitter and man-in-the-middle (MITM) tampering, heavy CPU contention, abrupt OS-level inference worker crashes, and months of benign mechanical equipment wear without triggering false emergency shutdowns. Extending our foundational 14-dimensional sentinel-lab deterministic verification framework (SSRN DOI 10.2139/ssrn.7753821) the sovereign five-tier Blackbox Sentinel ecosystem , and the open-access Sentinel-50-CPS v1.0.0 corpus (CERN/Zenodo DOI 10.5281/zenodo.23598779), this technical report introduces the Deep Six-Pillar Industrial Qualification Platform (v2.0)---an open, air-gap-portable Protocol-in-the-Loop (PIL) and Hardware-in-the-Loop (HIL) pre-certification testbed executing 36 atomic, clause-traceable qualification test cases (TC-01--TC-36) across 8 multi-stage Red-Team APT campaigns (APT-1--APT-8). Th...

## Key Results & Empirical Highlights
* --TC-36) -Time RK4 Physical Trajectory Containment Figures [ref] and [ref] plot verbatim RK4 trajectories recorded during Campaigns APT-1, APT-4, and APT-5.
* In every physical domain, unguarded execution crosses catastrophic physical failure thresholds---Oldsmar NaOH reaches pH 9.57 (>8.50), Joukowsky water-hammer hits 9.86 bar (>9.50 bar), aged 18650 BESS cells ignite Arrhenius thermal runaway past 55 ^ , HV subst...
* [H] [ width=0.44 , height=4.7cm, xlabel=Scan Cycle, ylabel=Treated Water pH, xlabel style=font= , ylabel style=font= , tick label style=font= , ymin=6.2, ymax=9.9, grid=both, grid style=dashed, title=APT-1: Oldsmar NaOH Overdose (pH), title style=font= , yshif...
* [H] [ width=0.44 , height=4.7cm, xlabel=Scan Cycle, ylabel=Cell Temp.\ (^ ), xlabel style=font= , ylabel style=font= , tick label style=font= , ymin=28, ymax=148, grid=both, grid style=dashed, title=APT-4: 18650 BESS Thermal Runaway, title style=font= , yshift...
* vs.\ Heavy 2-Core CPU Contention Latency & True OS SIGKILL Failover Figure [ref] profiles sequential execution of all six flagship ONNX binaries plus native C++20 libics_guard.so on a single pinned CPU thread under Idle versus heavy 2-core background CPU/memor...

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).

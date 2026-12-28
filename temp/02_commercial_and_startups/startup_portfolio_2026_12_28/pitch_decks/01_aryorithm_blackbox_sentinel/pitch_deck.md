# Aryorithm - Blackbox Sentinel: Technical & Commercial Pitch Deck (28 Slides)

**Author:** Kamran Saberifard, Chief Systems Architect (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Date:** December 28, 2026 | **DOIs:** `10.5281/zenodo.23598779` | `10.2139/ssrn.7753821`  
**Web:** https://www.aryorithm.com | **Email:** `kamran.saberifard@aryorithm.com`

---

## Slide 1: Title Slide
**Aryorithm - Blackbox Sentinel**  
*Sovereign, Sub-Microsecond Active Defense for Critical Cyber-Physical Infrastructure*

## Slide 2: Executive Summary: One-Minute Thesis
*Deterministic, air-gapped active defense for critical cyber-physical infrastructure*

- **Core Mission:** Replace reactive, cloud-dependent monitoring with deterministic, sub-microsecond in-kernel and physics-aware enforcement.
- **Verified Engineering Base:** 15 compiled C++20/eBPF/AI repositories, 92 active CTests (100% passing), 90/90 Docker scenarios, 62 CLI recipes (`/usr/local/bin/aryo`).
- **Empirical Highlights:** 43.4 ns/pkt eBPF/XDP drop; 100% synchronous W+X `SIGKILL`; 547.5 ns unsafe PLC block; 134.60M live sanitized fuzz runs (0 findings); 100/100 real-dataset L3 ONNX models.
- **Commercial Strategy:** One legal entity (**Aryorithm**) anchoring passive OT/SOC shadow pilots (**Offer A**) and automated parser-audit SaaS (**ProtoProof**, **Offer B**).

> **Speaker Notes:** Open by framing Aryorithm as deep-tech systems engineering—not a wrapper. Emphasize that every number on every slide comes verbatim from reproducible local tests and sealed JSON ledgers.

---

## Slide 3: The Critical-Infrastructure Security Gap
*Why passive alerting fails when attackers issue syntactically valid commands*

- **Legacy Protocol Exposure:** Power, water, pipeline, and factory environments rely on unauthenticated Modbus TCP, S7Comm, IEC-104, and GOOSE/SV.
- **Semantic Blind Spot:** Valid RFC commands that drive plants out of safe physical limits evade signature IDSs.
- **Same-Machine Evidence (Project #0):** Suricata caught 16.67%, Zeek caught 0%, Sentinel blocked 100.0% in 547.5 ns.
- **Air-Gap Reality:** Regulated operators cannot stream raw logs or prompts to cloud SIEMs or external LLM APIs.

> **Speaker Notes:** Highlight that this is a physics-and-semantics failure, not a shortage of dashboard alerts.

---

## Slide 4: Why Legacy Security Stacks Miss the Deadline
*Asynchronous userspace daemons cannot win races against in-memory exploits or fast PLCs*

- **Userspace Audit Race:** Async daemons observe syscalls after execution proceeds.
- **Cloud SIEM Latency:** Seconds-to-minutes pipelines lose races against fast physical processes.
- **Analyzer Overhead (Paper C v2, 10K PCAP):** TShark 13.73 us/pkt (182.0 MB), Zeek 48.80 us/pkt, Suricata 1,200.1 us/pkt (627.3 MB) cold batch.
- **Consequence:** Teams either fly blind or suffer false-shutdown risk.

> **Speaker Notes:** Frame TShark, Zeek, and Suricata respectfully: they excel at out-of-band forensics, whereas Sentinel covers deterministic inline enforcement.

---

## Slide 5: The Response-Time Hierarchy
*Matching enforcement latency strictly to physical and exploit timescales*

| Threat Class | Attack Timescale | Legacy Tool | Sentinel Layer |
| :--- | :--- | :--- | :--- |
| Packet flood / L2 spoof | 10-100 ns | Suricata / iptables | XDP / eBPF drop (43.4 ns/pkt) |
| Malformed binary frame | 10-50 ns | Userspace parser | C++20 -O3 .so (3.3-6.1 ns/pkt) |
| Fileless W+X shellcode | <1 us | Async Falco/Tetragon | Sync BPF-LSM SIGKILL (0% survival) |
| Unsafe PLC command | us-ms | Passive OT IDS | Inline CBF gate (547.5 ns) |
| Rare drift anomaly | ms-s | sklearn (3.1-3.5 ms) | 9.4 KB ONNX ORT (3.4-3.8 us) |
| Kill-chain triage | s-min | Cloud SIEM + LLM API | Air-gapped SOC + offline 1.5B SLM |

> **Speaker Notes:** This single table explains the entire platform architecture intuitively to both CTOs and non-technical board members.

---

## Slide 6: Solution Overview: Three-Plane Sovereign Architecture
*Layered containment designed so no single model failure can breach physical safety*

1. **Plane 1 - Kernel Enforcement:** eBPF/XDP drops and synchronous BPF-LSM policy.
2. **Plane 2 - Deterministic C++20 Guards & CBFs:** Five `.so` dissectors enforcing bounds checks and Control Barrier Functions.
3. **Plane 3 - Calibrated Edge AI & Air-Gapped SOC:** 100 opset-17 ONNX models (9.4 KB) + offline INT4 SLM + tamper-evident `.slab` storage.

**Design Invariant:** Neural L3 outputs cannot bypass deterministic L2 CBF clamps.

> **Speaker Notes:** Stress defense-in-depth: AI assists triage and multivariate detection, never sole actuation authority.

---

## Slide 7: Plane 1: Kernel eBPF/XDP & Synchronous W+X Enforcement
*Verified against CNCF Falco, Cilium Tetragon, and Suricata (Project #1)*

- **Drop Speed:** 43.4 ns/pkt in-kernel eBPF/XDP (1,024x faster than Suricata).
- **Synchronous W+X:** Immediate BPF-LSM `SIGKILL` (0.0% survival vs. 100% on async Falco/Tetragon).
- **Corpora:** BETH (1.14M rows), 120k XDP flood, 500k vault events.
- **Live Host:** Linux 7.0+, active `bpf` LSM, BTF verified.

> **Speaker Notes:** Keep focus on the structural advantage: synchronous LSM denial vs. post-hoc ring-buffer observation.

---

## Slide 8: Plane 2: Deterministic C++20 Guards & Control Barrier Functions
*Sub-30 ns wire parsing unified with compile-time century.hpp invariants*

- **5 Installed `.so` Plugins:** `ics` (21.8 KB), `ccsds` (26.3 KB), `net` (26.3 KB), `motion` (22.1 KB), `vision` (22.1 KB).
- **100 Canonical Pillars:** 86 wire + 14 core hosts + 15 Frontier Gates.
- **Safety Guarantee:** Zero-heap CBF clamps; 24/24 coupled RK4 twins + 2M zero-heap soaks.
- **Clean ABI:** Uniform `sentinel_plugin_get_descriptor()` C interface.

> **Speaker Notes:** Point out that Option A consolidation keeps all 100 pillars inside 5 clean plugins—zero plugin sprawl.

---

## Slide 9: Plane 3: Sovereign Air-Gapped SOC & Offline INT4 SLM
*Zero-cloud-egress operations verified 9/9 CTest inside decoupled sentinel-fs*

- **Zero-Symlink `sentinel-fs`:** `registry/` (189 MB) + `ir_registry/` (894 MB).
- **Offline `INF-03` SLM:** Qwen2.5-1.5B INT4 (909.9 MB), CPU-only: 1.45 s load, 8.8 tok/s.
- **CTest Qualification:** 9/9 PASS (3.51 s), Canary rollback, Qt6 Studio, PKI/RBAC.
- **Alert Compression:** 4,009.8x (24,059 -> 6 tickets); 4.39 us synchronous SOAR.

> **Speaker Notes:** Be upfront: 8.8 tok/s on CPU is built for concise incident summaries and structured playbooks—not long chatbot essays—without a GPU.

---

## Slide 10: Signed Supply-Chain Hot-Patching (.spkg + Wasm3 + eBPF)
*Track 1: Zero-reboot signed updates across kernel and userspace sandboxes*

- **Format:** `ARYOSPKG` 4-way Merkle SHA-256 + Ed25519 covering 6 typed kinds.
- **eBPF:** 12/12 CO-RE `.bpf.o` pass live Linux 7.0 verifier (10.89-14.79 ms).
- **Wasm3:** 25/25 panic-elided Rust `#![no_std]` (425-720 B); 2.5M `libm3.a` runs (37.9-61.3 ns pinned).
- **Tamper Proof:** 100.0% `.spkg` catch vs. 0.0% unsigned.

> **Speaker Notes:** Highlight the operational payoff for utilities: patch a new CVE rule in milliseconds without rebooting a plant server.

---

## Slide 11: Empirical Pillar A: 134.60M Sanitized Fuzz Runs & -O3 Speed
*Paper C Expanded v2: Clang 21.1.8 libFuzzer + ASan + UBSan + 10K PCAP diff*

- **Fuzzing:** 134,599,343 live sanitized runs (0 crashes/UB/hangs).
- **Dictionary Gain:** `ics-guard` +91.0% edge coverage (189 -> 361).
- **Production -O3:** 3.3-6.1 ns/pkt (163-304 Mpps); 25.4 ns chained; 13.0 MB RSS.
- **Real Faults Caught:** AppArmor dotfile restriction + OpenVINO/TBB `dlclose()` segfault.

> **Speaker Notes:** Also note honestly: in-memory compute excludes NIC DMA, and dynamic fuzzing is L2/L3 assurance rather than L4 formal proof.

---

## Slide 12: Empirical Pillar B: 100/100 Real-Dataset L3 ONNX Models
*Paper B Expanded v2: Replacing synthetic waves with 11 real public corpora*

- **Models:** 100/100 opset-17 ONNX (9.4 KB each, 962,600 B total).
- **11 Real Corpora:** OPSSAT-AD (0.9444), BETH (0.9746), WiFi CSI (0.9992), HDFS (0.9171), GenAI (0.8442), BATADAL (0.8369), MSL (0.6115), etc.
- **Calibration:** ECE 0.23909 -> 0.07102 (3.37x); parity <= 1.07e-6.
- **Honesty:** 31 `L3-EMPIRICAL`, 69 `L3-DOMAIN-PROXY`; 11 legacy mismatches documented.

> **Speaker Notes:** Investors and academic reviewers respect honesty: flagging proxy pillars and removing synthetic AUROC=1.0000 claims dramatically raises credibility.

---

## Slide 13: Scientific Edge: Rare-Class Platt Sign Guard & Batch-1 Pareto
*Live proof of Theorem 1 and 19x-1,012x faster inference vs. classical ML*

- **Theorem 1 Rescue:** Guard rescued 6/6 rare `hai_86ch` pillars (+0.3567 mean AUROC) while preserving genuine `bgl_128ch` inversions.
- **Speedup (3.4-3.8 us, 9.4 KB):** 19-21x vs. PCA, 21-24x vs. OC-SVM, 861-997x vs. LOF, 932-1,012x vs. IsolationForest.
- **No Point-Adjust:** Honest NASA MSL window-lag and FGSM/PGD-10 stress reporting.

> **Speaker Notes:** This slide demonstrates real algorithmic sophistication—far beyond calling off-the-shelf scikit-learn.

---

## Slide 14: Operational Proof & Qualification Ledger
*Continuous, reproducible engineering verification as of December 28, 2026*

| Layer | Result | Evidence |
| :--- | :--- | :--- |
| Core CTests | 84/84 PASS | All core repos + SOC 9/9 |
| New Dec 27 CTests | 2 Track 1 + 6 Paper C PASS | Wasm3, native, ASan/UBSan replay, -O3 smoke |
| Docker Matrix | 90/90 Clean | Scenario 05 3/3 quorum |
| Qualification v3 | 50/50 PASS | 50/50 1-byte tamper caught |
| Dataset | Sentinel-50-CPS v1.0.0 | 50 captures, 47.31 MB, CC-BY-4.0 |
| Paper Suites | 21/21 PASS | Track 1, Paper B v2, Paper C v2 (70 PDFs total) |

> **Speaker Notes:** Remind evaluators that the entire stack runs reproducibly under CMake/CTest—no slideware.

---

## Slide 15: Flagship Wedge 1: ics-guard (SKUs #01-#10)
*Immediate critical-infrastructure entry via passive 14-30 day shadow audits*

- **10 SKUs:** Substation, S7 PLC, Modbus, PMU, Water, Nuclear, Pipeline, LNG, Rail, Smelter.
- **Zero-Risk Entry:** Read-only TAP/SPAN shadow pilot (14-30 days).
- **Ready Assets:** `30day_shadow_pilot_loi.pdf` + water demo MP4.
- **Conversion:** EUR 3K-15K/site/yr license after audit.

> **Speaker Notes:** Utilities never buy inline blocking on day one; always lead with passive shadow-mode discovery.

---

## Slide 16: Flagship Wedge 2: Sovereign Air-Gapped SOC
*Target buyer: defense, central banks, energy, hospitals barred from cloud SIEMs*

- **Zero Cloud Egress:** Full stack + `.slab` vault + offline INT4 SLM inside air-gapped VLANs.
- **Compliance Fit:** NIS2, IEC 62443, data sovereignty.
- **Packaging:** Clean `sentinel-fs` decoupling + `.deb` targets.
- **Pricing:** EUR 15K-60K/yr SOC cluster + edge nodes.

> **Speaker Notes:** Position this against Splunk/QRadar total cost of ownership and cloud-LLM privacy objections.

---

## Slide 17: Full 50-SKU Ecosystem Map (Five Cartridges)
*Expanding account value without incorporating separate companies*

| Cartridge | SKUs | Focus | Treatment |
| :--- | :--- | :--- | :--- |
| `ics-guard` | 10 | Power, water, oil/gas, rail | Core Wave-1 wedge |
| `ccsds-guard` | 10 | UAV, satcom, rover | Grant / OEM SKU |
| `net-guard` | 9 | 5G, GOOSE/SV, ITCH, PQC | OEM licensing SKU |
| `motion-guard` | 10 | Cobot, CAN-FD, TSN | OEM / ProtoProof |
| `vision-guard` | 11 | RTSP, GigE, RAM ToF | Partner / WaveCare |

> **Speaker Notes:** Crucial discipline slide: 50 SKUs show depth, NOT 50 simultaneous sales pitches.

---

## Slide 18: Competitive Landscape Matrix
*Positioning honestly against incumbent OT, eBPF, SIEM, and IDS tools*

| Platform | Inline Block | Physics CBF | Sync W+X | Air-Gap SLM | Signed .spkg | RSS |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Claroty/Nozomi/Dragos | Rare (passive) | No | No | Cloud | No | High |
| Suricata 8.0.3 | IPS | No (16.7%) | No | No | No | 627 MB |
| Zeek 9.0.2 | Monitor | No (0%) | No | No | No | Container |
| Falco / Tetragon | Alert/async | No | Async | No | No | Mod-High |
| Splunk / QRadar | SIEM | No | No | Cloud/Heavy | No | Multi-GB |
| **Aryorithm Sentinel** | **Yes (ns)** | **Yes** | **Sync SIGKILL** | **Yes (CPU)** | **Yes** | **13 MB (.so)** |

> **Speaker Notes:** Acknowledge incumbents' strengths (massive L7 signatures, global sales, existing deployments); Sentinel wins on deterministic inline physics, air-gap sovereignty, and footprint.

---

## Slide 19: Why Now: Regulatory & Market Catalysts (2026-2027)
*Compliance deadlines turning security assurance into mandatory budget*

- **EU CRA:** Drives demand for reproducible fuzzing (`ProtoProof`) and signed updates (`.spkg`).
- **NIS2 / IEC 62443:** Mandates immutable evidence and active OT defense.
- **EU AI Act Art. 15:** Pulls calibrated Edge AI (`Paper B v2`) and agentic guardrails (`BoundAI`).
- **Sovereignty:** Growing preference for zero-cloud-egress on-prem security.

> **Speaker Notes:** Tie every product wedge directly to an enforceable statutory or procurement deadline.

---

## Slide 20: Dual-Wedge Go-to-Market Motion
*Pairing fast pure-software revenue with larger enterprise shadow pilots*

- **Wedge A (EUR 2.5K-5K):** Passive 14-30 day OT/SOC shadow pilot converting to EUR 15K-60K/yr.
- **Wedge B (EUR 1.5K-3.5K):** Pure-software `ProtoProof` parser audit converting to EUR 5K/qtr retainers.
- **Channel:** OT integrators, university labs, NATO DIANA / CR14.
- **Outbound:** Lead with sealed JSON ledgers and 2-page technical brief.

> **Speaker Notes:** Investors love a dual wedge: Wedge B proves fast cash velocity while Wedge A builds high-ACV enterprise moat.

---

## Slide 21: Business Model & Indicative Pricing Tiers
*Software-first gross margins with modular expansion paths (no custom hardware manufacturing)*

| Offer | Indicative Price (EUR) | Billing | Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof Rapid | 1,500 | Fixed (5-7 d) | 1 parser |
| ProtoProof CRA Pack | 3,500 | Fixed (10-14 d) | Up to 4 parsers |
| ProtoProof Retainer | 5,000/qtr | Recurring | Fleet CI |
| Aryorithm Shadow Pilot | 2,500-5,000 | One-time | Passive OT audit |
| Edge OT Guard | 3,000-15,000/yr | Annual/site | Utilities |
| Sovereign SOC | 15,000-60,000/yr | Annual/cluster | Defense/banking |
| OEM Licensing | 20,000-100,000+ | NRE + royalty | Space/5G/robotics |

> **Speaker Notes:** All pricing is explicitly indicative—calibrated to clear European SMB/utility procurement thresholds without multi-quarter board sign-off.

---

## Slide 22: Corporate Structure & Spinout Optionality
*One disciplined legal entity first; spin out only on validated pull*

- **One Legal Entity:** Aryorithm holds all IP, grants, and revenue.
- **Market-Facing Brands:** Blackbox Sentinel (OT/SOC), ProtoProof (fuzzing/CRA), BoundAI (AI safety VC narrative).
- **Not Standalone Startups:** `Sentinel-50-CPS`, `TwinQual`, 50 SKUs, `P05-P99` research IP.

> **Speaker Notes:** This slide reassures sophisticated investors that you understand focus and capital discipline.

---

## Slide 23: Scholarly, Dataset & Publication Moat
*10 seven-venue suites (70 PDFs), 7 Elsevier triads, 6 theses (576 pp.)*

- **Preprints & Data:** Zenodo `23598779`, SSRN `7753821`, `Sentinel-50-CPS v1.0.0`.
- **Tier S Suites:** Project #0, Project #1, Track 1, Paper C v2, Project #2 (S/A).
- **Tier A & Triads:** Paper B v2, 7 Elsevier submission triads, Projects #3-#6.
- **Theses:** 6 M.Sc. monographs (576 pp.) + 14-slide deck.

> **Speaker Notes:** Peer-reviewed depth creates massive trust with European grant committees, labs, and CISOs—impossible for copycats to fake quickly.

---

## Slide 24: Honest Engineering Boundaries & Risk Register
*Proactive transparency that strengthens technical due diligence*

| Risk | Current Reality | Mitigation |
| :--- | :--- | :--- |
| Hardware roots | No physical TPM 2.0/DPU/TDX locally | Ed25519 today; pilot IPC validation |
| L4 solvers | Z3/dReal/Lean 4 absent locally | Honest L2/L3 scope; lab partners |
| 69/100 proxy models | Domain proxies only | Pilot telemetry onboarding |
| Adversarial ML | PGD-10 drops P31 to 0.306 | Mandatory L2 CBF shield |
| Multi-VM HA | 4-VM rollout deferred | Directive #10 |
| Revenue | Pre-revenue today | Wave-1 audits & shadow pilots |

> **Speaker Notes:** Never hide gaps in deep-tech diligence. Stating what is missing—and how you mitigate it—wins senior technical reviewers instantly.

---

## Slide 25: Ecosystem Readiness & Accelerator Channels
*Assets already prepared in direction6_launch_kit/ and startup_kits/*

- **Visa Kits:** Estonia, Finland, Netherlands BV, Canada.
- **Programs:** Intel Liftoff, NVIDIA Inception, NATO DIANA / CR14, EU Digital Europe (Jan 14, 2027).
- **Media & LOIs:** 5 MP4 demos + SRT, shadow-pilot LOI PDF, ProtoProof 2-pp. brief.
- **Manual Check:** Confirm real co-founders & office address before filing.

> **Speaker Notes:** Note the imminent January 14, 2027 EU Digital Europe deadline and confirm all legal entity facts first.

---

## Slide 26: 18-Month Roadmap & Execution Milestones
*Phased transition from verified TRL 6-7 software to recurring commercial revenue*

- **Months 1-3:** Incorporate, apply to grants/accelerators, close 2-3 ProtoProof audits, submit Wave-1 papers.
- **Months 4-6:** 2-3 OT/SOC shadow pilots, 4-VM HA rollout, physical TPM 2.0 on IPC.
- **Months 7-12:** Annual license conversions, self-serve ProtoProof CI, Sentinel-78-CPS, BoundAI pilot.
- **Months 13-18:** Evaluate BoundAI spinout; OEM NRE licensing.

> **Speaker Notes:** Every quarter ties technical milestones directly to commercial revenue or non-dilutive grant validation.

---

## Slide 27: Leadership, Advisors & Governance
*Founder-verified team placeholder (no unconfirmed names included)*

- **Founder & Chief Systems Architect:** Kamran Saberifard (Mehr Astan University).
- **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]`
- **Next Key Hires:** EU OT Sales Engineer, Embedded/HIL QA Engineer, CRA/IEC 62443 Compliance Lead.

> **Speaker Notes:** Intentionally scrubbed of unconfirmed placeholder personas to keep this deck 100% due-diligence safe.

---

## Slide 28: Strategic Use of Funds / Pilot Ask
*Capital-efficient path to hardware-in-the-loop proof and European commercial pilots*

- **Customer Ask:** 14-30 d shadow pilot (EUR 2.5K-5K) or 5-14 d ProtoProof audit (EUR 1.5K-3.5K).
- **Indicative Pre-Seed Allocation (EUR 250K-500K):** 45% HIL/TPM/ARM64 lab & engineering, 30% EU pilots & OT sales, 15% legal/IP/incorporation, 10% cloud compute & contingency.

> **Speaker Notes:** Ties investment directly to closing the exact hardware gaps disclosed on Slide 24.

---

## Slide 29: Summary: Why Aryorithm Wins
*Three structural moats that compound over time*

1. **Deterministic Physics + Kernel Speed:** Sub-50 ns drops, sync W+X `SIGKILL`, 3.3-6.1 ns `-O3` guards, CBF invariance.
2. **Air-Gapped Sovereignty:** Zero cloud egress, `.slab` vaults, signed `.spkg`, offline CPU INT4 SLM.
3. **Empirical Honesty:** 134.60M fuzz runs, 100 real-data ONNX models, 92 CTests, transparent L2/L3 vs. L4 boundaries.

> **Speaker Notes:** Leave the room remembering three crisp pillars: speed/physics, sovereignty, and verified proof.

---

## Slide 30: Appendix: Key File & Evidence Index
*Every claim in this deck maps to a reproducible local artifact*

- Preprints/Data: `ssrn.7753821`, `zenodo.23598779`, `Sentinel-50-CPS v1.0.0`.
- Papers: Track 1, Paper B v2, Paper C v2 (all 7/7 PASS).
- Reports: Master Papers Table (4 pp.), Master Startup Dossier (7 pp.), ProtoProof Brief (2 pp.).
- Media/LOIs: 5 MP4 demos + `30day_shadow_pilot_loi.pdf`.

> **Speaker Notes:** Available instantly during live due-diligence or technical committee interviews.

---

## Slide 31: Contact & Next Step
*Request a 20-minute live demo, mutual NDA, or redacted JSON ledger*

**Kamran Saberifard** — Chief Systems Architect, **Aryorithm**
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
- Email: `kamran.saberifard@aryorithm.com` | `kamran.saberifard@stu.mehrastan.ac.ir`
- Web: `https://www.aryorithm.com`
- DOIs: `10.5281/zenodo.23598779` | `10.2139/ssrn.7753821`

**Next Step:** Schedule a 20-minute technical walkthrough for Offer A (passive OT/SOC shadow pilot) or Offer B (ProtoProof parser audit).

> **Speaker Notes:** Close cleanly and invite one concrete action: scoping call, NDA, or demo.

---

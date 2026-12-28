# Aryorithm / Blackbox Sentinel - All 19 Full Institutional Business Plans (Expanded v2)

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Date:** December 28, 2026 | **Scope:** 19 Complete 20-Section Business Plans (incl. Monthly Cash Flows, 3x3 Sensitivity, Objections, Checklists, KPIs & Outbound Scripts)  
**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0` (CC-BY-4.0)

> **Strict Financial & Engineering Honesty Notice:** The ecosystem is **pre-revenue** with zero audited paid invoices logged to date. Every revenue, OpEx, cash-flow, sensitivity, and break-even table is a Python-computed **illustrative planning assumption**—NOT historical results or guaranteed forecasts. Items tagged `NO` (incl. `Sentinel-50-CPS`, SKUs `#5-#8/#15-#17`, `TwinQual`, `P05-P99`) are NOT recommended as standalone VC startups. No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean 4) exist locally.

## Master Index (All 19 Full 20-Section Plans)

| # | Entity / Project | Tier | Standalone Startup? | Y1 Base Rev.* | Y3 Base Rev.* |
| :---: | :--- | :---: | :--- | ---: | ---: |
| 1 | Aryorithm (Parent Holding Entity) | Tier S | YES - Sole Parent Legal Entity | EUR 82,000 | EUR 623,000 |
| 2 | Blackbox Sentinel (Core Runtime & aryo CLI) | Tier S | YES - Flagship Product Suite (inside Aryorithm) | EUR 24,500 | EUR 290,000 |
| 3 | Sovereign Air-Gapped SOC (sentinel-soc-enterprise) | Tier S | YES - Primary Enterprise Revenue Line (inside Aryorithm) | EUR 35,000 | EUR 315,000 |
| 4 | ics-guard (Deterministic OT/SCADA Safety Gate, SKUs #01-#10) | Tier S | YES - Strongest Immediate OT Commercial Wedge | EUR 30,000 | EUR 290,000 |
| 5 | ccsds-guard (Space & UAV Telecommand, 10 SKUs) | Tier B | NO - Internal SKU / OEM Licensing Module Only | EUR 0 | EUR 75,000 |
| 6 | net-guard (5G, O-RAN, GOOSE/SV & PQC, 9 SKUs) | Tier B | NO - Internal SKU / OEM Licensing Module Only | EUR 0 | EUR 90,000 |
| 7 | motion-guard (Robotics, CAN-FD & TSN, 10 SKUs) | Tier B | NO - Internal SKU / OEM Licensing Module Only | EUR 0 | EUR 75,000 |
| 8 | vision-guard (RTSP, GigE & RAM Privacy, 11 SKUs) | Tier B | NO - Internal SKU / SDK Module Only | EUR 4,000 | EUR 30,000 |
| 9 | Sentinel-50-CPS v1.0.0 & Qualification v3.0 | Tier B | NO - Open Dataset & Credibility Asset (NOT a Startup) | EUR 0 | EUR 0 |
| 10 | ProtoProof / FuzzForge OT / ParserShield | Tier S | YES - Best Near-Term Pure-Software Startup / Cash-Flow Wedge | EUR 57,000 | EUR 345,000 |
| 11 | SigPatch / ZeroReboot / HotRune (Track 1 .spkg) | Tier A | CONDITIONAL - Strong Feature Inside Aryorithm First | EUR 12,000 | EUR 120,000 |
| 12 | BoundAI / GuardRail Physics / TRiSMGate | Tier A | YES - Best Standalone AI-Safety VC / Accelerator Spinout | EUR 54,500 | EUR 624,000 |
| 13 | CalibEdge / PlattGuard / DriftProof AI | Tier A | CONDITIONAL - Launch as ProtoProof Add-On Module First | EUR 4,000 | EUR 42,000 |
| 14 | WaveCare / StillSense / ZeroCam Health | Tier A | CONDITIONAL - Partner-Triggered Vertical Spinout Only | EUR 0 | EUR 144,000 |
| 15 | OrbitLock / TeleShield (Space & UAV Licensing Label) | Tier B | NO - OEM Licensing & Grant Label Only | EUR 0 | EUR 50,000 |
| 16 | SliceGuard / GridWire / QuantWire (OEM Label) | Tier B | NO - Carrier / Appliance OEM Licensing Label Only | EUR 0 | EUR 60,000 |
| 17 | CobotBarrier / KinemaSafe (Robotics OEM Label) | Tier B | NO - Embedded Robotics OEM Licensing Label Only | EUR 0 | EUR 50,000 |
| 18 | TwinQual / CyberActuary (Assurance & Risk Lab) | Tier B | NO - Grant / Consulting Unit Inside Aryorithm | EUR 0 | EUR 40,000 |
| 19 | Extreme-Physics Pillar IP (P05-P99 Research Backlog) | Tier B | NO - Long-Term Patent & Academic Research Backlog (NOT a Startup) | EUR 0 | EUR 0 |

---

## Plan #1: Aryorithm (Parent Holding Entity)
**Tier:** Tier S | **Standalone Startup Verdict:** `YES - Sole Parent Legal Entity`  
**Tagline:** *Unified sovereign cyber-physical defense IP, platforms, and spinout holding company* | **Artifact:** `startup_portfolio_2026_12_28/ + direction6_launch_kit/ + blackbox-sentinel/`

### 1. Executive Summary & Viability Determination
Serve as the single incorporated legal entity owning all Blackbox Sentinel IP, executing pilot contracts, filing dual-use/EU grants, and incubating focused commercial product brands without premature corporate fragmentation. Verdict: **YES - Sole Parent Legal Entity**. Primary proof anchor: 15 compiled C++20/eBPF/AI repositories; 92 active CTests (100% passing: 84 core + 2 Track 1 + 6 Paper C); 90/90 clean Docker scenarios; 62 CLI recipes installed in /usr/local/bin/aryo.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Serve as the single incorporated legal entity owning all Blackbox Sentinel IP, executing pilot contracts, filing dual-use/EU grants, and incubating focused commercial product brands without premature corporate fragmentation. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Fragmenting 15 interconnected C++20/eBPF/AI repositories across multiple premature legal entities splits IP ownership, triples accounting and regulatory compliance costs, weakens grant-committee scoring, and delays enterprise procurement.  
**Cost of Inaction:** Missed EU Digital Europe / NATO DIANA deadlines, diluted founder bandwidth across legal admin, and stalled procurement when CISOs demand one accountable counterparty with clean IP chain-of-title.

### 4. Product & Technical Architecture Specification
Three-plane spine under one C ABI (sentinel_plugin_get_descriptor): Plane 1 (Linux eBPF/XDP + BPF-LSM + signed ARYOSPKG .spkg); Plane 2 (5 flagship C++20 .so dissectors + 100 compile-time century.hpp pillars + zero-heap CBFs); Plane 3 (100 opset-17 9.4 KB ONNX models + offline INF-03 INT4 SLM + tamper-evident .slab CAS vaults).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 15 compiled C++20/eBPF/AI repositories; 92 active CTests (100% passing: 84 core + 2 Track 1 + 6 Paper C); 90/90 clean Docker scenarios; 62 CLI recipes installed in /usr/local/bin/aryo.
- **Secondary Proof & Baselines:** 10 seven-venue academic suites (70 official-template PDFs; Track 1, Paper B v2, and Paper C v2 all 7/7 PASS at 0.0pt overfull); 7 Elsevier submission triads; 6 M.Sc. thesis monographs (576 pp.) + 14-slide defense deck.
- **Provenance & Lineage:** SSRN 10.2139/ssrn.7753821; CERN/Zenodo 10.5281/zenodo.23598779; Sentinel-50-CPS v1.0.0 (CC-BY-4.0); qual-v3 (50/50 PASS); Master Papers Table (4 pp.) & Master Startup Dossier (7 pp.).

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** EU/national utilities, regulated banks, defense contractors, hardware OEMs, and dual-use/academic grant agencies.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | VP Engineering / CISO / Plant Security Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | Principal Linux/OT/Embedded Security Architect | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Managing Director / Procurement / Grant Panel | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Legal/NDA review, inline-risk conservatism, pre-revenue status |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU CRA | Signed update & fuzz-testing readiness | Track 1 .spkg + Paper C CTest ledgers |
| EU NIS2 | Active resilience & immutable incident logs | .slab tamper-evident vault + SOC mapping |
| IEC 62443 | Zone/conduit enforcement & SDL-4 testing | ics-guard + ProtoProof JSON reports |
| EU AI Act Art. 15 | Robustness, calibration & safety clamping | Paper B v2 ECE/Thm. 1 + BoundAI CBF |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Claroty / Nozomi / Dragos | High (asset discovery) | Rarely inline physics | Cloud/hybrid | High license |
| Splunk / QRadar | SIEM maturity | No OT CBF/eBPF | Heavy/cloud-first | Very high TCO |
| Falco / Tetragon | Strong K8s eBPF | Async W+X (100% surv.) | No OT/SLM | Open-core/ent. |
| ForAllSecure / Defensics | Mature fuzzing | No inline OT defense | N/A | High annual fee |
| Aryorithm (Parent Stack) | 10 suites / 92 CTests | Yes (ns CBF + sync LSM) | Zero cloud egress | Lean software |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Dual Wave-1 wedge: Offer B (ProtoProof 5-14 day pure-software parser audit, EUR 1.5K-3.5K) for immediate cash velocity + Offer A (14-30 day passive read-only TAP/SPAN OT/SOC shadow pilot, EUR 2.5K-5K) converting to annual licenses.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Strict CMake/CTest engineering; zero-symlink sentinel-fs storage decoupling; Debian (.deb) packaging; mutual NDA before every engagement; remote-first EU deployment; resumable offline asset downloader (15/15 --verify-only PASS).

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof Audit (avg) | EUR 2,500 | Fixed fee (5-14 d) | OEM firmware/QA teams |
| ProtoProof CI Retainer | EUR 5,000/qtr | Recurring quarterly | Multi-parser fleet |
| OT/SOC Shadow Pilot | EUR 3,500 avg | One-time 14-30 d POC | Utilities, water, plants |
| Edge OT Guard (ics-guard) | EUR 6,000/yr | Annual / site (3K-15K) | Substations, factories |
| Sovereign SOC Cluster | EUR 25,000/yr | Annual / cluster (15K-60K) | Defense, banking, energy |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~26 units/yr @ EUR 6,000. Gross margin assumption: 86%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 45,100 | EUR 6,314 | EUR 38,786 | EUR 121,500 | EUR -82,714 | EUR -82,714 |
| Conservative | Year 2 | EUR 149,050 | EUR 20,867 | EUR 128,183 | EUR 261,000 | EUR -132,817 | EUR -215,531 |
| Conservative | Year 3 | EUR 342,650 | EUR 47,971 | EUR 294,679 | EUR 468,000 | EUR -173,321 | EUR -388,852 |
| Base | Year 1 | EUR 82,000 | EUR 11,480 | EUR 70,520 | EUR 135,000 | EUR -64,480 | EUR -64,480 |
| Base | Year 2 | EUR 271,000 | EUR 37,940 | EUR 233,060 | EUR 290,000 | EUR -56,940 | EUR -121,420 |
| Base | Year 3 | EUR 623,000 | EUR 87,220 | EUR 535,780 | EUR 520,000 | EUR 15,780 | EUR -105,640 |
| Upside | Year 1 | EUR 135,300 | EUR 18,942 | EUR 116,358 | EUR 168,750 | EUR -52,392 | EUR -52,392 |
| Upside | Year 2 | EUR 447,150 | EUR 62,601 | EUR 384,549 | EUR 362,500 | EUR 22,049 | EUR -30,343 |
| Upside | Year 3 | EUR 1,027,950 | EUR 143,913 | EUR 884,037 | EUR 650,000 | EUR 234,037 | EUR 203,694 |

**Illustrative Capital / Budget Allocation (Target: EUR 350,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| R&D & Physical HIL/TPM Lab | 45% | EUR 157,500 | TPM 2.0 IPCs, S7/Modbus PLC bench, ARM64 boards, kernel 5.15-7.x CI |
| EU Pilots, Sales & Compliance | 30% | EUR 105,000 | Outbound, shadow-pilot delivery, CRA/NIS2 pre-audit packaging |
| Legal, Incorporation & IP | 15% | EUR 52,500 | OU/Oy/BV/Corp setup, trademark/domain clearance, NDA/DPA |
| Cloud Compute & Contingency | 10% | EUR 35,000 | Xeon AMX/GPU benchmark credits & 10% buffer |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** M1-6: Founder + part-time OT outbound & legal counsel. M6-12: (1) EU OT Sales Engineer, (2) Embedded Linux/HIL QA Engineer. M12-18: (3) CRA/IEC 62443 Compliance Lead.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Incorporate entity; submit EU Digital Europe (Jan 14, 2027), Intel Liftoff & visa pack | Entity ID + 2-3 ProtoProof audits + 2 LoRs |
| Q2 (M4-M6) | Acquire S7/Modbus PLC + TPM 2.0 IPC; run Directive #1 & #10 (4-VM HA) | 2-3 passive OT/SOC shadow pilots complete |
| Q3-Q4 (M7-M12) | Convert pilots to annual ARR; package self-serve ProtoProof CI; Sentinel-78-CPS | EUR 80K-150K annualized run-rate target |
| Y2 H1-H2 | Expand partner integrator channel; evaluate BoundAI separate VC spinout | 3-7 SOC clusters + 10-18 OT sites (Base) |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Pre-revenue / slow sales | High / High | No audited paid invoices logged yet | Lead with EUR 1.5K-3.5K fast-turnaround ProtoProof audits |
| Founder bandwidth | High / Med | Single core architect across 15 repos | Freeze non-core SKUs (#5-#8, #15-#19); focus on 2 wedges |
| Missing physical HW | Med / High | No local TPM 2.0, DPU, TDX, or PLC rig | State honestly; fund HIL bench from pre-seed/pilot cash |
| L4 solver absence | Low / Med | Z3/dReal/Lean 4 absent locally | Frame strictly as L1-L3 engineering assurance |
| Placeholder draft bios | Med / High | Unverified names/address in legacy NL draft | Replace with signed committed facts before external filing |
| Incumbent lock-in | Med / Med | Claroty/Splunk entrenched in large firms | Target mid-market SMBs & air-gapped sovereignty niches |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 11,250 | EUR -11,250 | EUR -11,250 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 11,250 | EUR -11,250 | EUR -22,500 |
| M03 | EUR 1,640 | EUR 230 | EUR 1,410 | EUR 11,250 | EUR -9,840 | EUR -32,340 |
| M04 | EUR 2,460 | EUR 344 | EUR 2,116 | EUR 11,250 | EUR -9,134 | EUR -41,474 |
| M05 | EUR 4,100 | EUR 574 | EUR 3,526 | EUR 11,250 | EUR -7,724 | EUR -49,198 |
| M06 | EUR 5,740 | EUR 804 | EUR 4,936 | EUR 11,250 | EUR -6,314 | EUR -55,512 |
| M07 | EUR 7,380 | EUR 1,033 | EUR 6,347 | EUR 11,250 | EUR -4,903 | EUR -60,415 |
| M08 | EUR 9,020 | EUR 1,263 | EUR 7,757 | EUR 11,250 | EUR -3,493 | EUR -63,908 |
| M09 | EUR 10,660 | EUR 1,492 | EUR 9,168 | EUR 11,250 | EUR -2,082 | EUR -65,990 |
| M10 | EUR 12,300 | EUR 1,722 | EUR 10,578 | EUR 11,250 | EUR -672 | EUR -66,662 |
| M11 | EUR 13,940 | EUR 1,952 | EUR 11,988 | EUR 11,250 | EUR 738 | EUR -65,924 |
| M12 | EUR 14,760 | EUR 2,066 | EUR 12,694 | EUR 11,250 | EUR 1,444 | EUR -64,480 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 327,075 | EUR 281,284 | EUR 520,000 | EUR -238,716 |
| Price -30% | Vol Base | EUR 436,100 | EUR 375,046 | EUR 520,000 | EUR -144,954 |
| Price -30% | Vol +25% | EUR 545,125 | EUR 468,807 | EUR 520,000 | EUR -51,193 |
| Price Base | Vol -25% | EUR 467,250 | EUR 401,835 | EUR 520,000 | EUR -118,165 |
| Price Base | Vol Base | EUR 623,000 | EUR 535,780 | EUR 520,000 | EUR 15,780 |
| Price Base | Vol +25% | EUR 778,750 | EUR 669,725 | EUR 520,000 | EUR 149,725 |
| Price +30% | Vol -25% | EUR 607,425 | EUR 522,385 | EUR 520,000 | EUR 2,385 |
| Price +30% | Vol Base | EUR 809,900 | EUR 696,514 | EUR 520,000 | EUR 176,514 |
| Price +30% | Vol +25% | EUR 1,012,375 | EUR 870,643 | EUR 520,000 | EUR 350,643 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We cannot put an inline blocker in front of a live PLC/server. | Every pilot starts strictly read-only/passive via TAP/SPAN ports or dry-run audit mode—zero inline interception until you authorize promotion. |
| We already deployed Claroty / Nozomi / Splunk / Falco. | We complement discovery and cloud/async tools by closing the deterministic inline physics gap (547.5 ns vs. Suricata 16.67% / Zeek 0%) and synchronous W+X gap (0.0% vs. 100% survival). |
| Is your company too early / pre-revenue? | Yes, we disclose pre-revenue status plainly. Our 92 active CTests, 134.60M fuzz runs, 100 real-dataset ONNX models, and 70 compiled PDFs de-risk the technology far beyond typical MVPs. |
| What about physical TPM 2.0 / DPU hardware? | The interface is hardware-ready and Ed25519 VM-attested today; physical TPM 2.0 and SmartNIC benchmarks are scoped explicitly for pilot hardware. |
| Does the offline SLM require expensive GPUs? | No. INF-03 Qwen2.5-1.5B INT4 loads in 1.45 s and runs CPU-only (~8.8 tok/s) for concise triage inside air-gapped VLANs; GPU is optional for heavier RAG. |
| What if an ML model is attacked via FGSM/PGD? | We measured PGD-10 degradation openly (e.g., P31: 0.569 -> 0.306). Deterministic L2 CBFs stay strictly beneath L3 ML so neural evasion cannot breach physical limits. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: Aryorithm (Tier S)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built Aryorithm to solve a specific problem: Fragmenting 15 interconnected C++20/eBPF/AI repositories across multiple premature legal entities splits IP ownership, triples accounting and regulatory compliance costs, weakens grant-committee scoring, and delays enterprise procurement.. Verified locally (Dec 2026): 15 compiled C++20/eBPF/AI repositories. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #2: Blackbox Sentinel (Core Runtime & aryo CLI)
**Tier:** Tier S | **Standalone Startup Verdict:** `YES - Flagship Product Suite (inside Aryorithm)`  
**Tagline:** *Driver-level eBPF/XDP packet drops, synchronous W+X SIGKILL, and CBF runtime defense* | **Artifact:** `blackbox-sentinel/ + sentinel-stack/ + same_machine_kernel_ebpf_benchmark_papers/`

### 1. Executive Summary & Viability Determination
Deliver the core sovereign Linux runtime protecting edge IPCs and critical servers from network floods, memory exploits, and unsafe control-plane actions without reboots or cloud dependencies. Verdict: **YES - Flagship Product Suite (inside Aryorithm)**. Primary proof anchor: 43.4 ns/pkt in-kernel eBPF/XDP drop (1,024x faster than Suricata); 100.0% synchronous W+X SIGKILL (0.0% exploit survival vs. 100.0% on CNCF Falco & Cilium Tetragon, Project #1).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Deliver the core sovereign Linux runtime protecting edge IPCs and critical servers from network floods, memory exploits, and unsafe control-plane actions without reboots or cloud dependencies. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Userspace detection daemons (Auditd, Falco, Tetragon) consume ring-buffer events asynchronously after code executes—losing the race against fileless shellcode and high-rate packet floods.  
**Cost of Inaction:** Host takeover before alert dispatch, lateral movement across OT gateways, multi-hour downtime for emergency kernel patching, and uncontrolled escalation into physical equipment.

### 4. Product & Technical Architecture Specification
Core host binaries (blackbox-essential, blackbox-sentinel, sentinel-nexus gRPC :50051, sentinel-shamir-vault), 62 recipes in /usr/local/bin/aryo, Linux 7.0+ active bpf LSM + 7.08 MB BTF, loading 5 flagship .so plugins.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 43.4 ns/pkt in-kernel eBPF/XDP drop (1,024x faster than Suricata); 100.0% synchronous W+X SIGKILL (0.0% exploit survival vs. 100.0% on CNCF Falco & Cilium Tetragon, Project #1).
- **Secondary Proof & Baselines:** blackbox-sentinel 6/6 CTest (0.33s, 30/30 plugins + 34 modules, TestModulesHardened 127/127); sentinel-century-pillars 8/8 CTest (24/24 RK4 twins, 2M zero-heap soaks); Scenario 05 3/3 quorum live.
- **Provenance & Lineage:** Project #1 (same_machine_kernel_ebpf_benchmark_papers/, 7 PDFs, Tier S); BETH 1.14M rows, 120k XDP flood, 500k vault events; SSRN 7753821; Zenodo 23598779.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** OT infrastructure architects, defense Linux integrators, sovereign cloud operators, and critical-facility sysadmins.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Lead Linux Security Engineer / OT Architect | Needs fast, verifiable technical proof |
| Technical Evaluator | Kernel/SRE Engineer verifying BPF-LSM overhead | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Head of IT/OT Infrastructure / CISO | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Legacy pre-5.15 kernels; fear of kernel-hook false kills |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU NIS2 | Continuous host resilience & rapid containment | BPF-LSM synchronous denial + event log |
| IEC 62443-3-3 | Host hardening & least-privilege execution | W+X enforcement + signed .spkg policies |
| EU CRA | Runtime exploit mitigation & signed updates | 12/12 CO-RE eBPF verified on Linux 7.0 |
| Internal Hardening | CWE-22 path confinement & auth controls | sentinel-nexus 4/4 CWE-22 403 verified |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| CNCF Falco | Rich K8s rules | Async ring buffer (100% surv.) | No XDP/CBF | OSS + Sysdig Ent. |
| Cilium Tetragon | Strong eBPF tracing | Async/limited W+X | No OT dissector | OSS + Cisco/Iso. |
| CrowdStrike Falcon | Broad EDR brand | Cloud-dependent telemetry | No OT CBF | High per-seat SaaS |
| iptables / nftables | Kernel L3/L4 filter | No semantic/W+X | No plugin ABI | Built-in OSS |
| Blackbox Sentinel | Sync BPF-LSM + XDP | 0.0% W+X survival | 43.4 ns + CBF | Lean C++20 sub. |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
14-day side-by-side virtual-appliance test replaying fileless W+X PoC and 120k flood against customer's current Falco/Suricata stack; convert directly to annual per-site/node subscription.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Packaged Debian/Linux daemon with CO-RE eBPF objects, systemd units, strict API/ABI/SONAME stability, and 62 aryo CLI recipes. Dry-run/audit mode precedes blocking mode.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Shadow / Audit POC | EUR 2,500 | 14-30 day trial | Up to 5 Linux edge hosts |
| Site Runtime License | EUR 3,000/yr | Annual (up to 10 nodes) | Industrial plants / edge |
| Fleet Node Tier | EUR 180/node/yr | Volume (>50 nodes) | Telco / distributed infra |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~25 units/yr @ EUR 3,000. Gross margin assumption: 88%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 13,475 | EUR 1,617 | EUR 11,858 | EUR 58,500 | EUR -46,642 | EUR -46,642 |
| Conservative | Year 2 | EUR 59,400 | EUR 7,128 | EUR 52,272 | EUR 126,000 | EUR -73,728 | EUR -120,370 |
| Conservative | Year 3 | EUR 159,500 | EUR 19,140 | EUR 140,360 | EUR 216,000 | EUR -75,640 | EUR -196,010 |
| Base | Year 1 | EUR 24,500 | EUR 2,940 | EUR 21,560 | EUR 65,000 | EUR -43,440 | EUR -43,440 |
| Base | Year 2 | EUR 108,000 | EUR 12,960 | EUR 95,040 | EUR 140,000 | EUR -44,960 | EUR -88,400 |
| Base | Year 3 | EUR 290,000 | EUR 34,800 | EUR 255,200 | EUR 240,000 | EUR 15,200 | EUR -73,200 |
| Upside | Year 1 | EUR 40,425 | EUR 4,851 | EUR 35,574 | EUR 81,250 | EUR -45,676 | EUR -45,676 |
| Upside | Year 2 | EUR 178,200 | EUR 21,384 | EUR 156,816 | EUR 175,000 | EUR -18,184 | EUR -63,860 |
| Upside | Year 3 | EUR 478,500 | EUR 57,420 | EUR 421,080 | EUR 300,000 | EUR 121,080 | EUR 57,220 |

**Illustrative Capital / Budget Allocation (Target: EUR 180,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Multi-Kernel CO-RE CI (5.15-7.x) | 40% | EUR 72,000 | Prevent kernel mismatch regressions across Ubuntu/Debian/RHEL |
| HttpServer.cpp & Fleet Agent Hardening | 25% | EUR 45,000 | Complete Directive #1 & automated enrollment |
| Customer POC & OT Integrator Enablement | 25% | EUR 45,000 | On-site/remote benchmark kits & playbooks |
| Legal, Packaging & Contingency | 10% | EUR 18,000 | Code-signing certs, .deb/.rpm builds |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Shared Aryorithm team + 1 dedicated Linux Kernel/eBPF Engineer (CO-RE portability & XDP NIC testing).

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Resolve HttpServer.cpp warnings (Directive #1); build kernel 5.15/6.1/6.8 CI | 0 regressions across 4 LTS kernels |
| Q2 (M4-M6) | Add safe dry-run hysteresis mode for W+X; run 2 customer side-by-side POCs | 2 signed pilot reports |
| Q3-Q4 (M7-M12) | Ship automated .spkg fleet rollouts + RPM packaging; convert pilots | 8-15 licensed edge sites (Base) |
| Y2 H1-H2 | Physical TPM 2.0 + ARM64 board support with OEM IPC partners | 40+ sites / 200+ managed nodes |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Old plant kernels (<5.15) | High / High | BPF-LSM absent on legacy CentOS/Ubuntu 18.04 | Offer userspace/Wasm3 fallback mode |
| False-positive SIGKILL | Med / High | Could disrupt JIT runtimes if uncalibrated | Mandatory dry-run allow-listing during pilot |
| Cloud EDR incumbents | High / Med | Deep enterprise contracts & SOC teams | Target air-gapped & OT Linux niches first |
| No physical DPU/XDP NIC | Med / Med | Benchmarked on VMware vNIC only | Validate on Intel X710/E810 hardware in Q2 |
| Solo maintenance load | Med / Med | Core daemon + CLI + gRPC plane | Hire Linux kernel engineer post-pilot |
| Key management | Low / High | Developer key mode 0600 on disk | Integrate HSM / PKCS#11 signing ceremony |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 5,416 | EUR -5,416 | EUR -5,416 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 5,416 | EUR -5,416 | EUR -10,832 |
| M03 | EUR 490 | EUR 59 | EUR 431 | EUR 5,416 | EUR -4,985 | EUR -15,817 |
| M04 | EUR 735 | EUR 88 | EUR 647 | EUR 5,416 | EUR -4,769 | EUR -20,586 |
| M05 | EUR 1,225 | EUR 147 | EUR 1,078 | EUR 5,416 | EUR -4,338 | EUR -24,924 |
| M06 | EUR 1,715 | EUR 206 | EUR 1,509 | EUR 5,416 | EUR -3,907 | EUR -28,831 |
| M07 | EUR 2,205 | EUR 265 | EUR 1,940 | EUR 5,416 | EUR -3,476 | EUR -32,307 |
| M08 | EUR 2,695 | EUR 323 | EUR 2,372 | EUR 5,416 | EUR -3,044 | EUR -35,351 |
| M09 | EUR 3,185 | EUR 382 | EUR 2,803 | EUR 5,416 | EUR -2,613 | EUR -37,964 |
| M10 | EUR 3,675 | EUR 441 | EUR 3,234 | EUR 5,416 | EUR -2,182 | EUR -40,146 |
| M11 | EUR 4,165 | EUR 500 | EUR 3,665 | EUR 5,416 | EUR -1,751 | EUR -41,897 |
| M12 | EUR 4,410 | EUR 529 | EUR 3,881 | EUR 5,424 | EUR -1,543 | EUR -43,440 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 152,250 | EUR 133,980 | EUR 240,000 | EUR -106,020 |
| Price -30% | Vol Base | EUR 203,000 | EUR 178,640 | EUR 240,000 | EUR -61,360 |
| Price -30% | Vol +25% | EUR 253,750 | EUR 223,300 | EUR 240,000 | EUR -16,700 |
| Price Base | Vol -25% | EUR 217,500 | EUR 191,400 | EUR 240,000 | EUR -48,600 |
| Price Base | Vol Base | EUR 290,000 | EUR 255,200 | EUR 240,000 | EUR 15,200 |
| Price Base | Vol +25% | EUR 362,500 | EUR 319,000 | EUR 240,000 | EUR 79,000 |
| Price +30% | Vol -25% | EUR 282,750 | EUR 248,820 | EUR 240,000 | EUR 8,820 |
| Price +30% | Vol Base | EUR 377,000 | EUR 331,760 | EUR 240,000 | EUR 91,760 |
| Price +30% | Vol +25% | EUR 471,250 | EUR 414,700 | EUR 240,000 | EUR 174,700 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We cannot put an inline blocker in front of a live PLC/server. | Every pilot starts strictly read-only/passive via TAP/SPAN ports or dry-run audit mode—zero inline interception until you authorize promotion. |
| We already deployed Claroty / Nozomi / Splunk / Falco. | We complement discovery and cloud/async tools by closing the deterministic inline physics gap (547.5 ns vs. Suricata 16.67% / Zeek 0%) and synchronous W+X gap (0.0% vs. 100% survival). |
| Is your company too early / pre-revenue? | Yes, we disclose pre-revenue status plainly. Our 92 active CTests, 134.60M fuzz runs, 100 real-dataset ONNX models, and 70 compiled PDFs de-risk the technology far beyond typical MVPs. |
| What about physical TPM 2.0 / DPU hardware? | The interface is hardware-ready and Ed25519 VM-attested today; physical TPM 2.0 and SmartNIC benchmarks are scoped explicitly for pilot hardware. |
| Does the offline SLM require expensive GPUs? | No. INF-03 Qwen2.5-1.5B INT4 loads in 1.45 s and runs CPU-only (~8.8 tok/s) for concise triage inside air-gapped VLANs; GPU is optional for heavier RAG. |
| What if an ML model is attacked via FGSM/PGD? | We measured PGD-10 degradation openly (e.g., P31: 0.569 -> 0.306). Deterministic L2 CBFs stay strictly beneath L3 ML so neural evasion cannot breach physical limits. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: Blackbox Sentinel (Tier S)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built Blackbox Sentinel to solve a specific problem: Userspace detection daemons (Auditd, Falco, Tetragon) consume ring-buffer events asynchronously after code executes—losing the race against fileless shellcode and high-rate packet floods.. Verified locally (Dec 2026): 43.4 ns/pkt in-kernel eBPF/XDP drop (1,024x faster than Suricata). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #3: Sovereign Air-Gapped SOC (sentinel-soc-enterprise)
**Tier:** Tier S | **Standalone Startup Verdict:** `YES - Primary Enterprise Revenue Line (inside Aryorithm)`  
**Tagline:** *Zero-cloud-egress on-premises SIEM, tamper-evident .slab vault, and offline INT4 SLM* | **Artifact:** `sentinel-soc-enterprise/ + journal_sentinel_sovereign_soc/ + PRODUCT_REPORT.md`

### 1. Executive Summary & Viability Determination
Provide regulated enterprises, utilities, banks, and defense sites with a turnkey, self-contained SOC cluster and offline AI triage assistant operating with $0.00 cloud egress. Verdict: **YES - Primary Enterprise Revenue Line (inside Aryorithm)**. Primary proof anchor: 9/9 CTest PASS (3.51s, Dec 26, zero symlinks): mTLS, .slab tamper, AST criteria, OpenVINO 7.32-8.06 us, 5-Guard Hub 0.041-1.569 us, 2,000x compression, 0.00% UPAR, Qt6 boot, PKI/RBAC.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Provide regulated enterprises, utilities, banks, and defense sites with a turnkey, self-contained SOC cluster and offline AI triage assistant operating with $0.00 cloud egress. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Cloud SIEMs and external LLM copilots violate air-gap, secrecy, banking, and data-residency rules; legacy on-prem SIEMs (Splunk/QRadar) impose crushing cost and multi-GB operational bloat while burying analysts in raw alerts.  
**Cost of Inaction:** Non-compliance with EU NIS2/sovereignty mandates, data-leakage risk via third-party AI APIs, severe analyst alert fatigue (24,000+ raw events/day), and slow incident response.

### 4. Product & Technical Architecture Specification
Zero-symlink sentinel-fs layout (~/.sentinel/models/registry/ 189 MB SHA-256 CAS + ir_registry/ 894 MB OpenVINO IR incl. copilot_slm_int4_ov/); Qt6 Studio UI; PKI/RBAC; Canary rule promotion/rollback; 5-Guard Hub; offline OpenVINO GenAI bridge.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 9/9 CTest PASS (3.51s, Dec 26, zero symlinks): mTLS, .slab tamper, AST criteria, OpenVINO 7.32-8.06 us, 5-Guard Hub 0.041-1.569 us, 2,000x compression, 0.00% UPAR, Qt6 boot, PKI/RBAC.
- **Secondary Proof & Baselines:** INF-03 Qwen2.5-1.5B-Instruct-int4-ov (909,864,660 B, SHA-256 c06a0c73...): 1.45s cold load, 113.7 ms/tok (~8.8 tok/s CPU-only, no GPU); Project #6: 4,009.8x alert compression (24,059->6) & 4.39 us synchronous SOAR (110x faster than Wazuh).
- **Provenance & Lineage:** journal_sentinel_sovereign_soc/ (Triad 1, refreshed Dec 26: 9+1+2 pp.); same_machine_soc_siem_benchmark_papers/ (7 PDFs, Loghub BGL 4.75M, HDFS v1 11.18M, 24k Suricata alerts); PRODUCT_REPORT.md.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Defense ministries, central banks, energy/water operators, healthcare systems, and sovereign government agencies.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | SOC Manager / Head of SecOps | Needs fast, verifiable technical proof |
| Technical Evaluator | Lead SIEM Engineer / Infrastructure Architect | Demands zero-regression & transparent benchmarks |
| Economic Buyer | CISO / CIO / Public-Sector Procurement | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Multi-VM HA proof needed; 6-12 mo. SIEM tender cycle |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU NIS2 | 72-hr incident reporting & audit preservation | Compressed kill-chain tickets + .slab vault |
| GDPR / Secrecy | Zero PII/log egress outside jurisdiction | XINFER_OFFLINE=1, $0.00 cloud egress |
| IEC 62443 | Tamper-evident security event logging | 1-byte .slab tamper caught 50/50 |
| Internal Mapping | 6-framework compliance checklist scoring | 100.0% internal control-mapping tests |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Splunk Enterprise | Industry standard | Very high GB/day cost | Cloud AI upsell | Multi-GB RAM |
| IBM QRadar | Strong legacy base | Complex ops & cost | No offline 1.5B SLM | Heavy appliances |
| Elastic On-Prem | Flexible OSS core | Slow tuning/SOAR | DIY AI privacy | High cluster RAM |
| Wazuh | Free OSS adoption | 110x slower SOAR | No CBF / .slab CAS | Moderate RAM |
| Sentinel Sovereign SOC | 9/9 CTest + SLM | 4.39 us SOAR + .slab | 100% air-gapped | Lean CPU-only |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
30-day offline OVA/VMware evaluation ingesting customer's historical PCAP/Suricata logs (zero live-network risk). Expand base SOC cluster license with edge ics-guard agents and signed .spkg update feeds.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Turnkey Debian .deb / OVA deployment keeping /opt/sentinel-soc/models/ir_registry clean; resumable IPv4 offline asset bundle (15/15 --verify-only PASS, bypassing hf-xet hangs).

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Air-Gapped POC (30 d) | EUR 5,000 | One-time fixed fee | Single-cluster historical/SPAN test |
| Standard SOC Cluster | EUR 25,000/yr | Annual subscription | Mid-market bank/utility/hospital |
| Enterprise HA Cluster | EUR 55,000/yr | Annual + SLA | Multi-site defense/national grid |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~5 units/yr @ EUR 25,000. Gross margin assumption: 84%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 19,250 | EUR 3,080 | EUR 16,170 | EUR 99,000 | EUR -82,830 | EUR -82,830 |
| Conservative | Year 2 | EUR 68,750 | EUR 11,000 | EUR 57,750 | EUR 207,000 | EUR -149,250 | EUR -232,080 |
| Conservative | Year 3 | EUR 173,250 | EUR 27,720 | EUR 145,530 | EUR 369,000 | EUR -223,470 | EUR -455,550 |
| Base | Year 1 | EUR 35,000 | EUR 5,600 | EUR 29,400 | EUR 110,000 | EUR -80,600 | EUR -80,600 |
| Base | Year 2 | EUR 125,000 | EUR 20,000 | EUR 105,000 | EUR 230,000 | EUR -125,000 | EUR -205,600 |
| Base | Year 3 | EUR 315,000 | EUR 50,400 | EUR 264,600 | EUR 410,000 | EUR -145,400 | EUR -351,000 |
| Upside | Year 1 | EUR 57,750 | EUR 9,240 | EUR 48,510 | EUR 137,500 | EUR -88,990 | EUR -88,990 |
| Upside | Year 2 | EUR 206,250 | EUR 33,000 | EUR 173,250 | EUR 287,500 | EUR -114,250 | EUR -203,240 |
| Upside | Year 3 | EUR 519,750 | EUR 83,160 | EUR 436,590 | EUR 512,500 | EUR -75,910 | EUR -279,150 |

**Illustrative Capital / Budget Allocation (Target: EUR 260,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| 4-VM HA Cluster Rollout (Directive #10) | 35% | EUR 91,000 | Active-passive failover, quorum recovery, load soak |
| Qt6 Studio UI & RBAC Enterprise Polish | 25% | EUR 65,000 | Dashboard exports, PDF compliance reports, SSO/LDAP |
| GPU Optional SLM Tier & Connectors | 20% | EUR 52,000 | Syslog/CEF/LEEF/STIX/TAXII ingestion adapters |
| Public-Sector Sales & POC Delivery | 20% | EUR 52,000 | Tender packs, pilot engineers, security audits |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** SOC Implementation Engineer + Enterprise SecOps Account Executive (EU regulated markets) + Qt6/UI developer.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Submit Triad 1 to JISA/COSE; package offline OVA installer | Zero-touch 15-min offline install |
| Q2 (M4-M6) | Execute Directive #10 (VM-2/3/4 10.50.0.x HA cluster) | Verified failover & quorum SLA |
| Q3-Q4 (M7-M12) | Add CEF/Syslog/STIX connectors & optional GPU 7B SLM tier | 1-3 paying SOC clusters (Base) |
| Y2 H1-H2 | Partner with EU MSSPs/defense integrators for multi-site tenders | 5-10 active clusters |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Unverified 4-VM HA | Med / High | Single-VM Scenario 05 live; 4-VM deferred | Complete Directive #10 before SLA contracts |
| CPU SLM throughput | Med / Low | ~8.8 tok/s CPU-only (1.5B) | Position for triage; add optional GPU tier for RAG |
| Long tender cycles | High / Med | 6-12 mo. government/bank procurement | Bridge cash flow via ProtoProof audits |
| Log-connector gaps | Med / Med | No Splunk-sized app marketplace | Support standard Syslog/JSON/EVE/STIX first |
| SLM hallucination risk | Low / High | AI could misstate severity | Ground strictly in .slab facts + human confirmation |
| Support SLA burden | Med / Med | 24/7 SOC expectations | Sell through EU MSSP/integrator partners |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 9,166 | EUR -9,166 | EUR -9,166 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 9,166 | EUR -9,166 | EUR -18,332 |
| M03 | EUR 700 | EUR 112 | EUR 588 | EUR 9,166 | EUR -8,578 | EUR -26,910 |
| M04 | EUR 1,050 | EUR 168 | EUR 882 | EUR 9,166 | EUR -8,284 | EUR -35,194 |
| M05 | EUR 1,750 | EUR 280 | EUR 1,470 | EUR 9,166 | EUR -7,696 | EUR -42,890 |
| M06 | EUR 2,450 | EUR 392 | EUR 2,058 | EUR 9,166 | EUR -7,108 | EUR -49,998 |
| M07 | EUR 3,150 | EUR 504 | EUR 2,646 | EUR 9,166 | EUR -6,520 | EUR -56,518 |
| M08 | EUR 3,850 | EUR 616 | EUR 3,234 | EUR 9,166 | EUR -5,932 | EUR -62,450 |
| M09 | EUR 4,550 | EUR 728 | EUR 3,822 | EUR 9,166 | EUR -5,344 | EUR -67,794 |
| M10 | EUR 5,250 | EUR 840 | EUR 4,410 | EUR 9,166 | EUR -4,756 | EUR -72,550 |
| M11 | EUR 5,950 | EUR 952 | EUR 4,998 | EUR 9,166 | EUR -4,168 | EUR -76,718 |
| M12 | EUR 6,300 | EUR 1,008 | EUR 5,292 | EUR 9,174 | EUR -3,882 | EUR -80,600 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 165,375 | EUR 138,915 | EUR 410,000 | EUR -271,085 |
| Price -30% | Vol Base | EUR 220,500 | EUR 185,220 | EUR 410,000 | EUR -224,780 |
| Price -30% | Vol +25% | EUR 275,625 | EUR 231,525 | EUR 410,000 | EUR -178,475 |
| Price Base | Vol -25% | EUR 236,250 | EUR 198,450 | EUR 410,000 | EUR -211,550 |
| Price Base | Vol Base | EUR 315,000 | EUR 264,600 | EUR 410,000 | EUR -145,400 |
| Price Base | Vol +25% | EUR 393,750 | EUR 330,750 | EUR 410,000 | EUR -79,250 |
| Price +30% | Vol -25% | EUR 307,125 | EUR 257,985 | EUR 410,000 | EUR -152,015 |
| Price +30% | Vol Base | EUR 409,500 | EUR 343,980 | EUR 410,000 | EUR -66,020 |
| Price +30% | Vol +25% | EUR 511,875 | EUR 429,975 | EUR 410,000 | EUR 19,975 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We cannot put an inline blocker in front of a live PLC/server. | Every pilot starts strictly read-only/passive via TAP/SPAN ports or dry-run audit mode—zero inline interception until you authorize promotion. |
| We already deployed Claroty / Nozomi / Splunk / Falco. | We complement discovery and cloud/async tools by closing the deterministic inline physics gap (547.5 ns vs. Suricata 16.67% / Zeek 0%) and synchronous W+X gap (0.0% vs. 100% survival). |
| Is your company too early / pre-revenue? | Yes, we disclose pre-revenue status plainly. Our 92 active CTests, 134.60M fuzz runs, 100 real-dataset ONNX models, and 70 compiled PDFs de-risk the technology far beyond typical MVPs. |
| What about physical TPM 2.0 / DPU hardware? | The interface is hardware-ready and Ed25519 VM-attested today; physical TPM 2.0 and SmartNIC benchmarks are scoped explicitly for pilot hardware. |
| Does the offline SLM require expensive GPUs? | No. INF-03 Qwen2.5-1.5B INT4 loads in 1.45 s and runs CPU-only (~8.8 tok/s) for concise triage inside air-gapped VLANs; GPU is optional for heavier RAG. |
| What if an ML model is attacked via FGSM/PGD? | We measured PGD-10 degradation openly (e.g., P31: 0.569 -> 0.306). Deterministic L2 CBFs stay strictly beneath L3 ML so neural evasion cannot breach physical limits. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: Sovereign Air-Gapped SOC (Tier S)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built Sovereign Air-Gapped SOC to solve a specific problem: Cloud SIEMs and external LLM copilots violate air-gap, secrecy, banking, and data-residency rules. Verified locally (Dec 2026): 9/9 CTest PASS (3.51s, Dec 26, zero symlinks): mTLS, .slab tamper, AST criteria, OpenVINO 7.32-8.06 us, 5-Guard Hub 0.041-1.569 us, 2,000x compression, 0.00% UPAR, Qt6 boot, PKI/RBAC.. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #4: ics-guard (Deterministic OT/SCADA Safety Gate, SKUs #01-#10)
**Tier:** Tier S | **Standalone Startup Verdict:** `YES - Strongest Immediate OT Commercial Wedge`  
**Tagline:** *Sub-microsecond semantic blocking of RFC-compliant unsafe PLC commands* | **Artifact:** `ics-guard/ + same_machine_ot_cps_benchmark_papers/ + 30day_shadow_pilot_loi.pdf`

### 1. Executive Summary & Viability Determination
Protect water, energy, pipeline, LNG, rail, and manufacturing PLCs against malicious or erroneous yet syntactically valid commands using deterministic Control Barrier Functions. Verdict: **YES - Strongest Immediate OT Commercial Wedge**. Primary proof anchor: 10/10 unit tests PASS; 100.0% unsafe RFC-compliant command interception in 547.5 ns (Suricata 16.67%, Zeek 0%, Project #0); 4.8 ns/pkt amortized -O3 .so (206.74 Mpps, 12.9 MB RSS, Paper C v2).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Protect water, energy, pipeline, LNG, rail, and manufacturing PLCs against malicious or erroneous yet syntactically valid commands using deterministic Control Barrier Functions. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Modbus TCP, S7Comm, IEC 60870-5-104, and IEEE C37.118 carry zero authentication or physical-limit awareness. An attacker with network access sends legitimate-looking writes causing overdosing, breaker trips, or compressor surge.  
**Cost of Inaction:** Catastrophic physical damage, contamination events, prolonged regional outages, and regulatory sanctions under EU NIS2.

### 4. Product & Technical Architecture Specification
21.8 KB C++20 shared object (ics_guard_dissector_plugin.so) validating Modbus (:502), S7Comm/COTP (:102), IEC-104 (:2404), C37.118, and CART/HVDC/SYNC with native P02 CBF certificates (cbf_certificate.hpp) across 10 SKUs (#01-#10).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 10/10 unit tests PASS; 100.0% unsafe RFC-compliant command interception in 547.5 ns (Suricata 16.67%, Zeek 0%, Project #0); 4.8 ns/pkt amortized -O3 .so (206.74 Mpps, 12.9 MB RSS, Paper C v2).
- **Secondary Proof & Baselines:** 30,611,040 live Clang 21 sanitized fuzz runs (13.23M undirected + 17.38M dict, 0 findings; +91.0% dict edge gain: 189->361); BATADAL 0.8452 AUROC (3.5 us ORT) beating 4 external unsupervised ML baselines.
- **Provenance & Lineage:** Project #0 (same_machine_ot_cps_benchmark_papers/, 7 PDFs, Tier S); HAI 23.05, BATADAL, ELECTRON IEC-104, 4SICS; Paper B v2 & Paper C v2; SKUs #01-#10.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Municipal water boards (Waterschappen), electricity DSOs, gas/LNG terminals, rail signaling operators, and smelters.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | OT Security Manager / SCADA Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | Control/PLC Engineer (Siemens/Schneider/ABB) | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Plant Director / CISO / Utility Board | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Strict resistance to inline latency/trips without proof |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU NIS2 | Essential-entity active OT protection | Real-time anomaly + unsafe-cmd blocking |
| IEC 62443-3-3 | Zone/conduit DPI & physical integrity | Modbus/S7/IEC-104 semantic gate |
| Water Resilience | Chemical dosing safety verification | SKU #05 live 3/3 quorum Scenario 05 |
| EU CRA | Hardened parser fuzzing evidence | 30.6M+ sanitized runs, 0 findings |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Claroty / Nozomi | Strong asset inventory | Passive only (no CBF) | No 547 ns block | High enterprise |
| Dragos | Threat intel leadership | Alert-focused | No inline barrier | Very high ACV |
| Suricata 8.0.3 | OSS signatures | 16.67% unsafe-cmd* | 627 MB RSS | Free OSS |
| Zeek 9.0.2 | Forensic logs | 0% unsafe-cmd* | Monitor only | Free OSS |
| ics-guard (Aryorithm) | 100% block / 547.5 ns | Native P02 CBF | 12.9 MB RSS | EUR 3K-15K/site |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Mandatory passive-first entry: 14-30 day read-only TAP/SPAN shadow pilot (EUR 2.5K-5K) using compiled 30day_shadow_pilot_loi.pdf + water-dosing demo video. Target WaterCampus (NL), regional DSOs, and OT system integrators.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Passive virtual TAP appliance first; graduates to hardware-bypass DIN-rail gateway post-HIL proof. Zero PLC firmware edits required.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Shadow Audit POC | EUR 3,500 avg | 14-30 day passive | 1 substation / water plant |
| Annual Site License | EUR 6,000/yr | Per site (range 3K-15K) | Continuous passive/hybrid |
| Integrator Channel | 20-30% margin | Wholesale partner tier | Regional OT integrators |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~14 units/yr @ EUR 6,000. Gross margin assumption: 86%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 16,500 | EUR 2,310 | EUR 14,190 | EUR 63,000 | EUR -48,810 | EUR -48,810 |
| Conservative | Year 2 | EUR 66,000 | EUR 9,240 | EUR 56,760 | EUR 139,500 | EUR -82,740 | EUR -131,550 |
| Conservative | Year 3 | EUR 159,500 | EUR 22,330 | EUR 137,170 | EUR 234,000 | EUR -96,830 | EUR -228,380 |
| Base | Year 1 | EUR 30,000 | EUR 4,200 | EUR 25,800 | EUR 70,000 | EUR -44,200 | EUR -44,200 |
| Base | Year 2 | EUR 120,000 | EUR 16,800 | EUR 103,200 | EUR 155,000 | EUR -51,800 | EUR -96,000 |
| Base | Year 3 | EUR 290,000 | EUR 40,600 | EUR 249,400 | EUR 260,000 | EUR -10,600 | EUR -106,600 |
| Upside | Year 1 | EUR 49,500 | EUR 6,930 | EUR 42,570 | EUR 87,500 | EUR -44,930 | EUR -44,930 |
| Upside | Year 2 | EUR 198,000 | EUR 27,720 | EUR 170,280 | EUR 193,750 | EUR -23,470 | EUR -68,400 |
| Upside | Year 3 | EUR 478,500 | EUR 66,990 | EUR 411,510 | EUR 325,000 | EUR 86,510 | EUR 18,110 |

**Illustrative Capital / Budget Allocation (Target: EUR 190,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Physical PLC/HIL Test Bench | 35% | EUR 66,500 | Real Siemens S7-1200/1500, Schneider Modbus, hardware bypass NIC |
| Water/Grid Shadow-Pilot Delivery | 30% | EUR 57,000 | Field setup, custom CBF setpoint authoring, executive audit PDFs |
| Channel Integrator Kit & Training | 20% | EUR 38,000 | White-label deployment playbooks & certification docs |
| Legal/Insurance & Contingency | 15% | EUR 28,500 | Passive-mode E&O liability scoping & reserve |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** OT Systems Integrator (PLC/SCADA field fluency) + founder; university advisory LoRs (TU Delft / WaterCampus / Aalto).

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Outreach to 20 water/DSO/factory targets; close 2 shadow audits | 2 signed pilot LOIs / POs |
| Q2 (M4-M6) | Procure real S7/Modbus PLC bench; validate shadow-to-inline bypass | Published HIL report |
| Q3-Q4 (M7-M12) | Convert 2+ pilots to annual EUR 6K+ licenses; sign 1 OT integrator | 8-12 licensed sites (Base) |
| Y2 H1-H2 | Replicate across DSOs, gas/LNG & rail SKUs (#06-#10) | 25-40 licensed sites |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Inline-risk aversion | High / High | Operators fear accidental plant trip | Always start passive TAP/SPAN + hardware bypass |
| No physical PLC yet | Med / High | Tested on Docker/PCAP/RK4 only | Buy real S7-1200/Modbus rig in Q2 |
| PGD-10 ML fragility | Med / Med | ind-570ch L3 drops to 0.3058 | Never replace deterministic L2 CBFs with ML |
| Long utility cycles | High / Med | 3-9 mo. public tenders | Use sub-EUR 5K discretionary POC pricing |
| Integrator competition | Med / Low | Claroty/Nozomi partner lock-in | Offer complementary inline gate + lower cost |
| SWaT/WADI gated | Low / Low | Manual NDA needed for data | Rely on HAI/BATADAL/ELECTRON open proofs |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 5,833 | EUR -5,833 | EUR -5,833 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 5,833 | EUR -5,833 | EUR -11,666 |
| M03 | EUR 600 | EUR 84 | EUR 516 | EUR 5,833 | EUR -5,317 | EUR -16,983 |
| M04 | EUR 900 | EUR 126 | EUR 774 | EUR 5,833 | EUR -5,059 | EUR -22,042 |
| M05 | EUR 1,500 | EUR 210 | EUR 1,290 | EUR 5,833 | EUR -4,543 | EUR -26,585 |
| M06 | EUR 2,100 | EUR 294 | EUR 1,806 | EUR 5,833 | EUR -4,027 | EUR -30,612 |
| M07 | EUR 2,700 | EUR 378 | EUR 2,322 | EUR 5,833 | EUR -3,511 | EUR -34,123 |
| M08 | EUR 3,300 | EUR 462 | EUR 2,838 | EUR 5,833 | EUR -2,995 | EUR -37,118 |
| M09 | EUR 3,900 | EUR 546 | EUR 3,354 | EUR 5,833 | EUR -2,479 | EUR -39,597 |
| M10 | EUR 4,500 | EUR 630 | EUR 3,870 | EUR 5,833 | EUR -1,963 | EUR -41,560 |
| M11 | EUR 5,100 | EUR 714 | EUR 4,386 | EUR 5,833 | EUR -1,447 | EUR -43,007 |
| M12 | EUR 5,400 | EUR 756 | EUR 4,644 | EUR 5,837 | EUR -1,193 | EUR -44,200 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 152,250 | EUR 130,935 | EUR 260,000 | EUR -129,065 |
| Price -30% | Vol Base | EUR 203,000 | EUR 174,580 | EUR 260,000 | EUR -85,420 |
| Price -30% | Vol +25% | EUR 253,750 | EUR 218,225 | EUR 260,000 | EUR -41,775 |
| Price Base | Vol -25% | EUR 217,500 | EUR 187,050 | EUR 260,000 | EUR -72,950 |
| Price Base | Vol Base | EUR 290,000 | EUR 249,400 | EUR 260,000 | EUR -10,600 |
| Price Base | Vol +25% | EUR 362,500 | EUR 311,750 | EUR 260,000 | EUR 51,750 |
| Price +30% | Vol -25% | EUR 282,750 | EUR 243,165 | EUR 260,000 | EUR -16,835 |
| Price +30% | Vol Base | EUR 377,000 | EUR 324,220 | EUR 260,000 | EUR 64,220 |
| Price +30% | Vol +25% | EUR 471,250 | EUR 405,275 | EUR 260,000 | EUR 145,275 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We cannot put an inline blocker in front of a live PLC/server. | Every pilot starts strictly read-only/passive via TAP/SPAN ports or dry-run audit mode—zero inline interception until you authorize promotion. |
| We already deployed Claroty / Nozomi / Splunk / Falco. | We complement discovery and cloud/async tools by closing the deterministic inline physics gap (547.5 ns vs. Suricata 16.67% / Zeek 0%) and synchronous W+X gap (0.0% vs. 100% survival). |
| Is your company too early / pre-revenue? | Yes, we disclose pre-revenue status plainly. Our 92 active CTests, 134.60M fuzz runs, 100 real-dataset ONNX models, and 70 compiled PDFs de-risk the technology far beyond typical MVPs. |
| What about physical TPM 2.0 / DPU hardware? | The interface is hardware-ready and Ed25519 VM-attested today; physical TPM 2.0 and SmartNIC benchmarks are scoped explicitly for pilot hardware. |
| Does the offline SLM require expensive GPUs? | No. INF-03 Qwen2.5-1.5B INT4 loads in 1.45 s and runs CPU-only (~8.8 tok/s) for concise triage inside air-gapped VLANs; GPU is optional for heavier RAG. |
| What if an ML model is attacked via FGSM/PGD? | We measured PGD-10 degradation openly (e.g., P31: 0.569 -> 0.306). Deterministic L2 CBFs stay strictly beneath L3 ML so neural evasion cannot breach physical limits. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: ics-guard (Tier S)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built ics-guard to solve a specific problem: Modbus TCP, S7Comm, IEC 60870-5-104, and IEEE C37.118 carry zero authentication or physical-limit awareness. An attacker with network access sends legitimate-looking writes causing overdosing, breaker trips, or compressor surge.. Verified locally (Dec 2026): 10/10 unit tests PASS. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #5: ccsds-guard (Space & UAV Telecommand, 10 SKUs)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Internal SKU / OEM Licensing Module Only`  
**Tagline:** *Sub-30 ns STANAG 4586 & CCSDS 132/133 telecommand validation library* | **Artifact:** `ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/`

### 1. Executive Summary & Viability Determination
Provide an embedded C++20 telecommand verification library protecting UAV ground links and satellite uplink/downlink pipelines under Aryorithm OEM/grant licensing. Verdict: **NO - Internal SKU / OEM Licensing Module Only**. Primary proof anchor: 9/9 unit tests PASS; 22.68 ns CCSDS check vs. 158.5 us ccsdspy (Project #5); 5.9 ns/pkt -O3 .so (168.56 Mpps, 13.0 MB RSS); 12.12 ns rover-slip CBF.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Provide an embedded C++20 telecommand verification library protecting UAV ground links and satellite uplink/downlink pipelines under Aryorithm OEM/grant licensing. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Spoofed waypoints, NaN/Inf IEEE-754 telemetry injections, command replays, and GPS spoofing compromise autonomous UAVs and CubeSats.  
**Cost of Inaction:** Loss of mission, flyaway/collision hazard, or unauthorized orbital maneuver.

### 4. Product & Technical Architecture Specification
26.3 KB C++20 .so (ccsds_guard_dissector_plugin.so) implementing STANAG 4586 DLI parsing, CCSDS 132/133 anti-replay window, GPS spoof detector, and Burckhardt rover-slip CBF.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 9/9 unit tests PASS; 22.68 ns CCSDS check vs. 158.5 us ccsdspy (Project #5); 5.9 ns/pkt -O3 .so (168.56 Mpps, 13.0 MB RSS); 12.12 ns rover-slip CBF.
- **Secondary Proof & Baselines:** 23,144,514 live sanitized fuzz runs (0 findings; 3.43x undirected edge growth: 129->442); ESA OPSSAT-AD 0.9444 mean AUROC (+0.1686 vs. legacy synthetic).
- **Provenance & Lineage:** project5_aerospace_robotics_benchmark_papers/ (7 PDFs); Paper B v2 (OPSSAT-AD + fixed NASA MSL); Paper C v2; SKUs #11-#17, #19-#20, #35.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Defense UAV OEMs, CubeSat operators, ground-station integrators, ESA/NATO DIANA consortia.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Avionics Security Architect | Needs fast, verifiable technical proof |
| Technical Evaluator | Flight-Software / Ground-Station Lead | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Defense Programs / Grant Officer | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | DO-178C, ITAR/dual-use, 18-36 mo. procurement |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| DO-178C / ECSS | Flight-software verification rigor | CTest + 23.1M fuzz runs (pre-audit only) |
| EU Dual-Use / ITAR | Export control on UAV/satcom tech | Requires legal screening before foreign sales |
| STANAG 4586 | NATO UAV DLI compliance | Native DLI + 3D waypoint validation |
| CCSDS 132/133 | Space Data Link Security | Anti-replay sliding window + parser |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| ccsdspy (Python) | Convenient offline analysis | 158.5 us (too slow inline) | No CBF/replay | Free OSS |
| Prime in-house C/FPGA | Flight-certified heritage | Expensive custom build | Long lead time | Internal cost |
| ccsds-guard (SKU) | 5.9 ns -O3 + 23.1M fuzz | 26.3 KB C++20 lib | OPSSAT 0.9444 | OEM NRE + royalty |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Do NOT run cold commercial startup outreach; attach exclusively to NATO DIANA, ESA BIC, and university CubeSat grant proposals or partner NRE bids.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero-change frozen SKU library maintained inside Aryorithm; cross-compile ARM64 only once a funded hardware partner provides target avionics boards.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Grant Work-Package | EUR 25,000-75,000 | Non-dilutive R&D | ESA / NATO DIANA consortium |
| OEM Integration NRE | EUR 25,000 | One-time fee | Ground-station / UAV vendor |
| Per-Unit Royalty | EUR 150-500/unit | Optional production | Shipped airframes / ground nodes |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 25,000. Gross margin assumption: 80%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 10,800 | EUR -10,800 | EUR -10,800 |
| Conservative | Year 2 | EUR 13,750 | EUR 2,750 | EUR 11,000 | EUR 31,500 | EUR -20,500 | EUR -31,300 |
| Conservative | Year 3 | EUR 41,250 | EUR 8,250 | EUR 33,000 | EUR 54,000 | EUR -21,000 | EUR -52,300 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 12,000 | EUR -12,000 | EUR -12,000 |
| Base | Year 2 | EUR 25,000 | EUR 5,000 | EUR 20,000 | EUR 35,000 | EUR -15,000 | EUR -27,000 |
| Base | Year 3 | EUR 75,000 | EUR 15,000 | EUR 60,000 | EUR 60,000 | EUR 0 | EUR -27,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 15,000 | EUR -15,000 | EUR -15,000 |
| Upside | Year 2 | EUR 41,250 | EUR 8,250 | EUR 33,000 | EUR 43,750 | EUR -10,750 | EUR -25,750 |
| Upside | Year 3 | EUR 123,750 | EUR 24,750 | EUR 99,000 | EUR 75,000 | EUR 24,000 | EUR -1,750 |

**Illustrative Capital / Budget Allocation (Target: EUR 50,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| ARM64 Cross-Compile & QEMU Bench | 40% | EUR 20,000 | Match flight-adjacent SBC architectures |
| Grant / Consortium Proposal Prep | 35% | EUR 17,500 | ESA/NATO DIANA documentation |
| Export-Control Legal Review | 25% | EUR 12,500 | EU dual-use classification screening |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero dedicated headcount unless funded by an ESA/NATO grant or OEM NRE.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q2 Y1 | Maintain clean code + submit Project #5 to IEEE TAES/T-RO | Journal submission logged |
| Q3-Q4 Y1 | Attach to 1-2 NATO DIANA / ESA BIC consortia | Partner LOI / grant bid |
| Y2 H1-H2 | Port ARM64 & test on partner ground-station SDR/UAV HIL | First NRE integration |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| 18-36 mo. space sales | High / High | Kills standalone bootstrapped startups | Keep strictly as Aryorithm grant/OEM SKU |
| No flight hardware | High / Med | Zero radiation/flight tests locally | Target ground stations first, not flight CPU |
| Export control | Med / High | UAV/missile SKUs trigger restrictions | Obtain legal classification prior to demos |
| NASA MSL raw AUROC | Low / Med | 0.6115 honest point-wise score | Disclose transparently; pair with deterministic rules |
| Missing ARM64 toolchain | Low / Low | No local aarch64-linux-gnu-g++ | Add when partner funds port |
| Distraction risk | High / Med | Could pull founder off Wave 1 OT/ProtoProof | Enforce strict freeze policy |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -1,000 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -2,000 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -3,000 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -4,000 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -5,000 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -6,000 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -7,000 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -8,000 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -9,000 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -10,000 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -11,000 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -12,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 39,375 | EUR 31,500 | EUR 60,000 | EUR -28,500 |
| Price -30% | Vol Base | EUR 52,500 | EUR 42,000 | EUR 60,000 | EUR -18,000 |
| Price -30% | Vol +25% | EUR 65,625 | EUR 52,500 | EUR 60,000 | EUR -7,500 |
| Price Base | Vol -25% | EUR 56,250 | EUR 45,000 | EUR 60,000 | EUR -15,000 |
| Price Base | Vol Base | EUR 75,000 | EUR 60,000 | EUR 60,000 | EUR 0 |
| Price Base | Vol +25% | EUR 93,750 | EUR 75,000 | EUR 60,000 | EUR 15,000 |
| Price +30% | Vol -25% | EUR 73,125 | EUR 58,500 | EUR 60,000 | EUR -1,500 |
| Price +30% | Vol Base | EUR 97,500 | EUR 78,000 | EUR 60,000 | EUR 18,000 |
| Price +30% | Vol +25% | EUR 121,875 | EUR 97,500 | EUR 60,000 | EUR 37,500 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: ccsds-guard (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built ccsds-guard to solve a specific problem: Spoofed waypoints, NaN/Inf IEEE-754 telemetry injections, command replays, and GPS spoofing compromise autonomous UAVs and CubeSats.. Verified locally (Dec 2026): 9/9 unit tests PASS. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #6: net-guard (5G, O-RAN, GOOSE/SV & PQC, 9 SKUs)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Internal SKU / OEM Licensing Module Only`  
**Tagline:** *6.1 ns multi-protocol library for GTP-U, O-RAN E2, IEC 61850 L2, ITCH, and ML-KEM* | **Artifact:** `net-guard/ + same_machine_libfuzzer_dissectors_papers/`

### 1. Executive Summary & Viability Determination
Serve as an embedded high-speed C++20 verification library licensed to SmartNIC, private-5G, digital-substation, and HFT infrastructure vendors under Aryorithm. Verdict: **NO - Internal SKU / OEM Licensing Module Only**. Primary proof anchor: 10/10 unit tests PASS (incl. dual-header GTP-U C1 & PQC ML-KEM); 6.1 ns/pkt amortized -O3 .so (163.01 Mpps, 13.0 MB RSS, Paper C v2).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Serve as an embedded high-speed C++20 verification library licensed to SmartNIC, private-5G, digital-substation, and HFT infrastructure vendors under Aryorithm. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Non-IP Layer-2 grid protection (GOOSE/SV), 5G GTP-U/O-RAN E2 interfaces, and NASDAQ ITCH feeds run on sub-microsecond budgets incompatible with generic DPI boxes.  
**Cost of Inaction:** Slice-hopping attacks in private 5G, spoofed GOOSE substation trips, rogue O-RAN xApps, and fat-finger order storms.

### 4. Product & Technical Architecture Specification
26.3 KB C++20 .so (net_guard_dissector_plugin.so) linking OpenSSL 3.5.5 crypto, dual-header GTP-U validator, VLAN 0x8100 peel, SCTP O-RAN parser, and PQC ML-KEM hooks.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 10/10 unit tests PASS (incl. dual-header GTP-U C1 & PQC ML-KEM); 6.1 ns/pkt amortized -O3 .so (163.01 Mpps, 13.0 MB RSS, Paper C v2).
- **Secondary Proof & Baselines:** 25,294,335 live sanitized fuzz runs (0 findings; edges 160->381->400); BETH eBPF 0.9746 mean AUROC; HDFS v1 0.9171 (Stage 6: 0.9879 at 3.5 us).
- **Provenance & Lineage:** net-guard/ + Paper C v2 (stage0..6) + Paper B v2 + SKUs #21-#28, #30.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Private-5G integrators, SmartNIC/DPU vendors, substation IED makers, and HFT platform teams.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Principal Network / Packet-Processing Architect | Needs fast, verifiable technical proof |
| Technical Evaluator | DPDK / XDP / SmartNIC Systems Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Product (OEM Appliance Vendor) | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | 12-24 mo. carrier RFPs; no DPU hardware testbed |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| 3GPP / O-RAN WG11 | 5G UPF & E2AP interface security | Dual-header GTP-U + SCTP checks |
| IEC 62351 | Substation GOOSE/SV authenticity | stNum regression & delta checks |
| NIST FIPS 203/204 | Post-quantum transition readiness | ML-KEM-768/1024 & ML-DSA-65 hooks |
| MiFID II (RTS 6) | Pre-trade fat-finger risk controls | ITCH 5.0 order-collar validator |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Nokia / Ericsson Sec. | Carrier-grade scale | Closed, high cost | No HFT/GOOSE | Tier-1 bundles |
| Palo Alto 5G | Enterprise brand | Higher latency/RSS | No GOOSE/ITCH | High appliance cost |
| Custom FPGA/DPDK | Max hardware line rate | Long dev cycle | Bespoke upkeep | Internal R&D |
| net-guard (SKU) | 6.1 ns / 26.3 KB | 5 protocols + PQC | 25.3M fuzz runs | OEM NRE + royalty |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Use ProtoProof GTP-U/GOOSE/SV/TLS fuzzing audits as the low-friction entry door, converting OEMs that need an embedded runtime guard into NRE/royalty deals.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero-change internal library inside Aryorithm; port to customer DPDK/XDP/SmartNIC targets strictly under paid NRE.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof Entry Audit | EUR 3,500 | Fixed fee (10-14 d) | GTP-U/GOOSE/TLS parser QA |
| OEM Integration NRE | EUR 30,000 | One-time fee | Appliance/NIC vendor port |
| Per-Port/Appliance Royalty | EUR 250-1,000 | Recurring unit | Shipped appliances |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 30,000. Gross margin assumption: 82%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 9,000 | EUR -9,000 | EUR -9,000 |
| Conservative | Year 2 | EUR 16,500 | EUR 2,970 | EUR 13,530 | EUR 25,200 | EUR -11,670 | EUR -20,670 |
| Conservative | Year 3 | EUR 49,500 | EUR 8,910 | EUR 40,590 | EUR 49,500 | EUR -8,910 | EUR -29,580 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 10,000 | EUR -10,000 | EUR -10,000 |
| Base | Year 2 | EUR 30,000 | EUR 5,400 | EUR 24,600 | EUR 28,000 | EUR -3,400 | EUR -13,400 |
| Base | Year 3 | EUR 90,000 | EUR 16,200 | EUR 73,800 | EUR 55,000 | EUR 18,800 | EUR 5,400 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 12,500 | EUR -12,500 | EUR -12,500 |
| Upside | Year 2 | EUR 49,500 | EUR 8,910 | EUR 40,590 | EUR 35,000 | EUR 5,590 | EUR -6,910 |
| Upside | Year 3 | EUR 148,500 | EUR 26,730 | EUR 121,770 | EUR 68,750 | EUR 53,020 | EUR 46,110 |

**Illustrative Capital / Budget Allocation (Target: EUR 60,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| 10/25/100G Hardware NIC Testbed | 50% | EUR 30,000 | Validate real DPDK/XDP line rate off VMware |
| O-RAN / GOOSE Real-PCAP Expansion | 30% | EUR 18,000 | Expand external interoperability tests |
| Documentation & OEM SDK Kit | 20% | EUR 12,000 | Integration guide & C API examples |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero dedicated headcount unless funded by a carrier/SmartNIC NRE.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q4 Y1 | Retain frozen inside Aryorithm; pitch via ProtoProof audits | 1-2 audit leads |
| Y2 H1-H2 | Partner with SmartNIC/substation vendor for hardware line-rate test | First OEM NRE |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| No SmartNIC/DPU locally | High / Med | No BlueField-3/IPU benchmarked | State clearly; test via partner lab |
| Carrier RFP inertia | High / High | 12-24 mo. sales cycles | Target private-5G & IED vendors instead |
| Incumbent lock-in | High / Med | Nokia/Ericsson/Cisco footprints | Focus on niche multi-protocol + PQC |
| HFT compliance | Med / Med | Exchange latency testing strict | Keep ITCH as specialized SDK option |
| Distraction risk | High / Med | Wide domain sprawl | Enforce Wave-1 focus on OT & ProtoProof |
| PQC spec evolution | Low / Low | OpenSSL 3.5.5 FIPS tracks standards | Update via standard OpenSSL builds |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -833 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -1,666 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -2,499 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -3,332 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -4,165 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -4,998 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -5,831 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -6,664 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -7,497 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -8,330 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -9,163 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 837 | EUR -837 | EUR -10,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 47,250 | EUR 38,745 | EUR 55,000 | EUR -16,255 |
| Price -30% | Vol Base | EUR 63,000 | EUR 51,660 | EUR 55,000 | EUR -3,340 |
| Price -30% | Vol +25% | EUR 78,750 | EUR 64,575 | EUR 55,000 | EUR 9,575 |
| Price Base | Vol -25% | EUR 67,500 | EUR 55,350 | EUR 55,000 | EUR 350 |
| Price Base | Vol Base | EUR 90,000 | EUR 73,800 | EUR 55,000 | EUR 18,800 |
| Price Base | Vol +25% | EUR 112,500 | EUR 92,250 | EUR 55,000 | EUR 37,250 |
| Price +30% | Vol -25% | EUR 87,750 | EUR 71,955 | EUR 55,000 | EUR 16,955 |
| Price +30% | Vol Base | EUR 117,000 | EUR 95,940 | EUR 55,000 | EUR 40,940 |
| Price +30% | Vol +25% | EUR 146,250 | EUR 119,925 | EUR 55,000 | EUR 64,925 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: net-guard (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built net-guard to solve a specific problem: Non-IP Layer-2 grid protection (GOOSE/SV), 5G GTP-U/O-RAN E2 interfaces, and NASDAQ ITCH feeds run on sub-microsecond budgets incompatible with generic DPI boxes.. Verified locally (Dec 2026): 10/10 unit tests PASS (incl. dual-header GTP-U C1 & PQC ML-KEM). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #7: motion-guard (Robotics, CAN-FD & TSN, 10 SKUs)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Internal SKU / OEM Licensing Module Only`  
**Tagline:** *3.3 ns EtherCAT/CAN-FD/TSN motion safety barrier (303.73 Mpps)* | **Artifact:** `motion-guard/ + project5_aerospace_robotics_benchmark_papers/`

### 1. Executive Summary & Viability Determination
Deliver an ultra-fast embedded C++20 motion-safety library for robotics, AMR, mining, automotive, and surgical OEMs under Aryorithm licensing—never carrying solo physical-injury liability. Verdict: **NO - Internal SKU / OEM Licensing Module Only**. Primary proof anchor: 10/10 unit tests PASS (incl. ISO 15066 SSM A3); 3.3 ns/pkt amortized -O3 .so (18 ns p50, 28 ns p99, 303.73 Mpps, 13.0 MB RSS, Paper C v2).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Deliver an ultra-fast embedded C++20 motion-safety library for robotics, AMR, mining, automotive, and surgical OEMs under Aryorithm licensing—never carrying solo physical-injury liability. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Malicious or corrupted EtherCAT, CAN-FD, or TSN frames can drive robotic joints, autonomous vehicles, or surgical tools outside safe velocity, torque, or keep-out boundaries within milliseconds.  
**Cost of Inaction:** Human injury, equipment collision, emergency line stoppages, and failed ISO 10218 / ISO 26262 safety audits.

### 4. Product & Technical Architecture Specification
22.1 KB C++20 .so (motion_guard_dissector_plugin.so) routing CAN-FD (reserved=1), POSIX ShmRing MOT1/SURG (reserved=2), and EtherCAT 0x88A4 + ISO 15066 SSM CBF.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 10/10 unit tests PASS (incl. ISO 15066 SSM A3); 3.3 ns/pkt amortized -O3 .so (18 ns p50, 28 ns p99, 303.73 Mpps, 13.0 MB RSS, Paper C v2).
- **Secondary Proof & Baselines:** 30,646,698 live sanitized fuzz runs (0 findings; edges 83->246); 3.28 us 1 kHz cobot safety loop (0% miss vs. 70.7% breach on static clamp, Project #5); WiFi CSI proxy 0.9992 AUROC.
- **Provenance & Lineage:** motion-guard/ + project5_aerospace_robotics_benchmark_papers/ + Paper C v2 + SKUs #18, #31-#34, #36-#40.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Cobot, AMR/AGV, mining-vehicle, Tier-1 auto ECU, and surgical-robot OEMs.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Functional Safety Lead / Embedded Firmware VP | Needs fast, verifiable technical proof |
| Technical Evaluator | Control/Motion Engineer (EtherCAT/CAN-FD) | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Engineering / Product Safety Board | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | ISO 10218/26262 liability & cert burden |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| ISO 10218 / 15066 | Collaborative-robot speed & separation | SSM barrier test verified in software |
| ISO/SAE 21434 | Automotive CAN-FD cybersecurity testing | 30.6M+ sanitized fuzz runs (ProtoProof) |
| ISO 26262 | Functional safety ASIL process | Requires OEM-led external certification |
| IEC 62304 | Medical/surgical software lifecycle | Requires partner QMS & clinical trials |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Beckhoff TwinSAFE | Certified hardware PLC | Higher cost/fixed logic | No fuzz/cyber | Safety HW |
| Pilz Safety PLC | Industrial cert moat | Hardware-centric | Slow cyber update | PLC ecosystem |
| QNX / Green Hills | Certified RTOS | Expensive seat/royalty | No domain CBF | OS platform |
| motion-guard (SKU) | 3.3 ns / 303.73 Mpps | 30.6M fuzz runs | 22.1 KB C++20 | OEM SDK royalty |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Enter robotics/auto OEMs strictly via ProtoProof ISO 21434 CAN-FD/EtherCAT fuzzing audits (zero safety liability!). Upsell embedded SDK licensing only after trust is built.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Frozen internal SKU library; physical testing occurs only inside partner robotics labs or funded HIL rigs.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof CAN-FD Audit | EUR 2,500 avg | Fixed fee (5-14 d) | Auto/robotics firmware QA |
| OEM SDK NRE | EUR 25,000 | One-time fee | Controller port & docs |
| Per-Robot/Vehicle Royalty | EUR 25-150/unit | Volume production | Embedded runtime |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 25,000. Gross margin assumption: 82%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 9,000 | EUR -9,000 | EUR -9,000 |
| Conservative | Year 2 | EUR 13,750 | EUR 2,475 | EUR 11,275 | EUR 22,500 | EUR -11,225 | EUR -20,225 |
| Conservative | Year 3 | EUR 41,250 | EUR 7,425 | EUR 33,825 | EUR 45,000 | EUR -11,175 | EUR -31,400 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 10,000 | EUR -10,000 | EUR -10,000 |
| Base | Year 2 | EUR 25,000 | EUR 4,500 | EUR 20,500 | EUR 25,000 | EUR -4,500 | EUR -14,500 |
| Base | Year 3 | EUR 75,000 | EUR 13,500 | EUR 61,500 | EUR 50,000 | EUR 11,500 | EUR -3,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 12,500 | EUR -12,500 | EUR -12,500 |
| Upside | Year 2 | EUR 41,250 | EUR 7,425 | EUR 33,825 | EUR 31,250 | EUR 2,575 | EUR -9,925 |
| Upside | Year 3 | EUR 123,750 | EUR 22,275 | EUR 101,475 | EUR 62,500 | EUR 38,975 | EUR 29,050 |

**Illustrative Capital / Budget Allocation (Target: EUR 50,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| CAN-FD / EtherCAT Bench Rig | 45% | EUR 22,500 | Real SocketCAN interface + EtherCAT slave emulator |
| PREEMPT_RT Latency Profiling | 30% | EUR 15,000 | Deterministic worst-case execution time study |
| ISO 15066 / 21434 Mapping Pack | 25% | EUR 12,500 | Pre-audit documentation templates |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero dedicated headcount unless funded by OEM NRE or robotics grant.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q4 Y1 | Sell CAN-FD/EtherCAT parser audits via ProtoProof; keep SDK frozen | 1-3 auto/robot audits |
| Y2 H1-H2 | Collaborate with university robotics lab for physical cobot HIL | Published HIL benchmark |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Product liability | Med / Critical | Physical injury exposure | OEM owns certification; contract caps liability |
| No physical robot/CAN | High / Med | Software/PCAP tested only | Acquire SocketCAN/EtherCAT bench later |
| Cert cost (ISO 26262) | High / High | Six-figure external audit fees | Never fund standalone pre-revenue |
| RTOS portability | Med / Low | Linux-focused today | Port C++20 core only under NRE |
| HCRL dataset gap caveat | Low / Low | Published 22s gap artifact in CAN data | Audit/mask gaps before any ML training |
| Focus dilution | High / Med | Outside Wave-1 OT/SOC wedge | Route inquiries to ProtoProof first |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -833 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -1,666 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -2,499 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -3,332 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -4,165 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -4,998 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -5,831 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -6,664 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -7,497 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -8,330 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 833 | EUR -833 | EUR -9,163 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 837 | EUR -837 | EUR -10,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 39,375 | EUR 32,287 | EUR 50,000 | EUR -17,713 |
| Price -30% | Vol Base | EUR 52,500 | EUR 43,050 | EUR 50,000 | EUR -6,950 |
| Price -30% | Vol +25% | EUR 65,625 | EUR 53,813 | EUR 50,000 | EUR 3,813 |
| Price Base | Vol -25% | EUR 56,250 | EUR 46,125 | EUR 50,000 | EUR -3,875 |
| Price Base | Vol Base | EUR 75,000 | EUR 61,500 | EUR 50,000 | EUR 11,500 |
| Price Base | Vol +25% | EUR 93,750 | EUR 76,875 | EUR 50,000 | EUR 26,875 |
| Price +30% | Vol -25% | EUR 73,125 | EUR 59,963 | EUR 50,000 | EUR 9,963 |
| Price +30% | Vol Base | EUR 97,500 | EUR 79,950 | EUR 50,000 | EUR 29,950 |
| Price +30% | Vol +25% | EUR 121,875 | EUR 99,937 | EUR 50,000 | EUR 49,937 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: motion-guard (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built motion-guard to solve a specific problem: Malicious or corrupted EtherCAT, CAN-FD, or TSN frames can drive robotic joints, autonomous vehicles, or surgical tools outside safe velocity, torque, or keep-out boundaries within milliseconds.. Verified locally (Dec 2026): 10/10 unit tests PASS (incl. ISO 15066 SSM A3). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #8: vision-guard (RTSP, GigE & RAM Privacy, 11 SKUs)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Internal SKU / SDK Module Only`  
**Tagline:** *5.2 ns camera protocol hardening and zero-disk-egress RAM-only privacy ring* | **Artifact:** `vision-guard/ + same_machine_libfuzzer_dissectors_papers/`

### 1. Executive Summary & Viability Determination
Supply a compact C++20 hardening module for industrial camera protocols (GigE Vision GVCP, RTSP/ONVIF) and RAM-only privacy isolation (VIS1/DMS1) inside Aryorithm, ProtoProof, and partner WaveCare pilots. Verdict: **NO - Internal SKU / SDK Module Only**. Primary proof anchor: 9/9 unit tests PASS (incl. WiFi CSI privacy C2/C3 & DMS gaze); 5.2 ns/pkt amortized -O3 .so (191.16 Mpps, 13.0 MB RSS, Paper C v2).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Supply a compact C++20 hardening module for industrial camera protocols (GigE Vision GVCP, RTSP/ONVIF) and RAM-only privacy isolation (VIS1/DMS1) inside Aryorithm, ProtoProof, and partner WaveCare pilots. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** IP cameras routinely ship fragile RTSP/ONVIF and GigE Vision parsers vulnerable to path traversal, oversized headers, and register writes, while storing raw video on disk creates GDPR/HIPAA breach liability.  
**Cost of Inaction:** Remote camera hijacking, unauthorized exposure/zoom tampering on factory inspection lines, and regulatory fines over disk-persisted PII video.

### 4. Product & Technical Architecture Specification
22.1 KB C++20 .so (vision_guard_dissector_plugin.so) isolating V4L2/MIPI-CSI2 pixel buffers (skipping CART magic collisions), RAM-only VIS1/DMS1 rings, GigE GVCP (:3956), and RTSP/ONVIF (:8554/:3702).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 9/9 unit tests PASS (incl. WiFi CSI privacy C2/C3 & DMS gaze); 5.2 ns/pkt amortized -O3 .so (191.16 Mpps, 13.0 MB RSS, Paper C v2).
- **Secondary Proof & Baselines:** 24,902,756 live sanitized fuzz runs (9.24M undirected + 15.66M dict, 0 findings; edges 128->333->338).
- **Provenance & Lineage:** vision-guard/ + same_machine_libfuzzer_dissectors_papers/ + Project #4 (privacy component) + SKUs #29, #41-#50.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Industrial camera OEMs, factory-vision integrators, hospitals (SKU #43), and transit agencies.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Camera Firmware / Privacy Architect | Needs fast, verifiable technical proof |
| Technical Evaluator | Embedded Linux / V4L2 Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Engineering (Camera OEM) / DPO | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Fragmented SKUs; no single platform buyer |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| GDPR | Data minimization / zero disk PII | RAM-only ShmRing (0.0 MB disk leak) |
| HIPAA | Protected patient imaging privacy | SKU #43 volatile ToF isolation |
| EU CRA | IoT/camera firmware robustness | 24.9M+ RTSP/GVCP fuzz runs |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Milestone / Genetec | Full VMS suite | Heavy disk-first stack | Not inline parser | High per-camera |
| Vendor firmware SDKs | Tight HW tie-in | Frequently un-fuzzed | Closed source | Bundled |
| vision-guard (SKU) | 5.2 ns + 0B disk leak | 24.9M fuzz runs | 22.1 KB C++20 | Bundled / OEM |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Monetize RTSP/ONVIF/GigE parser audits immediately via ProtoProof; reserve privacy health sensing for WaveCare (#14) partner trials.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero-change SDK module inside Aryorithm; zero standalone marketing budget.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof RTSP/GigE Audit | EUR 2,000 avg | Fixed fee (5-10 d) | Camera OEM firmware |
| Embedded SDK Royalty | EUR 5-25/camera | Volume OEM | Industrial/medical cams |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~4 units/yr @ EUR 2,000. Gross margin assumption: 85%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 2,200 | EUR 330 | EUR 1,870 | EUR 5,400 | EUR -3,530 | EUR -3,530 |
| Conservative | Year 2 | EUR 6,600 | EUR 990 | EUR 5,610 | EUR 10,800 | EUR -5,190 | EUR -8,720 |
| Conservative | Year 3 | EUR 16,500 | EUR 2,475 | EUR 14,025 | EUR 21,600 | EUR -7,575 | EUR -16,295 |
| Base | Year 1 | EUR 4,000 | EUR 600 | EUR 3,400 | EUR 6,000 | EUR -2,600 | EUR -2,600 |
| Base | Year 2 | EUR 12,000 | EUR 1,800 | EUR 10,200 | EUR 12,000 | EUR -1,800 | EUR -4,400 |
| Base | Year 3 | EUR 30,000 | EUR 4,500 | EUR 25,500 | EUR 24,000 | EUR 1,500 | EUR -2,900 |
| Upside | Year 1 | EUR 6,600 | EUR 990 | EUR 5,610 | EUR 7,500 | EUR -1,890 | EUR -1,890 |
| Upside | Year 2 | EUR 19,800 | EUR 2,970 | EUR 16,830 | EUR 15,000 | EUR 1,830 | EUR -60 |
| Upside | Year 3 | EUR 49,500 | EUR 7,425 | EUR 42,075 | EUR 30,000 | EUR 12,075 | EUR 12,015 |

**Illustrative Capital / Budget Allocation (Target: EUR 20,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Real GigE / USB-V4L2 Camera Bench | 50% | EUR 10,000 | Validate live camera streams beyond PCAP |
| Real Industrial Defect Dataset Subset | 30% | EUR 6,000 | Curate MVTec-style subset for non-proxy ML |
| SDK Docs & Examples | 20% | EUR 4,000 | Clean integration guide for camera OEMs |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero dedicated headcount.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q4 Y1 | Offer RTSP/GVCP audits under ProtoProof; keep SKU frozen | 1-2 camera audits |
| Y2 H1-H2 | Integrate real GigE camera rig if OEM requests SDK | Optional OEM license |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| No real surgical/EUV imagery | High / Med | Paper B v2 uses domain proxies | Never claim clinical/fab ML accuracy |
| Fragmented 11 SKUs | High / Low | Diverse unrelated buyers | Do NOT build standalone company |
| Camera margin pressure | Med / Low | Low per-device royalty ceiling | Sell B2B firmware audits instead |
| Physical camera missing | Med / Low | PCAP/ring tests only locally | Low-cost USB/GigE bench later |
| MVTec NC license | Low / Low | CC BY-NC-SA restricts commercial use | Avoid NC datasets in paid training |
| Bandwidth drag | Med / Low | Distracts from Wave-1 focus | Maintain passive/frozen status |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 500 | EUR -500 | EUR -500 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 500 | EUR -500 | EUR -1,000 |
| M03 | EUR 80 | EUR 12 | EUR 68 | EUR 500 | EUR -432 | EUR -1,432 |
| M04 | EUR 120 | EUR 18 | EUR 102 | EUR 500 | EUR -398 | EUR -1,830 |
| M05 | EUR 200 | EUR 30 | EUR 170 | EUR 500 | EUR -330 | EUR -2,160 |
| M06 | EUR 280 | EUR 42 | EUR 238 | EUR 500 | EUR -262 | EUR -2,422 |
| M07 | EUR 360 | EUR 54 | EUR 306 | EUR 500 | EUR -194 | EUR -2,616 |
| M08 | EUR 440 | EUR 66 | EUR 374 | EUR 500 | EUR -126 | EUR -2,742 |
| M09 | EUR 520 | EUR 78 | EUR 442 | EUR 500 | EUR -58 | EUR -2,800 |
| M10 | EUR 600 | EUR 90 | EUR 510 | EUR 500 | EUR 10 | EUR -2,790 |
| M11 | EUR 680 | EUR 102 | EUR 578 | EUR 500 | EUR 78 | EUR -2,712 |
| M12 | EUR 720 | EUR 108 | EUR 612 | EUR 500 | EUR 112 | EUR -2,600 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 15,750 | EUR 13,388 | EUR 24,000 | EUR -10,612 |
| Price -30% | Vol Base | EUR 21,000 | EUR 17,850 | EUR 24,000 | EUR -6,150 |
| Price -30% | Vol +25% | EUR 26,250 | EUR 22,312 | EUR 24,000 | EUR -1,688 |
| Price Base | Vol -25% | EUR 22,500 | EUR 19,125 | EUR 24,000 | EUR -4,875 |
| Price Base | Vol Base | EUR 30,000 | EUR 25,500 | EUR 24,000 | EUR 1,500 |
| Price Base | Vol +25% | EUR 37,500 | EUR 31,875 | EUR 24,000 | EUR 7,875 |
| Price +30% | Vol -25% | EUR 29,250 | EUR 24,862 | EUR 24,000 | EUR 862 |
| Price +30% | Vol Base | EUR 39,000 | EUR 33,150 | EUR 24,000 | EUR 9,150 |
| Price +30% | Vol +25% | EUR 48,750 | EUR 41,438 | EUR 24,000 | EUR 17,438 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: vision-guard (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built vision-guard to solve a specific problem: IP cameras routinely ship fragile RTSP/ONVIF and GigE Vision parsers vulnerable to path traversal, oversized headers, and register writes, while storing raw video on disk creates GDPR/HIPAA breach liability.. Verified locally (Dec 2026): 9/9 unit tests PASS (incl. WiFi CSI privacy C2/C3 & DMS gaze). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #9: Sentinel-50-CPS v1.0.0 & Qualification v3.0
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Open Dataset & Credibility Asset (NOT a Startup)`  
**Tagline:** *Open CC-BY-4.0 benchmark dataset and tamper-evident qualification suite* | **Artifact:** `temp/sentinel_50_cps_release/ + preprint_industrial_qualification_v2/`

### 1. Executive Summary & Viability Determination
Provide free, open, checksum-sealed cyber-physical captures and qualification checks that maximize academic citations, independent evaluator trust, and inbound pilot credibility for Aryorithm and ProtoProof. Verdict: **NO - Open Dataset & Credibility Asset (NOT a Startup)**. Primary proof anchor: 50/50 [PASS] in sentinel-cps-qual-v3; 50/50 1-byte .slab tamper caught; 24/24 SHA-256 sealed artifacts.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Provide free, open, checksum-sealed cyber-physical captures and qualification checks that maximize academic citations, independent evaluator trust, and inbound pilot credibility for Aryorithm and ProtoProof. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Cyber-physical security evaluations suffer from opaque proprietary captures, NDA-gated datasets (SWaT/WADI), and irreproducible vendor claims that block peer review and enterprise due diligence.  
**Cost of Inaction:** Without an open, tamper-evident benchmark, reviewers and procurement engineers treat startup claims skeptically—lengthening sales and academic review cycles.

### 4. Product & Technical Architecture Specification
Open CC-BY-4.0 archive (50 .slab/.pcap/.csv captures, 47.31 MB, MANIFEST.json) paired with sentinel-cps-qual-v3 (v2.0 36/36 + v3.0 14/14 = 50/50 PASS, 24/24 SHA-256 artifacts).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 50/50 [PASS] in sentinel-cps-qual-v3; 50/50 1-byte .slab tamper caught; 24/24 SHA-256 sealed artifacts.
- **Secondary Proof & Baselines:** preprint_industrial_qualification_v2 (23 pp.) compiled; planned expansion to Sentinel-78-CPS & Qualification v4.0 (Directive #11).
- **Provenance & Lineage:** temp/sentinel_50_cps_release/MANIFEST.json; sentinel-cps-qual-v3/; SSRN 7753821; Zenodo 23598779.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** FREE OPEN USERS (NOT a paying standalone customer market): university researchers, journal reviewers, defense labs, and prospective Aryorithm evaluators.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Academic Reviewer / Lab PI | Needs fast, verifiable technical proof |
| Technical Evaluator | Independent Technical Auditor | Demands zero-regression & transparent benchmarks |
| Economic Buyer | None (CC-BY-4.0 open release) | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Zero direct recurring revenue by design |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| Artifact Evaluation | Reproducible research badging | SHA-256 MANIFEST + 47.31 MB pack |
| Open Science (EU) | FAIR data compliance for grants | CC-BY-4.0 open Zenodo license |
| Pre-Audit Trust | Independent tamper-check proof | 50/50 1-byte .slab tamper detection |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| SWaT / WADI (iTrust) | Large physical plant data | Manual NDA gate; 764 GB PCAP | Non-redistribution | Academic free |
| HAI / BATADAL / OPSSAT | Gold-standard public corpora | CSV-focused, no .slab | No qual harness | Open free |
| Sentinel-50-CPS v1.0 | Compact 47.31 MB triad | .slab+.pcap+.csv + qual-v3 | 50 captures only | Open CC-BY-4.0 |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Distribute openly via Zenodo DOI + submit Data in Brief descriptor (upgrade to Nature Scientific Data upon completing Sentinel-78-CPS / v4.0) to drive inbound citations, university LoRs, and enterprise trust.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero ongoing hosting cost (Zenodo permanent archive); periodic versioned releases alongside ecosystem milestones (Directive #11).

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Open Public Dataset | EUR 0 | CC-BY-4.0 permanent | Researchers, labs, reviewers |
| Indirect Lead-Gen ROI | Pilot accelerator | Trust multiplier | Supports Aryorithm & ProtoProof |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** N/A (EUR 0 open/research asset). Gross margin assumption: 100%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 2,250 | EUR -2,250 | EUR -2,250 |
| Conservative | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 3,600 | EUR -3,600 | EUR -5,850 |
| Conservative | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 4,500 | EUR -4,500 | EUR -10,350 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 2,500 | EUR -2,500 | EUR -2,500 |
| Base | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 4,000 | EUR -4,000 | EUR -6,500 |
| Base | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 | EUR -11,500 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 3,125 | EUR -3,125 | EUR -3,125 |
| Upside | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 | EUR -8,125 |
| Upside | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 6,250 | EUR -6,250 | EUR -14,375 |

**Illustrative Capital / Budget Allocation (Target: EUR 12,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Sentinel-78-CPS Expansion (Dir. #11) | 50% | EUR 6,000 | 28 additional captures & v4.0 harness |
| Data in Brief / Sci. Data Submission | 30% | EUR 3,600 | APC / formatting / metadata QA |
| DOI Preservation & Artifact Mirror | 20% | EUR 2,400 | Redundant checksum verification |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero dedicated headcount; maintained part-time by founder alongside publications.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q2 Y1 | Finalize Data in Brief descriptor + Zenodo permanent archive | Published open DOI |
| Q3-Q4 Y1 | Execute Directive #11 (Sentinel-78-CPS / Qualification v4.0) | Target Scientific Data |
| Y2 | Encourage third-party benchmark citations & academic LoRs | Inbound grant/pilot trust |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Pitching as a startup | High / High | Investors instantly reject non-monetizable datasets | NEVER pitch standalone—list strictly as asset |
| Small capture count (50) | Med / Low | Smaller than multi-day plant logs | Expand to 78-CPS & cite HAI/OPSSAT alongside |
| APC publication cost | Low / Low | Open-access data journal fee | Budget EUR 1K-2.5K or choose diamond OA |
| Maintenance drift | Low / Low | Format mismatch as core evolves | Lock checksummed versioned releases |
| Misuse of claims | Low / Med | Confusing qual-v3 with IEC cert | State explicitly: internal harness, not accredited cert |
| Zero direct ROI | Expected | EUR 0 direct revenue | Track indirect metric: citations & pilot conversions |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -208 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -416 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -624 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -832 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -1,040 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -1,248 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -1,456 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -1,664 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -1,872 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -2,080 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 208 | EUR -208 | EUR -2,288 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 212 | EUR -212 | EUR -2,500 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price -30% | Vol Base | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price -30% | Vol +25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price Base | Vol -25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price Base | Vol Base | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price Base | Vol +25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price +30% | Vol -25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price +30% | Vol Base | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |
| Price +30% | Vol +25% | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this NOT recommended as a standalone startup? | Open CC-BY-4.0 datasets, bespoke consulting formulas, and TRL 2-4 research catalogs lack repeatable high-margin SaaS revenue on their own. |
| Then why include a full business plan here? | To document operational maintenance, grant/citation ROI, honest boundaries, and cost governance inside Aryorithm without misleading investors. |
| Can third parties verify or reuse the asset? | Yes where open-licensed (Sentinel-50-CPS CC-BY-4.0); research headers remain governed by repository license and DOI citations. |
| Does this claim physical nuclear/fusion/EUV proof? | No. Zero physical rigs, QKD-014, or L4 solvers exist locally; extreme-physics models are explicitly analytical/L3-DOMAIN-PROXY. |
| How does it generate value for Aryorithm? | Builds academic citations, supports Artifact Evaluation badges, anchors EU/national grant bids, and accelerates enterprise pilot trust. |
| When would you invest more capital here? | Only when a national lab, insurer, or grant consortium funds concrete deliverables (e.g., Sentinel-78-CPS / Qualification v4.0). |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | DOI/citation logged |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| External Citations / DOIs | 2+ | 5+ | 15+ | >=20/yr -> fund v4.0 | 0 interest -> archive |
| Grant Consortium Bids | 1 | 2 | 3 | Award >= EUR 50K | No fit -> freeze |
| Artifact Integrity Checks | 100% | 100% | 100% | Automated CI green | Any hash drift -> halt |
| Inbound Pilot Assists | 1 | 2 | 5 | Supports Aryorithm POs | Unused -> prune |
| Annual Maintenance Cost | <=EUR 1K | <=EUR 2K | <=EUR 5K | Stay grant-neutral | Over budget -> cap |
| Honesty / Scope Compliance | 100% | 100% | 100% | Zero overclaims | Any ambiguity -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `Open CPS benchmark & qualification collaboration: Sentinel-50-CPS v1.0.0 & Qualification v3.0`  
**Body:** Hello [Name], I am Kamran Saberifard (Mehr Astan University / Aryorithm). We maintain Sentinel-50-CPS v1.0.0 & Qualification v3.0 (temp/sentinel_50_cps_release/MANIFEST.json)—a compact, checksum-sealed research and verification resource. Would you be open to a 15-minute call to explore artifact evaluation, joint benchmarking, or a grant work-package? No commercial sales pitch; full transparency on local VMware/L1-L3 boundaries.

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #10: ProtoProof / FuzzForge OT / ParserShield
**Tier:** Tier S | **Standalone Startup Verdict:** `YES - Best Near-Term Pure-Software Startup / Cash-Flow Wedge`  
**Tagline:** *Automated Clang libFuzzer, ASan/UBSan & differential PCAP audits for OT/CPS OEMs* | **Artifact:** `protoproof_offer_sheet/main.pdf + same_machine_libfuzzer_dissectors_papers/ + track3_paper_c_libfuzzer/`

### 1. Executive Summary & Viability Determination
Generate fast, repeatable, high-margin pure-software B2B revenue by auditing binary C/C++ protocol parsers for OEMs facing EU Cyber Resilience Act (CRA), IEC 62443-4-1, and ISO/SAE 21434 deadlines. Verdict: **YES - Best Near-Term Pure-Software Startup / Cash-Flow Wedge**. Primary proof anchor: Paper C Expanded v2: 134,599,343 live sanitized runs (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs); +91.0% dict edge gain on ics-guard (189->361, +184 features); 6/6 CTest replay PASS (0.11s).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Generate fast, repeatable, high-margin pure-software B2B revenue by auditing binary C/C++ protocol parsers for OEMs facing EU Cyber Resilience Act (CRA), IEC 62443-4-1, and ISO/SAE 21434 deadlines. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Industrial, aerospace, automotive, medical, and telecom OEMs ship C/C++ parsers handling untrusted wire bytes. One unchecked length field or teardown fault blocks procurement and triggers CRA liability, while generic random fuzzing stalls behind magic bytes.  
**Cost of Inaction:** Delayed EU market access under CRA, costly field recalls, failed customer penetration tests, and manual QA bottlenecks costing weeks per firmware release.

### 4. Product & Technical Architecture Specification
Isolated CMake/CTest fuzzing project compiling customer .cpp/.c directly with Clang 21.1.8 (-fsanitize=fuzzer,address,undefined), selector-byte steering driver, custom framing-token dictionaries, differential PCAP replay vs. TShark 4.6.4 / Zeek 9.0.2 / Suricata 8.0.3, and RTLD_NODELETE -O3 latency profiling.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** Paper C Expanded v2: 134,599,343 live sanitized runs (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs); +91.0% dict edge gain on ics-guard (189->361, +184 features); 6/6 CTest replay PASS (0.11s).
- **Secondary Proof & Baselines:** 5M installed -O3 .so calls (3.3-6.1 ns/pkt, 163-304 Mpps, 13.0 MB RSS) vs. TShark 4.6.4 (137.3 ms, 182 MB), Zeek 9.0.2 (488.0 ms), Suricata 8.0.3 (12.0 s, 627 MB); 2 real bugs caught (AppArmor dotfile + OpenVINO/TBB dlclose SIGSEGV).
- **Provenance & Lineage:** same_machine_libfuzzer_dissectors_papers/ (7/7 PASS, 9-16 pp., 0.0pt, 36 refs, 7 figs, stage0..6); protoproof_offer_sheet/main.pdf (2 pp., 436.8 KB, pure B&W technical brief).

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** VP Engineering, Product Security Officer, and Embedded QA Lead at SMB/mid-market OEMs (20-500 engineers) shipping OT, drone, auto, medical, or telecom firmware.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Product Security / Embedded QA Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | Senior C/C++ Firmware Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Engineering / CTO | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | NDA redlines; fear of revealing source code |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU CRA | Mandatory vulnerability testing & SBOM/QA | Reproducible fuzz ledgers + CTest regression |
| IEC 62443-4-1 | SDL-4 security verification testing | ASan/UBSan + dict ablation + diff PCAP |
| ISO/SAE 21434 | Automotive CAN-FD/Ethernet fuzzing | Clause 10/11 pre-audit engineering pack |
| IEC 62304 | Medical-device parser robustness | Traceable seed corpus + reproducer pack |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Black Duck Defensics | Broad protocol suite | High annual cost/heavy setup | Opaque OSS diff | High enterprise |
| ForAllSecure Mayhem | Strong automation | Expensive seat/core pricing | Generic OT dicts | High enterprise |
| Code Intel. (CI Fuzz) | Nice developer UX | Higher annual contract | Limited CPS diff | Mid-high SaaS |
| Manual Audit Boutiques | Deep human insight | Slow (weeks), EUR 25K+ | One-off PDF | Very high |
| ProtoProof (Aryorithm) | 21 OT/aero dicts ready | 5-14 d fixed fee EUR 1.5-3.5K | TShark/Zeek/Suri diff | Fastest wedge |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Direct outbound to 50+ European PLC/RTU/drone/auto/med OEMs attaching the crisp 2-page B&W technical brief + redacted JSON ledger. Lead with a 20-minute scoping call, mutual NDA, and EUR 1,500 Rapid Parser Audit—converting to EUR 5,000/qtr retainers + EUR 2,000 CalibEdge add-on.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
100% remote, zero hardware shipping, zero plant risk. Each engagement runs inside an ephemeral isolated VM/container; customer code is purged on written request after handoff. Break-even at lean burn (~EUR 4K/mo) requires ~2 Rapid Audits or <1 Retainer/month.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Rapid Parser Audit | EUR 1,500 | Fixed (5-7 days) | 1 parser + dict + CTest + PDF |
| Multi-Protocol CRA Pack | EUR 3,500 | Fixed (10-14 days) | Up to 4 parsers + diff PCAP |
| Enterprise CI Retainer | EUR 5,000/qtr | Recurring quarterly | Multi-hour fuzz + CVE seeds |
| CalibEdge Add-On | EUR 2,000 avg | Optional upsell | TinyML ONNX calibration audit |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~16 units/yr @ EUR 3,500. Gross margin assumption: 85%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 31,350 | EUR 4,702 | EUR 26,648 | EUR 43,200 | EUR -16,552 | EUR -16,552 |
| Conservative | Year 2 | EUR 99,275 | EUR 14,891 | EUR 84,384 | EUR 106,200 | EUR -21,816 | EUR -38,368 |
| Conservative | Year 3 | EUR 189,750 | EUR 28,462 | EUR 161,288 | EUR 193,500 | EUR -32,212 | EUR -70,580 |
| Base | Year 1 | EUR 57,000 | EUR 8,550 | EUR 48,450 | EUR 48,000 | EUR 450 | EUR 450 |
| Base | Year 2 | EUR 180,500 | EUR 27,075 | EUR 153,425 | EUR 118,000 | EUR 35,425 | EUR 35,875 |
| Base | Year 3 | EUR 345,000 | EUR 51,750 | EUR 293,250 | EUR 215,000 | EUR 78,250 | EUR 114,125 |
| Upside | Year 1 | EUR 94,050 | EUR 14,108 | EUR 79,942 | EUR 60,000 | EUR 19,942 | EUR 19,942 |
| Upside | Year 2 | EUR 297,825 | EUR 44,674 | EUR 253,151 | EUR 147,500 | EUR 105,651 | EUR 125,593 |
| Upside | Year 3 | EUR 569,250 | EUR 85,388 | EUR 483,862 | EUR 268,750 | EUR 215,112 | EUR 340,705 |

**Illustrative Capital / Budget Allocation (Target: EUR 180,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Self-Serve Docker/CLI SaaS Automation | 50% | EUR 90,000 | Automated harness scaffolding, web report portal, ARM64 QEMU |
| EU OEM Outbound & Events | 30% | EUR 54,000 | SPS Nuremberg, Embedded World, LinkedIn/direct engineering sales |
| Legal, Mutual NDA & Trademark | 10% | EUR 18,000 | Brand clearance + clean liability-capped SOW templates |
| Compute & Contingency | 10% | EUR 18,000 | Dedicated bare-metal fuzzing CPUs + buffer |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Founder handles first 5-10 audits; add 1 Fuzzing/C++ QA Engineer at 4+ retainers + 1 part-time Technical Outbound Lead.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Launch outbound with 2-pp. brief; close 2-3 paid EUR 1.5K-3.5K audits | First EUR 5K-10K real revenue |
| Q2 (M4-M6) | Convert 2 audits to EUR 5K/qtr retainers; add ARM64 QEMU runner | Recurring retainer base + case study |
| Q3-Q4 (M7-M12) | Ship self-serve Docker CLI + CalibEdge add-on upsell | 6+ active retainers (Base Y1->Y2) |
| Y2 H1-H2 | Integrate GitHub/GitLab CI plugin; evaluate separate spinout if >EUR 250K ARR | 12+ retainers + 16 CRA packs/yr |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Services margin trap | Med / Med | Custom harness work takes hours | Automate scaffolding & templates from audit #1 |
| L2/L3 vs. L4 expectations | Low / High | Buyers may assume formal proof | Explicitly state dynamic fuzzing != L4 / accredited cert |
| NDA/source reluctance | Med / Med | OEMs guard firmware C code | Offer customer-side Docker runner option |
| Trademark/domain collision | Med / Med | Unchecked names today | Verify ProtoProof/FuzzForge/ParserShield before launch |
| ARM64/MCU gap | Med / Low | x86_64 host only locally | Use QEMU / customer cross-compiler toolchain |
| Incumbent Defensics deals | Med / Low | Locked annual contracts | Win SMBs priced out of Defensics |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 4,000 | EUR -4,000 | EUR -4,000 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 4,000 | EUR -4,000 | EUR -8,000 |
| M03 | EUR 1,140 | EUR 171 | EUR 969 | EUR 4,000 | EUR -3,031 | EUR -11,031 |
| M04 | EUR 1,710 | EUR 256 | EUR 1,454 | EUR 4,000 | EUR -2,546 | EUR -13,577 |
| M05 | EUR 2,850 | EUR 428 | EUR 2,422 | EUR 4,000 | EUR -1,578 | EUR -15,155 |
| M06 | EUR 3,990 | EUR 598 | EUR 3,392 | EUR 4,000 | EUR -608 | EUR -15,763 |
| M07 | EUR 5,130 | EUR 770 | EUR 4,360 | EUR 4,000 | EUR 360 | EUR -15,403 |
| M08 | EUR 6,270 | EUR 940 | EUR 5,330 | EUR 4,000 | EUR 1,330 | EUR -14,073 |
| M09 | EUR 7,410 | EUR 1,112 | EUR 6,298 | EUR 4,000 | EUR 2,298 | EUR -11,775 |
| M10 | EUR 8,550 | EUR 1,282 | EUR 7,268 | EUR 4,000 | EUR 3,268 | EUR -8,507 |
| M11 | EUR 9,690 | EUR 1,454 | EUR 8,236 | EUR 4,000 | EUR 4,236 | EUR -4,271 |
| M12 | EUR 10,260 | EUR 1,539 | EUR 8,721 | EUR 4,000 | EUR 4,721 | EUR 450 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 181,125 | EUR 153,956 | EUR 215,000 | EUR -61,044 |
| Price -30% | Vol Base | EUR 241,500 | EUR 205,275 | EUR 215,000 | EUR -9,725 |
| Price -30% | Vol +25% | EUR 301,875 | EUR 256,594 | EUR 215,000 | EUR 41,594 |
| Price Base | Vol -25% | EUR 258,750 | EUR 219,938 | EUR 215,000 | EUR 4,938 |
| Price Base | Vol Base | EUR 345,000 | EUR 293,250 | EUR 215,000 | EUR 78,250 |
| Price Base | Vol +25% | EUR 431,250 | EUR 366,562 | EUR 215,000 | EUR 151,562 |
| Price +30% | Vol -25% | EUR 336,375 | EUR 285,919 | EUR 215,000 | EUR 70,919 |
| Price +30% | Vol Base | EUR 448,500 | EUR 381,225 | EUR 215,000 | EUR 166,225 |
| Price +30% | Vol +25% | EUR 560,625 | EUR 476,531 | EUR 215,000 | EUR 261,531 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We already run unit tests and basic ASan. | Unit tests validate expected paths; dictionary-guided libFuzzer explores malformed length lies and teardown paths (e.g., our +91.0% edge jump on ics-guard and real dlclose() SIGSEGV). |
| Can we share proprietary firmware C code safely? | Yes. Engagements run under mutual NDA inside isolated offline containers, with written post-handoff purge—or via a customer-side Docker runner you control. |
| Does this replace accredited IEC 62443 / CRA certification? | No. We state honestly that ProtoProof delivers reproducible L2/L3 dynamic pre-audit evidence to accelerate internal QA and external Notified Body review. |
| Our targets are ARM64 / bare-metal MCUs, not x86_64. | We compile portable C/C++ harnesses on x86_64 first and support QEMU/cross-toolchain runners when you supply the target SDK. |
| Why fixed fee instead of Defensics / Mayhem licenses? | Fixed EUR 1.5K-3.5K packs remove annual seat lock-in and deliver immediate CTest regression targets + differential TShark/Zeek/Suricata reports in 5-14 days. |
| What if zero crashes are found? | A clean sanitizer-verified ledger showing millions of executions, edge-coverage growth, dictionary ablation, and differential PCAP behavior is itself high-value compliance evidence. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: ProtoProof / FuzzForge OT / ParserShield (Tier S)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built ProtoProof / FuzzForge OT / ParserShield to solve a specific problem: Industrial, aerospace, automotive, medical, and telecom OEMs ship C/C++ parsers handling untrusted wire bytes. One unchecked length field or teardown fault blocks procurement and triggers CRA liability, while generic random fuzzing stalls behind magic bytes.. Verified locally (Dec 2026): Paper C Expanded v2: 134,599,343 live sanitized runs (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #11: SigPatch / ZeroReboot / HotRune (Track 1 .spkg)
**Tier:** Tier A | **Standalone Startup Verdict:** `CONDITIONAL - Strong Feature Inside Aryorithm First`  
**Tagline:** *Cryptographically signed CO-RE eBPF and 425-byte Rust Wasm3 zero-reboot hot-patching* | **Artifact:** `same_machine_spkg_bytecode_hotpatch_papers/ + track1_bytecode_spkg/`

### 1. Executive Summary & Viability Determination
Deliver atomic, tamper-proof hot-patches across both kernel eBPF vaccines and sandboxed packet-dissector Wasm3 plugins without rebooting critical Linux edge nodes. Verdict: **CONDITIONAL - Strong Feature Inside Aryorithm First**. Primary proof anchor: 12/12 CO-RE eBPF pass live Linux 7.0 bpftool prog loadall (10.89-14.79 ms, 10,184 B xlated, 6,028 B JITed); 12/12 tamper rejected.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Deliver atomic, tamper-proof hot-patches across both kernel eBPF vaccines and sandboxed packet-dissector Wasm3 plugins without rebooting critical Linux edge nodes. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Emergency patching of critical Linux hosts forces planned downtime/reboots, while unsigned script/Wasm rule updates accept 1-byte tampering (0.0% catch in Track 1).  
**Cost of Inaction:** Unpatched exposure windows lasting days/weeks, service disruption during reboots, or supply-chain compromise via tampered rule bundles.

### 4. Product & Technical Architecture Specification
ARYOSPKG (.spkg) envelope binding 4-way Merkle SHA-256 + Ed25519 over 6 typed kinds; 12 CO-RE eBPF .bpf.o (4,336-8,392 B, BTF=True) + 25 panic-elided Rust #![no_std] .wasm (425-720 B after 862x-1,109x shrink) in libm3.a.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 12/12 CO-RE eBPF pass live Linux 7.0 bpftool prog loadall (10.89-14.79 ms, 10,184 B xlated, 6,028 B JITed); 12/12 tamper rejected.
- **Secondary Proof & Baselines:** 25/25 .wasm -> .spkg (1,910-2,890 B, 25/25 tamper rejected); 2.5M live libm3.a runs (37.9-61.3 ns pinned vs. 16.6-18.2 ns native C++20); unsigned 1B tamper 0.0% vs. 100.0% .spkg.
- **Provenance & Lineage:** same_machine_spkg_bytecode_hotpatch_papers/ (7/7 PASS, 8-15 pp., manifest synced +0.0 KB); track1_bytecode_spkg/; 2/2 Track 1 CTests.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Cloud-native SREs, telecom edge operators, and utilities managing >100 Linux edge nodes.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Platform Security / SRE Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | Kernel/Rust Security Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Infrastructure / CISO | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Well-funded eBPF incumbents (Cisco/Sysdig/TuxCare) |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU CRA | Signed automatic security updates | Ed25519 + 4-way Merkle .spkg |
| SLSA / Supply Chain | Artifact provenance & integrity | 100% 1-byte tamper rejection |
| NIS2 | Rapid zero-downtime mitigation | 10.89-14.79 ms live BPF reload |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Cilium/Isovalent (Cisco) | Massive K8s footprint | Heavy cloud focus | No 425 B Wasm3 | Enterprise |
| TuxCare / Canonical | Mature CVE livepatch | Full C kernel focus | No packet Wasm | Per-node SaaS |
| Falco / Sysdig | Broad detection rules | No signed Wasm3 hot-patch | Async rules | Enterprise |
| SigPatch (.spkg) | Unified eBPF+Wasm3 | 425-720 B panic-elided | 100% Merkle+Ed25519 | Add-on/future |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Ship strictly as an enterprise hot-patch engine bundled inside Aryorithm OT/SOC first. Trigger standalone spinout ONLY if 3+ non-OT Linux fleet operators pull specifically for .spkg.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Signed CI pipeline issuing typed .spkg bundles; add k-of-n watchdog hysteresis for hypervisor jitter and HSM signing keys before production fleet scale.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Bundled w/ Aryorithm | EUR 5-20/node/mo | Add-on subscription | Existing OT/SOC fleets |
| Signed Rule Feed | EUR 1,000/mo | Optional enterprise | Multi-site CVE vaccines |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~2 units/yr @ EUR 12,000. Gross margin assumption: 86%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 6,600 | EUR 924 | EUR 5,676 | EUR 22,500 | EUR -16,824 | EUR -16,824 |
| Conservative | Year 2 | EUR 26,400 | EUR 3,696 | EUR 22,704 | EUR 54,000 | EUR -31,296 | EUR -48,120 |
| Conservative | Year 3 | EUR 66,000 | EUR 9,240 | EUR 56,760 | EUR 108,000 | EUR -51,240 | EUR -99,360 |
| Base | Year 1 | EUR 12,000 | EUR 1,680 | EUR 10,320 | EUR 25,000 | EUR -14,680 | EUR -14,680 |
| Base | Year 2 | EUR 48,000 | EUR 6,720 | EUR 41,280 | EUR 60,000 | EUR -18,720 | EUR -33,400 |
| Base | Year 3 | EUR 120,000 | EUR 16,800 | EUR 103,200 | EUR 120,000 | EUR -16,800 | EUR -50,200 |
| Upside | Year 1 | EUR 19,800 | EUR 2,772 | EUR 17,028 | EUR 31,250 | EUR -14,222 | EUR -14,222 |
| Upside | Year 2 | EUR 79,200 | EUR 11,088 | EUR 68,112 | EUR 75,000 | EUR -6,888 | EUR -21,110 |
| Upside | Year 3 | EUR 198,000 | EUR 27,720 | EUR 170,280 | EUR 150,000 | EUR 20,280 | EUR -830 |

**Illustrative Capital / Budget Allocation (Target: EUR 80,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Multi-Kernel CO-RE Test Matrix | 45% | EUR 36,000 | 5.10/5.15/6.1/6.8/7.0 verifier validation |
| HSM Signing & Rollback Console | 30% | EUR 24,000 | Enterprise PKCS#11 ceremony + atomic rollback |
| ARM64 Cross-Build & Hysteresis | 25% | EUR 20,000 | aarch64 Wasm3/eBPF + k-of-n watchdog |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Shared Linux/Rust kernel engineer inside Aryorithm.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q2 Y1 | Submit Track 1 to USENIX/CCS/TDSC; integrate k-of-n watchdog hysteresis | Paper submitted |
| Q3-Q4 Y1 | Build 5.15-7.x CO-RE matrix & bundle into Aryorithm pilots | First fleet update demo |
| Y2 | Evaluate standalone pull from >=3 non-OT fleet operators | Spinout go/no-go gate |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Crowded cloud market | High / High | Cisco/Sysdig/TuxCare dominate | Stay bundled inside OT/sovereign niche |
| Kernel churn | Med / Med | Verifier rules shift across versions | Automate CO-RE CI matrix |
| Wasm watchdog jitter | Med / Low | Hypervisor causes 50 us spikes | Enforce k-of-n hysteresis |
| Signing key loss | Low / Critical | Single Ed25519 key compromises feed | Add offline root + HSM rotation |
| No ARM64 locally | Low / Low | Toolchain absent on VM | Install when targeting ARM64 IPCs |
| Premature spinout | Med / Med | Splits brand equity early | Keep inside Aryorithm |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 2,083 | EUR -2,083 | EUR -2,083 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 2,083 | EUR -2,083 | EUR -4,166 |
| M03 | EUR 240 | EUR 34 | EUR 206 | EUR 2,083 | EUR -1,877 | EUR -6,043 |
| M04 | EUR 360 | EUR 50 | EUR 310 | EUR 2,083 | EUR -1,773 | EUR -7,816 |
| M05 | EUR 600 | EUR 84 | EUR 516 | EUR 2,083 | EUR -1,567 | EUR -9,383 |
| M06 | EUR 840 | EUR 118 | EUR 722 | EUR 2,083 | EUR -1,361 | EUR -10,744 |
| M07 | EUR 1,080 | EUR 151 | EUR 929 | EUR 2,083 | EUR -1,154 | EUR -11,898 |
| M08 | EUR 1,320 | EUR 185 | EUR 1,135 | EUR 2,083 | EUR -948 | EUR -12,846 |
| M09 | EUR 1,560 | EUR 218 | EUR 1,342 | EUR 2,083 | EUR -741 | EUR -13,587 |
| M10 | EUR 1,800 | EUR 252 | EUR 1,548 | EUR 2,083 | EUR -535 | EUR -14,122 |
| M11 | EUR 2,040 | EUR 286 | EUR 1,754 | EUR 2,083 | EUR -329 | EUR -14,451 |
| M12 | EUR 2,160 | EUR 302 | EUR 1,858 | EUR 2,087 | EUR -229 | EUR -14,680 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 63,000 | EUR 54,180 | EUR 120,000 | EUR -65,820 |
| Price -30% | Vol Base | EUR 84,000 | EUR 72,240 | EUR 120,000 | EUR -47,760 |
| Price -30% | Vol +25% | EUR 105,000 | EUR 90,300 | EUR 120,000 | EUR -29,700 |
| Price Base | Vol -25% | EUR 90,000 | EUR 77,400 | EUR 120,000 | EUR -42,600 |
| Price Base | Vol Base | EUR 120,000 | EUR 103,200 | EUR 120,000 | EUR -16,800 |
| Price Base | Vol +25% | EUR 150,000 | EUR 129,000 | EUR 120,000 | EUR 9,000 |
| Price +30% | Vol -25% | EUR 117,000 | EUR 100,620 | EUR 120,000 | EUR -19,380 |
| Price +30% | Vol Base | EUR 156,000 | EUR 134,160 | EUR 120,000 | EUR 14,160 |
| Price +30% | Vol +25% | EUR 195,000 | EUR 167,700 | EUR 120,000 | EUR 47,700 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this marked CONDITIONAL instead of YES? | Because standalone customer budgets or buyer channels are less proven today than Aryorithm OT/SOC, ProtoProof, or BoundAI—bundling lowers CAC. |
| What concrete trigger unlocks a standalone spinout? | At least 3-5 paying pilots/LOIs or a dedicated partner/grant funding independent productization. |
| Can we still pilot this capability today? | Yes—bundled inside Aryorithm (.spkg), ProtoProof (CalibEdge), or partner-sponsored facility testing (WaveCare). |
| What technical gaps remain? | Explicitly documented in Section 14 (e.g., multi-kernel CO-RE matrix, automated CSV/UI connectors, or physical multi-room RF trials). |
| Does it use real public datasets or synthetic waves? | Verified real public corpora (HAI, BATADAL, OPSSAT-AD, BETH, Loghub, Zenodo WiFi CSI); proxy models are tagged honestly. |
| How is licensing structured during validation? | Simple fixed-fee pilot or add-on module under Aryorithm's existing entity—zero multi-company friction. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: SigPatch / ZeroReboot / HotRune (Tier A)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built SigPatch / ZeroReboot / HotRune to solve a specific problem: Emergency patching of critical Linux hosts forces planned downtime/reboots, while unsigned script/Wasm rule updates accept 1-byte tampering (0.0% catch in Track 1).. Verified locally (Dec 2026): 12/12 CO-RE eBPF pass live Linux 7.0 bpftool prog loadall (10.89-14.79 ms, 10,184 B xlated, 6,028 B JITed). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #12: BoundAI / GuardRail Physics / TRiSMGate
**Tier:** Tier A | **Standalone Startup Verdict:** `YES - Best Standalone AI-Safety VC / Accelerator Spinout`  
**Tagline:** *87-microsecond deterministic CBF physical safety firewall for agentic AI & copilots* | **Artifact:** `same_machine_genai_copilot_benchmark_papers/ + journal_prop26/elsevier/ + thesis_prop26_trism_cbf_copilot/`

### 1. Executive Summary & Viability Determination
Prevent LLM agents, tool-calling copilots, and MCP servers connected to physical infrastructure, SCADA historians, or robotics from executing unsafe commands—at sub-100 us latency and zero cloud egress. Verdict: **YES - Best Standalone AI-Safety VC / Accelerator Spinout**. Primary proof anchor: Project #2 / Prop #26: 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster); 132.8 MB vs. 1.37 GB RAM (10.3x smaller); 0.00% UPAR across 6 regimes (R1-R6) & 5 HIL plants (HAI, BATADAL, NASA, SKAB, UCI).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Prevent LLM agents, tool-calling copilots, and MCP servers connected to physical infrastructure, SCADA historians, or robotics from executing unsafe commands—at sub-100 us latency and zero cloud egress. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Agentic AI fails in physically dangerous ways missed by toxicity filters: indirect RAG/historian prompt injections, polite unit-confusion hallucinations (bar vs. psi), multi-turn boiling-frog drift, and state-dependent transient hazards.  
**Cost of Inaction:** Catastrophic physical actuation errors, regulatory penalties under EU AI Act Article 15, and blocked enterprise adoption of agentic AI inside industrial/robotics operations.

### 4. Product & Technical Architecture Specification
TRiSM+CBF governor ONNX + stateful C++20 barrier sidecar proxy sitting between LLM frameworks (LangGraph/MCP/internal copilots) and real control/API endpoints; 0.00% UPAR gate enforcing h(x) >= 0.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** Project #2 / Prop #26: 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster); 132.8 MB vs. 1.37 GB RAM (10.3x smaller); 0.00% UPAR across 6 regimes (R1-R6) & 5 HIL plants (HAI, BATADAL, NASA, SKAB, UCI).
- **Secondary Proof & Baselines:** Paper B v2 Stage 6 (P50 GenAI coupled): 9.4 KB ORT L3-AE at 3.4 us batch-1 (0.8416 AUROC), beating OneClassSVM (0.6715, 78 us), LOF (0.8061, 3,212 us), IsolationForest (0.8086, 3,440 us), and PCA (0.8243, 70 us).
- **Provenance & Lineage:** same_machine_genai_copilot_benchmark_papers/ (7 PDFs, Tier S/A); journal_prop26/elsevier/ (Triad 6: 10+1+3 pp.); thesis_prop26 (95 pp.); real prompt corpora (ToxicChat, JailbreakBench, HarmBench, InjecAgent, PKU-SafeRLHF).

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** AI Engineering VPs, CISOs, and Robotics Platform Leads deploying agentic LLMs/MCP tools in manufacturing, energy, logistics, and industrial SaaS.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Head of AI Platform / Agentic Security | Needs fast, verifiable technical proof |
| Technical Evaluator | ML Security / Robotics Software Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | CTO / CISO / AI Safety Sponsor | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Needs live multi-model enterprise MCP red-teaming |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU AI Act Art. 15 | High-risk AI accuracy, robustness & safety | Deterministic CBF + 0.00% UPAR log |
| NIST AI RMF | Measure/manage physical risk | 6-regime red-team scorecard |
| IEC 62443 | Supervisory command gating | Sidecar firewall before PLC/API |
| GDPR / Air-Gap | On-prem prompt privacy | Zero external guardrail API calls |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Lakera Guard | Strong SaaS prompt sec. | NLP/text focus; cloud-first | No physical CBF | Enterprise SaaS |
| ProtectAI (DeBERTa) | Popular OSS model | 41.2 ms / 1.37 GB (471x slower) | No unit/state CBF | OSS + Ent. |
| NVIDIA NeMo Guard. | Ecosystem integration | LLM-loop latency | Not C++20 CBF | OSS + HW tie |
| Guardrails AI | Python schema checks | Not sub-100 us inline | No plant ODE | OSS + SaaS |
| BoundAI (Aryorithm) | 87.37 us / 132.8 MB | Physical unit + state CBF | 0.00% UPAR* | Sidecar SDK |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Open-source a clean MCP unit-confusion + CBF policy validator for instant robotics/AI-dev adoption; convert regulated teams needing air-gapped SLAs, policy authoring, and audit logs to EUR 4K pilots and Team/Enterprise tiers.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero-hardware Docker/gRPC sidecar container + Python/C++ SDK running inside customer VPCs or air-gapped clusters.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Design-Partner Pilot | EUR 4,000 | 30-day POC | 1 agentic workflow + red-team |
| Team Tier | EUR 2,000/mo | Monthly SaaS/on-prem | Single cluster / agent fleet |
| Enterprise Tier | EUR 7,500/mo | Annual SLA | Multi-plant + custom CBF + audit |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~84 units/yr @ EUR 2,000. Gross margin assumption: 86%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 29,975 | EUR 4,196 | EUR 25,779 | EUR 130,500 | EUR -104,721 | EUR -104,721 |
| Conservative | Year 2 | EUR 127,050 | EUR 17,787 | EUR 109,263 | EUR 306,000 | EUR -196,737 | EUR -301,458 |
| Conservative | Year 3 | EUR 343,200 | EUR 48,048 | EUR 295,152 | EUR 576,000 | EUR -280,848 | EUR -582,306 |
| Base | Year 1 | EUR 54,500 | EUR 7,630 | EUR 46,870 | EUR 145,000 | EUR -98,130 | EUR -98,130 |
| Base | Year 2 | EUR 231,000 | EUR 32,340 | EUR 198,660 | EUR 340,000 | EUR -141,340 | EUR -239,470 |
| Base | Year 3 | EUR 624,000 | EUR 87,360 | EUR 536,640 | EUR 640,000 | EUR -103,360 | EUR -342,830 |
| Upside | Year 1 | EUR 89,925 | EUR 12,590 | EUR 77,335 | EUR 181,250 | EUR -103,915 | EUR -103,915 |
| Upside | Year 2 | EUR 381,150 | EUR 53,361 | EUR 327,789 | EUR 425,000 | EUR -97,211 | EUR -201,126 |
| Upside | Year 3 | EUR 1,029,600 | EUR 144,144 | EUR 885,456 | EUR 800,000 | EUR 85,456 | EUR -115,670 |

**Illustrative Capital / Budget Allocation (Target: EUR 400,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| MCP/Agentic SDK & Live Red-Teaming | 50% | EUR 200,000 | Multi-model frontier-agent tests beyond 6 regimes |
| Design-Partner Pilots & OSS Community | 25% | EUR 100,000 | Open-source checker + 2-3 robotics/industrial pilots |
| EU AI Act Mapping, Legal & Trademark | 15% | EUR 60,000 | Spinout readiness, IP assignment, domain |
| GPU / API Red-Team Compute & Buffer | 10% | EUR 40,000 | Automated adversarial evaluation farm |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** AI-Agent Security Engineer (MCP/LLM red-teaming) + Enterprise AI GTM Lead + founder.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1 (M1-M3) | Package Docker/gRPC sidecar + OSS MCP unit-confusion checker | OSS launch + 2 AI-accel apps |
| Q2 (M4-M6) | Live multi-model red-team benchmark; onboard 2 design partners | 2 signed pilot evaluations |
| Q3-Q4 (M7-M12) | Convert to Team/Enterprise tiers; evaluate separate VC seed | EUR 4K-10K+ MRR target |
| Y2 H1-H2 | Scale robotics & industrial-copilot integrations | 7+ Team / 4+ Ent. accounts (Base) |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Crowded LLM-guardrail VC | High / High | Lakera/ProtectAI well funded | Stay laser-focused on *physical/tool* agents |
| Narrow 6-regime benchmark | Med / High | VCs want live frontier-agent proof | Run multi-model MCP red-team suite in Q2 |
| FGSM/PGD L3 fragility | Med / Med | P50 drops 0.844 -> 0.739 | Keep deterministic CBF clamp mandatory |
| Zero external partners | High / Med | Pre-revenue today | Use OSS MCP demo for inbound leads |
| Domain/trademark check | Med / Low | Unverified brand availability | Screen BoundAI/GuardRail Physics/TRiSMGate |
| Policy authoring friction | Med / Med | Users must define physical bounds | Ship pre-built SI-unit & industrial templates |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 12,083 | EUR -12,083 | EUR -12,083 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 12,083 | EUR -12,083 | EUR -24,166 |
| M03 | EUR 1,090 | EUR 153 | EUR 937 | EUR 12,083 | EUR -11,146 | EUR -35,312 |
| M04 | EUR 1,635 | EUR 229 | EUR 1,406 | EUR 12,083 | EUR -10,677 | EUR -45,989 |
| M05 | EUR 2,725 | EUR 382 | EUR 2,343 | EUR 12,083 | EUR -9,740 | EUR -55,729 |
| M06 | EUR 3,815 | EUR 534 | EUR 3,281 | EUR 12,083 | EUR -8,802 | EUR -64,531 |
| M07 | EUR 4,905 | EUR 687 | EUR 4,218 | EUR 12,083 | EUR -7,865 | EUR -72,396 |
| M08 | EUR 5,995 | EUR 839 | EUR 5,156 | EUR 12,083 | EUR -6,927 | EUR -79,323 |
| M09 | EUR 7,085 | EUR 992 | EUR 6,093 | EUR 12,083 | EUR -5,990 | EUR -85,313 |
| M10 | EUR 8,175 | EUR 1,144 | EUR 7,031 | EUR 12,083 | EUR -5,052 | EUR -90,365 |
| M11 | EUR 9,265 | EUR 1,297 | EUR 7,968 | EUR 12,083 | EUR -4,115 | EUR -94,480 |
| M12 | EUR 9,810 | EUR 1,373 | EUR 8,437 | EUR 12,087 | EUR -3,650 | EUR -98,130 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 327,600 | EUR 281,736 | EUR 640,000 | EUR -358,264 |
| Price -30% | Vol Base | EUR 436,800 | EUR 375,648 | EUR 640,000 | EUR -264,352 |
| Price -30% | Vol +25% | EUR 546,000 | EUR 469,560 | EUR 640,000 | EUR -170,440 |
| Price Base | Vol -25% | EUR 468,000 | EUR 402,480 | EUR 640,000 | EUR -237,520 |
| Price Base | Vol Base | EUR 624,000 | EUR 536,640 | EUR 640,000 | EUR -103,360 |
| Price Base | Vol +25% | EUR 780,000 | EUR 670,800 | EUR 640,000 | EUR 30,800 |
| Price +30% | Vol -25% | EUR 608,400 | EUR 523,224 | EUR 640,000 | EUR -116,776 |
| Price +30% | Vol Base | EUR 811,200 | EUR 697,632 | EUR 640,000 | EUR 57,632 |
| Price +30% | Vol +25% | EUR 1,014,000 | EUR 872,040 | EUR 640,000 | EUR 232,040 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| We already use Lakera / ProtectAI / OpenAI moderation. | Those focus on NLP toxicity/jailbreaks and run in tens of ms. BoundAI adds sub-100 us deterministic physical-unit and state-dependent CBF clamping (87.37 us vs. 41.2 ms DeBERTa). |
| How do you handle novel multi-turn prompt injections? | Deterministic CBF bounds enforce h(x) >= 0 regardless of how the prompt bypassed text classifiers—giving 0.00% UPAR across tested regimes R1-R6. |
| Will an extra proxy break our agent latency budget? | 87.37 us adds <0.1 ms—imperceptible next to 500-2,000 ms LLM token generation. |
| Do prompts leave our air-gapped VPC? | No. The C++20/ONNX sidecar executes locally with zero external API calls. |
| Why are current benchmarks only 6 regimes? | We disclose that honestly; Q2 design-partner work expands live multi-model enterprise MCP red-teaming. |
| Who writes the physical safety bounds? | We ship SI-unit and common industrial templates; your domain engineer approves every hard operational limit before enforcement. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: BoundAI / GuardRail Physics / TRiSMGate (Tier A)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built BoundAI / GuardRail Physics / TRiSMGate to solve a specific problem: Agentic AI fails in physically dangerous ways missed by toxicity filters: indirect RAG/historian prompt injections, polite unit-confusion hallucinations (bar vs. psi), multi-turn boiling-frog drift, and state-dependent transient hazards.. Verified locally (Dec 2026): Project #2 / Prop #26: 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #13: CalibEdge / PlattGuard / DriftProof AI
**Tier:** Tier A | **Standalone Startup Verdict:** `CONDITIONAL - Launch as ProtoProof Add-On Module First`  
**Tagline:** *9.4 KB calibrated TinyML anomaly QA, Theorem 1 rare-class guard, and FGSM/PGD audits* | **Artifact:** `same_machine_real_l3_onnx_100pillar_papers/ + track2_paper_b_l3_onnx/`

### 1. Executive Summary & Viability Determination
Help edge-AI and predictive-maintenance teams eliminate silent anomaly-model failures (synthetic overfitting, rare-class Platt inversion, drift, and excessive sklearn CPU latency) via opset-17 ONNX qualification. Verdict: **CONDITIONAL - Launch as ProtoProof Add-On Module First**. Primary proof anchor: Paper B Expanded v2: 100/100 single-file opset-17 ONNX models (9.4 KB ea., 962,600 B total, max |ORT-OV| <= 1.07e-6) across 11 real corpora; mean ECE cut 3.37x (0.23909->0.07102); Theorem 1 rescued 6/6 rare hai_86ch pillars (+0.3567 mean AUROC).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Help edge-AI and predictive-maintenance teams eliminate silent anomaly-model failures (synthetic overfitting, rare-class Platt inversion, drift, and excessive sklearn CPU latency) via opset-17 ONNX qualification. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Anomaly detectors trained on synthetic data fail on real field telemetry, silently invert AUROC under rare-event (<1%) Platt calibration, and stall edge CPUs under heavy tree/density ensembles.  
**Cost of Inaction:** Missed incipient faults in industrial assets, inverted alarm confidence, and missed real-time deadlines on low-power edge CPUs.

### 4. Product & Technical Architecture Specification
Leak-free PyTorch->ONNX opset-17 exporter + ORT/OpenVINO parity check + Theorem 1 Wald sign-consistency guard (z < -1.96 AND n1_cal >= 100) + FGSM/PGD-10/drift/dropout stress suite.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** Paper B Expanded v2: 100/100 single-file opset-17 ONNX models (9.4 KB ea., 962,600 B total, max |ORT-OV| <= 1.07e-6) across 11 real corpora; mean ECE cut 3.37x (0.23909->0.07102); Theorem 1 rescued 6/6 rare hai_86ch pillars (+0.3567 mean AUROC).
- **Secondary Proof & Baselines:** Stage 6 batch-1 ORT p50 (3.4-3.8 us, 9.4 KB): 19-21x faster than PCA-RE, 21-24x vs. OC-SVM, 861-997x vs. LOF, 932-1,012x vs. IsolationForest; beats IFo on 6/6 valid datasets & leads outright on BATADAL, GenAI, HDFS v1.
- **Provenance & Lineage:** same_machine_real_l3_onnx_100pillar_papers/ (7/7 PASS, 8-16 pp., 0.0pt, 36 refs, 7 figs, stage0..6); ~/.sentinel/models/calibrated_real_v2/.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** TinyML, predictive-maintenance, and industrial MLOps teams deploying anomaly models on edge CPUs.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | MLOps / Edge-AI Tech Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | ML Engineer checking ECE & latency | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Data Science / OEM Head of AI | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Tight standalone budgets for calibration tools |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU AI Act Art. 15 | Accuracy, robustness & calibration logs | ECE + FGSM/PGD + Theorem 1 JSON |
| ISO/IEC 24029 | Neural-network robustness assessment | Noise/drift/dropout stress suite |
| No Point-Adjust | Honest scientific V&V | Point-wise AUROC/PR-AUC/F1/FPR95 |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Arize / WhyLabs | Cloud ML observability | Heavy SaaS, cloud focus | No 9.4 KB edge ONNX | High SaaS |
| Evidently / Cleanlab | Great data/tabular QA | Python-heavy, no ORT/OV | No Platt sign guard | OSS + Ent. |
| Giskard | LLM/ML testing | No industrial edge focus | No sub-4 us bench | OSS + Ent. |
| CalibEdge (Module) | Thm. 1 + 3.4 us ONNX | 11 real corpora tested | Zero-leakage CLI | EUR 1K-3K add-on |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Zero-CAC upsell inside ProtoProof: offer EUR 1K-3K TinyML Model Qualification whenever an OEM client also ships an onboard anomaly detector. Open-source Theorem 1 guard snippet for inbound leads.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Dockerized Python CLI outputting verified .onnx + JSON ledger + PDF audit summary; zero customer data leaves local runner.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| ProtoProof Add-On Audit | EUR 2,000 avg | Fixed fee (1K-3K) | Single model family QA |
| Future Dev CLI License | EUR 99-499/mo | Recurring (Phase 2) | Automated CI calibration |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~10 units/yr @ EUR 2,000. Gross margin assumption: 86%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 2,200 | EUR 308 | EUR 1,892 | EUR 16,200 | EUR -14,308 | EUR -14,308 |
| Conservative | Year 2 | EUR 7,700 | EUR 1,078 | EUR 6,622 | EUR 43,200 | EUR -36,578 | EUR -50,886 |
| Conservative | Year 3 | EUR 23,100 | EUR 3,234 | EUR 19,866 | EUR 85,500 | EUR -65,634 | EUR -116,520 |
| Base | Year 1 | EUR 4,000 | EUR 560 | EUR 3,440 | EUR 18,000 | EUR -14,560 | EUR -14,560 |
| Base | Year 2 | EUR 14,000 | EUR 1,960 | EUR 12,040 | EUR 48,000 | EUR -35,960 | EUR -50,520 |
| Base | Year 3 | EUR 42,000 | EUR 5,880 | EUR 36,120 | EUR 95,000 | EUR -58,880 | EUR -109,400 |
| Upside | Year 1 | EUR 6,600 | EUR 924 | EUR 5,676 | EUR 22,500 | EUR -16,824 | EUR -16,824 |
| Upside | Year 2 | EUR 23,100 | EUR 3,234 | EUR 19,866 | EUR 60,000 | EUR -40,134 | EUR -56,958 |
| Upside | Year 3 | EUR 69,300 | EUR 9,702 | EUR 59,598 | EUR 118,750 | EUR -59,152 | EUR -116,110 |

**Illustrative Capital / Budget Allocation (Target: EUR 55,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Automated CSV/Parquet Connectors | 45% | EUR 24,750 | Replace per-dataset scripts with plug-and-play ingestion |
| CI Report & Dashboard CLI | 30% | EUR 16,500 | Self-serve HTML/PDF calibration report |
| Theorem 1 OSS Package & Docs | 25% | EUR 13,750 | PyPI/community lead-gen release |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Part-time MLOps engineer only after >=5 paid add-ons.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q2 Y1 | Submit Paper B v2 to IEEE TII/TIFS; bundle as ProtoProof add-on | 2 add-on sales |
| Q3-Q4 Y1 | Release OSS Theorem 1 Platt guard + generic CLI | Community stars + inbound |
| Y2 | Consider standalone SaaS only if >=5 recurring teams demand it | Spinout go/no-go gate |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Weak standalone budget | High / High | Hard to sell calibration alone | Bundle strictly inside ProtoProof first |
| 69/100 proxy models | Med / Med | No open nuclear/fusion telemetry | Disclose honestly; test client's real data |
| MSL window-lag negative | Low / Low | 0.5102 -> 0.3817 point-wise | Honest documentation + domain-specific nets |
| PGD-10 vulnerability | Med / Med | Drops P31 to 0.3058 | Recommend L2 CBF shield alongside |
| No GUI / connectors | Med / Low | Script-based today | Productize CLI before scaling |
| P25 single-class slice | Low / Low | First 2,500 rows uniform | Always use stratified/full eval splits |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 1,500 | EUR -1,500 | EUR -1,500 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 1,500 | EUR -1,500 | EUR -3,000 |
| M03 | EUR 80 | EUR 11 | EUR 69 | EUR 1,500 | EUR -1,431 | EUR -4,431 |
| M04 | EUR 120 | EUR 17 | EUR 103 | EUR 1,500 | EUR -1,397 | EUR -5,828 |
| M05 | EUR 200 | EUR 28 | EUR 172 | EUR 1,500 | EUR -1,328 | EUR -7,156 |
| M06 | EUR 280 | EUR 39 | EUR 241 | EUR 1,500 | EUR -1,259 | EUR -8,415 |
| M07 | EUR 360 | EUR 50 | EUR 310 | EUR 1,500 | EUR -1,190 | EUR -9,605 |
| M08 | EUR 440 | EUR 62 | EUR 378 | EUR 1,500 | EUR -1,122 | EUR -10,727 |
| M09 | EUR 520 | EUR 73 | EUR 447 | EUR 1,500 | EUR -1,053 | EUR -11,780 |
| M10 | EUR 600 | EUR 84 | EUR 516 | EUR 1,500 | EUR -984 | EUR -12,764 |
| M11 | EUR 680 | EUR 95 | EUR 585 | EUR 1,500 | EUR -915 | EUR -13,679 |
| M12 | EUR 720 | EUR 101 | EUR 619 | EUR 1,500 | EUR -881 | EUR -14,560 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 22,050 | EUR 18,963 | EUR 95,000 | EUR -76,037 |
| Price -30% | Vol Base | EUR 29,400 | EUR 25,284 | EUR 95,000 | EUR -69,716 |
| Price -30% | Vol +25% | EUR 36,750 | EUR 31,605 | EUR 95,000 | EUR -63,395 |
| Price Base | Vol -25% | EUR 31,500 | EUR 27,090 | EUR 95,000 | EUR -67,910 |
| Price Base | Vol Base | EUR 42,000 | EUR 36,120 | EUR 95,000 | EUR -58,880 |
| Price Base | Vol +25% | EUR 52,500 | EUR 45,150 | EUR 95,000 | EUR -49,850 |
| Price +30% | Vol -25% | EUR 40,950 | EUR 35,217 | EUR 95,000 | EUR -59,783 |
| Price +30% | Vol Base | EUR 54,600 | EUR 46,956 | EUR 95,000 | EUR -48,044 |
| Price +30% | Vol +25% | EUR 68,250 | EUR 58,695 | EUR 95,000 | EUR -36,305 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this marked CONDITIONAL instead of YES? | Because standalone customer budgets or buyer channels are less proven today than Aryorithm OT/SOC, ProtoProof, or BoundAI—bundling lowers CAC. |
| What concrete trigger unlocks a standalone spinout? | At least 3-5 paying pilots/LOIs or a dedicated partner/grant funding independent productization. |
| Can we still pilot this capability today? | Yes—bundled inside Aryorithm (.spkg), ProtoProof (CalibEdge), or partner-sponsored facility testing (WaveCare). |
| What technical gaps remain? | Explicitly documented in Section 14 (e.g., multi-kernel CO-RE matrix, automated CSV/UI connectors, or physical multi-room RF trials). |
| Does it use real public datasets or synthetic waves? | Verified real public corpora (HAI, BATADAL, OPSSAT-AD, BETH, Loghub, Zenodo WiFi CSI); proxy models are tagged honestly. |
| How is licensing structured during validation? | Simple fixed-fee pilot or add-on module under Aryorithm's existing entity—zero multi-company friction. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: CalibEdge / PlattGuard / DriftProof AI (Tier A)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built CalibEdge / PlattGuard / DriftProof AI to solve a specific problem: Anomaly detectors trained on synthetic data fail on real field telemetry, silently invert AUROC under rare-event (<1%) Platt calibration, and stall edge CPUs under heavy tree/density ensembles.. Verified locally (Dec 2026): Paper B Expanded v2: 100/100 single-file opset-17 ONNX models (9.4 KB ea., 962,600 B total, max |ORT-OV| <= 1.07e-6) across 11 real corpora. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #14: WaveCare / StillSense / ZeroCam Health
**Tier:** Tier A | **Standalone Startup Verdict:** `CONDITIONAL - Partner-Triggered Vertical Spinout Only`  
**Tagline:** *Camera-free, zero-disk-leak Wi-Fi CSI elder-care and fall/presence monitoring* | **Artifact:** `same_machine_wifi_csi_health_papers/ + vision-guard/`

### 1. Executive Summary & Viability Determination
Deliver dignified, privacy-preserving ambient presence and fall-risk monitoring in senior-living and hospital rooms using commodity Wi-Fi CSI with zero camera hardware and zero disk-persisted biometric PII. Verdict: **CONDITIONAL - Partner-Triggered Vertical Spinout Only**. Primary proof anchor: Project #4: 16.01 ns volatile RAM-only ShmRing (0.0 MB disk leak); 12.83 ns assistive Nagumo CBF (-50.3% impact jerk); DC-shift equivariance collapses frailty-drift FQR 98.24% -> 0.53% (0.9889 Clean/Drift F1, 0.9944 RF Jamming F1).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Deliver dignified, privacy-preserving ambient presence and fall-risk monitoring in senior-living and hospital rooms using commodity Wi-Fi CSI with zero camera hardware and zero disk-persisted biometric PII. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Elderly falls go undetected at night; wearables are forgotten, cameras are rejected in private bedrooms/bathrooms (GDPR/HIPAA/dignity), and naive RF sensing floods staff with false alarms under slow frailty drift.  
**Cost of Inaction:** Delayed emergency response after falls, legal liability from camera leaks, and caregiver alarm fatigue.

### 4. Product & Technical Architecture Specification
Project #4 Wi-Fi CSI pipeline (Zenodo 25020011 362k pkts + HF aselya9185 15k windows) + volatile RAM-only ShmRing (0.0 MB disk leak) + DC-shift equivariance + assistive jerk CBF + SKU #43.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** Project #4: 16.01 ns volatile RAM-only ShmRing (0.0 MB disk leak); 12.83 ns assistive Nagumo CBF (-50.3% impact jerk); DC-shift equivariance collapses frailty-drift FQR 98.24% -> 0.53% (0.9889 Clean/Drift F1, 0.9944 RF Jamming F1).
- **Secondary Proof & Baselines:** Paper B v2 (15 WiFi CSI 64-subcarrier pillars): mean AUROC 0.9992 [0.9975, 0.9995], beating Stage 4 IsolationForest (0.5501) and PCA (0.6867).
- **Provenance & Lineage:** same_machine_wifi_csi_health_papers/ (7 PDFs, Tier A, IEEE IoT-J / JBHI target); cached 2.7G CSI corpora; SKU #43.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Senior-living chains, nursing homes, home-health providers, hospitals, and ISP smart-home router partners.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Director of Care Operations / Innovation | Needs fast, verifiable technical proof |
| Technical Evaluator | Facility IT / Privacy Officer (DPO) | Demands zero-regression & transparent benchmarks |
| Economic Buyer | CEO / Healthcare Group Procurement | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | 90-180 day clinical pilots; router chipset access |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| GDPR Privacy | Zero biometric disk storage | Volatile RAM-only ShmRing (0 MB leak) |
| HIPAA | Protected room-level health info | SKU #43 non-video isolation |
| EU MDR (Risk) | Medical-device classification | Position non-diagnostic wellness first |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Origin Wireless / Cognitive | Broad ISP WiFi Motion | Less focus on drift FQR | Closed cloud | ISP bundle |
| Vayyar (60GHz radar) | High fall accuracy | Dedicated radar HW cost | Per-room install | Hardware+SaaS |
| Kami Vision (camera) | Rich event video | Privacy/camera rejection | Cloud/PII risk | Per-cam SaaS |
| WaveCare (Concept) | RAM-only 0B leak | 0.53% drift FQR | No camera needed | EUR 10-35/rm/mo |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Do NOT run solo alongside OT security. Submit Project #4 to IEEE IoT-J/JBHI to attract healthcare-lab partners; trigger spinout ONLY with a signed facility LOI or AAL grant.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Edge Wi-Fi mini-hub / router-SDK deployment; requires physical multi-room RF calibration per floorplan.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Partner Pilot (5-10 rooms) | EUR 3,000-5,000 | 90-day trial | Senior-living / university lab |
| Facility SaaS | EUR 10-35/room/mo | Annual per-room | Multi-site care chains |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~64 units/yr @ EUR 240. Gross margin assumption: 78%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 10,800 | EUR -10,800 | EUR -10,800 |
| Conservative | Year 2 | EUR 13,200 | EUR 2,904 | EUR 10,296 | EUR 85,500 | EUR -75,204 | EUR -86,004 |
| Conservative | Year 3 | EUR 79,200 | EUR 17,424 | EUR 61,776 | EUR 198,000 | EUR -136,224 | EUR -222,228 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 12,000 | EUR -12,000 | EUR -12,000 |
| Base | Year 2 | EUR 24,000 | EUR 5,280 | EUR 18,720 | EUR 95,000 | EUR -76,280 | EUR -88,280 |
| Base | Year 3 | EUR 144,000 | EUR 31,680 | EUR 112,320 | EUR 220,000 | EUR -107,680 | EUR -195,960 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 15,000 | EUR -15,000 | EUR -15,000 |
| Upside | Year 2 | EUR 39,600 | EUR 8,712 | EUR 30,888 | EUR 118,750 | EUR -87,862 | EUR -102,862 |
| Upside | Year 3 | EUR 237,600 | EUR 52,272 | EUR 185,328 | EUR 275,000 | EUR -89,672 | EUR -192,534 |

**Illustrative Capital / Budget Allocation (Target: EUR 150,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Physical Wi-Fi Chipset & Room Lab | 40% | EUR 60,000 | ESP32-S3/AX200/Nexmon multi-room hardware trials |
| Clinical / Elder-Care PilotOps | 35% | EUR 52,500 | Partner facility setup, staff feedback, ethics/IRB |
| Privacy/MDR Legal Classification | 15% | EUR 22,500 | Confirm non-diagnostic wellness vs. Class I/IIa |
| Contingency | 10% | EUR 15,000 | RF hardware spares & travel |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Activate healthcare co-founder / IoT product lead ONLY upon signed LOI.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Q1-Q2 Y1 | Submit Project #4 to IEEE IoT-J/JBHI; keep dormant commercially | Partner outreach via paper |
| Q3-Q4 Y1 | Go/no-go gate: signed facility LOI or AAL health grant? | Spin out ONLY if YES |
| Y2 | Run 10-room physical pilot on commodity Wi-Fi chipsets | Real-world FQR validation |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Unrelated sales motion | High / High | Completely different buyer from OT | Keep dormant until partner leads |
| Chipset fragmentation | High / Med | CSI APIs vary by Wi-Fi silicon | Standardize on 1 reference mini-hub |
| Medical-device MDR | Med / High | Diagnosis claims trigger heavy audit | Strict non-diagnostic wellness copy |
| Multipath room drift | Med / Med | Furniture/pet movement noise | Physical multi-room pilot required |
| No clinical trial yet | High / Med | Public datasets only today | Require IRB/partner facility test |
| Founder distraction | High / High | Splits focus from Aryorithm | Do not allocate solo cycles now |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -1,000 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -2,000 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -3,000 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -4,000 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -5,000 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -6,000 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -7,000 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -8,000 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -9,000 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -10,000 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -11,000 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -12,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 75,600 | EUR 58,968 | EUR 220,000 | EUR -161,032 |
| Price -30% | Vol Base | EUR 100,800 | EUR 78,624 | EUR 220,000 | EUR -141,376 |
| Price -30% | Vol +25% | EUR 126,000 | EUR 98,280 | EUR 220,000 | EUR -121,720 |
| Price Base | Vol -25% | EUR 108,000 | EUR 84,240 | EUR 220,000 | EUR -135,760 |
| Price Base | Vol Base | EUR 144,000 | EUR 112,320 | EUR 220,000 | EUR -107,680 |
| Price Base | Vol +25% | EUR 180,000 | EUR 140,400 | EUR 220,000 | EUR -79,600 |
| Price +30% | Vol -25% | EUR 140,400 | EUR 109,512 | EUR 220,000 | EUR -110,488 |
| Price +30% | Vol Base | EUR 187,200 | EUR 146,016 | EUR 220,000 | EUR -73,984 |
| Price +30% | Vol +25% | EUR 234,000 | EUR 182,520 | EUR 220,000 | EUR -37,480 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this marked CONDITIONAL instead of YES? | Because standalone customer budgets or buyer channels are less proven today than Aryorithm OT/SOC, ProtoProof, or BoundAI—bundling lowers CAC. |
| What concrete trigger unlocks a standalone spinout? | At least 3-5 paying pilots/LOIs or a dedicated partner/grant funding independent productization. |
| Can we still pilot this capability today? | Yes—bundled inside Aryorithm (.spkg), ProtoProof (CalibEdge), or partner-sponsored facility testing (WaveCare). |
| What technical gaps remain? | Explicitly documented in Section 14 (e.g., multi-kernel CO-RE matrix, automated CSV/UI connectors, or physical multi-room RF trials). |
| Does it use real public datasets or synthetic waves? | Verified real public corpora (HAI, BATADAL, OPSSAT-AD, BETH, Loghub, Zenodo WiFi CSI); proxy models are tagged honestly. |
| How is licensing structured during validation? | Simple fixed-fee pilot or add-on module under Aryorithm's existing entity—zero multi-company friction. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: WaveCare / StillSense / ZeroCam Health (Tier A)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built WaveCare / StillSense / ZeroCam Health to solve a specific problem: Elderly falls go undetected at night. Verified locally (Dec 2026): Project #4: 16.01 ns volatile RAM-only ShmRing (0.0 MB disk leak). We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #15: OrbitLock / TeleShield (Space & UAV Licensing Label)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - OEM Licensing & Grant Label Only`  
**Tagline:** *External aerospace/UAV branding wrapper for ccsds-guard & Project #5 assets* | **Artifact:** `ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/`

### 1. Executive Summary & Viability Determination
Provide a clean sector-specific brand label when submitting Aryorithm aerospace R&D consortia (ESA, NATO DIANA) or negotiating ground-station OEM licenses—never an independent venture. Verdict: **NO - OEM Licensing & Grant Label Only**. Primary proof anchor: 9/9 unit tests; 5.9 ns/pkt -O3 .so (168.56 Mpps); 23.14M fuzz runs (0 findings); OPSSAT-AD 0.9444 mean AUROC.

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Provide a clean sector-specific brand label when submitting Aryorithm aerospace R&D consortia (ESA, NATO DIANA) or negotiating ground-station OEM licenses—never an independent venture. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Orbital and UAV telecommand links demand ultra-lightweight, fuzz-hardened protection against spoofing, replay, and invalid floating-point waypoints.  
**Cost of Inaction:** Ground-station latency bottlenecks and unverified command ingestion pipelines.

### 4. Product & Technical Architecture Specification
Wraps ccsds-guard (#5, 26.3 KB .so), ESA OPSSAT-AD/NASA MSL ONNX profiles, Project #5 rover-slip CBF, and SKUs #11-#17, #19-#20, #35.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 9/9 unit tests; 5.9 ns/pkt -O3 .so (168.56 Mpps); 23.14M fuzz runs (0 findings); OPSSAT-AD 0.9444 mean AUROC.
- **Secondary Proof & Baselines:** 22.68 ns CCSDS check vs. 158.5 us ccsdspy; 12.12 ns rover-slip CBF; 7-venue Project #5 suite (9-17 pp.).
- **Provenance & Lineage:** ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/ + Paper B/C v2.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** ESA/NATO DIANA grant officers, CubeSat primes, and tactical UAV integrators.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Mission Security Engineer | Needs fast, verifiable technical proof |
| Technical Evaluator | Flight/Ground Software Lead | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Program Director / Grant Panel | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | 18-36 mo. procurement + ITAR/dual-use |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| ECSS / DO-178C | Space/airborne assurance | Pre-audit software verification only |
| EU Dual-Use / ITAR | Export controls | Legal review required prior to sale |
| CCSDS 132/133 | Space telecommand security | Native anti-replay + header parser |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Internal Prime R&D | Flight heritage | Slow/expensive | Bespoke | Internal budget |
| ccsdspy | OSS Python | 158.5 us (slow) | Forensic only | Free OSS |
| OrbitLock (Label) | 5.9 ns C++20 | 23.1M fuzz runs | OPSSAT 0.9444 | Grant/NRE |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Attach exclusively to non-dilutive ESA BIC / NATO DIANA / Horizon Space consortium bids under Aryorithm.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero standalone infrastructure; shares ccsds-guard codebase completely.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Consortium Grant WP | EUR 50,000+ | Non-dilutive | ESA / NATO DIANA |
| Ground-Station NRE | EUR 25,000 | One-time fee | OEM integration |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 25,000. Gross margin assumption: 80%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 4,500 | EUR -4,500 | EUR -4,500 |
| Conservative | Year 2 | EUR 13,750 | EUR 2,750 | EUR 11,000 | EUR 13,500 | EUR -2,500 | EUR -7,000 |
| Conservative | Year 3 | EUR 27,500 | EUR 5,500 | EUR 22,000 | EUR 27,000 | EUR -5,000 | EUR -12,000 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 | EUR -5,000 |
| Base | Year 2 | EUR 25,000 | EUR 5,000 | EUR 20,000 | EUR 15,000 | EUR 5,000 | EUR 0 |
| Base | Year 3 | EUR 50,000 | EUR 10,000 | EUR 40,000 | EUR 30,000 | EUR 10,000 | EUR 10,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 6,250 | EUR -6,250 | EUR -6,250 |
| Upside | Year 2 | EUR 41,250 | EUR 8,250 | EUR 33,000 | EUR 18,750 | EUR 14,250 | EUR 8,000 |
| Upside | Year 3 | EUR 82,500 | EUR 16,500 | EUR 66,000 | EUR 37,500 | EUR 28,500 | EUR 36,500 |

**Illustrative Capital / Budget Allocation (Target: EUR 30,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Proposal Authoring & Legal | 50% | EUR 15,000 | Grant bids + export-control check |
| ARM64 Ground-Station Port | 50% | EUR 15,000 | Triggered only upon award |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** None without awarded grant.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Y1 | Keep as passive grant label under Aryorithm | 1-2 bids submitted |
| Y2 | Execute hardware tests only if grant/NRE awarded | Partner SDR/UAV test |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Capital intensity | High / High | Space HW costs far exceed software | Stay strictly ground-side & grant-funded |
| Export control | Med / High | Dual-use rules restrict buyers | Screen jurisdictions legally |
| No flight heritage | High / Med | No orbital test logged | Target ground stations first |
| Long cycles | High / High | 18-36 mo. sales | No standalone startup |
| NASA MSL raw score | Low / Med | 0.6115 honest point-wise | Disclose transparently |
| Brand overlap | Low / Low | Shares tech with #5 | Merge cleanly into Aryorithm appendix |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -416 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -832 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,248 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,664 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,080 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,496 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,912 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,328 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,744 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,160 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,576 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 424 | EUR -424 | EUR -5,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 26,250 | EUR 21,000 | EUR 30,000 | EUR -9,000 |
| Price -30% | Vol Base | EUR 35,000 | EUR 28,000 | EUR 30,000 | EUR -2,000 |
| Price -30% | Vol +25% | EUR 43,750 | EUR 35,000 | EUR 30,000 | EUR 5,000 |
| Price Base | Vol -25% | EUR 37,500 | EUR 30,000 | EUR 30,000 | EUR 0 |
| Price Base | Vol Base | EUR 50,000 | EUR 40,000 | EUR 30,000 | EUR 10,000 |
| Price Base | Vol +25% | EUR 62,500 | EUR 50,000 | EUR 30,000 | EUR 20,000 |
| Price +30% | Vol -25% | EUR 48,750 | EUR 39,000 | EUR 30,000 | EUR 9,000 |
| Price +30% | Vol Base | EUR 65,000 | EUR 52,000 | EUR 30,000 | EUR 22,000 |
| Price +30% | Vol +25% | EUR 81,250 | EUR 65,000 | EUR 30,000 | EUR 35,000 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: OrbitLock / TeleShield (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built OrbitLock / TeleShield to solve a specific problem: Orbital and UAV telecommand links demand ultra-lightweight, fuzz-hardened protection against spoofing, replay, and invalid floating-point waypoints.. Verified locally (Dec 2026): 9/9 unit tests. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #16: SliceGuard / GridWire / QuantWire (OEM Label)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Carrier / Appliance OEM Licensing Label Only`  
**Tagline:** *External telecom, substation-L2 & HFT branding wrapper for net-guard* | **Artifact:** `net-guard/ + same_machine_libfuzzer_dissectors_papers/`

### 1. Executive Summary & Viability Determination
Serve as the OEM licensing brand for SmartNIC, private-5G, digital-substation, and low-latency trading integrators licensing net-guard inside Aryorithm. Verdict: **NO - Carrier / Appliance OEM Licensing Label Only**. Primary proof anchor: 10/10 unit tests; 6.1 ns/pkt -O3 .so (163.01 Mpps, 13.0 MB RSS); 25.29M fuzz runs (0 findings).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Serve as the OEM licensing brand for SmartNIC, private-5G, digital-substation, and low-latency trading integrators licensing net-guard inside Aryorithm. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** GTP-U slice hopping, O-RAN E2 spoofing, IEC 61850 GOOSE/SV tampering, and HFT fat-finger orders evade slow DPI appliances.  
**Cost of Inaction:** 5G slice breach, false substation relay trip, or catastrophic trading error.

### 4. Product & Technical Architecture Specification
Wraps net-guard (#6, 26.3 KB .so), OpenSSL 3.5.5 ML-KEM hooks, and SKUs #21-#28, #30.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 10/10 unit tests; 6.1 ns/pkt -O3 .so (163.01 Mpps, 13.0 MB RSS); 25.29M fuzz runs (0 findings).
- **Secondary Proof & Baselines:** Paper B v2: BETH 0.9746 AUROC, HDFS v1 0.9879 (Stage 6 at 3.5 us).
- **Provenance & Lineage:** net-guard/ + Paper C v2 + Paper B v2.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** SmartNIC/DPU OEMs, private-5G campus vendors, substation IED makers.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Network Appliance Architect | Needs fast, verifiable technical proof |
| Technical Evaluator | DPDK/XDP Lead | Demands zero-regression & transparent benchmarks |
| Economic Buyer | OEM VP Product | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Carrier RFPs + missing physical DPU lab |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| 3GPP / O-RAN WG11 | 5G/E2 security | GTP-U + SCTP parser |
| IEC 62351 | Grid L2 protection | GOOSE/SV validators |
| NIST FIPS 203/204 | PQC readiness | ML-KEM/ML-DSA integration |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Nokia / Ericsson | Carrier scale | Closed/high cost | No HFT/GOOSE | Bundle |
| Palo Alto 5G | Enterprise brand | Heavier footprint | No L2 grid | High ACV |
| SliceGuard (Label) | 6.1 ns / 26.3 KB | 5 protocols + PQC | 25.3M fuzz | OEM NRE |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
No standalone sales; feed leads via ProtoProof GTP-U/GOOSE/TLS parser audits into OEM SDK discussions.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Shares net-guard codebase identically; zero extra maintenance cost.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| OEM NRE | EUR 30,000 | One-time fee | Appliance port |
| Royalty | EUR 250-1,000/unit | Per appliance | Production shipments |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 30,000. Gross margin assumption: 82%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 4,500 | EUR -4,500 | EUR -4,500 |
| Conservative | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 10,800 | EUR -10,800 | EUR -15,300 |
| Conservative | Year 3 | EUR 33,000 | EUR 5,940 | EUR 27,060 | EUR 22,500 | EUR 4,560 | EUR -10,740 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 | EUR -5,000 |
| Base | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 12,000 | EUR -12,000 | EUR -17,000 |
| Base | Year 3 | EUR 60,000 | EUR 10,800 | EUR 49,200 | EUR 25,000 | EUR 24,200 | EUR 7,200 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 6,250 | EUR -6,250 | EUR -6,250 |
| Upside | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 15,000 | EUR -15,000 | EUR -21,250 |
| Upside | Year 3 | EUR 99,000 | EUR 17,820 | EUR 81,180 | EUR 31,250 | EUR 49,930 | EUR 28,680 |

**Illustrative Capital / Budget Allocation (Target: EUR 30,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Hardware NIC Testbed | 70% | EUR 21,000 | Partner/lab 25G/100G line-rate proof |
| SDK Docs & Examples | 30% | EUR 9,000 | C API integration guide |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** None without OEM NRE.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Y1 | Keep dormant; sell GTP-U/GOOSE fuzzing via ProtoProof | Audit pipeline |
| Y2 | Execute hardware NIC port only if partner signs NRE | First royalty deal |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| No DPU/SmartNIC locally | High / Med | No BlueField-3/IPU benchmark | State honestly; use partner lab |
| Carrier RFP duration | High / High | 12-24 mo. cycles | No standalone company |
| Incumbent lock-in | High / Med | Deep telecom contracts | Target boutique private-5G OEMs |
| HFT bar | Med / Low | Sub-us determinism audits | Keep optional |
| Focus drag | High / Med | Splits founder focus | Strict freeze |
| Brand duplication | Low / Low | Wraps #6 | Retain strictly as OEM label |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -416 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -832 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,248 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,664 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,080 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,496 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,912 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,328 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,744 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,160 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,576 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 424 | EUR -424 | EUR -5,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 31,500 | EUR 25,830 | EUR 25,000 | EUR 830 |
| Price -30% | Vol Base | EUR 42,000 | EUR 34,440 | EUR 25,000 | EUR 9,440 |
| Price -30% | Vol +25% | EUR 52,500 | EUR 43,050 | EUR 25,000 | EUR 18,050 |
| Price Base | Vol -25% | EUR 45,000 | EUR 36,900 | EUR 25,000 | EUR 11,900 |
| Price Base | Vol Base | EUR 60,000 | EUR 49,200 | EUR 25,000 | EUR 24,200 |
| Price Base | Vol +25% | EUR 75,000 | EUR 61,500 | EUR 25,000 | EUR 36,500 |
| Price +30% | Vol -25% | EUR 58,500 | EUR 47,970 | EUR 25,000 | EUR 22,970 |
| Price +30% | Vol Base | EUR 78,000 | EUR 63,960 | EUR 25,000 | EUR 38,960 |
| Price +30% | Vol +25% | EUR 97,500 | EUR 79,950 | EUR 25,000 | EUR 54,950 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: SliceGuard / GridWire / QuantWire (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built SliceGuard / GridWire / QuantWire to solve a specific problem: GTP-U slice hopping, O-RAN E2 spoofing, IEC 61850 GOOSE/SV tampering, and HFT fat-finger orders evade slow DPI appliances.. Verified locally (Dec 2026): 10/10 unit tests. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #17: CobotBarrier / KinemaSafe (Robotics OEM Label)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Embedded Robotics OEM Licensing Label Only`  
**Tagline:** *External robotics & auto branding wrapper for motion-guard + Prop #17 v2* | **Artifact:** `motion-guard/ + journal_prop17/elsevier_v2/ + thesis_prop17/integrated_5scenarios_v2/`

### 1. Executive Summary & Viability Determination
Provide a focused brand label when licensing motion-guard and Prop #17 survival-TTB algorithms to robotics, AMR, automotive, or surgical OEMs who own physical safety certification. Verdict: **NO - Embedded Robotics OEM Licensing Label Only**. Primary proof anchor: 10/10 unit tests; 3.3 ns/pkt -O3 .so (303.73 Mpps); 30.65M fuzz runs (0 findings).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Provide a focused brand label when licensing motion-guard and Prop #17 survival-TTB algorithms to robotics, AMR, automotive, or surgical OEMs who own physical safety certification. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Dynamic kinematic hazards and malicious CAN-FD/EtherCAT commands outpace static emergency stops and torque clamps.  
**Cost of Inaction:** Workplace collisions, equipment damage, and delayed ISO 10218/26262 approvals.

### 4. Product & Technical Architecture Specification
Wraps motion-guard (#7, 22.1 KB .so) + ISO 15066 SSM + Prop #17 v2 survival TTB (-84.8% jerk attenuation across 5 Docker twins).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 10/10 unit tests; 3.3 ns/pkt -O3 .so (303.73 Mpps); 30.65M fuzz runs (0 findings).
- **Secondary Proof & Baselines:** Prop #17 v2 (journal_prop17/elsevier_v2/, 13 pp., 52/55 Q1 refs; 111-pp. thesis): -84.8% jerk across 74,018 HW windows.
- **Provenance & Lineage:** motion-guard/ + journal_prop17/elsevier_v2/ + thesis_prop17/integrated_5scenarios_v2/ + Project #5.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Cobot/AMR/mining/auto/surgical OEMs and robotics research labs.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Functional Safety Lead | Needs fast, verifiable technical proof |
| Technical Evaluator | Control/Motion Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | VP Engineering / Safety Board | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | ISO cert cost & product liability |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| ISO 10218/15066 | Cobot speed/separation | SSM software barrier |
| ISO/SAE 21434 | Auto CAN-FD cybersecurity | 30.6M+ fuzz proof |
| IEC 61508 / 26262 | Functional safety | OEM-led external cert |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Beckhoff TwinSAFE | HW safety cert | Costly/fixed logic | No ML TTB | Safety HW |
| Pilz | Trusted PLC brand | Hardware bound | Slow cyber patch | PLC stack |
| CobotBarrier (Label) | 3.3 ns + -84.8% jerk | 30.6M fuzz runs | RESS-ready paper | OEM royalty |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Submit Triad 2 (Prop #17 v2) to Elsevier RESS; sell CAN-FD/EtherCAT audits via ProtoProof; engage robotics OEMs strictly via NRE/royalty.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Shares motion-guard codebase completely; zero standalone burn.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| OEM SDK NRE | EUR 25,000 | One-time fee | Controller port |
| Per-Robot Royalty | EUR 25-150/unit | Volume production | Embedded license |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 25,000. Gross margin assumption: 82%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 4,500 | EUR -4,500 | EUR -4,500 |
| Conservative | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 10,800 | EUR -10,800 | EUR -15,300 |
| Conservative | Year 3 | EUR 27,500 | EUR 4,950 | EUR 22,550 | EUR 22,500 | EUR 50 | EUR -15,250 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 5,000 | EUR -5,000 | EUR -5,000 |
| Base | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 12,000 | EUR -12,000 | EUR -17,000 |
| Base | Year 3 | EUR 50,000 | EUR 9,000 | EUR 41,000 | EUR 25,000 | EUR 16,000 | EUR -1,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 6,250 | EUR -6,250 | EUR -6,250 |
| Upside | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 15,000 | EUR -15,000 | EUR -21,250 |
| Upside | Year 3 | EUR 82,500 | EUR 14,850 | EUR 67,650 | EUR 31,250 | EUR 36,400 | EUR 15,150 |

**Illustrative Capital / Budget Allocation (Target: EUR 30,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Cobot/CAN-FD HIL Lab | 65% | EUR 19,500 | Real motor/bus validation via uni partner |
| RESS Submission & Outreach | 35% | EUR 10,500 | Academic credibility driving OEM inbound |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** None without OEM NRE.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Y1 | M.Sc. defense + submit Prop #17 v2 to Elsevier RESS | Published Q1 paper |
| Y2 | Joint university robotics HIL pilot if partner commits | HIL validation report |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Physical-injury liability | Med / Critical | High legal barrier | OEM holds cert & insurance |
| No physical robot rig | High / Med | Docker/RK4 only locally | Partner with uni robotics lab |
| Cert cost | High / High | Six-figure audit | Never fund standalone |
| Long OEM cycles | High / Med | 12-24 mo. design-ins | Monetize audits via ProtoProof |
| Brand overlap | Low / Low | Wraps #7 | Keep inside Aryorithm appendix |
| Focus risk | Med / Med | Splits founder cycles | Passive status only |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -416 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -832 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,248 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -1,664 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,080 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,496 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -2,912 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,328 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -3,744 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,160 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 416 | EUR -416 | EUR -4,576 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 424 | EUR -424 | EUR -5,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 26,250 | EUR 21,525 | EUR 25,000 | EUR -3,475 |
| Price -30% | Vol Base | EUR 35,000 | EUR 28,700 | EUR 25,000 | EUR 3,700 |
| Price -30% | Vol +25% | EUR 43,750 | EUR 35,875 | EUR 25,000 | EUR 10,875 |
| Price Base | Vol -25% | EUR 37,500 | EUR 30,750 | EUR 25,000 | EUR 5,750 |
| Price Base | Vol Base | EUR 50,000 | EUR 41,000 | EUR 25,000 | EUR 16,000 |
| Price Base | Vol +25% | EUR 62,500 | EUR 51,250 | EUR 25,000 | EUR 26,250 |
| Price +30% | Vol -25% | EUR 48,750 | EUR 39,975 | EUR 25,000 | EUR 14,975 |
| Price +30% | Vol Base | EUR 65,000 | EUR 53,300 | EUR 25,000 | EUR 28,300 |
| Price +30% | Vol +25% | EUR 81,250 | EUR 66,625 | EUR 25,000 | EUR 41,625 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why not launch this as a standalone venture startup? | Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient. |
| Who owns DO-178C / ISO 26262 / carrier certification? | The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts. |
| Has this run on our exact target silicon/hardware? | Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE. |
| How do you protect against memory corruption in the SDK? | Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings. |
| What licensing structure do you offer? | One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties. |
| How can we test quality before signing NRE? | Start with a 5-14 day ProtoProof parser audit against your existing protocol stack. |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | Invoice/LOI or LoR |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| Qualified Discovery Calls | 6 | 15 | 40 | >=25% call-to-pilot | <10% -> tighten ICP |
| Signed Paid Pilots / Audits | 1-2 | 3-4 | 8-12+ | Positive cash payback | 0 after 60 calls -> pivot |
| Pilot-to-Recurring Conv. | N/A | 40% | 60%+ | >=60% -> hire sales | <25% -> revisit pricing |
| Gross Margin (Est.) | >=80% | >=82% | >=85% | Software-level margin | <65% -> automate delivery |
| CTest / Sanitizer Pass Rate | 100% | 100% | 100% | Zero crash regressions | Any fail -> block ship |
| Honest Scope Disclosure | 100% | 100% | 100% | Signed SOW alignment | Any overclaim -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `20-min technical scoping: CobotBarrier / KinemaSafe (Tier B)`  
**Body:** Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. We built CobotBarrier / KinemaSafe to solve a specific problem: Dynamic kinematic hazards and malicious CAN-FD/EtherCAT commands outpace static emergency stops and torque clamps.. Verified locally (Dec 2026): 10/10 unit tests. We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a 20-minute scoping call?

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #18: TwinQual / CyberActuary (Assurance & Risk Lab)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Grant / Consulting Unit Inside Aryorithm`  
**Tagline:** *Coupled RK4 digital-twin qualification and analytical cyber-risk advisory unit* | **Artifact:** `sentinel-century-pillars/ + preprint_industrial_qualification_v2/`

### 1. Executive Summary & Viability Determination
Generate occasional non-dilutive R&D grant work-packages and bespoke assurance/insurer advisory engagements leveraging Aryorithm's 24 RK4 digital twins and deterministic P16 OpVaR formula. Verdict: **NO - Grant / Consulting Unit Inside Aryorithm**. Primary proof anchor: sentinel-century-pillars 8/8 CTest PASS (0.16s, -Werror, 24 RK4 twins); qual-v3 50/50 PASS (50/50 1-byte tamper caught).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Generate occasional non-dilutive R&D grant work-packages and bespoke assurance/insurer advisory engagements leveraging Aryorithm's 24 RK4 digital twins and deterministic P16 OpVaR formula. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Cyber-insurers and regulators rely on qualitative IT questionnaires that cannot quantify physical-outage margin (min h(x)) across coupled CPS assets.  
**Cost of Inaction:** Mispriced industrial cyber premiums and weak pre-audit assurance testing.

### 4. Product & Technical Architecture Specification
sentinel-century-pillars (8/8 CTest, 24/24 RK4 twins, 2M zero-heap soaks) + P16 deterministic OpVaR formula + Sentinel-50-CPS / qual-v3 (50/50 PASS).

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** sentinel-century-pillars 8/8 CTest PASS (0.16s, -Werror, 24 RK4 twins); qual-v3 50/50 PASS (50/50 1-byte tamper caught).
- **Secondary Proof & Baselines:** preprint_industrial_qualification_v2 (23 pp.); planned Sentinel-78-CPS / qual-v4.0 (Directive #11).
- **Provenance & Lineage:** sentinel-century-pillars/ + sentinel-cps-qual-v3/ + preprint_industrial_qualification_v2/.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** Cyber-insurance research teams, national cert labs, regulators, and Horizon/EU grant consortia.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | Cyber Risk Modeler / Lab Director | Needs fast, verifiable technical proof |
| Technical Evaluator | Actuarial / Testing Engineer | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Chief Underwriting Officer / Grant PI | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | P16 lacks historical claims calibration |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| EU NIS2 | Stress-testing & resilience audits | RK4 fault-storm scenarios |
| Actuarial Standards | Claims-backed loss calibration | Gap: analytical model only today |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| Kovrr / CyberCube | Historical claims data | IT-centric, less physics | High SaaS | Ent. SaaS |
| TUV / DNV Labs | Accredited cert authority | Slow/expensive custom | Trusted brand | Consulting |
| TwinQual (Unit) | Runnable RK4 twins | No claims dataset yet | 23-pp. preprint | Bespoke/grant |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
Opportunistic only: include as a work-package inside EU Horizon / Digital Europe / insurer research grants—never pursue VC funding as a standalone SaaS startup.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Founder + university co-PIs delivering bespoke reports/code bundles inside project-based contracts.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Bespoke Twin Assessment | EUR 15,000-40,000 | Project fee | Custom plant modeling |
| Grant Work-Package | EUR 50,000+ | Non-dilutive | EU/national consortium |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** ~1 units/yr @ EUR 20,000. Gross margin assumption: 70%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 7,200 | EUR -7,200 | EUR -7,200 |
| Conservative | Year 2 | EUR 11,000 | EUR 3,300 | EUR 7,700 | EUR 16,200 | EUR -8,500 | EUR -15,700 |
| Conservative | Year 3 | EUR 22,000 | EUR 6,600 | EUR 15,400 | EUR 27,000 | EUR -11,600 | EUR -27,300 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 8,000 | EUR -8,000 | EUR -8,000 |
| Base | Year 2 | EUR 20,000 | EUR 6,000 | EUR 14,000 | EUR 18,000 | EUR -4,000 | EUR -12,000 |
| Base | Year 3 | EUR 40,000 | EUR 12,000 | EUR 28,000 | EUR 30,000 | EUR -2,000 | EUR -14,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 10,000 | EUR -10,000 | EUR -10,000 |
| Upside | Year 2 | EUR 33,000 | EUR 9,900 | EUR 23,100 | EUR 22,500 | EUR 600 | EUR -9,400 |
| Upside | Year 3 | EUR 66,000 | EUR 19,800 | EUR 46,200 | EUR 37,500 | EUR 8,700 | EUR -700 |

**Illustrative Capital / Budget Allocation (Target: EUR 25,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Sentinel-78-CPS / v4.0 (Dir. #11) | 60% | EUR 15,000 | Expand twin/capture library |
| Insurer Research Outreach | 40% | EUR 10,000 | Whitepaper & consortium pitching |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** None; project-based contractors/students only if funded.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Y1 | Keep passive; include P16/twins in grant WPs if relevant | 1 joint proposal |
| Y2 | Execute Sentinel-78-CPS / v4.0 if grant or Scientific Data warrants | v4.0 release |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| No historical claims data | High / High | P16 is analytical only | Never claim actuarial underwriting cert |
| Non-repeatable revenue | High / Med | Consulting-style work | Keep inside Aryorithm as unit |
| VC mismatch | High / High | Not venture-scalable | Do NOT pitch VCs standalone |
| Directive #11 deferred | Med / Low | v4.0 not built yet | Deliver only if funded |
| Scope creep | Med / Med | Custom physics models take weeks | Cap fixed-fee scope strictly |
| Accreditation gap | Low / Med | Not TUV/DNV accredited | Position as pre-audit research lab |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -666 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -1,332 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -1,998 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -2,664 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -3,330 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -3,996 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -4,662 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -5,328 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -5,994 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -6,660 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 666 | EUR -666 | EUR -7,326 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 674 | EUR -674 | EUR -8,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 21,000 | EUR 14,700 | EUR 30,000 | EUR -15,300 |
| Price -30% | Vol Base | EUR 28,000 | EUR 19,600 | EUR 30,000 | EUR -10,400 |
| Price -30% | Vol +25% | EUR 35,000 | EUR 24,500 | EUR 30,000 | EUR -5,500 |
| Price Base | Vol -25% | EUR 30,000 | EUR 21,000 | EUR 30,000 | EUR -9,000 |
| Price Base | Vol Base | EUR 40,000 | EUR 28,000 | EUR 30,000 | EUR -2,000 |
| Price Base | Vol +25% | EUR 50,000 | EUR 35,000 | EUR 30,000 | EUR 5,000 |
| Price +30% | Vol -25% | EUR 39,000 | EUR 27,300 | EUR 30,000 | EUR -2,700 |
| Price +30% | Vol Base | EUR 52,000 | EUR 36,400 | EUR 30,000 | EUR 6,400 |
| Price +30% | Vol +25% | EUR 65,000 | EUR 45,500 | EUR 30,000 | EUR 15,500 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this NOT recommended as a standalone startup? | Open CC-BY-4.0 datasets, bespoke consulting formulas, and TRL 2-4 research catalogs lack repeatable high-margin SaaS revenue on their own. |
| Then why include a full business plan here? | To document operational maintenance, grant/citation ROI, honest boundaries, and cost governance inside Aryorithm without misleading investors. |
| Can third parties verify or reuse the asset? | Yes where open-licensed (Sentinel-50-CPS CC-BY-4.0); research headers remain governed by repository license and DOI citations. |
| Does this claim physical nuclear/fusion/EUV proof? | No. Zero physical rigs, QKD-014, or L4 solvers exist locally; extreme-physics models are explicitly analytical/L3-DOMAIN-PROXY. |
| How does it generate value for Aryorithm? | Builds academic citations, supports Artifact Evaluation badges, anchors EU/national grant bids, and accelerates enterprise pilot trust. |
| When would you invest more capital here? | Only when a national lab, insurer, or grant consortium funds concrete deliverables (e.g., Sentinel-78-CPS / Qualification v4.0). |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | DOI/citation logged |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| External Citations / DOIs | 2+ | 5+ | 15+ | >=20/yr -> fund v4.0 | 0 interest -> archive |
| Grant Consortium Bids | 1 | 2 | 3 | Award >= EUR 50K | No fit -> freeze |
| Artifact Integrity Checks | 100% | 100% | 100% | Automated CI green | Any hash drift -> halt |
| Inbound Pilot Assists | 1 | 2 | 5 | Supports Aryorithm POs | Unused -> prune |
| Annual Maintenance Cost | <=EUR 1K | <=EUR 2K | <=EUR 5K | Stay grant-neutral | Over budget -> cap |
| Honesty / Scope Compliance | 100% | 100% | 100% | Zero overclaims | Any ambiguity -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `Open CPS benchmark & qualification collaboration: TwinQual / CyberActuary`  
**Body:** Hello [Name], I am Kamran Saberifard (Mehr Astan University / Aryorithm). We maintain TwinQual / CyberActuary (sentinel-century-pillars/ + sentinel-cps-qual-v3/ + preprint_industrial_qualification_v2/.)—a compact, checksum-sealed research and verification resource. Would you be open to a 15-minute call to explore artifact evaluation, joint benchmarking, or a grant work-package? No commercial sales pitch; full transparency on local VMware/L1-L3 boundaries.

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

## Plan #19: Extreme-Physics Pillar IP (P05-P99 Research Backlog)
**Tier:** Tier B | **Standalone Startup Verdict:** `NO - Long-Term Patent & Academic Research Backlog (NOT a Startup)`  
**Tagline:** *Compile-time catalog of analytical physical-safety invariants for frontier infrastructure* | **Artifact:** `sentinel-century-pillars/include/century/tier*.hpp + century_100_pillars_and_150_candidates.pdf`

### 1. Executive Summary & Viability Determination
Preserve and selectively publish or patent analytical barrier predicates spanning fusion, nuclear MSR, EUV, quantum, hypersonic, and bio-safety domains—strictly as long-horizon research IP. Verdict: **NO - Long-Term Patent & Academic Research Backlog (NOT a Startup)**. Primary proof anchor: 100/100 compile-time registry verified; 8/8 CTest PASS (0.16s, -Werror).

### 2. Strategic Mandate & Positioning
Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: Preserve and selectively publish or patent analytical barrier predicates spanning fusion, nuclear MSR, EUV, quantum, hypersonic, and bio-safety domains—strictly as long-horizon research IP. This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.

### 3. Problem Analysis & Cost of Inaction
**Problem:** Frontier-infrastructure systems lack reusable software representations linking classical physical safety inequalities (Kantrowitz, Sutton-Graves, Preston MRR, Coulomb stress, Monod, CHSH) to cyber monitoring.  
**Cost of Inaction:** Loss of long-term IP differentiation and missed national-lab collaboration opportunities.

### 4. Product & Technical Architecture Specification
Header-only C++20 tier0-tier4.hpp inside sentinel-century-pillars/ (static_assert 100/100 kPillarRegistry, -Werror, zero-heap) paired with 69 L3-DOMAIN-PROXY opset-17 ONNX models.

### 5. Empirical Verification & Sealed Evidence Ledger
- **Primary Proof:** 100/100 compile-time registry verified; 8/8 CTest PASS (0.16s, -Werror).
- **Secondary Proof & Baselines:** 69/100 proxy ONNX models verified opset-17 in calibrated_real_v2/ (mean AUROC 0.7419, explicitly labeled L3-DOMAIN-PROXY in Paper B v2).
- **Provenance & Lineage:** century_100_pillars_and_150_candidates.pdf (5 pp.); sentinel-century-pillars/; Paper B v2 Appendix Table A1/A2.

### 6. Market Segmentation, ICP & Buying Committee
**Target Market:** NOT a commercial customer market: national energy/nuclear/space labs, frontier-science grant committees, patent offices.

| Role | Persona | Key Objection / Gate |
| :--- | :--- | :--- |
| Champion | National Lab PI / Control-Theory Professor | Needs fast, verifiable technical proof |
| Technical Evaluator | Domain Physicist / Patent Counsel | Demands zero-regression & transparent benchmarks |
| Economic Buyer | Long-horizon R&D grant / patent office | Budget threshold, ROI, legal liability |
| Primary Blocker | Process / Compliance | Zero physical rigs, real field data, or L4 solvers |

*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*

### 7. Regulatory, Standards & Compliance Alignment

| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |
| :--- | :--- | :--- |
| Domain-Specific | NRC / ITER / BSL-4 / FAA / EUV | Strictly out of current commercial scope |

### 8. Competitive Landscape & Honest Positioning

| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |
| :--- | :--- | :--- | :--- | :--- |
| National Lab Control Groups | Physical plant access | Closed/domain-siloed | No unified C++ ABI | Public R&D |
| Academic CPS Labs | Deep formal proofs | Prototype MATLAB/Python | No .so runtime | Grant R&D |
| P05-P99 Catalog | Unified 100-pillar ABI | Header-only C++20 | Proxy ML only | Research IP |

### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook
DO NOT pitch commercially to enterprise CISOs or seed VCs. Reference strictly in academic vision sections, patent disclosures, or national-lab R&D partnerships.
- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.
- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.
- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.

### 10. Operations, Engineering Workflow & Deployment
Zero ongoing burn (header-only static repository); archive cleanly alongside monographs.

### 11. Monetization, Pricing Tiers & Unit Economics

| Tier / Line | Indicative Price | Structure | Target Segment |
| :--- | :--- | :--- | :--- |
| Commercial Revenue | EUR 0 | Not a commercial product | Research IP only |
| Strategic Value | Patents / Grants | Long-horizon optionality | National-lab partnerships |

**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** N/A (EUR 0 open/research asset). Gross margin assumption: 100%.

### 12. Three-Year Illustrative Financial Model & Use of Funds
*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*

| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 900 | EUR -900 | EUR -900 |
| Conservative | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 1,800 | EUR -1,800 | EUR -2,700 |
| Conservative | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 2,700 | EUR -2,700 | EUR -5,400 |
| Base | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 1,000 | EUR -1,000 | EUR -1,000 |
| Base | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 2,000 | EUR -2,000 | EUR -3,000 |
| Base | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 | EUR -6,000 |
| Upside | Year 1 | EUR 0 | EUR 0 | EUR 0 | EUR 1,250 | EUR -1,250 | EUR -1,250 |
| Upside | Year 2 | EUR 0 | EUR 0 | EUR 0 | EUR 2,500 | EUR -2,500 | EUR -3,750 |
| Upside | Year 3 | EUR 0 | EUR 0 | EUR 0 | EUR 3,750 | EUR -3,750 | EUR -7,500 |

**Illustrative Capital / Budget Allocation (Target: EUR 10,000):**

| Allocation Category | Share | Amount | Purpose |
| :--- | :---: | ---: | :--- |
| Prior-Art / Provisional Patent Review | 70% | EUR 7,000 | Select 1-2 strongest novel barrier encodings |
| Archival Monograph Maintenance | 30% | EUR 3,000 | Academic DOI preservation |

### 13. Organization, Governance & 24-Month Execution Roadmap
**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** Zero commercial headcount.

| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |
| :--- | :--- | :--- |
| Y1 | Keep cleanly archived; cite in academic appendix only | Zero commercial distraction |
| Y2+ | Extract single pillar only if a national lab funds real plant HIL | Opportunistic joint grant |

### 14. Comprehensive Risk Register & Honest Maturity Boundaries

| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |
| :--- | :---: | :--- | :--- |
| Credibility damage | Critical / High | Pitching fusion/nuclear startups w/o rigs fails | NEVER pitch standalone commercially |
| Proxy ML caveat | High / Med | 69/100 ONNX use proxy telemetry | Always disclose L3-DOMAIN-PROXY |
| Missing L4 solvers | Med / Med | No Z3/dReal/Lean 4 locally | Do not claim mechanized formal proof |
| No physical rigs | Critical / Med | No MSR/EUV/QKD/dilution fridge | Academic analytical models only |
| Patent cost | Med / Low | Broad filings drain cash | File only on partner-validated pillars |
| Scope creep | High / High | 100 pillars can hijack founder focus | Strict freeze until Wave-1 revenue |

*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*

### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)
*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*

| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -83 |
| M02 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -166 |
| M03 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -249 |
| M04 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -332 |
| M05 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -415 |
| M06 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -498 |
| M07 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -581 |
| M08 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -664 |
| M09 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -747 |
| M10 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -830 |
| M11 | EUR 0 | EUR 0 | EUR 0 | EUR 83 | EUR -83 | EUR -913 |
| M12 | EUR 0 | EUR 0 | EUR 0 | EUR 87 | EUR -87 | EUR -1,000 |

### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)

| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Price -30% | Vol -25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price -30% | Vol Base | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price -30% | Vol +25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price Base | Vol -25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price Base | Vol Base | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price Base | Vol +25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price +30% | Vol -25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price +30% | Vol Base | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |
| Price +30% | Vol +25% | EUR 0 | EUR 0 | EUR 3,000 | EUR -3,000 |

### 17. Buyer-Objection Handling & Due-Diligence Q&A

| Realistic Objection / Question | Honest, Evidence-Backed Response |
| :--- | :--- |
| Why is this NOT recommended as a standalone startup? | Open CC-BY-4.0 datasets, bespoke consulting formulas, and TRL 2-4 research catalogs lack repeatable high-margin SaaS revenue on their own. |
| Then why include a full business plan here? | To document operational maintenance, grant/citation ROI, honest boundaries, and cost governance inside Aryorithm without misleading investors. |
| Can third parties verify or reuse the asset? | Yes where open-licensed (Sentinel-50-CPS CC-BY-4.0); research headers remain governed by repository license and DOI citations. |
| Does this claim physical nuclear/fusion/EUV proof? | No. Zero physical rigs, QKD-014, or L4 solvers exist locally; extreme-physics models are explicitly analytical/L3-DOMAIN-PROXY. |
| How does it generate value for Aryorithm? | Builds academic citations, supports Artifact Evaluation badges, anchors EU/national grant bids, and accelerates enterprise pilot trust. |
| When would you invest more capital here? | Only when a national lab, insurer, or grant consortium funds concrete deliverables (e.g., Sentinel-78-CPS / Qualification v4.0). |

### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist

| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |
| :---: | :--- | :--- | :--- | :--- |
| 01 | Pre-Pilot | Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum | Founder / Legal | Signed PDF on file |
| 02 | Pre-Pilot | Confirm real target environment (OS/kernel/CPU/build system) | Customer Eng. | Written spec sheet |
| 03 | Isolation | Provision isolated VM/container or read-only TAP/SPAN feed | Ops / Customer | Zero prod write path |
| 04 | Integrity | Record SHA-256 baseline hashes of input code/data/configs | Aryorithm QA | MANIFEST.json sealed |
| 05 | Execution | Run automated CMake/CTest or leak-free Python verification | Aryorithm Eng. | 100% reproducible exit=0 |
| 06 | Ablation | Capture baseline-vs-hardened or before-vs-after metrics | Aryorithm Eng. | Verbatim JSON ledger |
| 07 | Review | Log real defects, false alarms, and honest negative findings | Both Teams | Signed findings triage |
| 08 | Handoff | Deliver PDF technical report + raw JSON + regression suite | Aryorithm | Checksummed archive |
| 09 | Privacy | Purge confidential customer source/PCAPs if requested | Aryorithm Ops | Written purge confirm |
| 10 | Closeout | Convert to annual license/retainer OR capture academic LoR | Founder / Sponsor | DOI/citation logged |

### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds

| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |
| :--- | :---: | :---: | :---: | :--- | :--- |
| External Citations / DOIs | 2+ | 5+ | 15+ | >=20/yr -> fund v4.0 | 0 interest -> archive |
| Grant Consortium Bids | 1 | 2 | 3 | Award >= EUR 50K | No fit -> freeze |
| Artifact Integrity Checks | 100% | 100% | 100% | Automated CI green | Any hash drift -> halt |
| Inbound Pilot Assists | 1 | 2 | 5 | Supports Aryorithm POs | Unused -> prune |
| Annual Maintenance Cost | <=EUR 1K | <=EUR 2K | <=EUR 5K | Stay grant-neutral | Over budget -> cap |
| Honesty / Scope Compliance | 100% | 100% | 100% | Zero overclaims | Any ambiguity -> revise |

### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
**Subject:** `Open CPS benchmark & qualification collaboration: Extreme-Physics Pillar IP`  
**Body:** Hello [Name], I am Kamran Saberifard (Mehr Astan University / Aryorithm). We maintain Extreme-Physics Pillar IP (century_100_pillars_and_150_candidates.pdf (5 pp.))—a compact, checksum-sealed research and verification resource. Would you be open to a 15-minute call to explore artifact evaluation, joint benchmarking, or a grant work-package? No commercial sales pitch; full transparency on local VMware/L1-L3 boundaries.

| Slot | Agenda Item |
| :---: | :--- |
| 00-03 min | Context & mutual role confirmation; state honest maturity & NDA posture upfront. |
| 03-08 min | Customer pain diagnosis: current tools, protocol/model stack, compliance deadline. |
| 08-14 min | Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip. |
| 14-18 min | Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee. |
| 18-20 min | Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date. |

---

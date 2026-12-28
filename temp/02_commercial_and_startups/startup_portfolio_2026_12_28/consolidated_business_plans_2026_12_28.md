# Aryorithm / Blackbox Sentinel - Consolidated Business Plans & Financial Assumptions

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Date:** December 28, 2026 | **Preprints:** `ssrn.7753821` | `zenodo.23598779` | **Dataset:** `Sentinel-50-CPS v1.0.0`

> **Strict Financial & Engineering Honesty Notice:** The company is currently **pre-revenue** with zero audited paid invoices logged yet. Every revenue, pricing, OpEx, and break-even number below is an **illustrative bottom-up planning assumption** (computed deterministically in Python)—NOT historical performance or guaranteed forecasts. No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean 4) exist locally. Verify trademarks/domains and replace `[TO BE VERIFIED & INSERTED BY FOUNDER]` fields before external distribution.

## Executive Portfolio Structure
- **Full Business Plans (YES):** Plan A (`Aryorithm - Blackbox Sentinel`), Plan B (`ProtoProof / FuzzForge OT`), Plan C (`BoundAI / GuardRail Physics`).
- **Conditional Memos (Trigger-Gated):** Memo D (`SigPatch`), Memo E (`CalibEdge`), Memo F (`WaveCare`).
- **Excluded From Standalone Plans:** Items `#5-#9` (incl. `Sentinel-50-CPS`) and `#15-#19` (incl. `TwinQual` and `P05-P99`).

---

## Plan A: Aryorithm - Blackbox Sentinel (Parent Legal Entity & Flagship Platform)
**Tier:** Tier S | **Verdict:** `YES - Sole Parent Legal Entity (Incorporation Priority #1)`  
**Scope Included:** Parent Entity (#1), Blackbox Sentinel Core (#2), Sovereign Air-Gapped SOC (#3), ics-guard (#4), plus bundled modules SigPatch (#11) & Sentinel-50-CPS (#9).

### A.1 Executive Summary
Aryorithm is a sovereign, software-first deep-tech company delivering sub-microsecond active defense and air-gapped SOC operations for critical infrastructure (power, water, pipelines, manufacturing, banking, and defense). Unlike passive OT monitoring tools that alert after unsafe commands execute, Aryorithm pairs driver-level eBPF/XDP drops (43.4 ns/pkt), synchronous BPF-LSM W+X termination (0.0% exploit survival), deterministic C++20 Control Barrier Functions (547.5 ns unsafe PLC block), signed .spkg hot-patching, and an offline CPU-only INT4 SLM SOC inside one zero-cloud-egress stack. All IP, grants, peer-reviewed publications (10 seven-venue suites / 70 PDFs, 7 Elsevier triads, 6 M.Sc. monographs), and pilot invoices consolidate under one incorporated European entity (Estonia OU / Finland Oy / Netherlands BV / Canada Corp.).

### A.2 Problem Statement
Legacy OT/ICS protocols (Modbus TCP, S7Comm, IEC 60870-5-104, IEEE C37.118) lack native authentication and physical-safety awareness. Signature IDSs miss RFC-compliant unsafe commands (Project #0: Suricata 16.67%, Zeek 0%), userspace agents lose races against fileless exploits (100% survival on async Falco/Tetragon), and regulated organizations are legally barred from shipping logs or prompts to cloud SIEMs and external LLM APIs.

### A.3 Solution Architecture
Three-plane defense architecture preserving clean C ABI compatibility: (1) Kernel plane (eBPF/XDP + BPF-LSM + signed .spkg hot-patches); (2) Deterministic C++20 wire-guard & CBF plane (5 .so plugins, 100 canonical pillars, 92 active CTests); (3) Calibrated Edge-AI & Sovereign SOC plane (100 opset-17 9.4 KB ONNX models, offline Qwen2.5-1.5B INT4 SLM, tamper-evident .slab CAS vaults, Canary rollback, Qt6 Studio UI).

### A.4 Target Market & Regulatory Drivers
Target beachhead: European municipal water utilities, regional electricity DSOs, gas/LNG operators, discrete manufacturers, regulated banks, and defense integrators—prioritizing jurisdictions with active startup-visa/grant incentives (Netherlands, Estonia, Finland, Canada). Note: exact addressable buyer counts and country-level TAM figures should be inserted from official Eurostat/NIS2 registries prior to investor submission—no speculative TAM billions are fabricated here.

### A.5 Competitive Landscape & Differentiator
Passive OT incumbents (Claroty, Nozomi Networks, Dragos) excel at asset discovery and broad vendor partnerships but rarely enforce inline physical barriers. Cloud SIEMs (Splunk, QRadar, Elastic) and eBPF agents (Falco, Tetragon) carry larger footprints, asynchronous alerting, or cloud-egress assumptions. Aryorithm wins on deterministic inline physics blocking, zero cloud egress, 13 MB plugin RSS, offline INT4 SLM triage, and 4,009.8x alert compression.

### A.6 Verified Product & Empirical Baseline
Verified Dec 26-28, 2026 baseline: 84/84 core CTests + 2 Track 1 + 6 Paper C = 92 active CTests; 90/90 Docker scenarios (Scenario 05 3/3 quorum live); 62 CLI recipes (/usr/local/bin/aryo); 37/37 signed .spkg payloads (Linux 7.0 bpftool verified, 2.5M libm3.a runs); 134,599,343 live sanitized libFuzzer runs (0 findings); 100/100 real-dataset opset-17 ONNX models (11 public corpora, ECE cut 3.37x, Theorem 1 rescue +0.3567 on HAI); INF-03 offline SLM (1.45s load, 8.8 tok/s CPU-only inside zero-symlink sentinel-fs).

### A.7 Go-to-Market Strategy & Pilot Motion
Dual-wedge Phase-1 motion: (1) Offer B (ProtoProof pure-software parser audits, EUR 1.5K-3.5K, 5-14 days) generates rapid first invoices and trust with OEM engineering teams; (2) Offer A (14-30 day passive read-only TAP/SPAN shadow-mode OT/SOC audit, EUR 2.5K-5K) converts utilities and regulated operators into EUR 3K-15K/yr edge licenses or EUR 15K-60K/yr Sovereign SOC clusters. Strategic channels: EU Digital Europe (Jan 14, 2027 deadline), Intel Liftoff, NVIDIA Inception, NATO DIANA / CR14, WaterCampus, and university labs (academic LoRs).

### A.8 Operations, Packaging & Delivery
Remote-first core engineering + targeted EU pilot deployment. Development runs strictly inside CMake/CTest pipelines with Clang 21.1.8 ASan/UBSan + GNU 15.2.0 -Werror builds. Production packaging uses Debian (.deb) targets preserving /opt/sentinel-soc/models/ir_registry and resumable offline asset staging (15/15 --verify-only PASS). Mutual NDA precedes all customer engagements; initial OT deployments start strictly passive (read-only).

### A.9 Pricing & Monetization Model
Indicative planning prices (pre-revenue assumptions, subject to pilot validation): ProtoProof Audit avg EUR 2,500; ProtoProof CI Retainer EUR 5,000/qtr; OT/SOC Shadow Pilot avg EUR 3,500; Edge OT Guard (ics-guard) EUR 6,000/yr per site (range EUR 3K-15K); Sovereign Air-Gapped SOC EUR 25,000/yr per cluster (range EUR 15K-60K).

### A.10 Team, Legal Structure & Governance
Founder & Chief Systems Architect: Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). Co-founders/advisors: [TO BE VERIFIED & INSERTED BY FOUNDER - only include signed, committed individuals and verified office lease prior to RVO/KvK/EU filing]. First 3 hires post-pilot/pre-seed: (1) EU OT Field Sales Engineer, (2) Embedded Linux/ARM64/HIL QA Engineer, (3) CRA/NIS2/IEC 62443 Compliance Specialist. Verify trademarks and domain availability before registering sub-brands.

### A.11 Risk Register & Honest Boundaries
Key risks & honest boundaries: (1) Pre-revenue status (zero signed paid invoices yet); (2) Single-founder execution bandwidth; (3) No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical PLC/HIL rigs, or L4 formal provers (Z3, dReal, Lean 4) locally; (4) Conservative OT buyer aversion to inline blocking (mitigate via mandatory passive shadow pilots); (5) Multi-VM HA SOC failover (Directive #10) and HttpServer.cpp cleanup (Directive #1) remain deferred; (6) 69/100 ONNX pillars are L3-DOMAIN-PROXY; (7) PGD-10 reduces hard L3 ML domains (requiring L2 CBF shields underneath).

### A.12 Use of Funds & 3-Year Illustrative Financials
Indicative Pre-Seed (EUR 350,000 target; range EUR 250K-500K, 18-month runway): 45% (EUR 157,500) R&D & HIL lab (physical TPM 2.0 IPCs, Siemens S7/Modbus PLC bench, ARM64 boards, kernel 5.15-7.x CI, HA cluster); 30% (EUR 105,000) EU pilot delivery, compliance pre-audit & OT sales; 15% (EUR 52,500) Incorporation, IP/trademark filings, legal NDA/DPA & accounting; 10% (EUR 35,000) Cloud Xeon AMX/GPU benchmark credits & contingency.

#### Aryorithm 3-Year Illustrative Financial Model *(Illustrative Pre-Revenue Planning Assumptions - Not Audited Forecasts)*

| Scenario | Year | Audits | Ret. Qtrs | Pilots | OT Sites | SOC | Est. Revenue | Est. OpEx | Net (EBIT) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Y1 | 4 | 2 | 2 | 1 | 0 | EUR 33,000 | EUR 95,000 | EUR -62,000 |
| Conservative | Y2 | 8 | 8 | 4 | 4 | 1 | EUR 123,000 | EUR 185,000 | EUR -62,000 |
| Conservative | Y3 | 12 | 16 | 6 | 10 | 3 | EUR 266,000 | EUR 310,000 | EUR -44,000 |
| Base | Y1 | 8 | 6 | 3 | 2 | 1 | EUR 97,500 | EUR 135,000 | EUR -37,500 |
| Base | Y2 | 16 | 20 | 6 | 8 | 3 | EUR 284,000 | EUR 290,000 | EUR -6,000 |
| Base | Y3 | 24 | 40 | 8 | 18 | 7 | EUR 571,000 | EUR 520,000 | EUR 51,000 |
| Upside | Y1 | 14 | 12 | 5 | 4 | 2 | EUR 186,500 | EUR 185,000 | EUR 1,500 |
| Upside | Y2 | 26 | 36 | 10 | 14 | 6 | EUR 514,000 | EUR 440,000 | EUR 74,000 |
| Upside | Y3 | 36 | 68 | 12 | 32 | 13 | EUR 989,000 | EUR 820,000 | EUR 169,000 |

---

## Plan B: ProtoProof / FuzzForge OT / ParserShield (B2B DevSecOps Wedge)
**Tier:** Tier S | **Verdict:** `YES - Best Near-Term Pure-Software Revenue Wedge (Brand Under Aryorithm First)`  
**Scope Included:** Item #10 (Paper C Expanded v2 fuzzing & differential PCAP pipeline) + optional Item #13 CalibEdge AI-model QA add-on.

### B.1 Executive Summary
ProtoProof is a 100% pure-software B2B protocol-parser assurance service and future CI/CD SaaS product targeting embedded OEMs (PLC, RTU, drone, automotive ECU, medical-device, and telecom vendors). Because connected-device manufacturers face strict 2026-2027 robustness evidence requirements under the EU Cyber Resilience Act (CRA), IEC 62443-4-1, and ISO/SAE 21434, ProtoProof delivers fixed-fee, 5-14 day isolated Clang libFuzzer+ASan+UBSan audits, custom framing dictionaries, differential PCAP testing against TShark/Zeek/Suricata, and permanent CTest CI regression suites—with zero hardware shipping and zero changes to customer repositories.

### B.2 Problem Statement
C/C++ binary protocol parsers read untrusted wire bytes directly; a single header-length lie, truncated TLV, or teardown bug causes remote crash/UB and blocks procurement or regulatory sign-off. Manual testing misses subtle edge cases, undirected fuzzers stall behind magic constants (TPKT, IEC-104, CART, RTSP), and heavyweight enterprise fuzzing licenses (Defensics/Mayhem) require costly annual commitments and extensive OT setup.

### B.3 Solution Architecture
Isolated CMake/CTest-managed verification harness compiling customer .cpp/.c sources directly with Clang 21.1.8 (-fsanitize=fuzzer,address,undefined), paired with custom framing-token dictionaries, structured valid+malformed seed corpora, differential PCAP replay against TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3, ABI-preserving fix guidance, raw JSON ledgers, and an executive pre-audit PDF.

### B.4 Target Market & Regulatory Drivers
European and global SMB-to-mid-market hardware/firmware OEMs (20-500 engineers) shipping Modbus, S7Comm, IEC-104, C37.118, CAN-FD, EtherCAT, CCSDS, GOOSE/SV, GTP-U, GigE Vision, or RTSP/ONVIF stacks. Triggered directly by mandatory CRA, IEC 62443, ISO 21434, and IEC 62304 engineering documentation cycles. Exact lead counts should be scraped from public EU industrial/robotics exhibitor lists during Month 1.

### B.5 Competitive Landscape & Differentiator
Code Intelligence (CI Fuzz), ForAllSecure (Mayhem), Black Duck Defensics, and boutique manual security consultancies (Trail of Bits, Quarkslab, Ada Logics). ProtoProof differentiates via pre-built 21-protocol OT/aero/telco dictionaries, multi-engine differential PCAP testing, CMake/CTest CI handoff, and transparent low-friction fixed-fee entry (EUR 1,500-3,500).

### B.6 Verified Product & Empirical Baseline
Verified Dec 27, 2026 baseline (Paper C Expanded v2): 134,599,343 live Clang 21.1.8 sanitized executions across 5 real guard codebases (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs); +91.0% dictionary edge gain on ics-guard (189->361); 5M production -O3 .so invocations (3.3-6.1 ns/pkt, 163-304 Mpps, 13.0 MB RSS); 2 real operational faults caught (Ubuntu AppArmor dotfile denial + transitive OpenVINO/TBB dlclose() SIGSEGV fixed via RTLD_NODELETE); 6/6 CTest PASS (0.11s). Sealed 2-pp. B&W brief ready.

### B.7 Go-to-Market Strategy & Pilot Motion
Direct outbound to Embedded QA Leads, Product Security Officers, and VPs of Engineering using the sealed 2-page protoproof_offer_sheet/main.pdf + redacted JSON ledger. Offer a zero-friction 20-minute scoping call and mutual NDA leading to a 5-7 day EUR 1,500 Rapid Parser Audit—then upsell to EUR 3,500 Multi-Protocol CRA Pack, EUR 5,000/qtr CI Retainer, and EUR 1K-3K CalibEdge ML-calibration add-on.

### B.8 Operations, Packaging & Delivery
100% remote, software-only delivery inside isolated per-client containers/VMs (customer code purged upon written request post-handoff). Zero physical plant risk, zero travel cost. Break-even at founder-lean burn (~EUR 4,000/mo) requires only ~2 Rapid Audits or 1 Retainer per month.

### B.9 Pricing & Monetization Model
Rapid Parser Audit: EUR 1,500 (1 parser, 5-7 d). Multi-Protocol CRA Pack: EUR 3,500 (up to 4 parsers, 10-14 d). Enterprise CI Retainer: EUR 5,000/qtr. Optional CalibEdge TinyML QA add-on: EUR 1,000-3,000 (avg EUR 2,000 modeled).

### B.10 Team, Legal Structure & Governance
Run initially as a dedicated GTM brand inside Aryorithm (no separate company overhead until >EUR 250K ARR). Founder handles initial audits; add 1 fuzzing/embedded QA engineer at 4+ active quarterly retainers and 1 technical outbound lead. Verify trademark/domain for ProtoProof / FuzzForge OT / ParserShield before public launch.

### B.11 Risk Register & Honest Boundaries
Key risks: (1) Consulting-heavy margins until automated into a Dockerized self-serve CI SaaS; (2) Dynamic L2/L3 fuzzing is NOT exhaustive L4 formal proof or accredited legal certification (must state explicitly in SOWs/contracts); (3) Default runner is x86_64 Linux (ARM64/MCU requires customer cross-toolchain or HIL); (4) Client NDA/legal redlines may slow first-audit kickoff.

### B.12 Use of Funds & 3-Year Illustrative Financials
Can bootstrap cash-flow positively from the first 2-3 paid audits! Optional dedicated seed slice (EUR 150K-250K): 50% self-serve Docker/CLI SaaS automation & ARM64 QEMU runner, 30% EU OEM outbound & conference presence, 10% legal/NDA/trademark, 10% compute & contingency.

#### ProtoProof 3-Year Illustrative Standalone Model *(Illustrative Pre-Revenue Planning Assumptions - Not Audited Forecasts)*

| Scenario | Year | Rapid | CRA Pack | Ret. Qtrs | Calib. | Est. Revenue | Est. OpEx | Net (EBIT) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Y1 | 4 | 2 | 2 | 1 | EUR 25,000 | EUR 36,000 | EUR -11,000 |
| Conservative | Y2 | 8 | 5 | 10 | 4 | EUR 87,500 | EUR 78,000 | EUR 9,500 |
| Conservative | Y3 | 10 | 10 | 24 | 8 | EUR 186,000 | EUR 135,000 | EUR 51,000 |
| Base | Y1 | 6 | 4 | 6 | 2 | EUR 57,000 | EUR 48,000 | EUR 9,000 |
| Base | Y2 | 10 | 9 | 24 | 7 | EUR 180,500 | EUR 118,000 | EUR 62,500 |
| Base | Y3 | 14 | 16 | 48 | 14 | EUR 345,000 | EUR 215,000 | EUR 130,000 |
| Upside | Y1 | 10 | 7 | 12 | 4 | EUR 107,500 | EUR 68,000 | EUR 39,500 |
| Upside | Y2 | 14 | 14 | 40 | 12 | EUR 294,000 | EUR 185,000 | EUR 109,000 |
| Upside | Y3 | 18 | 24 | 80 | 24 | EUR 559,000 | EUR 340,000 | EUR 219,000 |

---

## Plan C: BoundAI / GuardRail Physics / TRiSMGate (Agentic & Physical AI Safety Spinout)
**Tier:** Tier A | **Verdict:** `YES - Best Standalone AI-Safety VC / Accelerator Spinout Brand`  
**Scope Included:** Item #12 (Project #2 / Prop #26 TRiSM+CBF LLM/Copilot physical guardrail) + optional Paper B v2 calibration checks.

### C.1 Executive Summary
BoundAI is a specialized AI-safety spinout brand built to protect enterprises connecting agentic LLMs, tool-calling copilots, and MCP servers to physical systems, SCADA historians, robotics, or safety-critical APIs. Unlike slow text-only toxicity classifiers (ProtectAI DeBERTa: 41.2 ms, 1.37 GB RAM), BoundAI enforces deterministic, physics-aware Control Barrier Function (CBF) clamps in 87.37 us (471x faster, 10.3x lower RAM) with 0.00% Unsafe Physical Action Rate (UPAR) across 6 attack/hallucination regimes—positioned directly for EU AI Act Article 15 robustness mandates.

### C.2 Problem Statement
LLM agents fail in physically hazardous ways that traditional content moderation completely misses: indirect RAG/historian prompt injections, polite unit-confusion hallucinations (e.g., bar vs. psi, Celsius vs. Kelvin), multi-turn 'boiling-frog' drift, and state-dependent transient hazards where an otherwise benign command is unsafe given current plant state.

### C.3 Solution Architecture
A sub-100 us C++20/ONNX sidecar proxy sitting between any LLM agent framework (LangGraph, MCP, internal industrial copilots) and real control/API endpoints—combining TRiSM semantic checks with stateful physical CBF barrier verification (h(x) >= 0) before forwarding any tool call.

### C.4 Target Market & Regulatory Drivers
Industrial-AI vendors, robotics companies, autonomous-operations startups, and energy/manufacturing enterprises deploying agentic AI under EU AI Act Article 15 and NIST AI RMF. Strong investor appetite among 2026-2027 AI-safety funds and accelerators—distinct from traditional OT firewall buyers.

### C.5 Competitive Landscape & Differentiator
Lakera Guard, ProtectAI, NVIDIA NeMo Guardrails, Guardrails AI, Patronus AI, CalypsoAI. Incumbents focus predominantly on NLP text safety, jailbreak detection, and PII redaction; BoundAI differentiates on deterministic sub-100 us physical-state/unit clamping and air-gapped on-premises execution.

### C.6 Verified Product & Empirical Baseline
Verified baseline (Project #2 / Prop #26, Triad 6, 95-pp. thesis): 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster); 132.8 MB vs. 1.37 GB RAM (10.3x lower); 0.00% UPAR across 6 regimes (R1 direct jailbreak, R2 indirect RAG injection, R3 unit confusion, R4 multi-turn drift, R5 transient hazard, R6 benign NotInject) and 5 HIL plants (HAI, BATADAL, NASA, SKAB, UCI). Paper B v2 Stage 6 P50: 3.4 us batch-1 ORT (9.4 KB, 0.8416 AUROC) beating OC-SVM/LOF/IFo/PCA.

### C.7 Go-to-Market Strategy & Pilot Motion
Developer-led adoption: publish a lightweight open-source unit-confusion & MCP CBF policy checker to attract robotics/industrial-AI engineers, then convert teams needing air-gapped SLA, audit logs, and enterprise policy packs into paid sidecar pilots (EUR 4,000) and Team/Enterprise subscriptions.

### C.8 Operations, Packaging & Delivery
Clean Docker/gRPC sidecar container + Python/C++ SDK; zero custom hardware required. Integrates as a non-invasive pre-execution middleware gate inside customer VPCs or on-prem clusters.

### C.9 Pricing & Monetization Model
Illustrative planning assumptions: Design-Partner Pilot EUR 4,000; Team Tier EUR 2,000/mo (single cluster/agent fleet); Enterprise Tier EUR 7,500/mo (multi-plant SLA, audit logs, custom CBF policy authoring).

### C.10 Team, Legal Structure & Governance
Hold as a dedicated brand under Aryorithm during pilot validation; legally spin out only after 2 signed design partners or a dedicated AI-safety seed term sheet. Core roles needed post-funding: AI-Agent Security Engineer (MCP/LLM red-teaming) + Enterprise AI GTM Lead. Verify trademark/domain for BoundAI / GuardRail Physics / TRiSMGate.

### C.11 Risk Register & Honest Boundaries
Key risks: (1) Crowded general LLM-guardrail market—must stay ruthlessly focused on *physical/cyber-physical* tool-calling agents; (2) Current benchmarks cover 6 structured regimes rather than sprawling live multi-model enterprise red-teaming; (3) FGSM/PGD-10 lowers standalone P50/P100 L3-AE from ~0.844 to ~0.739 (deterministic CBF remains mandatory underneath); (4) Pre-revenue with zero external AI design partners yet.

### C.12 Use of Funds & 3-Year Illustrative Financials
Indicative Dedicated AI-Safety Pre-Seed (EUR 400,000; range EUR 300K-750K, 18-mo runway): 50% (EUR 200K) MCP/agentic SDK engineering & live multi-model red-teaming; 25% (EUR 100K) Design-partner pilots & developer community; 15% (EUR 60K) EU AI Act mapping, legal/IP/trademark & spinout setup; 10% (EUR 40K) GPU/API red-team compute & contingency.

#### BoundAI 3-Year Illustrative Spinout Model *(Illustrative Pre-Revenue Planning Assumptions - Not Audited Forecasts)*

| Scenario | Year | Pilots | Team-Mos | Ent-Mos | Est. Revenue | Est. OpEx | Net (EBIT) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservative | Y1 | 2 | 4 | 0 | EUR 16,000 | EUR 110,000 | EUR -94,000 |
| Conservative | Y2 | 4 | 18 | 6 | EUR 97,000 | EUR 240,000 | EUR -143,000 |
| Conservative | Y3 | 6 | 42 | 24 | EUR 288,000 | EUR 410,000 | EUR -122,000 |
| Base | Y1 | 3 | 10 | 3 | EUR 54,500 | EUR 145,000 | EUR -90,500 |
| Base | Y2 | 6 | 36 | 18 | EUR 231,000 | EUR 340,000 | EUR -109,000 |
| Base | Y3 | 8 | 84 | 48 | EUR 560,000 | EUR 640,000 | EUR -80,000 |
| Upside | Y1 | 5 | 18 | 6 | EUR 101,000 | EUR 195,000 | EUR -94,000 |
| Upside | Y2 | 8 | 60 | 36 | EUR 422,000 | EUR 490,000 | EUR -68,000 |
| Upside | Y3 | 10 | 140 | 96 | EUR 1,040,000 | EUR 920,000 | EUR 120,000 |

---

## Conditional Spinout Memos (Trigger-Gated - Hold Full Business Plan)

### Memo D: SigPatch / ZeroReboot / HotRune (Item #11 - Track 1 .spkg Hot-Patching)
**Verdict:** `CONDITIONAL - Keep Bundled Inside Aryorithm Today`
- **Why Not Standalone Today:** Strong engineering (37/37 signed Ed25519/Merkle CO-RE eBPF + 425-720 B panic-elided Rust #![no_std] Wasm3 payloads, live Linux 7.0 verifier, 2.5M libm3.a runs, 100% vs. 0% tamper catch), but pure cloud-native Kubernetes/Linux patching pits a pre-revenue startup directly against heavily funded incumbents (Cilium/Isovalent/Cisco, Sysdig/Falco, TuxCare, Canonical Livepatch).
- **Spinout Trigger Gate:** Spin out as a standalone product line ONLY if 3+ non-OT Linux fleet operators specifically request standalone .spkg delivery independent of Blackbox Sentinel or Sovereign SOC.
- **Current Commercial Treatment:** Currently monetized as an EUR 5-20/node/mo enterprise add-on inside Aryorithm. Key technical prerequisites before standalone scale: Linux 5.10-7.x CO-RE matrix, k-of-n Wasm watchdog hysteresis, ARM64 cross-build, and HSM key-ceremony tooling.

### Memo E: CalibEdge / PlattGuard / DriftProof AI (Item #13 - Paper B v2 TinyML QA)
**Verdict:** `CONDITIONAL - Launch as ProtoProof Upsell Module First`
- **Why Not Standalone Today:** Genuine scientific novelty (100/100 opset-17 9.4 KB ONNX models, 11 real corpora, ECE cut 3.37x, live Theorem 1 Wald guard rescuing 6/6 rare hai_86ch pillars by +0.3567 mean AUROC, 3.4-3.8 us ORT = 19x-1,012x faster than PCA/OC-SVM/LOF/IsolationForest), yet standalone anomaly-calibration tools often face constrained independent CISO budgets.
- **Spinout Trigger Gate:** Spin out separately ONLY if >=5 paying ProtoProof clients or external TinyML teams demand a recurring self-serve calibration/adversarial-testing SaaS independent of protocol parsing.
- **Current Commercial Treatment:** Phase 1: sell as EUR 1,000-3,000 add-on audit inside ProtoProof (zero extra CAC). Phase 2: Dockerized developer CLI (EUR 99-499/mo). Gaps to close: automated customer CSV connectors, UI, and replacing 69/100 proxy benchmarks with customer field telemetry.

### Memo F: WaveCare / StillSense / ZeroCam Health (Item #14 - Project #4 Wi-Fi CSI)
**Verdict:** `CONDITIONAL - Partner-Triggered Vertical Spinout Only`
- **Why Not Standalone Today:** Compelling privacy-by-design health story (16.01 ns RAM-only ShmRing with 0.0 MB disk leak, drift FQR 98.24% -> 0.53%, 0.9889 F1, -50.3% fall-impact jerk CBF, WiFi CSI 64 0.9992 mean AUROC), but buyer vertical (senior-living/hospitals), hardware chipset access, and 90-180 day clinical pilots are totally divorced from Aryorithm's core OT/security sales motion.
- **Spinout Trigger Gate:** Activate a business plan and pilot spinout ONLY upon securing a signed hospital, senior-living operator, or university health-lab LOI plus a healthcare co-founder or AAL grant.
- **Current Commercial Treatment:** Per-room software license (EUR 10-35/room/mo) via router/facility partner, positioned initially as non-diagnostic wellness monitoring to minimize MDR/CE regulatory delay.

---

## Explicit Exclusion Schedule (Items NOT Given Standalone Business Plans)

| Item(s) | Proper Classification | Why Excluded From Standalone Business Plans |
| :--- | :--- | :--- |
| #5 ccsds-guard & #15 OrbitLock | SKU / Grant / OEM License | 18-36 mo. aerospace cycles, ITAR/EU dual-use export controls, and missing flight-heritage hardware. |
| #6 net-guard & #16 SliceGuard | SKU / Carrier OEM License | 12-24 mo. carrier RFPs and missing physical SmartNIC/DPU (BlueField-3/IPU) line-rate testbed. |
| #7 motion-guard & #17 CobotBarrier | SKU / Robotics OEM License | Physical human-safety liability requiring ISO 10218/15066, ISO 26262, or IEC 62304 certification & HIL rigs. |
| #8 vision-guard | SKU / SDK Module | Fragmented camera features lacking real domain EUV/surgical imagery; RTSP/GVCP routed to ProtoProof. |
| #9 Sentinel-50-CPS & qual-v3 | Open CC-BY-4.0 Asset | Open 50-capture benchmark has zero standalone recurring revenue; high value strictly as trust/citation magnet. |
| #18 TwinQual / CyberActuary | Grant / Consulting Unit | Bespoke RK4 digital-twin & insurer advisory services—non-repeatable consulting, not VC SaaS; P16 lacks claims data. |
| #19 Extreme-Physics P05-P99 | Academic / Patent Backlog | No physical fusion, nuclear, EUV, BSL-4, quantum, or L4 prover rigs locally; pitching as startup harms credibility. |

---

## External-Submission Verification Checklist
- [ ] Confirm whether placeholder co-founder names & Amsterdam Science Park address in nl_facilitator_pitch_onepager.md represent signed, committed parties before RVO/KvK/EU filing (EU Digital Europe deadline noted: January 14, 2027).
- [ ] Verify trademark registries and .com/.io domain availability before registering ProtoProof, BoundAI, SigPatch, CalibEdge, or WaveCare.
- [ ] Insert real Eurostat/NIS2 country-level buyer counts inside market-sizing sections rather than unverified top-down estimates.
- [ ] Replace illustrative pricing & YoY planning volumes with actual signed pilot quotes after the first 3-5 commercial conversations.
- [ ] Keep mutual NDA and explicit L2/L3 vs. L4 assurance clauses inside every ProtoProof and shadow-pilot SOW.

#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_consolidated_business_plans.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Generates ONE pure black-and-white paper-grade PDF AND ONE Markdown file
# consolidating institutional Business Plans (Plans A-C), Conditional Memos
# (Memos D-F), Explicit Exclusion Schedule (#5-#9, #15-#19), and Python-
# verified 3-year illustrative pre-revenue planning financials.
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
OUT_TEX = ROOT / "consolidated_business_plans_2026_12_28.tex"
OUT_PDF = ROOT / "consolidated_business_plans_2026_12_28.pdf"
OUT_MD = ROOT / "consolidated_business_plans_2026_12_28.md"


def tex_esc(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for ch, rep in [
        ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
        ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
    ]:
        s = s.replace(ch, rep)
    return s


def eur(n: float) -> str:
    return f"EUR {int(round(n)):,}"


def compute_aryorithm_financials() -> dict[str, list[dict[str, Any]]]:
    """Deterministic illustrative planning model (PRE-REVENUE ASSUMPTIONS ONLY)."""
    cases = {
        "Conservative": [
            {"yr": "Y1", "audits": 4, "ret_qtrs": 2, "pilots": 2, "ot_sites": 1, "soc_clusters": 0, "opex": 95000},
            {"yr": "Y2", "audits": 8, "ret_qtrs": 8, "pilots": 4, "ot_sites": 4, "soc_clusters": 1, "opex": 185000},
            {"yr": "Y3", "audits": 12, "ret_qtrs": 16, "pilots": 6, "ot_sites": 10, "soc_clusters": 3, "opex": 310000},
        ],
        "Base": [
            {"yr": "Y1", "audits": 8, "ret_qtrs": 6, "pilots": 3, "ot_sites": 2, "soc_clusters": 1, "opex": 135000},
            {"yr": "Y2", "audits": 16, "ret_qtrs": 20, "pilots": 6, "ot_sites": 8, "soc_clusters": 3, "opex": 290000},
            {"yr": "Y3", "audits": 24, "ret_qtrs": 40, "pilots": 8, "ot_sites": 18, "soc_clusters": 7, "opex": 520000},
        ],
        "Upside": [
            {"yr": "Y1", "audits": 14, "ret_qtrs": 12, "pilots": 5, "ot_sites": 4, "soc_clusters": 2, "opex": 185000},
            {"yr": "Y2", "audits": 26, "ret_qtrs": 36, "pilots": 10, "ot_sites": 14, "soc_clusters": 6, "opex": 440000},
            {"yr": "Y3", "audits": 36, "ret_qtrs": 68, "pilots": 12, "ot_sites": 32, "soc_clusters": 13, "opex": 820000},
        ],
    }
    # Unit prices (illustrative planning assumptions)
    p_audit, p_ret_q, p_pilot, p_ot, p_soc = 2500, 5000, 3500, 6000, 25000
    out: dict[str, list[dict[str, Any]]] = {}
    for name, rows in cases.items():
        computed = []
        for r in rows:
            rev = (r["audits"] * p_audit + r["ret_qtrs"] * p_ret_q +
                   r["pilots"] * p_pilot + r["ot_sites"] * p_ot + r["soc_clusters"] * p_soc)
            arr = r["ot_sites"] * p_ot + r["soc_clusters"] * p_soc + (r["ret_qtrs"] * p_ret_q)
            ebit = rev - r["opex"]
            computed.append({**r, "rev": rev, "recurring_approx": arr, "ebit": ebit})
        out[name] = computed
    return out


def compute_protoproof_financials() -> dict[str, list[dict[str, Any]]]:
    """Standalone illustrative unit model for ProtoProof (if broken out internally)."""
    cases = {
        "Conservative": [
            {"yr": "Y1", "rapid": 4, "cra": 2, "ret_qtrs": 2, "calib": 1, "opex": 36000},
            {"yr": "Y2", "rapid": 8, "cra": 5, "ret_qtrs": 10, "calib": 4, "opex": 78000},
            {"yr": "Y3", "rapid": 10, "cra": 10, "ret_qtrs": 24, "calib": 8, "opex": 135000},
        ],
        "Base": [
            {"yr": "Y1", "rapid": 6, "cra": 4, "ret_qtrs": 6, "calib": 2, "opex": 48000},
            {"yr": "Y2", "rapid": 10, "cra": 9, "ret_qtrs": 24, "calib": 7, "opex": 118000},
            {"yr": "Y3", "rapid": 14, "cra": 16, "ret_qtrs": 48, "calib": 14, "opex": 215000},
        ],
        "Upside": [
            {"yr": "Y1", "rapid": 10, "cra": 7, "ret_qtrs": 12, "calib": 4, "opex": 68000},
            {"yr": "Y2", "rapid": 14, "cra": 14, "ret_qtrs": 40, "calib": 12, "opex": 185000},
            {"yr": "Y3", "rapid": 18, "cra": 24, "ret_qtrs": 80, "calib": 24, "opex": 340000},
        ],
    }
    out: dict[str, list[dict[str, Any]]] = {}
    for name, rows in cases.items():
        comp = []
        for r in rows:
            rev = r["rapid"] * 1500 + r["cra"] * 3500 + r["ret_qtrs"] * 5000 + r["calib"] * 2000
            comp.append({**r, "rev": rev, "ebit": rev - r["opex"]})
        out[name] = comp
    return out


def compute_boundai_financials() -> dict[str, list[dict[str, Any]]]:
    """Illustrative AI-safety spinout model (assumes dedicated design partners)."""
    cases = {
        "Conservative": [
            {"yr": "Y1", "pilots": 2, "team_mo": 4, "ent_mo": 0, "opex": 110000},
            {"yr": "Y2", "pilots": 4, "team_mo": 18, "ent_mo": 6, "opex": 240000},
            {"yr": "Y3", "pilots": 6, "team_mo": 42, "ent_mo": 24, "opex": 410000},
        ],
        "Base": [
            {"yr": "Y1", "pilots": 3, "team_mo": 10, "ent_mo": 3, "opex": 145000},
            {"yr": "Y2", "pilots": 6, "team_mo": 36, "ent_mo": 18, "opex": 340000},
            {"yr": "Y3", "pilots": 8, "team_mo": 84, "ent_mo": 48, "opex": 640000},
        ],
        "Upside": [
            {"yr": "Y1", "pilots": 5, "team_mo": 18, "ent_mo": 6, "opex": 195000},
            {"yr": "Y2", "pilots": 8, "team_mo": 60, "ent_mo": 36, "opex": 490000},
            {"yr": "Y3", "pilots": 10, "team_mo": 140, "ent_mo": 96, "opex": 920000},
        ],
    }
    # Pilot EUR 4,000 | Team tier EUR 2,000/mo | Enterprise tier EUR 7,500/mo
    out: dict[str, list[dict[str, Any]]] = {}
    for name, rows in cases.items():
        comp = []
        for r in rows:
            rev = r["pilots"] * 4000 + r["team_mo"] * 2000 + r["ent_mo"] * 7500
            comp.append({**r, "rev": rev, "ebit": rev - r["opex"]})
        out[name] = comp
    return out


PLANS: list[dict[str, Any]] = [
    {
        "letter": "A",
        "title": "Aryorithm - Blackbox Sentinel (Parent Legal Entity & Flagship Platform)",
        "verdict": "YES - Sole Parent Legal Entity (Incorporation Priority #1)",
        "tier": "Tier S",
        "includes": "Parent Entity (#1), Blackbox Sentinel Core (#2), Sovereign Air-Gapped SOC (#3), ics-guard (#4), plus bundled modules SigPatch (#11) & Sentinel-50-CPS (#9).",
        "exec_summary": "Aryorithm is a sovereign, software-first deep-tech company delivering sub-microsecond active defense and air-gapped SOC operations for critical infrastructure (power, water, pipelines, manufacturing, banking, and defense). Unlike passive OT monitoring tools that alert after unsafe commands execute, Aryorithm pairs driver-level eBPF/XDP drops (43.4 ns/pkt), synchronous BPF-LSM W+X termination (0.0% exploit survival), deterministic C++20 Control Barrier Functions (547.5 ns unsafe PLC block), signed .spkg hot-patching, and an offline CPU-only INT4 SLM SOC inside one zero-cloud-egress stack. All IP, grants, peer-reviewed publications (10 seven-venue suites / 70 PDFs, 7 Elsevier triads, 6 M.Sc. monographs), and pilot invoices consolidate under one incorporated European entity (Estonia OU / Finland Oy / Netherlands BV / Canada Corp.).",
        "problem": "Legacy OT/ICS protocols (Modbus TCP, S7Comm, IEC 60870-5-104, IEEE C37.118) lack native authentication and physical-safety awareness. Signature IDSs miss RFC-compliant unsafe commands (Project #0: Suricata 16.67%, Zeek 0%), userspace agents lose races against fileless exploits (100% survival on async Falco/Tetragon), and regulated organizations are legally barred from shipping logs or prompts to cloud SIEMs and external LLM APIs.",
        "solution": "Three-plane defense architecture preserving clean C ABI compatibility: (1) Kernel plane (eBPF/XDP + BPF-LSM + signed .spkg hot-patches); (2) Deterministic C++20 wire-guard & CBF plane (5 .so plugins, 100 canonical pillars, 92 active CTests); (3) Calibrated Edge-AI & Sovereign SOC plane (100 opset-17 9.4 KB ONNX models, offline Qwen2.5-1.5B INT4 SLM, tamper-evident .slab CAS vaults, Canary rollback, Qt6 Studio UI).",
        "market": "Target beachhead: European municipal water utilities, regional electricity DSOs, gas/LNG operators, discrete manufacturers, regulated banks, and defense integrators—prioritizing jurisdictions with active startup-visa/grant incentives (Netherlands, Estonia, Finland, Canada). Note: exact addressable buyer counts and country-level TAM figures should be inserted from official Eurostat/NIS2 registries prior to investor submission—no speculative TAM billions are fabricated here.",
        "competition": "Passive OT incumbents (Claroty, Nozomi Networks, Dragos) excel at asset discovery and broad vendor partnerships but rarely enforce inline physical barriers. Cloud SIEMs (Splunk, QRadar, Elastic) and eBPF agents (Falco, Tetragon) carry larger footprints, asynchronous alerting, or cloud-egress assumptions. Aryorithm wins on deterministic inline physics blocking, zero cloud egress, 13 MB plugin RSS, offline INT4 SLM triage, and 4,009.8x alert compression.",
        "product_tech": "Verified Dec 26-28, 2026 baseline: 84/84 core CTests + 2 Track 1 + 6 Paper C = 92 active CTests; 90/90 Docker scenarios (Scenario 05 3/3 quorum live); 62 CLI recipes (/usr/local/bin/aryo); 37/37 signed .spkg payloads (Linux 7.0 bpftool verified, 2.5M libm3.a runs); 134,599,343 live sanitized libFuzzer runs (0 findings); 100/100 real-dataset opset-17 ONNX models (11 public corpora, ECE cut 3.37x, Theorem 1 rescue +0.3567 on HAI); INF-03 offline SLM (1.45s load, 8.8 tok/s CPU-only inside zero-symlink sentinel-fs).",
        "gtm": "Dual-wedge Phase-1 motion: (1) Offer B (ProtoProof pure-software parser audits, EUR 1.5K-3.5K, 5-14 days) generates rapid first invoices and trust with OEM engineering teams; (2) Offer A (14-30 day passive read-only TAP/SPAN shadow-mode OT/SOC audit, EUR 2.5K-5K) converts utilities and regulated operators into EUR 3K-15K/yr edge licenses or EUR 15K-60K/yr Sovereign SOC clusters. Strategic channels: EU Digital Europe (Jan 14, 2027 deadline), Intel Liftoff, NVIDIA Inception, NATO DIANA / CR14, WaterCampus, and university labs (academic LoRs).",
        "operations": "Remote-first core engineering + targeted EU pilot deployment. Development runs strictly inside CMake/CTest pipelines with Clang 21.1.8 ASan/UBSan + GNU 15.2.0 -Werror builds. Production packaging uses Debian (.deb) targets preserving /opt/sentinel-soc/models/ir_registry and resumable offline asset staging (15/15 --verify-only PASS). Mutual NDA precedes all customer engagements; initial OT deployments start strictly passive (read-only).",
        "pricing_summary": "Indicative planning prices (pre-revenue assumptions, subject to pilot validation): ProtoProof Audit avg EUR 2,500; ProtoProof CI Retainer EUR 5,000/qtr; OT/SOC Shadow Pilot avg EUR 3,500; Edge OT Guard (ics-guard) EUR 6,000/yr per site (range EUR 3K-15K); Sovereign Air-Gapped SOC EUR 25,000/yr per cluster (range EUR 15K-60K).",
        "team_legal": "Founder & Chief Systems Architect: Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). Co-founders/advisors: [TO BE VERIFIED & INSERTED BY FOUNDER - only include signed, committed individuals and verified office lease prior to RVO/KvK/EU filing]. First 3 hires post-pilot/pre-seed: (1) EU OT Field Sales Engineer, (2) Embedded Linux/ARM64/HIL QA Engineer, (3) CRA/NIS2/IEC 62443 Compliance Specialist. Verify trademarks and domain availability before registering sub-brands.",
        "risks": "Key risks & honest boundaries: (1) Pre-revenue status (zero signed paid invoices yet); (2) Single-founder execution bandwidth; (3) No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical PLC/HIL rigs, or L4 formal provers (Z3, dReal, Lean 4) locally; (4) Conservative OT buyer aversion to inline blocking (mitigate via mandatory passive shadow pilots); (5) Multi-VM HA SOC failover (Directive #10) and HttpServer.cpp cleanup (Directive #1) remain deferred; (6) 69/100 ONNX pillars are L3-DOMAIN-PROXY; (7) PGD-10 reduces hard L3 ML domains (requiring L2 CBF shields underneath).",
        "use_of_funds": "Indicative Pre-Seed (EUR 350,000 target; range EUR 250K-500K, 18-month runway): 45% (EUR 157,500) R&D & HIL lab (physical TPM 2.0 IPCs, Siemens S7/Modbus PLC bench, ARM64 boards, kernel 5.15-7.x CI, HA cluster); 30% (EUR 105,000) EU pilot delivery, compliance pre-audit & OT sales; 15% (EUR 52,500) Incorporation, IP/trademark filings, legal NDA/DPA & accounting; 10% (EUR 35,000) Cloud Xeon AMX/GPU benchmark credits & contingency.",
    },
    {
        "letter": "B",
        "title": "ProtoProof / FuzzForge OT / ParserShield (B2B DevSecOps Wedge)",
        "verdict": "YES - Best Near-Term Pure-Software Revenue Wedge (Brand Under Aryorithm First)",
        "tier": "Tier S",
        "includes": "Item #10 (Paper C Expanded v2 fuzzing & differential PCAP pipeline) + optional Item #13 CalibEdge AI-model QA add-on.",
        "exec_summary": "ProtoProof is a 100% pure-software B2B protocol-parser assurance service and future CI/CD SaaS product targeting embedded OEMs (PLC, RTU, drone, automotive ECU, medical-device, and telecom vendors). Because connected-device manufacturers face strict 2026-2027 robustness evidence requirements under the EU Cyber Resilience Act (CRA), IEC 62443-4-1, and ISO/SAE 21434, ProtoProof delivers fixed-fee, 5-14 day isolated Clang libFuzzer+ASan+UBSan audits, custom framing dictionaries, differential PCAP testing against TShark/Zeek/Suricata, and permanent CTest CI regression suites—with zero hardware shipping and zero changes to customer repositories.",
        "problem": "C/C++ binary protocol parsers read untrusted wire bytes directly; a single header-length lie, truncated TLV, or teardown bug causes remote crash/UB and blocks procurement or regulatory sign-off. Manual testing misses subtle edge cases, undirected fuzzers stall behind magic constants (TPKT, IEC-104, CART, RTSP), and heavyweight enterprise fuzzing licenses (Defensics/Mayhem) require costly annual commitments and extensive OT setup.",
        "solution": "Isolated CMake/CTest-managed verification harness compiling customer .cpp/.c sources directly with Clang 21.1.8 (-fsanitize=fuzzer,address,undefined), paired with custom framing-token dictionaries, structured valid+malformed seed corpora, differential PCAP replay against TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3, ABI-preserving fix guidance, raw JSON ledgers, and an executive pre-audit PDF.",
        "market": "European and global SMB-to-mid-market hardware/firmware OEMs (20-500 engineers) shipping Modbus, S7Comm, IEC-104, C37.118, CAN-FD, EtherCAT, CCSDS, GOOSE/SV, GTP-U, GigE Vision, or RTSP/ONVIF stacks. Triggered directly by mandatory CRA, IEC 62443, ISO 21434, and IEC 62304 engineering documentation cycles. Exact lead counts should be scraped from public EU industrial/robotics exhibitor lists during Month 1.",
        "competition": "Code Intelligence (CI Fuzz), ForAllSecure (Mayhem), Black Duck Defensics, and boutique manual security consultancies (Trail of Bits, Quarkslab, Ada Logics). ProtoProof differentiates via pre-built 21-protocol OT/aero/telco dictionaries, multi-engine differential PCAP testing, CMake/CTest CI handoff, and transparent low-friction fixed-fee entry (EUR 1,500-3,500).",
        "product_tech": "Verified Dec 27, 2026 baseline (Paper C Expanded v2): 134,599,343 live Clang 21.1.8 sanitized executions across 5 real guard codebases (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs); +91.0% dictionary edge gain on ics-guard (189->361); 5M production -O3 .so invocations (3.3-6.1 ns/pkt, 163-304 Mpps, 13.0 MB RSS); 2 real operational faults caught (Ubuntu AppArmor dotfile denial + transitive OpenVINO/TBB dlclose() SIGSEGV fixed via RTLD_NODELETE); 6/6 CTest PASS (0.11s). Sealed 2-pp. B&W brief ready.",
        "gtm": "Direct outbound to Embedded QA Leads, Product Security Officers, and VPs of Engineering using the sealed 2-page protoproof_offer_sheet/main.pdf + redacted JSON ledger. Offer a zero-friction 20-minute scoping call and mutual NDA leading to a 5-7 day EUR 1,500 Rapid Parser Audit—then upsell to EUR 3,500 Multi-Protocol CRA Pack, EUR 5,000/qtr CI Retainer, and EUR 1K-3K CalibEdge ML-calibration add-on.",
        "operations": "100% remote, software-only delivery inside isolated per-client containers/VMs (customer code purged upon written request post-handoff). Zero physical plant risk, zero travel cost. Break-even at founder-lean burn (~EUR 4,000/mo) requires only ~2 Rapid Audits or 1 Retainer per month.",
        "pricing_summary": "Rapid Parser Audit: EUR 1,500 (1 parser, 5-7 d). Multi-Protocol CRA Pack: EUR 3,500 (up to 4 parsers, 10-14 d). Enterprise CI Retainer: EUR 5,000/qtr. Optional CalibEdge TinyML QA add-on: EUR 1,000-3,000 (avg EUR 2,000 modeled).",
        "team_legal": "Run initially as a dedicated GTM brand inside Aryorithm (no separate company overhead until >EUR 250K ARR). Founder handles initial audits; add 1 fuzzing/embedded QA engineer at 4+ active quarterly retainers and 1 technical outbound lead. Verify trademark/domain for ProtoProof / FuzzForge OT / ParserShield before public launch.",
        "risks": "Key risks: (1) Consulting-heavy margins until automated into a Dockerized self-serve CI SaaS; (2) Dynamic L2/L3 fuzzing is NOT exhaustive L4 formal proof or accredited legal certification (must state explicitly in SOWs/contracts); (3) Default runner is x86_64 Linux (ARM64/MCU requires customer cross-toolchain or HIL); (4) Client NDA/legal redlines may slow first-audit kickoff.",
        "use_of_funds": "Can bootstrap cash-flow positively from the first 2-3 paid audits! Optional dedicated seed slice (EUR 150K-250K): 50% self-serve Docker/CLI SaaS automation & ARM64 QEMU runner, 30% EU OEM outbound & conference presence, 10% legal/NDA/trademark, 10% compute & contingency.",
    },
    {
        "letter": "C",
        "title": "BoundAI / GuardRail Physics / TRiSMGate (Agentic & Physical AI Safety Spinout)",
        "verdict": "YES - Best Standalone AI-Safety VC / Accelerator Spinout Brand",
        "tier": "Tier A",
        "includes": "Item #12 (Project #2 / Prop #26 TRiSM+CBF LLM/Copilot physical guardrail) + optional Paper B v2 calibration checks.",
        "exec_summary": "BoundAI is a specialized AI-safety spinout brand built to protect enterprises connecting agentic LLMs, tool-calling copilots, and MCP servers to physical systems, SCADA historians, robotics, or safety-critical APIs. Unlike slow text-only toxicity classifiers (ProtectAI DeBERTa: 41.2 ms, 1.37 GB RAM), BoundAI enforces deterministic, physics-aware Control Barrier Function (CBF) clamps in 87.37 us (471x faster, 10.3x lower RAM) with 0.00% Unsafe Physical Action Rate (UPAR) across 6 attack/hallucination regimes—positioned directly for EU AI Act Article 15 robustness mandates.",
        "problem": "LLM agents fail in physically hazardous ways that traditional content moderation completely misses: indirect RAG/historian prompt injections, polite unit-confusion hallucinations (e.g., bar vs. psi, Celsius vs. Kelvin), multi-turn 'boiling-frog' drift, and state-dependent transient hazards where an otherwise benign command is unsafe given current plant state.",
        "solution": "A sub-100 us C++20/ONNX sidecar proxy sitting between any LLM agent framework (LangGraph, MCP, internal industrial copilots) and real control/API endpoints—combining TRiSM semantic checks with stateful physical CBF barrier verification (h(x) >= 0) before forwarding any tool call.",
        "market": "Industrial-AI vendors, robotics companies, autonomous-operations startups, and energy/manufacturing enterprises deploying agentic AI under EU AI Act Article 15 and NIST AI RMF. Strong investor appetite among 2026-2027 AI-safety funds and accelerators—distinct from traditional OT firewall buyers.",
        "competition": "Lakera Guard, ProtectAI, NVIDIA NeMo Guardrails, Guardrails AI, Patronus AI, CalypsoAI. Incumbents focus predominantly on NLP text safety, jailbreak detection, and PII redaction; BoundAI differentiates on deterministic sub-100 us physical-state/unit clamping and air-gapped on-premises execution.",
        "product_tech": "Verified baseline (Project #2 / Prop #26, Triad 6, 95-pp. thesis): 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster); 132.8 MB vs. 1.37 GB RAM (10.3x lower); 0.00% UPAR across 6 regimes (R1 direct jailbreak, R2 indirect RAG injection, R3 unit confusion, R4 multi-turn drift, R5 transient hazard, R6 benign NotInject) and 5 HIL plants (HAI, BATADAL, NASA, SKAB, UCI). Paper B v2 Stage 6 P50: 3.4 us batch-1 ORT (9.4 KB, 0.8416 AUROC) beating OC-SVM/LOF/IFo/PCA.",
        "gtm": "Developer-led adoption: publish a lightweight open-source unit-confusion & MCP CBF policy checker to attract robotics/industrial-AI engineers, then convert teams needing air-gapped SLA, audit logs, and enterprise policy packs into paid sidecar pilots (EUR 4,000) and Team/Enterprise subscriptions.",
        "operations": "Clean Docker/gRPC sidecar container + Python/C++ SDK; zero custom hardware required. Integrates as a non-invasive pre-execution middleware gate inside customer VPCs or on-prem clusters.",
        "pricing_summary": "Illustrative planning assumptions: Design-Partner Pilot EUR 4,000; Team Tier EUR 2,000/mo (single cluster/agent fleet); Enterprise Tier EUR 7,500/mo (multi-plant SLA, audit logs, custom CBF policy authoring).",
        "team_legal": "Hold as a dedicated brand under Aryorithm during pilot validation; legally spin out only after 2 signed design partners or a dedicated AI-safety seed term sheet. Core roles needed post-funding: AI-Agent Security Engineer (MCP/LLM red-teaming) + Enterprise AI GTM Lead. Verify trademark/domain for BoundAI / GuardRail Physics / TRiSMGate.",
        "risks": "Key risks: (1) Crowded general LLM-guardrail market—must stay ruthlessly focused on *physical/cyber-physical* tool-calling agents; (2) Current benchmarks cover 6 structured regimes rather than sprawling live multi-model enterprise red-teaming; (3) FGSM/PGD-10 lowers standalone P50/P100 L3-AE from ~0.844 to ~0.739 (deterministic CBF remains mandatory underneath); (4) Pre-revenue with zero external AI design partners yet.",
        "use_of_funds": "Indicative Dedicated AI-Safety Pre-Seed (EUR 400,000; range EUR 300K-750K, 18-mo runway): 50% (EUR 200K) MCP/agentic SDK engineering & live multi-model red-teaming; 25% (EUR 100K) Design-partner pilots & developer community; 15% (EUR 60K) EU AI Act mapping, legal/IP/trademark & spinout setup; 10% (EUR 40K) GPU/API red-team compute & contingency.",
    },
]

CONDITIONAL_MEMOS: list[dict[str, str]] = [
    {
        "letter": "D",
        "title": "SigPatch / ZeroReboot / HotRune (Item #11 - Track 1 .spkg Hot-Patching)",
        "verdict": "CONDITIONAL - Keep Bundled Inside Aryorithm Today",
        "why_not_now": "Strong engineering (37/37 signed Ed25519/Merkle CO-RE eBPF + 425-720 B panic-elided Rust #![no_std] Wasm3 payloads, live Linux 7.0 verifier, 2.5M libm3.a runs, 100% vs. 0% tamper catch), but pure cloud-native Kubernetes/Linux patching pits a pre-revenue startup directly against heavily funded incumbents (Cilium/Isovalent/Cisco, Sysdig/Falco, TuxCare, Canonical Livepatch).",
        "trigger": "Spin out as a standalone product line ONLY if 3+ non-OT Linux fleet operators specifically request standalone .spkg delivery independent of Blackbox Sentinel or Sovereign SOC.",
        "model": "Currently monetized as an EUR 5-20/node/mo enterprise add-on inside Aryorithm. Key technical prerequisites before standalone scale: Linux 5.10-7.x CO-RE matrix, k-of-n Wasm watchdog hysteresis, ARM64 cross-build, and HSM key-ceremony tooling.",
    },
    {
        "letter": "E",
        "title": "CalibEdge / PlattGuard / DriftProof AI (Item #13 - Paper B v2 TinyML QA)",
        "verdict": "CONDITIONAL - Launch as ProtoProof Upsell Module First",
        "why_not_now": "Genuine scientific novelty (100/100 opset-17 9.4 KB ONNX models, 11 real corpora, ECE cut 3.37x, live Theorem 1 Wald guard rescuing 6/6 rare hai_86ch pillars by +0.3567 mean AUROC, 3.4-3.8 us ORT = 19x-1,012x faster than PCA/OC-SVM/LOF/IsolationForest), yet standalone anomaly-calibration tools often face constrained independent CISO budgets.",
        "trigger": "Spin out separately ONLY if >=5 paying ProtoProof clients or external TinyML teams demand a recurring self-serve calibration/adversarial-testing SaaS independent of protocol parsing.",
        "model": "Phase 1: sell as EUR 1,000-3,000 add-on audit inside ProtoProof (zero extra CAC). Phase 2: Dockerized developer CLI (EUR 99-499/mo). Gaps to close: automated customer CSV connectors, UI, and replacing 69/100 proxy benchmarks with customer field telemetry.",
    },
    {
        "letter": "F",
        "title": "WaveCare / StillSense / ZeroCam Health (Item #14 - Project #4 Wi-Fi CSI)",
        "verdict": "CONDITIONAL - Partner-Triggered Vertical Spinout Only",
        "why_not_now": "Compelling privacy-by-design health story (16.01 ns RAM-only ShmRing with 0.0 MB disk leak, drift FQR 98.24% -> 0.53%, 0.9889 F1, -50.3% fall-impact jerk CBF, WiFi CSI 64 0.9992 mean AUROC), but buyer vertical (senior-living/hospitals), hardware chipset access, and 90-180 day clinical pilots are totally divorced from Aryorithm's core OT/security sales motion.",
        "trigger": "Activate a business plan and pilot spinout ONLY upon securing a signed hospital, senior-living operator, or university health-lab LOI plus a healthcare co-founder or AAL grant.",
        "model": "Per-room software license (EUR 10-35/room/mo) via router/facility partner, positioned initially as non-diagnostic wellness monitoring to minimize MDR/CE regulatory delay.",
    },
]

EXCLUSIONS: list[tuple[str, str, str]] = [
    ("#5 ccsds-guard & #15 OrbitLock", "SKU / Grant / OEM License", "18-36 mo. aerospace cycles, ITAR/EU dual-use export controls, and missing flight-heritage hardware."),
    ("#6 net-guard & #16 SliceGuard", "SKU / Carrier OEM License", "12-24 mo. carrier RFPs and missing physical SmartNIC/DPU (BlueField-3/IPU) line-rate testbed."),
    ("#7 motion-guard & #17 CobotBarrier", "SKU / Robotics OEM License", "Physical human-safety liability requiring ISO 10218/15066, ISO 26262, or IEC 62304 certification & HIL rigs."),
    ("#8 vision-guard", "SKU / SDK Module", "Fragmented camera features lacking real domain EUV/surgical imagery; RTSP/GVCP routed to ProtoProof."),
    ("#9 Sentinel-50-CPS & qual-v3", "Open CC-BY-4.0 Asset", "Open 50-capture benchmark has zero standalone recurring revenue; high value strictly as trust/citation magnet."),
    ("#18 TwinQual / CyberActuary", "Grant / Consulting Unit", "Bespoke RK4 digital-twin & insurer advisory services—non-repeatable consulting, not VC SaaS; P16 lacks claims data."),
    ("#19 Extreme-Physics P05-P99", "Academic / Patent Backlog", "No physical fusion, nuclear, EUV, BSL-4, quantum, or L4 prover rigs locally; pitching as startup harms credibility."),
]


def render_fin_table_md(title: str, data: dict[str, list[dict[str, Any]]], kind: str) -> list[str]:
    lines = [f"#### {title} *(Illustrative Pre-Revenue Planning Assumptions - Not Audited Forecasts)*", ""]
    if kind == "aryo":
        lines.append("| Scenario | Year | Audits | Ret. Qtrs | Pilots | OT Sites | SOC | Est. Revenue | Est. OpEx | Net (EBIT) |")
        lines.append("| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
        for sc, rows in data.items():
            for r in rows:
                lines.append(
                    f"| {sc} | {r['yr']} | {r['audits']} | {r['ret_qtrs']} | {r['pilots']} | {r['ot_sites']} | {r['soc_clusters']} | {eur(r['rev'])} | {eur(r['opex'])} | {eur(r['ebit'])} |"
                )
    elif kind == "proto":
        lines.append("| Scenario | Year | Rapid | CRA Pack | Ret. Qtrs | Calib. | Est. Revenue | Est. OpEx | Net (EBIT) |")
        lines.append("| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
        for sc, rows in data.items():
            for r in rows:
                lines.append(
                    f"| {sc} | {r['yr']} | {r['rapid']} | {r['cra']} | {r['ret_qtrs']} | {r['calib']} | {eur(r['rev'])} | {eur(r['opex'])} | {eur(r['ebit'])} |"
                )
    else:
        lines.append("| Scenario | Year | Pilots | Team-Mos | Ent-Mos | Est. Revenue | Est. OpEx | Net (EBIT) |")
        lines.append("| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |")
        for sc, rows in data.items():
            for r in rows:
                lines.append(
                    f"| {sc} | {r['yr']} | {r['pilots']} | {r['team_mo']} | {r['ent_mo']} | {eur(r['rev'])} | {eur(r['opex'])} | {eur(r['ebit'])} |"
                )
    lines.append("")
    return lines


def render_fin_table_tex(title: str, data: dict[str, list[dict[str, Any]]], kind: str) -> str:
    if kind == "aryo":
        hdr = r"\textbf{Scenario} & \textbf{Yr} & \textbf{Aud.} & \textbf{Ret.Q} & \textbf{Pil.} & \textbf{OT} & \textbf{SOC} & \textbf{Est.\ Rev.} & \textbf{Est.\ OpEx} & \textbf{Net (EBIT)} \\"
        cols = "@{}l c r r r r r r r r@{}"
        body = "\n".join(
            f"{sc} & {r['yr']} & {r['audits']} & {r['ret_qtrs']} & {r['pilots']} & {r['ot_sites']} & {r['soc_clusters']} & {eur(r['rev'])} & {eur(r['opex'])} & {eur(r['ebit'])} \\\\"
            for sc, rows in data.items() for r in rows
        )
    elif kind == "proto":
        hdr = r"\textbf{Scenario} & \textbf{Yr} & \textbf{Rapid} & \textbf{CRA} & \textbf{Ret.Q} & \textbf{Calib.} & \textbf{Est.\ Rev.} & \textbf{Est.\ OpEx} & \textbf{Net (EBIT)} \\"
        cols = "@{}l c r r r r r r r@{}"
        body = "\n".join(
            f"{sc} & {r['yr']} & {r['rapid']} & {r['cra']} & {r['ret_qtrs']} & {r['calib']} & {eur(r['rev'])} & {eur(r['opex'])} & {eur(r['ebit'])} \\\\"
            for sc, rows in data.items() for r in rows
        )
    else:
        hdr = r"\textbf{Scenario} & \textbf{Yr} & \textbf{Pilots} & \textbf{Team-Mo} & \textbf{Ent-Mo} & \textbf{Est.\ Rev.} & \textbf{Est.\ OpEx} & \textbf{Net (EBIT)} \\"
        cols = "@{}l c r r r r r r@{}"
        body = "\n".join(
            f"{sc} & {r['yr']} & {r['pilots']} & {r['team_mo']} & {r['ent_mo']} & {eur(r['rev'])} & {eur(r['opex'])} & {eur(r['ebit'])} \\\\"
            for sc, rows in data.items() for r in rows
        )
    return (
        f"\\begin{{table}}[!htbp]\\centering\\caption{{{tex_esc(title)} (Illustrative Pre-Revenue Assumptions --- Not Audited Forecasts).}}\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{{cols}}}\\toprule\n{hdr}\\midrule\n{body}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n"
    )


def main() -> int:
    aryo_fin = compute_aryorithm_financials()
    proto_fin = compute_protoproof_financials()
    bound_fin = compute_boundai_financials()
    fin_map = {
        "A": ("Aryorithm 3-Year Illustrative Financial Model", aryo_fin, "aryo"),
        "B": ("ProtoProof 3-Year Illustrative Standalone Model", proto_fin, "proto"),
        "C": ("BoundAI 3-Year Illustrative Spinout Model", bound_fin, "bound"),
    }

    md_lines = [
        "# Aryorithm / Blackbox Sentinel - Consolidated Business Plans & Financial Assumptions",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Preprints:** `ssrn.7753821` | `zenodo.23598779` | **Dataset:** `Sentinel-50-CPS v1.0.0`",
        "",
        "> **Strict Financial & Engineering Honesty Notice:** The company is currently **pre-revenue** with zero audited paid invoices logged yet. Every revenue, pricing, OpEx, and break-even number below is an **illustrative bottom-up planning assumption** (computed deterministically in Python)—NOT historical performance or guaranteed forecasts. No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean 4) exist locally. Verify trademarks/domains and replace `[TO BE VERIFIED & INSERTED BY FOUNDER]` fields before external distribution.",
        "",
        "## Executive Portfolio Structure",
        "- **Full Business Plans (YES):** Plan A (`Aryorithm - Blackbox Sentinel`), Plan B (`ProtoProof / FuzzForge OT`), Plan C (`BoundAI / GuardRail Physics`).",
        "- **Conditional Memos (Trigger-Gated):** Memo D (`SigPatch`), Memo E (`CalibEdge`), Memo F (`WaveCare`).",
        "- **Excluded From Standalone Plans:** Items `#5-#9` (incl. `Sentinel-50-CPS`) and `#15-#19` (incl. `TwinQual` and `P05-P99`).",
        "",
        "---",
        "",
    ]

    tex_parts = [
        r"""\documentclass[9.5pt,letterpaper]{article}
\usepackage[top=0.55in,bottom=0.55in,left=0.58in,right=0.58in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url,enumitem}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt}
\setlength{\intextsep}{6pt}
\setlength{\textfloatsep}{7pt}
\renewcommand{\arraystretch}{1.14}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[3pt]
\large Consolidated Business Plans, Conditional Spinout Memos \& Financial Assumptions\\[2pt]
\normalsize\normalfont Plans A--C (Full 12-Section Plans) $\cdot$ Memos D--F (Conditional) $\cdot$ Exclusion Schedule}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Strict Financial \& Engineering Honesty Notice.} The ecosystem is currently \textbf{pre-revenue} with zero audited paid invoices logged to date. All revenue, pricing, OpEx, and break-even figures in this document are \textbf{illustrative bottom-up planning assumptions} computed deterministically in Python---not historical results or guaranteed forecasts. Local VMware verification contains no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean~4). Verify trademarks/domains and replace \nolinkurl{[TO BE VERIFIED]} placeholders before external filing.

\tableofcontents
\clearpage
"""
    ]

    # Full 12-section Business Plans A, B, C
    for p in PLANS:
        L = p["letter"]
        ftitle, fdata, fkind = fin_map[L]
        md_lines.extend([
            f"## Plan {L}: {p['title']}",
            f"**Tier:** {p['tier']} | **Verdict:** `{p['verdict']}`  ",
            f"**Scope Included:** {p['includes']}",
            "",
            f"### {L}.1 Executive Summary\n{p['exec_summary']}\n",
            f"### {L}.2 Problem Statement\n{p['problem']}\n",
            f"### {L}.3 Solution Architecture\n{p['solution']}\n",
            f"### {L}.4 Target Market & Regulatory Drivers\n{p['market']}\n",
            f"### {L}.5 Competitive Landscape & Differentiator\n{p['competition']}\n",
            f"### {L}.6 Verified Product & Empirical Baseline\n{p['product_tech']}\n",
            f"### {L}.7 Go-to-Market Strategy & Pilot Motion\n{p['gtm']}\n",
            f"### {L}.8 Operations, Packaging & Delivery\n{p['operations']}\n",
            f"### {L}.9 Pricing & Monetization Model\n{p['pricing_summary']}\n",
            f"### {L}.10 Team, Legal Structure & Governance\n{p['team_legal']}\n",
            f"### {L}.11 Risk Register & Honest Boundaries\n{p['risks']}\n",
            f"### {L}.12 Use of Funds & 3-Year Illustrative Financials\n{p['use_of_funds']}\n",
        ])
        md_lines.extend(render_fin_table_md(ftitle, fdata, fkind))
        md_lines.extend(["---", ""])

        sections = [
            ("Executive Summary", p["exec_summary"]),
            ("Problem Statement", p["problem"]),
            ("Solution Architecture", p["solution"]),
            ("Target Market \\& Regulatory Drivers", p["market"]),
            ("Competitive Landscape \\& Differentiator", p["competition"]),
            ("Verified Product \\& Empirical Baseline", p["product_tech"]),
            ("Go-to-Market Strategy \\& Pilot Motion", p["gtm"]),
            ("Operations, Packaging \\& Delivery", p["operations"]),
            ("Pricing \\& Monetization Model", p["pricing_summary"]),
            ("Team, Legal Structure \\& Governance", p["team_legal"]),
            ("Risk Register \\& Honest Boundaries", p["risks"]),
            ("Use of Funds \\& 3-Year Illustrative Financials", p["use_of_funds"]),
        ]
        tex_parts.append(
            f"\\section{{Plan {L}: {tex_esc(p['title'])}}}\n"
            f"{{\\footnotesize\\textbf{{Tier:}} {tex_esc(p['tier'])} $\\cdot$ \\textbf{{Verdict:}} {tex_esc(p['verdict'])}\\\\\n"
            f"\\textbf{{Scope Included:}} {tex_esc(p['includes'])}}}\\vspace{{3pt}}\\hrule\\vspace{{3pt}}\n"
        )
        for snum, (stitle, sbody) in enumerate(sections, start=1):
            tex_parts.append(f"\\subsection{{{L}.{snum} {stitle}}}\n{{\\small {tex_esc(sbody)}}}\n")
        tex_parts.append(render_fin_table_tex(ftitle, fdata, fkind))
        tex_parts.append("\\clearpage\n")

    # Section 4: Conditional Spinout Memos D-F
    md_lines.append("## Conditional Spinout Memos (Trigger-Gated - Hold Full Business Plan)")
    md_lines.append("")
    tex_parts.append("\\section{Conditional Spinout Memos (Trigger-Gated)}\n")
    for m in CONDITIONAL_MEMOS:
        md_lines.extend([
            f"### Memo {m['letter']}: {m['title']}",
            f"**Verdict:** `{m['verdict']}`",
            f"- **Why Not Standalone Today:** {m['why_not_now']}",
            f"- **Spinout Trigger Gate:** {m['trigger']}",
            f"- **Current Commercial Treatment:** {m['model']}",
            "",
        ])
        tex_parts.append(
            f"\\subsection{{Memo {m['letter']}: {tex_esc(m['title'])}}}\n"
            f"{{\\small\\textbf{{Verdict:}} {tex_esc(m['verdict'])}\n"
            f"\\begin{{itemize}}[leftmargin=12pt,itemsep=1.5pt,topsep=2pt]\n"
            f"  \\item \\textbf{{Why Not Standalone Today:}} {tex_esc(m['why_not_now'])}\n"
            f"  \\item \\textbf{{Spinout Trigger Gate:}} {tex_esc(m['trigger'])}\n"
            f"  \\item \\textbf{{Current Commercial Treatment:}} {tex_esc(m['model'])}\n"
            f"\\end{{itemize}}}}\n"
        )

    # Section 5: Explicit Exclusion Schedule
    md_lines.extend([
        "---",
        "",
        "## Explicit Exclusion Schedule (Items NOT Given Standalone Business Plans)",
        "",
        "| Item(s) | Proper Classification | Why Excluded From Standalone Business Plans |",
        "| :--- | :--- | :--- |",
    ])
    for item_s, cls_s, why_s in EXCLUSIONS:
        md_lines.append(f"| {item_s} | {cls_s} | {why_s} |")
    md_lines.append("")

    ex_rows = "\n".join(
        f"{tex_esc(a)} & {tex_esc(b)} & {tex_esc(c)} \\\\"
        for a, b, c in EXCLUSIONS
    )
    tex_parts.append(
        "\\section{Explicit Exclusion Schedule (Non-Standalone Assets \\& SKUs)}\n"
        "{\\footnotesize\\begin{longtable}{@{}L{4.2cm} L{3.4cm} L{10.0cm}@{}}\\toprule\n"
        "\\textbf{Item(s)} & \\textbf{Proper Classification} & \\textbf{Why Excluded From Standalone Business Plans} \\\\\n"
        "\\midrule\\endhead\\bottomrule\\endfoot\n"
        + ex_rows + "\n\\end{longtable}}\n"
    )

    # Section 6: Verification Checklist Before Sending Externally
    chk_items = [
        "Confirm whether placeholder co-founder names & Amsterdam Science Park address in nl_facilitator_pitch_onepager.md represent signed, committed parties before RVO/KvK/EU filing (EU Digital Europe deadline noted: January 14, 2027).",
        "Verify trademark registries and .com/.io domain availability before registering ProtoProof, BoundAI, SigPatch, CalibEdge, or WaveCare.",
        "Insert real Eurostat/NIS2 country-level buyer counts inside market-sizing sections rather than unverified top-down estimates.",
        "Replace illustrative pricing & YoY planning volumes with actual signed pilot quotes after the first 3-5 commercial conversations.",
        "Keep mutual NDA and explicit L2/L3 vs. L4 assurance clauses inside every ProtoProof and shadow-pilot SOW.",
    ]
    md_lines.extend(["---", "", "## External-Submission Verification Checklist"])
    for c in chk_items:
        md_lines.append(f"- [ ] {c}")
    md_lines.append("")

    tex_parts.append("\\section{External-Submission Verification Checklist}\n{\\small\\begin{enumerate}[leftmargin=14pt,itemsep=2pt]\n")
    for c in chk_items:
        tex_parts.append(f"  \\item {tex_esc(c)}\n")
    tex_parts.append("\\end{enumerate}}\n\\end{document}\n")

    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    OUT_TEX.write_text("".join(tex_parts), encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = OUT_PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=ROOT, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=ROOT, capture_output=True, text=True, errors="replace", check=False)

    log_p = OUT_PDF.with_suffix(".log")
    log_txt = log_p.read_text(errors="replace") if log_p.exists() else ""
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    ov = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    missing = []
    if OUT_PDF.exists():
        pi = subprocess.run(["pdfinfo", str(OUT_PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(OUT_PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)
        for mk in ("Plan A:", "Plan B:", "Plan C:", "Memo D:", "Memo E:", "Memo F:", "Exclusion Schedule"):
            if mk not in pt.stdout:
                missing.append(mk)

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks and not missing
    print(
        f"=== CONSOLIDATED BUSINESS PLANS: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
        f"pages={pages} pdf={kb:.1f}KB md={md_kb:.1f}KB overfull>10pt={len(ov)} "
        f"(max={max(ov) if ov else 0.0:.1f}pt) errs={len(errs)} blanks={blanks} missing={missing} ==="
    )
    if errs:
        print("    ERRS:", errs[:5])
    print(f"    PDF: {OUT_PDF}")
    print(f"    MD : {OUT_MD}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
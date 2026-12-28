#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_all_19_full_business_plans.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Generates ONE single pure black-and-white paper-grade PDF (~120-150 pp.) AND
# ONE single Markdown file containing FULL 14-section institutional Business
# Plans for ALL 19 ecosystem entries (#1-#19), with Python-verified 3-year
# illustrative pre-revenue financials, unit economics, compliance matrices,
# competitive tables, 24-month roadmaps, and 6-row risk registers.
# Zero colors, zero boxes, zero plots, zero fabricated traction/customers.
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
OUT_TEX = ROOT / "all_19_full_business_plans_2026_12_28.tex"
OUT_PDF = ROOT / "all_19_full_business_plans_2026_12_28.pdf"
OUT_MD = ROOT / "all_19_full_business_plans_2026_12_28.md"


def tex_esc(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for ch, rep in [
        ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
        ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
    ]:
        s = s.replace(ch, rep)
    return s


def eur(v: float) -> str:
    return f"EUR {int(round(v)):,}"


# ---------------------------------------------------------------------------
# Complete 19-Entity Verified Knowledge Base (Dec 26-28, 2026)
# ---------------------------------------------------------------------------
ENTITIES: list[dict[str, Any]] = [
    {
        "id": 1, "name": "Aryorithm (Parent Holding Entity)", "tier": "Tier S",
        "verdict": "YES - Sole Parent Legal Entity", "model_kind": "parent",
        "tagline": "Unified sovereign cyber-physical defense IP, platforms, and spinout holding company",
        "mandate": "Serve as the single incorporated legal entity owning all Blackbox Sentinel IP, executing pilot contracts, filing dual-use/EU grants, and incubating focused commercial product brands without premature corporate fragmentation.",
        "problem": "Fragmenting 15 interconnected C++20/eBPF/AI repositories across multiple premature legal entities splits IP ownership, triples accounting and regulatory compliance costs, weakens grant-committee scoring, and delays enterprise procurement.",
        "cost_inaction": "Missed EU Digital Europe / NATO DIANA deadlines, diluted founder bandwidth across legal admin, and stalled procurement when CISOs demand one accountable counterparty with clean IP chain-of-title.",
        "arch": "Three-plane spine under one C ABI (sentinel_plugin_get_descriptor): Plane 1 (Linux eBPF/XDP + BPF-LSM + signed ARYOSPKG .spkg); Plane 2 (5 flagship C++20 .so dissectors + 100 compile-time century.hpp pillars + zero-heap CBFs); Plane 3 (100 opset-17 9.4 KB ONNX models + offline INF-03 INT4 SLM + tamper-evident .slab CAS vaults).",
        "proof1": "15 compiled C++20/eBPF/AI repositories; 92 active CTests (100% passing: 84 core + 2 Track 1 + 6 Paper C); 90/90 clean Docker scenarios; 62 CLI recipes installed in /usr/local/bin/aryo.",
        "proof2": "10 seven-venue academic suites (70 official-template PDFs; Track 1, Paper B v2, and Paper C v2 all 7/7 PASS at 0.0pt overfull); 7 Elsevier submission triads; 6 M.Sc. thesis monographs (576 pp.) + 14-slide defense deck.",
        "lineage": "SSRN 10.2139/ssrn.7753821; CERN/Zenodo 10.5281/zenodo.23598779; Sentinel-50-CPS v1.0.0 (CC-BY-4.0); qual-v3 (50/50 PASS); Master Papers Table (4 pp.) & Master Startup Dossier (7 pp.).",
        "buyer": "EU/national utilities, regulated banks, defense contractors, hardware OEMs, and dual-use/academic grant agencies.",
        "champion": "VP Engineering / CISO / Plant Security Lead", "evaluator": "Principal Linux/OT/Embedded Security Architect",
        "economic": "Managing Director / Procurement / Grant Panel", "blocker": "Legal/NDA review, inline-risk conservatism, pre-revenue status",
        "regs": [("EU CRA", "Signed update & fuzz-testing readiness", "Track 1 .spkg + Paper C CTest ledgers"),
                 ("EU NIS2", "Active resilience & immutable incident logs", ".slab tamper-evident vault + SOC mapping"),
                 ("IEC 62443", "Zone/conduit enforcement & SDL-4 testing", "ics-guard + ProtoProof JSON reports"),
                 ("EU AI Act Art. 15", "Robustness, calibration & safety clamping", "Paper B v2 ECE/Thm. 1 + BoundAI CBF")],
        "comp": [("Claroty / Nozomi / Dragos", "High (asset discovery)", "Rarely inline physics", "Cloud/hybrid", "High license"),
                 ("Splunk / QRadar", "SIEM maturity", "No OT CBF/eBPF", "Heavy/cloud-first", "Very high TCO"),
                 ("Falco / Tetragon", "Strong K8s eBPF", "Async W+X (100% surv.)", "No OT/SLM", "Open-core/ent."),
                 ("ForAllSecure / Defensics", "Mature fuzzing", "No inline OT defense", "N/A", "High annual fee"),
                 ("Aryorithm (Parent Stack)", "10 suites / 92 CTests", "Yes (ns CBF + sync LSM)", "Zero cloud egress", "Lean software")],
        "gtm": "Dual Wave-1 wedge: Offer B (ProtoProof 5-14 day pure-software parser audit, EUR 1.5K-3.5K) for immediate cash velocity + Offer A (14-30 day passive read-only TAP/SPAN OT/SOC shadow pilot, EUR 2.5K-5K) converting to annual licenses.",
        "ops": "Strict CMake/CTest engineering; zero-symlink sentinel-fs storage decoupling; Debian (.deb) packaging; mutual NDA before every engagement; remote-first EU deployment; resumable offline asset downloader (15/15 --verify-only PASS).",
        "pricing": [("ProtoProof Audit (avg)", "EUR 2,500", "Fixed fee (5-14 d)", "OEM firmware/QA teams"),
                    ("ProtoProof CI Retainer", "EUR 5,000/qtr", "Recurring quarterly", "Multi-parser fleet"),
                    ("OT/SOC Shadow Pilot", "EUR 3,500 avg", "One-time 14-30 d POC", "Utilities, water, plants"),
                    ("Edge OT Guard (ics-guard)", "EUR 6,000/yr", "Annual / site (3K-15K)", "Substations, factories"),
                    ("Sovereign SOC Cluster", "EUR 25,000/yr", "Annual / cluster (15K-60K)", "Defense, banking, energy")],
        "unit_price": 6000, "cogs_pct": 0.14, "y1_opex": 135000, "y2_opex": 290000, "y3_opex": 520000,
        "rev_base": (82000, 271000, 623000), "uof_target": 350000,
        "uof_split": [("R&D & Physical HIL/TPM Lab", 0.45, "TPM 2.0 IPCs, S7/Modbus PLC bench, ARM64 boards, kernel 5.15-7.x CI"),
                      ("EU Pilots, Sales & Compliance", 0.30, "Outbound, shadow-pilot delivery, CRA/NIS2 pre-audit packaging"),
                      ("Legal, Incorporation & IP", 0.15, "OU/Oy/BV/Corp setup, trademark/domain clearance, NDA/DPA"),
                      ("Cloud Compute & Contingency", 0.10, "Xeon AMX/GPU benchmark credits & 10% buffer")],
        "hires": "M1-6: Founder + part-time OT outbound & legal counsel. M6-12: (1) EU OT Sales Engineer, (2) Embedded Linux/HIL QA Engineer. M12-18: (3) CRA/IEC 62443 Compliance Lead.",
        "roadmap": [("Q1 (M1-M3)", "Incorporate entity; submit EU Digital Europe (Jan 14, 2027), Intel Liftoff & visa pack", "Entity ID + 2-3 ProtoProof audits + 2 LoRs"),
                    ("Q2 (M4-M6)", "Acquire S7/Modbus PLC + TPM 2.0 IPC; run Directive #1 & #10 (4-VM HA)", "2-3 passive OT/SOC shadow pilots complete"),
                    ("Q3-Q4 (M7-M12)", "Convert pilots to annual ARR; package self-serve ProtoProof CI; Sentinel-78-CPS", "EUR 80K-150K annualized run-rate target"),
                    ("Y2 H1-H2", "Expand partner integrator channel; evaluate BoundAI separate VC spinout", "3-7 SOC clusters + 10-18 OT sites (Base)")],
        "risks": [("Pre-revenue / slow sales", "High / High", "No audited paid invoices logged yet", "Lead with EUR 1.5K-3.5K fast-turnaround ProtoProof audits"),
                  ("Founder bandwidth", "High / Med", "Single core architect across 15 repos", "Freeze non-core SKUs (#5-#8, #15-#19); focus on 2 wedges"),
                  ("Missing physical HW", "Med / High", "No local TPM 2.0, DPU, TDX, or PLC rig", "State honestly; fund HIL bench from pre-seed/pilot cash"),
                  ("L4 solver absence", "Low / Med", "Z3/dReal/Lean 4 absent locally", "Frame strictly as L1-L3 engineering assurance"),
                  ("Placeholder draft bios", "Med / High", "Unverified names/address in legacy NL draft", "Replace with signed committed facts before external filing"),
                  ("Incumbent lock-in", "Med / Med", "Claroty/Splunk entrenched in large firms", "Target mid-market SMBs & air-gapped sovereignty niches")],
        "artifact": "startup_portfolio_2026_12_28/ + direction6_launch_kit/ + blackbox-sentinel/",
    },
    {
        "id": 2, "name": "Blackbox Sentinel (Core Runtime & aryo CLI)", "tier": "Tier S",
        "verdict": "YES - Flagship Product Suite (inside Aryorithm)", "model_kind": "product",
        "tagline": "Driver-level eBPF/XDP packet drops, synchronous W+X SIGKILL, and CBF runtime defense",
        "mandate": "Deliver the core sovereign Linux runtime protecting edge IPCs and critical servers from network floods, memory exploits, and unsafe control-plane actions without reboots or cloud dependencies.",
        "problem": "Userspace detection daemons (Auditd, Falco, Tetragon) consume ring-buffer events asynchronously after code executes—losing the race against fileless shellcode and high-rate packet floods.",
        "cost_inaction": "Host takeover before alert dispatch, lateral movement across OT gateways, multi-hour downtime for emergency kernel patching, and uncontrolled escalation into physical equipment.",
        "arch": "Core host binaries (blackbox-essential, blackbox-sentinel, sentinel-nexus gRPC :50051, sentinel-shamir-vault), 62 recipes in /usr/local/bin/aryo, Linux 7.0+ active bpf LSM + 7.08 MB BTF, loading 5 flagship .so plugins.",
        "proof1": "43.4 ns/pkt in-kernel eBPF/XDP drop (1,024x faster than Suricata); 100.0% synchronous W+X SIGKILL (0.0% exploit survival vs. 100.0% on CNCF Falco & Cilium Tetragon, Project #1).",
        "proof2": "blackbox-sentinel 6/6 CTest (0.33s, 30/30 plugins + 34 modules, TestModulesHardened 127/127); sentinel-century-pillars 8/8 CTest (24/24 RK4 twins, 2M zero-heap soaks); Scenario 05 3/3 quorum live.",
        "lineage": "Project #1 (same_machine_kernel_ebpf_benchmark_papers/, 7 PDFs, Tier S); BETH 1.14M rows, 120k XDP flood, 500k vault events; SSRN 7753821; Zenodo 23598779.",
        "buyer": "OT infrastructure architects, defense Linux integrators, sovereign cloud operators, and critical-facility sysadmins.",
        "champion": "Lead Linux Security Engineer / OT Architect", "evaluator": "Kernel/SRE Engineer verifying BPF-LSM overhead",
        "economic": "Head of IT/OT Infrastructure / CISO", "blocker": "Legacy pre-5.15 kernels; fear of kernel-hook false kills",
        "regs": [("EU NIS2", "Continuous host resilience & rapid containment", "BPF-LSM synchronous denial + event log"),
                 ("IEC 62443-3-3", "Host hardening & least-privilege execution", "W+X enforcement + signed .spkg policies"),
                 ("EU CRA", "Runtime exploit mitigation & signed updates", "12/12 CO-RE eBPF verified on Linux 7.0"),
                 ("Internal Hardening", "CWE-22 path confinement & auth controls", "sentinel-nexus 4/4 CWE-22 403 verified")],
        "comp": [("CNCF Falco", "Rich K8s rules", "Async ring buffer (100% surv.)", "No XDP/CBF", "OSS + Sysdig Ent."),
                 ("Cilium Tetragon", "Strong eBPF tracing", "Async/limited W+X", "No OT dissector", "OSS + Cisco/Iso."),
                 ("CrowdStrike Falcon", "Broad EDR brand", "Cloud-dependent telemetry", "No OT CBF", "High per-seat SaaS"),
                 ("iptables / nftables", "Kernel L3/L4 filter", "No semantic/W+X", "No plugin ABI", "Built-in OSS"),
                 ("Blackbox Sentinel", "Sync BPF-LSM + XDP", "0.0% W+X survival", "43.4 ns + CBF", "Lean C++20 sub.")],
        "gtm": "14-day side-by-side virtual-appliance test replaying fileless W+X PoC and 120k flood against customer's current Falco/Suricata stack; convert directly to annual per-site/node subscription.",
        "ops": "Packaged Debian/Linux daemon with CO-RE eBPF objects, systemd units, strict API/ABI/SONAME stability, and 62 aryo CLI recipes. Dry-run/audit mode precedes blocking mode.",
        "pricing": [("Shadow / Audit POC", "EUR 2,500", "14-30 day trial", "Up to 5 Linux edge hosts"),
                    ("Site Runtime License", "EUR 3,000/yr", "Annual (up to 10 nodes)", "Industrial plants / edge"),
                    ("Fleet Node Tier", "EUR 180/node/yr", "Volume (>50 nodes)", "Telco / distributed infra")],
        "unit_price": 3000, "cogs_pct": 0.12, "y1_opex": 65000, "y2_opex": 140000, "y3_opex": 240000,
        "rev_base": (24500, 108000, 290000), "uof_target": 180000,
        "uof_split": [("Multi-Kernel CO-RE CI (5.15-7.x)", 0.40, "Prevent kernel mismatch regressions across Ubuntu/Debian/RHEL"),
                      ("HttpServer.cpp & Fleet Agent Hardening", 0.25, "Complete Directive #1 & automated enrollment"),
                      ("Customer POC & OT Integrator Enablement", 0.25, "On-site/remote benchmark kits & playbooks"),
                      ("Legal, Packaging & Contingency", 0.10, "Code-signing certs, .deb/.rpm builds")],
        "hires": "Shared Aryorithm team + 1 dedicated Linux Kernel/eBPF Engineer (CO-RE portability & XDP NIC testing).",
        "roadmap": [("Q1 (M1-M3)", "Resolve HttpServer.cpp warnings (Directive #1); build kernel 5.15/6.1/6.8 CI", "0 regressions across 4 LTS kernels"),
                    ("Q2 (M4-M6)", "Add safe dry-run hysteresis mode for W+X; run 2 customer side-by-side POCs", "2 signed pilot reports"),
                    ("Q3-Q4 (M7-M12)", "Ship automated .spkg fleet rollouts + RPM packaging; convert pilots", "8-15 licensed edge sites (Base)"),
                    ("Y2 H1-H2", "Physical TPM 2.0 + ARM64 board support with OEM IPC partners", "40+ sites / 200+ managed nodes")],
        "risks": [("Old plant kernels (<5.15)", "High / High", "BPF-LSM absent on legacy CentOS/Ubuntu 18.04", "Offer userspace/Wasm3 fallback mode"),
                  ("False-positive SIGKILL", "Med / High", "Could disrupt JIT runtimes if uncalibrated", "Mandatory dry-run allow-listing during pilot"),
                  ("Cloud EDR incumbents", "High / Med", "Deep enterprise contracts & SOC teams", "Target air-gapped & OT Linux niches first"),
                  ("No physical DPU/XDP NIC", "Med / Med", "Benchmarked on VMware vNIC only", "Validate on Intel X710/E810 hardware in Q2"),
                  ("Solo maintenance load", "Med / Med", "Core daemon + CLI + gRPC plane", "Hire Linux kernel engineer post-pilot"),
                  ("Key management", "Low / High", "Developer key mode 0600 on disk", "Integrate HSM / PKCS#11 signing ceremony")],
        "artifact": "blackbox-sentinel/ + sentinel-stack/ + same_machine_kernel_ebpf_benchmark_papers/",
    },
    {
        "id": 3, "name": "Sovereign Air-Gapped SOC (sentinel-soc-enterprise)", "tier": "Tier S",
        "verdict": "YES - Primary Enterprise Revenue Line (inside Aryorithm)", "model_kind": "product",
        "tagline": "Zero-cloud-egress on-premises SIEM, tamper-evident .slab vault, and offline INT4 SLM",
        "mandate": "Provide regulated enterprises, utilities, banks, and defense sites with a turnkey, self-contained SOC cluster and offline AI triage assistant operating with $0.00 cloud egress.",
        "problem": "Cloud SIEMs and external LLM copilots violate air-gap, secrecy, banking, and data-residency rules; legacy on-prem SIEMs (Splunk/QRadar) impose crushing cost and multi-GB operational bloat while burying analysts in raw alerts.",
        "cost_inaction": "Non-compliance with EU NIS2/sovereignty mandates, data-leakage risk via third-party AI APIs, severe analyst alert fatigue (24,000+ raw events/day), and slow incident response.",
        "arch": "Zero-symlink sentinel-fs layout (~/.sentinel/models/registry/ 189 MB SHA-256 CAS + ir_registry/ 894 MB OpenVINO IR incl. copilot_slm_int4_ov/); Qt6 Studio UI; PKI/RBAC; Canary rule promotion/rollback; 5-Guard Hub; offline OpenVINO GenAI bridge.",
        "proof1": "9/9 CTest PASS (3.51s, Dec 26, zero symlinks): mTLS, .slab tamper, AST criteria, OpenVINO 7.32-8.06 us, 5-Guard Hub 0.041-1.569 us, 2,000x compression, 0.00% UPAR, Qt6 boot, PKI/RBAC.",
        "proof2": "INF-03 Qwen2.5-1.5B-Instruct-int4-ov (909,864,660 B, SHA-256 c06a0c73...): 1.45s cold load, 113.7 ms/tok (~8.8 tok/s CPU-only, no GPU); Project #6: 4,009.8x alert compression (24,059->6) & 4.39 us synchronous SOAR (110x faster than Wazuh).",
        "lineage": "journal_sentinel_sovereign_soc/ (Triad 1, refreshed Dec 26: 9+1+2 pp.); same_machine_soc_siem_benchmark_papers/ (7 PDFs, Loghub BGL 4.75M, HDFS v1 11.18M, 24k Suricata alerts); PRODUCT_REPORT.md.",
        "buyer": "Defense ministries, central banks, energy/water operators, healthcare systems, and sovereign government agencies.",
        "champion": "SOC Manager / Head of SecOps", "evaluator": "Lead SIEM Engineer / Infrastructure Architect",
        "economic": "CISO / CIO / Public-Sector Procurement", "blocker": "Multi-VM HA proof needed; 6-12 mo. SIEM tender cycle",
        "regs": [("EU NIS2", "72-hr incident reporting & audit preservation", "Compressed kill-chain tickets + .slab vault"),
                 ("GDPR / Secrecy", "Zero PII/log egress outside jurisdiction", "XINFER_OFFLINE=1, $0.00 cloud egress"),
                 ("IEC 62443", "Tamper-evident security event logging", "1-byte .slab tamper caught 50/50"),
                 ("Internal Mapping", "6-framework compliance checklist scoring", "100.0% internal control-mapping tests")],
        "comp": [("Splunk Enterprise", "Industry standard", "Very high GB/day cost", "Cloud AI upsell", "Multi-GB RAM"),
                 ("IBM QRadar", "Strong legacy base", "Complex ops & cost", "No offline 1.5B SLM", "Heavy appliances"),
                 ("Elastic On-Prem", "Flexible OSS core", "Slow tuning/SOAR", "DIY AI privacy", "High cluster RAM"),
                 ("Wazuh", "Free OSS adoption", "110x slower SOAR", "No CBF / .slab CAS", "Moderate RAM"),
                 ("Sentinel Sovereign SOC", "9/9 CTest + SLM", "4.39 us SOAR + .slab", "100% air-gapped", "Lean CPU-only")],
        "gtm": "30-day offline OVA/VMware evaluation ingesting customer's historical PCAP/Suricata logs (zero live-network risk). Expand base SOC cluster license with edge ics-guard agents and signed .spkg update feeds.",
        "ops": "Turnkey Debian .deb / OVA deployment keeping /opt/sentinel-soc/models/ir_registry clean; resumable IPv4 offline asset bundle (15/15 --verify-only PASS, bypassing hf-xet hangs).",
        "pricing": [("Air-Gapped POC (30 d)", "EUR 5,000", "One-time fixed fee", "Single-cluster historical/SPAN test"),
                    ("Standard SOC Cluster", "EUR 25,000/yr", "Annual subscription", "Mid-market bank/utility/hospital"),
                    ("Enterprise HA Cluster", "EUR 55,000/yr", "Annual + SLA", "Multi-site defense/national grid")],
        "unit_price": 25000, "cogs_pct": 0.16, "y1_opex": 110000, "y2_opex": 230000, "y3_opex": 410000,
        "rev_base": (35000, 125000, 315000), "uof_target": 260000,
        "uof_split": [("4-VM HA Cluster Rollout (Directive #10)", 0.35, "Active-passive failover, quorum recovery, load soak"),
                      ("Qt6 Studio UI & RBAC Enterprise Polish", 0.25, "Dashboard exports, PDF compliance reports, SSO/LDAP"),
                      ("GPU Optional SLM Tier & Connectors", 0.20, "Syslog/CEF/LEEF/STIX/TAXII ingestion adapters"),
                      ("Public-Sector Sales & POC Delivery", 0.20, "Tender packs, pilot engineers, security audits")],
        "hires": "SOC Implementation Engineer + Enterprise SecOps Account Executive (EU regulated markets) + Qt6/UI developer.",
        "roadmap": [("Q1 (M1-M3)", "Submit Triad 1 to JISA/COSE; package offline OVA installer", "Zero-touch 15-min offline install"),
                    ("Q2 (M4-M6)", "Execute Directive #10 (VM-2/3/4 10.50.0.x HA cluster)", "Verified failover & quorum SLA"),
                    ("Q3-Q4 (M7-M12)", "Add CEF/Syslog/STIX connectors & optional GPU 7B SLM tier", "1-3 paying SOC clusters (Base)"),
                    ("Y2 H1-H2", "Partner with EU MSSPs/defense integrators for multi-site tenders", "5-10 active clusters")],
        "risks": [("Unverified 4-VM HA", "Med / High", "Single-VM Scenario 05 live; 4-VM deferred", "Complete Directive #10 before SLA contracts"),
                  ("CPU SLM throughput", "Med / Low", "~8.8 tok/s CPU-only (1.5B)", "Position for triage; add optional GPU tier for RAG"),
                  ("Long tender cycles", "High / Med", "6-12 mo. government/bank procurement", "Bridge cash flow via ProtoProof audits"),
                  ("Log-connector gaps", "Med / Med", "No Splunk-sized app marketplace", "Support standard Syslog/JSON/EVE/STIX first"),
                  ("SLM hallucination risk", "Low / High", "AI could misstate severity", "Ground strictly in .slab facts + human confirmation"),
                  ("Support SLA burden", "Med / Med", "24/7 SOC expectations", "Sell through EU MSSP/integrator partners")],
        "artifact": "sentinel-soc-enterprise/ + journal_sentinel_sovereign_soc/ + PRODUCT_REPORT.md",
    },
    {
        "id": 4, "name": "ics-guard (Deterministic OT/SCADA Safety Gate, SKUs #01-#10)", "tier": "Tier S",
        "verdict": "YES - Strongest Immediate OT Commercial Wedge", "model_kind": "product",
        "tagline": "Sub-microsecond semantic blocking of RFC-compliant unsafe PLC commands",
        "mandate": "Protect water, energy, pipeline, LNG, rail, and manufacturing PLCs against malicious or erroneous yet syntactically valid commands using deterministic Control Barrier Functions.",
        "problem": "Modbus TCP, S7Comm, IEC 60870-5-104, and IEEE C37.118 carry zero authentication or physical-limit awareness. An attacker with network access sends legitimate-looking writes causing overdosing, breaker trips, or compressor surge.",
        "cost_inaction": "Catastrophic physical damage, contamination events, prolonged regional outages, and regulatory sanctions under EU NIS2.",
        "arch": "21.8 KB C++20 shared object (ics_guard_dissector_plugin.so) validating Modbus (:502), S7Comm/COTP (:102), IEC-104 (:2404), C37.118, and CART/HVDC/SYNC with native P02 CBF certificates (cbf_certificate.hpp) across 10 SKUs (#01-#10).",
        "proof1": "10/10 unit tests PASS; 100.0% unsafe RFC-compliant command interception in 547.5 ns (Suricata 16.67%, Zeek 0%, Project #0); 4.8 ns/pkt amortized -O3 .so (206.74 Mpps, 12.9 MB RSS, Paper C v2).",
        "proof2": "30,611,040 live Clang 21 sanitized fuzz runs (13.23M undirected + 17.38M dict, 0 findings; +91.0% dict edge gain: 189->361); BATADAL 0.8452 AUROC (3.5 us ORT) beating 4 external unsupervised ML baselines.",
        "lineage": "Project #0 (same_machine_ot_cps_benchmark_papers/, 7 PDFs, Tier S); HAI 23.05, BATADAL, ELECTRON IEC-104, 4SICS; Paper B v2 & Paper C v2; SKUs #01-#10.",
        "buyer": "Municipal water boards (Waterschappen), electricity DSOs, gas/LNG terminals, rail signaling operators, and smelters.",
        "champion": "OT Security Manager / SCADA Lead", "evaluator": "Control/PLC Engineer (Siemens/Schneider/ABB)",
        "economic": "Plant Director / CISO / Utility Board", "blocker": "Strict resistance to inline latency/trips without proof",
        "regs": [("EU NIS2", "Essential-entity active OT protection", "Real-time anomaly + unsafe-cmd blocking"),
                 ("IEC 62443-3-3", "Zone/conduit DPI & physical integrity", "Modbus/S7/IEC-104 semantic gate"),
                 ("Water Resilience", "Chemical dosing safety verification", "SKU #05 live 3/3 quorum Scenario 05"),
                 ("EU CRA", "Hardened parser fuzzing evidence", "30.6M+ sanitized runs, 0 findings")],
        "comp": [("Claroty / Nozomi", "Strong asset inventory", "Passive only (no CBF)", "No 547 ns block", "High enterprise"),
                 ("Dragos", "Threat intel leadership", "Alert-focused", "No inline barrier", "Very high ACV"),
                 ("Suricata 8.0.3", "OSS signatures", "16.67% unsafe-cmd*", "627 MB RSS", "Free OSS"),
                 ("Zeek 9.0.2", "Forensic logs", "0% unsafe-cmd*", "Monitor only", "Free OSS"),
                 ("ics-guard (Aryorithm)", "100% block / 547.5 ns", "Native P02 CBF", "12.9 MB RSS", "EUR 3K-15K/site")],
        "gtm": "Mandatory passive-first entry: 14-30 day read-only TAP/SPAN shadow pilot (EUR 2.5K-5K) using compiled 30day_shadow_pilot_loi.pdf + water-dosing demo video. Target WaterCampus (NL), regional DSOs, and OT system integrators.",
        "ops": "Passive virtual TAP appliance first; graduates to hardware-bypass DIN-rail gateway post-HIL proof. Zero PLC firmware edits required.",
        "pricing": [("Shadow Audit POC", "EUR 3,500 avg", "14-30 day passive", "1 substation / water plant"),
                    ("Annual Site License", "EUR 6,000/yr", "Per site (range 3K-15K)", "Continuous passive/hybrid"),
                    ("Integrator Channel", "20-30% margin", "Wholesale partner tier", "Regional OT integrators")],
        "unit_price": 6000, "cogs_pct": 0.14, "y1_opex": 70000, "y2_opex": 155000, "y3_opex": 260000,
        "rev_base": (30000, 120000, 290000), "uof_target": 190000,
        "uof_split": [("Physical PLC/HIL Test Bench", 0.35, "Real Siemens S7-1200/1500, Schneider Modbus, hardware bypass NIC"),
                      ("Water/Grid Shadow-Pilot Delivery", 0.30, "Field setup, custom CBF setpoint authoring, executive audit PDFs"),
                      ("Channel Integrator Kit & Training", 0.20, "White-label deployment playbooks & certification docs"),
                      ("Legal/Insurance & Contingency", 0.15, "Passive-mode E&O liability scoping & reserve")],
        "hires": "OT Systems Integrator (PLC/SCADA field fluency) + founder; university advisory LoRs (TU Delft / WaterCampus / Aalto).",
        "roadmap": [("Q1 (M1-M3)", "Outreach to 20 water/DSO/factory targets; close 2 shadow audits", "2 signed pilot LOIs / POs"),
                    ("Q2 (M4-M6)", "Procure real S7/Modbus PLC bench; validate shadow-to-inline bypass", "Published HIL report"),
                    ("Q3-Q4 (M7-M12)", "Convert 2+ pilots to annual EUR 6K+ licenses; sign 1 OT integrator", "8-12 licensed sites (Base)"),
                    ("Y2 H1-H2", "Replicate across DSOs, gas/LNG & rail SKUs (#06-#10)", "25-40 licensed sites")],
        "risks": [("Inline-risk aversion", "High / High", "Operators fear accidental plant trip", "Always start passive TAP/SPAN + hardware bypass"),
                  ("No physical PLC yet", "Med / High", "Tested on Docker/PCAP/RK4 only", "Buy real S7-1200/Modbus rig in Q2"),
                  ("PGD-10 ML fragility", "Med / Med", "ind-570ch L3 drops to 0.3058", "Never replace deterministic L2 CBFs with ML"),
                  ("Long utility cycles", "High / Med", "3-9 mo. public tenders", "Use sub-EUR 5K discretionary POC pricing"),
                  ("Integrator competition", "Med / Low", "Claroty/Nozomi partner lock-in", "Offer complementary inline gate + lower cost"),
                  ("SWaT/WADI gated", "Low / Low", "Manual NDA needed for data", "Rely on HAI/BATADAL/ELECTRON open proofs")],
        "artifact": "ics-guard/ + same_machine_ot_cps_benchmark_papers/ + 30day_shadow_pilot_loi.pdf",
    },
    {
        "id": 5, "name": "ccsds-guard (Space & UAV Telecommand, 10 SKUs)", "tier": "Tier B",
        "verdict": "NO - Internal SKU / OEM Licensing Module Only", "model_kind": "oem",
        "tagline": "Sub-30 ns STANAG 4586 & CCSDS 132/133 telecommand validation library",
        "mandate": "Provide an embedded C++20 telecommand verification library protecting UAV ground links and satellite uplink/downlink pipelines under Aryorithm OEM/grant licensing.",
        "problem": "Spoofed waypoints, NaN/Inf IEEE-754 telemetry injections, command replays, and GPS spoofing compromise autonomous UAVs and CubeSats.",
        "cost_inaction": "Loss of mission, flyaway/collision hazard, or unauthorized orbital maneuver.",
        "arch": "26.3 KB C++20 .so (ccsds_guard_dissector_plugin.so) implementing STANAG 4586 DLI parsing, CCSDS 132/133 anti-replay window, GPS spoof detector, and Burckhardt rover-slip CBF.",
        "proof1": "9/9 unit tests PASS; 22.68 ns CCSDS check vs. 158.5 us ccsdspy (Project #5); 5.9 ns/pkt -O3 .so (168.56 Mpps, 13.0 MB RSS); 12.12 ns rover-slip CBF.",
        "proof2": "23,144,514 live sanitized fuzz runs (0 findings; 3.43x undirected edge growth: 129->442); ESA OPSSAT-AD 0.9444 mean AUROC (+0.1686 vs. legacy synthetic).",
        "lineage": "project5_aerospace_robotics_benchmark_papers/ (7 PDFs); Paper B v2 (OPSSAT-AD + fixed NASA MSL); Paper C v2; SKUs #11-#17, #19-#20, #35.",
        "buyer": "Defense UAV OEMs, CubeSat operators, ground-station integrators, ESA/NATO DIANA consortia.",
        "champion": "Avionics Security Architect", "evaluator": "Flight-Software / Ground-Station Lead",
        "economic": "VP Defense Programs / Grant Officer", "blocker": "DO-178C, ITAR/dual-use, 18-36 mo. procurement",
        "regs": [("DO-178C / ECSS", "Flight-software verification rigor", "CTest + 23.1M fuzz runs (pre-audit only)"),
                 ("EU Dual-Use / ITAR", "Export control on UAV/satcom tech", "Requires legal screening before foreign sales"),
                 ("STANAG 4586", "NATO UAV DLI compliance", "Native DLI + 3D waypoint validation"),
                 ("CCSDS 132/133", "Space Data Link Security", "Anti-replay sliding window + parser")],
        "comp": [("ccsdspy (Python)", "Convenient offline analysis", "158.5 us (too slow inline)", "No CBF/replay", "Free OSS"),
                 ("Prime in-house C/FPGA", "Flight-certified heritage", "Expensive custom build", "Long lead time", "Internal cost"),
                 ("ccsds-guard (SKU)", "5.9 ns -O3 + 23.1M fuzz", "26.3 KB C++20 lib", "OPSSAT 0.9444", "OEM NRE + royalty")],
        "gtm": "Do NOT run cold commercial startup outreach; attach exclusively to NATO DIANA, ESA BIC, and university CubeSat grant proposals or partner NRE bids.",
        "ops": "Zero-change frozen SKU library maintained inside Aryorithm; cross-compile ARM64 only once a funded hardware partner provides target avionics boards.",
        "pricing": [("Grant Work-Package", "EUR 25,000-75,000", "Non-dilutive R&D", "ESA / NATO DIANA consortium"),
                    ("OEM Integration NRE", "EUR 25,000", "One-time fee", "Ground-station / UAV vendor"),
                    ("Per-Unit Royalty", "EUR 150-500/unit", "Optional production", "Shipped airframes / ground nodes")],
        "unit_price": 25000, "cogs_pct": 0.20, "y1_opex": 12000, "y2_opex": 35000, "y3_opex": 60000,
        "rev_base": (0, 25000, 75000), "uof_target": 50000,
        "uof_split": [("ARM64 Cross-Compile & QEMU Bench", 0.40, "Match flight-adjacent SBC architectures"),
                      ("Grant / Consortium Proposal Prep", 0.35, "ESA/NATO DIANA documentation"),
                      ("Export-Control Legal Review", 0.25, "EU dual-use classification screening")],
        "hires": "Zero dedicated headcount unless funded by an ESA/NATO grant or OEM NRE.",
        "roadmap": [("Q1-Q2 Y1", "Maintain clean code + submit Project #5 to IEEE TAES/T-RO", "Journal submission logged"),
                    ("Q3-Q4 Y1", "Attach to 1-2 NATO DIANA / ESA BIC consortia", "Partner LOI / grant bid"),
                    ("Y2 H1-H2", "Port ARM64 & test on partner ground-station SDR/UAV HIL", "First NRE integration")],
        "risks": [("18-36 mo. space sales", "High / High", "Kills standalone bootstrapped startups", "Keep strictly as Aryorithm grant/OEM SKU"),
                  ("No flight hardware", "High / Med", "Zero radiation/flight tests locally", "Target ground stations first, not flight CPU"),
                  ("Export control", "Med / High", "UAV/missile SKUs trigger restrictions", "Obtain legal classification prior to demos"),
                  ("NASA MSL raw AUROC", "Low / Med", "0.6115 honest point-wise score", "Disclose transparently; pair with deterministic rules"),
                  ("Missing ARM64 toolchain", "Low / Low", "No local aarch64-linux-gnu-g++", "Add when partner funds port"),
                  ("Distraction risk", "High / Med", "Could pull founder off Wave 1 OT/ProtoProof", "Enforce strict freeze policy")],
        "artifact": "ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/",
    },
    {
        "id": 6, "name": "net-guard (5G, O-RAN, GOOSE/SV & PQC, 9 SKUs)", "tier": "Tier B",
        "verdict": "NO - Internal SKU / OEM Licensing Module Only", "model_kind": "oem",
        "tagline": "6.1 ns multi-protocol library for GTP-U, O-RAN E2, IEC 61850 L2, ITCH, and ML-KEM",
        "mandate": "Serve as an embedded high-speed C++20 verification library licensed to SmartNIC, private-5G, digital-substation, and HFT infrastructure vendors under Aryorithm.",
        "problem": "Non-IP Layer-2 grid protection (GOOSE/SV), 5G GTP-U/O-RAN E2 interfaces, and NASDAQ ITCH feeds run on sub-microsecond budgets incompatible with generic DPI boxes.",
        "cost_inaction": "Slice-hopping attacks in private 5G, spoofed GOOSE substation trips, rogue O-RAN xApps, and fat-finger order storms.",
        "arch": "26.3 KB C++20 .so (net_guard_dissector_plugin.so) linking OpenSSL 3.5.5 crypto, dual-header GTP-U validator, VLAN 0x8100 peel, SCTP O-RAN parser, and PQC ML-KEM hooks.",
        "proof1": "10/10 unit tests PASS (incl. dual-header GTP-U C1 & PQC ML-KEM); 6.1 ns/pkt amortized -O3 .so (163.01 Mpps, 13.0 MB RSS, Paper C v2).",
        "proof2": "25,294,335 live sanitized fuzz runs (0 findings; edges 160->381->400); BETH eBPF 0.9746 mean AUROC; HDFS v1 0.9171 (Stage 6: 0.9879 at 3.5 us).",
        "lineage": "net-guard/ + Paper C v2 (stage0..6) + Paper B v2 + SKUs #21-#28, #30.",
        "buyer": "Private-5G integrators, SmartNIC/DPU vendors, substation IED makers, and HFT platform teams.",
        "champion": "Principal Network / Packet-Processing Architect", "evaluator": "DPDK / XDP / SmartNIC Systems Engineer",
        "economic": "VP Product (OEM Appliance Vendor)", "blocker": "12-24 mo. carrier RFPs; no DPU hardware testbed",
        "regs": [("3GPP / O-RAN WG11", "5G UPF & E2AP interface security", "Dual-header GTP-U + SCTP checks"),
                 ("IEC 62351", "Substation GOOSE/SV authenticity", "stNum regression & delta checks"),
                 ("NIST FIPS 203/204", "Post-quantum transition readiness", "ML-KEM-768/1024 & ML-DSA-65 hooks"),
                 ("MiFID II (RTS 6)", "Pre-trade fat-finger risk controls", "ITCH 5.0 order-collar validator")],
        "comp": [("Nokia / Ericsson Sec.", "Carrier-grade scale", "Closed, high cost", "No HFT/GOOSE", "Tier-1 bundles"),
                 ("Palo Alto 5G", "Enterprise brand", "Higher latency/RSS", "No GOOSE/ITCH", "High appliance cost"),
                 ("Custom FPGA/DPDK", "Max hardware line rate", "Long dev cycle", "Bespoke upkeep", "Internal R&D"),
                 ("net-guard (SKU)", "6.1 ns / 26.3 KB", "5 protocols + PQC", "25.3M fuzz runs", "OEM NRE + royalty")],
        "gtm": "Use ProtoProof GTP-U/GOOSE/SV/TLS fuzzing audits as the low-friction entry door, converting OEMs that need an embedded runtime guard into NRE/royalty deals.",
        "ops": "Zero-change internal library inside Aryorithm; port to customer DPDK/XDP/SmartNIC targets strictly under paid NRE.",
        "pricing": [("ProtoProof Entry Audit", "EUR 3,500", "Fixed fee (10-14 d)", "GTP-U/GOOSE/TLS parser QA"),
                    ("OEM Integration NRE", "EUR 30,000", "One-time fee", "Appliance/NIC vendor port"),
                    ("Per-Port/Appliance Royalty", "EUR 250-1,000", "Recurring unit", "Shipped appliances")],
        "unit_price": 30000, "cogs_pct": 0.18, "y1_opex": 10000, "y2_opex": 28000, "y3_opex": 55000,
        "rev_base": (0, 30000, 90000), "uof_target": 60000,
        "uof_split": [("10/25/100G Hardware NIC Testbed", 0.50, "Validate real DPDK/XDP line rate off VMware"),
                      ("O-RAN / GOOSE Real-PCAP Expansion", 0.30, "Expand external interoperability tests"),
                      ("Documentation & OEM SDK Kit", 0.20, "Integration guide & C API examples")],
        "hires": "Zero dedicated headcount unless funded by a carrier/SmartNIC NRE.",
        "roadmap": [("Q1-Q4 Y1", "Retain frozen inside Aryorithm; pitch via ProtoProof audits", "1-2 audit leads"),
                    ("Y2 H1-H2", "Partner with SmartNIC/substation vendor for hardware line-rate test", "First OEM NRE")],
        "risks": [("No SmartNIC/DPU locally", "High / Med", "No BlueField-3/IPU benchmarked", "State clearly; test via partner lab"),
                  ("Carrier RFP inertia", "High / High", "12-24 mo. sales cycles", "Target private-5G & IED vendors instead"),
                  ("Incumbent lock-in", "High / Med", "Nokia/Ericsson/Cisco footprints", "Focus on niche multi-protocol + PQC"),
                  ("HFT compliance", "Med / Med", "Exchange latency testing strict", "Keep ITCH as specialized SDK option"),
                  ("Distraction risk", "High / Med", "Wide domain sprawl", "Enforce Wave-1 focus on OT & ProtoProof"),
                  ("PQC spec evolution", "Low / Low", "OpenSSL 3.5.5 FIPS tracks standards", "Update via standard OpenSSL builds")],
        "artifact": "net-guard/ + same_machine_libfuzzer_dissectors_papers/",
    },
    {
        "id": 7, "name": "motion-guard (Robotics, CAN-FD & TSN, 10 SKUs)", "tier": "Tier B",
        "verdict": "NO - Internal SKU / OEM Licensing Module Only", "model_kind": "oem",
        "tagline": "3.3 ns EtherCAT/CAN-FD/TSN motion safety barrier (303.73 Mpps)",
        "mandate": "Deliver an ultra-fast embedded C++20 motion-safety library for robotics, AMR, mining, automotive, and surgical OEMs under Aryorithm licensing—never carrying solo physical-injury liability.",
        "problem": "Malicious or corrupted EtherCAT, CAN-FD, or TSN frames can drive robotic joints, autonomous vehicles, or surgical tools outside safe velocity, torque, or keep-out boundaries within milliseconds.",
        "cost_inaction": "Human injury, equipment collision, emergency line stoppages, and failed ISO 10218 / ISO 26262 safety audits.",
        "arch": "22.1 KB C++20 .so (motion_guard_dissector_plugin.so) routing CAN-FD (reserved=1), POSIX ShmRing MOT1/SURG (reserved=2), and EtherCAT 0x88A4 + ISO 15066 SSM CBF.",
        "proof1": "10/10 unit tests PASS (incl. ISO 15066 SSM A3); 3.3 ns/pkt amortized -O3 .so (18 ns p50, 28 ns p99, 303.73 Mpps, 13.0 MB RSS, Paper C v2).",
        "proof2": "30,646,698 live sanitized fuzz runs (0 findings; edges 83->246); 3.28 us 1 kHz cobot safety loop (0% miss vs. 70.7% breach on static clamp, Project #5); WiFi CSI proxy 0.9992 AUROC.",
        "lineage": "motion-guard/ + project5_aerospace_robotics_benchmark_papers/ + Paper C v2 + SKUs #18, #31-#34, #36-#40.",
        "buyer": "Cobot, AMR/AGV, mining-vehicle, Tier-1 auto ECU, and surgical-robot OEMs.",
        "champion": "Functional Safety Lead / Embedded Firmware VP", "evaluator": "Control/Motion Engineer (EtherCAT/CAN-FD)",
        "economic": "VP Engineering / Product Safety Board", "blocker": "ISO 10218/26262 liability & cert burden",
        "regs": [("ISO 10218 / 15066", "Collaborative-robot speed & separation", "SSM barrier test verified in software"),
                 ("ISO/SAE 21434", "Automotive CAN-FD cybersecurity testing", "30.6M+ sanitized fuzz runs (ProtoProof)"),
                 ("ISO 26262", "Functional safety ASIL process", "Requires OEM-led external certification"),
                 ("IEC 62304", "Medical/surgical software lifecycle", "Requires partner QMS & clinical trials")],
        "comp": [("Beckhoff TwinSAFE", "Certified hardware PLC", "Higher cost/fixed logic", "No fuzz/cyber", "Safety HW"),
                 ("Pilz Safety PLC", "Industrial cert moat", "Hardware-centric", "Slow cyber update", "PLC ecosystem"),
                 ("QNX / Green Hills", "Certified RTOS", "Expensive seat/royalty", "No domain CBF", "OS platform"),
                 ("motion-guard (SKU)", "3.3 ns / 303.73 Mpps", "30.6M fuzz runs", "22.1 KB C++20", "OEM SDK royalty")],
        "gtm": "Enter robotics/auto OEMs strictly via ProtoProof ISO 21434 CAN-FD/EtherCAT fuzzing audits (zero safety liability!). Upsell embedded SDK licensing only after trust is built.",
        "ops": "Frozen internal SKU library; physical testing occurs only inside partner robotics labs or funded HIL rigs.",
        "pricing": [("ProtoProof CAN-FD Audit", "EUR 2,500 avg", "Fixed fee (5-14 d)", "Auto/robotics firmware QA"),
                    ("OEM SDK NRE", "EUR 25,000", "One-time fee", "Controller port & docs"),
                    ("Per-Robot/Vehicle Royalty", "EUR 25-150/unit", "Volume production", "Embedded runtime")],
        "unit_price": 25000, "cogs_pct": 0.18, "y1_opex": 10000, "y2_opex": 25000, "y3_opex": 50000,
        "rev_base": (0, 25000, 75000), "uof_target": 50000,
        "uof_split": [("CAN-FD / EtherCAT Bench Rig", 0.45, "Real SocketCAN interface + EtherCAT slave emulator"),
                      ("PREEMPT_RT Latency Profiling", 0.30, "Deterministic worst-case execution time study"),
                      ("ISO 15066 / 21434 Mapping Pack", 0.25, "Pre-audit documentation templates")],
        "hires": "Zero dedicated headcount unless funded by OEM NRE or robotics grant.",
        "roadmap": [("Q1-Q4 Y1", "Sell CAN-FD/EtherCAT parser audits via ProtoProof; keep SDK frozen", "1-3 auto/robot audits"),
                    ("Y2 H1-H2", "Collaborate with university robotics lab for physical cobot HIL", "Published HIL benchmark")],
        "risks": [("Product liability", "Med / Critical", "Physical injury exposure", "OEM owns certification; contract caps liability"),
                  ("No physical robot/CAN", "High / Med", "Software/PCAP tested only", "Acquire SocketCAN/EtherCAT bench later"),
                  ("Cert cost (ISO 26262)", "High / High", "Six-figure external audit fees", "Never fund standalone pre-revenue"),
                  ("RTOS portability", "Med / Low", "Linux-focused today", "Port C++20 core only under NRE"),
                  ("HCRL dataset gap caveat", "Low / Low", "Published 22s gap artifact in CAN data", "Audit/mask gaps before any ML training"),
                  ("Focus dilution", "High / Med", "Outside Wave-1 OT/SOC wedge", "Route inquiries to ProtoProof first")],
        "artifact": "motion-guard/ + project5_aerospace_robotics_benchmark_papers/",
    },
    {
        "id": 8, "name": "vision-guard (RTSP, GigE & RAM Privacy, 11 SKUs)", "tier": "Tier B",
        "verdict": "NO - Internal SKU / SDK Module Only", "model_kind": "oem",
        "tagline": "5.2 ns camera protocol hardening and zero-disk-egress RAM-only privacy ring",
        "mandate": "Supply a compact C++20 hardening module for industrial camera protocols (GigE Vision GVCP, RTSP/ONVIF) and RAM-only privacy isolation (VIS1/DMS1) inside Aryorithm, ProtoProof, and partner WaveCare pilots.",
        "problem": "IP cameras routinely ship fragile RTSP/ONVIF and GigE Vision parsers vulnerable to path traversal, oversized headers, and register writes, while storing raw video on disk creates GDPR/HIPAA breach liability.",
        "cost_inaction": "Remote camera hijacking, unauthorized exposure/zoom tampering on factory inspection lines, and regulatory fines over disk-persisted PII video.",
        "arch": "22.1 KB C++20 .so (vision_guard_dissector_plugin.so) isolating V4L2/MIPI-CSI2 pixel buffers (skipping CART magic collisions), RAM-only VIS1/DMS1 rings, GigE GVCP (:3956), and RTSP/ONVIF (:8554/:3702).",
        "proof1": "9/9 unit tests PASS (incl. WiFi CSI privacy C2/C3 & DMS gaze); 5.2 ns/pkt amortized -O3 .so (191.16 Mpps, 13.0 MB RSS, Paper C v2).",
        "proof2": "24,902,756 live sanitized fuzz runs (9.24M undirected + 15.66M dict, 0 findings; edges 128->333->338).",
        "lineage": "vision-guard/ + same_machine_libfuzzer_dissectors_papers/ + Project #4 (privacy component) + SKUs #29, #41-#50.",
        "buyer": "Industrial camera OEMs, factory-vision integrators, hospitals (SKU #43), and transit agencies.",
        "champion": "Camera Firmware / Privacy Architect", "evaluator": "Embedded Linux / V4L2 Engineer",
        "economic": "VP Engineering (Camera OEM) / DPO", "blocker": "Fragmented SKUs; no single platform buyer",
        "regs": [("GDPR", "Data minimization / zero disk PII", "RAM-only ShmRing (0.0 MB disk leak)"),
                 ("HIPAA", "Protected patient imaging privacy", "SKU #43 volatile ToF isolation"),
                 ("EU CRA", "IoT/camera firmware robustness", "24.9M+ RTSP/GVCP fuzz runs")],
        "comp": [("Milestone / Genetec", "Full VMS suite", "Heavy disk-first stack", "Not inline parser", "High per-camera"),
                 ("Vendor firmware SDKs", "Tight HW tie-in", "Frequently un-fuzzed", "Closed source", "Bundled"),
                 ("vision-guard (SKU)", "5.2 ns + 0B disk leak", "24.9M fuzz runs", "22.1 KB C++20", "Bundled / OEM")],
        "gtm": "Monetize RTSP/ONVIF/GigE parser audits immediately via ProtoProof; reserve privacy health sensing for WaveCare (#14) partner trials.",
        "ops": "Zero-change SDK module inside Aryorithm; zero standalone marketing budget.",
        "pricing": [("ProtoProof RTSP/GigE Audit", "EUR 2,000 avg", "Fixed fee (5-10 d)", "Camera OEM firmware"),
                    ("Embedded SDK Royalty", "EUR 5-25/camera", "Volume OEM", "Industrial/medical cams")],
        "unit_price": 2000, "cogs_pct": 0.15, "y1_opex": 6000, "y2_opex": 12000, "y3_opex": 24000,
        "rev_base": (4000, 12000, 30000), "uof_target": 20000,
        "uof_split": [("Real GigE / USB-V4L2 Camera Bench", 0.50, "Validate live camera streams beyond PCAP"),
                      ("Real Industrial Defect Dataset Subset", 0.30, "Curate MVTec-style subset for non-proxy ML"),
                      ("SDK Docs & Examples", 0.20, "Clean integration guide for camera OEMs")],
        "hires": "Zero dedicated headcount.",
        "roadmap": [("Q1-Q4 Y1", "Offer RTSP/GVCP audits under ProtoProof; keep SKU frozen", "1-2 camera audits"),
                    ("Y2 H1-H2", "Integrate real GigE camera rig if OEM requests SDK", "Optional OEM license")],
        "risks": [("No real surgical/EUV imagery", "High / Med", "Paper B v2 uses domain proxies", "Never claim clinical/fab ML accuracy"),
                  ("Fragmented 11 SKUs", "High / Low", "Diverse unrelated buyers", "Do NOT build standalone company"),
                  ("Camera margin pressure", "Med / Low", "Low per-device royalty ceiling", "Sell B2B firmware audits instead"),
                  ("Physical camera missing", "Med / Low", "PCAP/ring tests only locally", "Low-cost USB/GigE bench later"),
                  ("MVTec NC license", "Low / Low", "CC BY-NC-SA restricts commercial use", "Avoid NC datasets in paid training"),
                  ("Bandwidth drag", "Med / Low", "Distracts from Wave-1 focus", "Maintain passive/frozen status")],
        "artifact": "vision-guard/ + same_machine_libfuzzer_dissectors_papers/",
    },
    {
        "id": 9, "name": "Sentinel-50-CPS v1.0.0 & Qualification v3.0", "tier": "Tier B",
        "verdict": "NO - Open Dataset & Credibility Asset (NOT a Startup)", "model_kind": "asset",
        "tagline": "Open CC-BY-4.0 benchmark dataset and tamper-evident qualification suite",
        "mandate": "Provide free, open, checksum-sealed cyber-physical captures and qualification checks that maximize academic citations, independent evaluator trust, and inbound pilot credibility for Aryorithm and ProtoProof.",
        "problem": "Cyber-physical security evaluations suffer from opaque proprietary captures, NDA-gated datasets (SWaT/WADI), and irreproducible vendor claims that block peer review and enterprise due diligence.",
        "cost_inaction": "Without an open, tamper-evident benchmark, reviewers and procurement engineers treat startup claims skeptically—lengthening sales and academic review cycles.",
        "arch": "Open CC-BY-4.0 archive (50 .slab/.pcap/.csv captures, 47.31 MB, MANIFEST.json) paired with sentinel-cps-qual-v3 (v2.0 36/36 + v3.0 14/14 = 50/50 PASS, 24/24 SHA-256 artifacts).",
        "proof1": "50/50 [PASS] in sentinel-cps-qual-v3; 50/50 1-byte .slab tamper caught; 24/24 SHA-256 sealed artifacts.",
        "proof2": "preprint_industrial_qualification_v2 (23 pp.) compiled; planned expansion to Sentinel-78-CPS & Qualification v4.0 (Directive #11).",
        "lineage": "temp/sentinel_50_cps_release/MANIFEST.json; sentinel-cps-qual-v3/; SSRN 7753821; Zenodo 23598779.",
        "buyer": "FREE OPEN USERS (NOT a paying standalone customer market): university researchers, journal reviewers, defense labs, and prospective Aryorithm evaluators.",
        "champion": "Academic Reviewer / Lab PI", "evaluator": "Independent Technical Auditor",
        "economic": "None (CC-BY-4.0 open release)", "blocker": "Zero direct recurring revenue by design",
        "regs": [("Artifact Evaluation", "Reproducible research badging", "SHA-256 MANIFEST + 47.31 MB pack"),
                 ("Open Science (EU)", "FAIR data compliance for grants", "CC-BY-4.0 open Zenodo license"),
                 ("Pre-Audit Trust", "Independent tamper-check proof", "50/50 1-byte .slab tamper detection")],
        "comp": [("SWaT / WADI (iTrust)", "Large physical plant data", "Manual NDA gate; 764 GB PCAP", "Non-redistribution", "Academic free"),
                 ("HAI / BATADAL / OPSSAT", "Gold-standard public corpora", "CSV-focused, no .slab", "No qual harness", "Open free"),
                 ("Sentinel-50-CPS v1.0", "Compact 47.31 MB triad", ".slab+.pcap+.csv + qual-v3", "50 captures only", "Open CC-BY-4.0")],
        "gtm": "Distribute openly via Zenodo DOI + submit Data in Brief descriptor (upgrade to Nature Scientific Data upon completing Sentinel-78-CPS / v4.0) to drive inbound citations, university LoRs, and enterprise trust.",
        "ops": "Zero ongoing hosting cost (Zenodo permanent archive); periodic versioned releases alongside ecosystem milestones (Directive #11).",
        "pricing": [("Open Public Dataset", "EUR 0", "CC-BY-4.0 permanent", "Researchers, labs, reviewers"),
                    ("Indirect Lead-Gen ROI", "Pilot accelerator", "Trust multiplier", "Supports Aryorithm & ProtoProof")],
        "unit_price": 0, "cogs_pct": 0.0, "y1_opex": 2500, "y2_opex": 4000, "y3_opex": 5000,
        "rev_base": (0, 0, 0), "uof_target": 12000,
        "uof_split": [("Sentinel-78-CPS Expansion (Dir. #11)", 0.50, "28 additional captures & v4.0 harness"),
                      ("Data in Brief / Sci. Data Submission", 0.30, "APC / formatting / metadata QA"),
                      ("DOI Preservation & Artifact Mirror", 0.20, "Redundant checksum verification")],
        "hires": "Zero dedicated headcount; maintained part-time by founder alongside publications.",
        "roadmap": [("Q1-Q2 Y1", "Finalize Data in Brief descriptor + Zenodo permanent archive", "Published open DOI"),
                    ("Q3-Q4 Y1", "Execute Directive #11 (Sentinel-78-CPS / Qualification v4.0)", "Target Scientific Data"),
                    ("Y2", "Encourage third-party benchmark citations & academic LoRs", "Inbound grant/pilot trust")],
        "risks": [("Pitching as a startup", "High / High", "Investors instantly reject non-monetizable datasets", "NEVER pitch standalone—list strictly as asset"),
                  ("Small capture count (50)", "Med / Low", "Smaller than multi-day plant logs", "Expand to 78-CPS & cite HAI/OPSSAT alongside"),
                  ("APC publication cost", "Low / Low", "Open-access data journal fee", "Budget EUR 1K-2.5K or choose diamond OA"),
                  ("Maintenance drift", "Low / Low", "Format mismatch as core evolves", "Lock checksummed versioned releases"),
                  ("Misuse of claims", "Low / Med", "Confusing qual-v3 with IEC cert", "State explicitly: internal harness, not accredited cert"),
                  ("Zero direct ROI", "Expected", "EUR 0 direct revenue", "Track indirect metric: citations & pilot conversions")],
        "artifact": "temp/sentinel_50_cps_release/ + preprint_industrial_qualification_v2/",
    },
    {
        "id": 10, "name": "ProtoProof / FuzzForge OT / ParserShield", "tier": "Tier S",
        "verdict": "YES - Best Near-Term Pure-Software Startup / Cash-Flow Wedge", "model_kind": "protoproof",
        "tagline": "Automated Clang libFuzzer, ASan/UBSan & differential PCAP audits for OT/CPS OEMs",
        "mandate": "Generate fast, repeatable, high-margin pure-software B2B revenue by auditing binary C/C++ protocol parsers for OEMs facing EU Cyber Resilience Act (CRA), IEC 62443-4-1, and ISO/SAE 21434 deadlines.",
        "problem": "Industrial, aerospace, automotive, medical, and telecom OEMs ship C/C++ parsers handling untrusted wire bytes. One unchecked length field or teardown fault blocks procurement and triggers CRA liability, while generic random fuzzing stalls behind magic bytes.",
        "cost_inaction": "Delayed EU market access under CRA, costly field recalls, failed customer penetration tests, and manual QA bottlenecks costing weeks per firmware release.",
        "arch": "Isolated CMake/CTest fuzzing project compiling customer .cpp/.c directly with Clang 21.1.8 (-fsanitize=fuzzer,address,undefined), selector-byte steering driver, custom framing-token dictionaries, differential PCAP replay vs. TShark 4.6.4 / Zeek 9.0.2 / Suricata 8.0.3, and RTLD_NODELETE -O3 latency profiling.",
        "proof1": "Paper C Expanded v2: 134,599,343 live sanitized runs (50.70M undirected + 83.90M dict, 0 crashes/UB/hangs); +91.0% dict edge gain on ics-guard (189->361, +184 features); 6/6 CTest replay PASS (0.11s).",
        "proof2": "5M installed -O3 .so calls (3.3-6.1 ns/pkt, 163-304 Mpps, 13.0 MB RSS) vs. TShark 4.6.4 (137.3 ms, 182 MB), Zeek 9.0.2 (488.0 ms), Suricata 8.0.3 (12.0 s, 627 MB); 2 real bugs caught (AppArmor dotfile + OpenVINO/TBB dlclose SIGSEGV).",
        "lineage": "same_machine_libfuzzer_dissectors_papers/ (7/7 PASS, 9-16 pp., 0.0pt, 36 refs, 7 figs, stage0..6); protoproof_offer_sheet/main.pdf (2 pp., 436.8 KB, pure B&W technical brief).",
        "buyer": "VP Engineering, Product Security Officer, and Embedded QA Lead at SMB/mid-market OEMs (20-500 engineers) shipping OT, drone, auto, medical, or telecom firmware.",
        "champion": "Product Security / Embedded QA Lead", "evaluator": "Senior C/C++ Firmware Engineer",
        "economic": "VP Engineering / CTO", "blocker": "NDA redlines; fear of revealing source code",
        "regs": [("EU CRA", "Mandatory vulnerability testing & SBOM/QA", "Reproducible fuzz ledgers + CTest regression"),
                 ("IEC 62443-4-1", "SDL-4 security verification testing", "ASan/UBSan + dict ablation + diff PCAP"),
                 ("ISO/SAE 21434", "Automotive CAN-FD/Ethernet fuzzing", "Clause 10/11 pre-audit engineering pack"),
                 ("IEC 62304", "Medical-device parser robustness", "Traceable seed corpus + reproducer pack")],
        "comp": [("Black Duck Defensics", "Broad protocol suite", "High annual cost/heavy setup", "Opaque OSS diff", "High enterprise"),
                 ("ForAllSecure Mayhem", "Strong automation", "Expensive seat/core pricing", "Generic OT dicts", "High enterprise"),
                 ("Code Intel. (CI Fuzz)", "Nice developer UX", "Higher annual contract", "Limited CPS diff", "Mid-high SaaS"),
                 ("Manual Audit Boutiques", "Deep human insight", "Slow (weeks), EUR 25K+", "One-off PDF", "Very high"),
                 ("ProtoProof (Aryorithm)", "21 OT/aero dicts ready", "5-14 d fixed fee EUR 1.5-3.5K", "TShark/Zeek/Suri diff", "Fastest wedge")],
        "gtm": "Direct outbound to 50+ European PLC/RTU/drone/auto/med OEMs attaching the crisp 2-page B&W technical brief + redacted JSON ledger. Lead with a 20-minute scoping call, mutual NDA, and EUR 1,500 Rapid Parser Audit—converting to EUR 5,000/qtr retainers + EUR 2,000 CalibEdge add-on.",
        "ops": "100% remote, zero hardware shipping, zero plant risk. Each engagement runs inside an ephemeral isolated VM/container; customer code is purged on written request after handoff. Break-even at lean burn (~EUR 4K/mo) requires ~2 Rapid Audits or <1 Retainer/month.",
        "pricing": [("Rapid Parser Audit", "EUR 1,500", "Fixed (5-7 days)", "1 parser + dict + CTest + PDF"),
                    ("Multi-Protocol CRA Pack", "EUR 3,500", "Fixed (10-14 days)", "Up to 4 parsers + diff PCAP"),
                    ("Enterprise CI Retainer", "EUR 5,000/qtr", "Recurring quarterly", "Multi-hour fuzz + CVE seeds"),
                    ("CalibEdge Add-On", "EUR 2,000 avg", "Optional upsell", "TinyML ONNX calibration audit")],
        "unit_price": 3500, "cogs_pct": 0.15, "y1_opex": 48000, "y2_opex": 118000, "y3_opex": 215000,
        "rev_base": (57000, 180500, 345000), "uof_target": 180000,
        "uof_split": [("Self-Serve Docker/CLI SaaS Automation", 0.50, "Automated harness scaffolding, web report portal, ARM64 QEMU"),
                      ("EU OEM Outbound & Events", 0.30, "SPS Nuremberg, Embedded World, LinkedIn/direct engineering sales"),
                      ("Legal, Mutual NDA & Trademark", 0.10, "Brand clearance + clean liability-capped SOW templates"),
                      ("Compute & Contingency", 0.10, "Dedicated bare-metal fuzzing CPUs + buffer")],
        "hires": "Founder handles first 5-10 audits; add 1 Fuzzing/C++ QA Engineer at 4+ retainers + 1 part-time Technical Outbound Lead.",
        "roadmap": [("Q1 (M1-M3)", "Launch outbound with 2-pp. brief; close 2-3 paid EUR 1.5K-3.5K audits", "First EUR 5K-10K real revenue"),
                    ("Q2 (M4-M6)", "Convert 2 audits to EUR 5K/qtr retainers; add ARM64 QEMU runner", "Recurring retainer base + case study"),
                    ("Q3-Q4 (M7-M12)", "Ship self-serve Docker CLI + CalibEdge add-on upsell", "6+ active retainers (Base Y1->Y2)"),
                    ("Y2 H1-H2", "Integrate GitHub/GitLab CI plugin; evaluate separate spinout if >EUR 250K ARR", "12+ retainers + 16 CRA packs/yr")],
        "risks": [("Services margin trap", "Med / Med", "Custom harness work takes hours", "Automate scaffolding & templates from audit #1"),
                  ("L2/L3 vs. L4 expectations", "Low / High", "Buyers may assume formal proof", "Explicitly state dynamic fuzzing != L4 / accredited cert"),
                  ("NDA/source reluctance", "Med / Med", "OEMs guard firmware C code", "Offer customer-side Docker runner option"),
                  ("Trademark/domain collision", "Med / Med", "Unchecked names today", "Verify ProtoProof/FuzzForge/ParserShield before launch"),
                  ("ARM64/MCU gap", "Med / Low", "x86_64 host only locally", "Use QEMU / customer cross-compiler toolchain"),
                  ("Incumbent Defensics deals", "Med / Low", "Locked annual contracts", "Win SMBs priced out of Defensics")],
        "artifact": "protoproof_offer_sheet/main.pdf + same_machine_libfuzzer_dissectors_papers/ + track3_paper_c_libfuzzer/",
    },
    {
        "id": 11, "name": "SigPatch / ZeroReboot / HotRune (Track 1 .spkg)", "tier": "Tier A",
        "verdict": "CONDITIONAL - Strong Feature Inside Aryorithm First", "model_kind": "cond",
        "tagline": "Cryptographically signed CO-RE eBPF and 425-byte Rust Wasm3 zero-reboot hot-patching",
        "mandate": "Deliver atomic, tamper-proof hot-patches across both kernel eBPF vaccines and sandboxed packet-dissector Wasm3 plugins without rebooting critical Linux edge nodes.",
        "problem": "Emergency patching of critical Linux hosts forces planned downtime/reboots, while unsigned script/Wasm rule updates accept 1-byte tampering (0.0% catch in Track 1).",
        "cost_inaction": "Unpatched exposure windows lasting days/weeks, service disruption during reboots, or supply-chain compromise via tampered rule bundles.",
        "arch": "ARYOSPKG (.spkg) envelope binding 4-way Merkle SHA-256 + Ed25519 over 6 typed kinds; 12 CO-RE eBPF .bpf.o (4,336-8,392 B, BTF=True) + 25 panic-elided Rust #![no_std] .wasm (425-720 B after 862x-1,109x shrink) in libm3.a.",
        "proof1": "12/12 CO-RE eBPF pass live Linux 7.0 bpftool prog loadall (10.89-14.79 ms, 10,184 B xlated, 6,028 B JITed); 12/12 tamper rejected.",
        "proof2": "25/25 .wasm -> .spkg (1,910-2,890 B, 25/25 tamper rejected); 2.5M live libm3.a runs (37.9-61.3 ns pinned vs. 16.6-18.2 ns native C++20); unsigned 1B tamper 0.0% vs. 100.0% .spkg.",
        "lineage": "same_machine_spkg_bytecode_hotpatch_papers/ (7/7 PASS, 8-15 pp., manifest synced +0.0 KB); track1_bytecode_spkg/; 2/2 Track 1 CTests.",
        "buyer": "Cloud-native SREs, telecom edge operators, and utilities managing >100 Linux edge nodes.",
        "champion": "Platform Security / SRE Lead", "evaluator": "Kernel/Rust Security Engineer",
        "economic": "VP Infrastructure / CISO", "blocker": "Well-funded eBPF incumbents (Cisco/Sysdig/TuxCare)",
        "regs": [("EU CRA", "Signed automatic security updates", "Ed25519 + 4-way Merkle .spkg"),
                 ("SLSA / Supply Chain", "Artifact provenance & integrity", "100% 1-byte tamper rejection"),
                 ("NIS2", "Rapid zero-downtime mitigation", "10.89-14.79 ms live BPF reload")],
        "comp": [("Cilium/Isovalent (Cisco)", "Massive K8s footprint", "Heavy cloud focus", "No 425 B Wasm3", "Enterprise"),
                 ("TuxCare / Canonical", "Mature CVE livepatch", "Full C kernel focus", "No packet Wasm", "Per-node SaaS"),
                 ("Falco / Sysdig", "Broad detection rules", "No signed Wasm3 hot-patch", "Async rules", "Enterprise"),
                 ("SigPatch (.spkg)", "Unified eBPF+Wasm3", "425-720 B panic-elided", "100% Merkle+Ed25519", "Add-on/future")],
        "gtm": "Ship strictly as an enterprise hot-patch engine bundled inside Aryorithm OT/SOC first. Trigger standalone spinout ONLY if 3+ non-OT Linux fleet operators pull specifically for .spkg.",
        "ops": "Signed CI pipeline issuing typed .spkg bundles; add k-of-n watchdog hysteresis for hypervisor jitter and HSM signing keys before production fleet scale.",
        "pricing": [("Bundled w/ Aryorithm", "EUR 5-20/node/mo", "Add-on subscription", "Existing OT/SOC fleets"),
                    ("Signed Rule Feed", "EUR 1,000/mo", "Optional enterprise", "Multi-site CVE vaccines")],
        "unit_price": 12000, "cogs_pct": 0.14, "y1_opex": 25000, "y2_opex": 60000, "y3_opex": 120000,
        "rev_base": (12000, 48000, 120000), "uof_target": 80000,
        "uof_split": [("Multi-Kernel CO-RE Test Matrix", 0.45, "5.10/5.15/6.1/6.8/7.0 verifier validation"),
                      ("HSM Signing & Rollback Console", 0.30, "Enterprise PKCS#11 ceremony + atomic rollback"),
                      ("ARM64 Cross-Build & Hysteresis", 0.25, "aarch64 Wasm3/eBPF + k-of-n watchdog")],
        "hires": "Shared Linux/Rust kernel engineer inside Aryorithm.",
        "roadmap": [("Q1-Q2 Y1", "Submit Track 1 to USENIX/CCS/TDSC; integrate k-of-n watchdog hysteresis", "Paper submitted"),
                    ("Q3-Q4 Y1", "Build 5.15-7.x CO-RE matrix & bundle into Aryorithm pilots", "First fleet update demo"),
                    ("Y2", "Evaluate standalone pull from >=3 non-OT fleet operators", "Spinout go/no-go gate")],
        "risks": [("Crowded cloud market", "High / High", "Cisco/Sysdig/TuxCare dominate", "Stay bundled inside OT/sovereign niche"),
                  ("Kernel churn", "Med / Med", "Verifier rules shift across versions", "Automate CO-RE CI matrix"),
                  ("Wasm watchdog jitter", "Med / Low", "Hypervisor causes 50 us spikes", "Enforce k-of-n hysteresis"),
                  ("Signing key loss", "Low / Critical", "Single Ed25519 key compromises feed", "Add offline root + HSM rotation"),
                  ("No ARM64 locally", "Low / Low", "Toolchain absent on VM", "Install when targeting ARM64 IPCs"),
                  ("Premature spinout", "Med / Med", "Splits brand equity early", "Keep inside Aryorithm")],
        "artifact": "same_machine_spkg_bytecode_hotpatch_papers/ + track1_bytecode_spkg/",
    },
    {
        "id": 12, "name": "BoundAI / GuardRail Physics / TRiSMGate", "tier": "Tier A",
        "verdict": "YES - Best Standalone AI-Safety VC / Accelerator Spinout", "model_kind": "boundai",
        "tagline": "87-microsecond deterministic CBF physical safety firewall for agentic AI & copilots",
        "mandate": "Prevent LLM agents, tool-calling copilots, and MCP servers connected to physical infrastructure, SCADA historians, or robotics from executing unsafe commands—at sub-100 us latency and zero cloud egress.",
        "problem": "Agentic AI fails in physically dangerous ways missed by toxicity filters: indirect RAG/historian prompt injections, polite unit-confusion hallucinations (bar vs. psi), multi-turn boiling-frog drift, and state-dependent transient hazards.",
        "cost_inaction": "Catastrophic physical actuation errors, regulatory penalties under EU AI Act Article 15, and blocked enterprise adoption of agentic AI inside industrial/robotics operations.",
        "arch": "TRiSM+CBF governor ONNX + stateful C++20 barrier sidecar proxy sitting between LLM frameworks (LangGraph/MCP/internal copilots) and real control/API endpoints; 0.00% UPAR gate enforcing h(x) >= 0.",
        "proof1": "Project #2 / Prop #26: 87.37 us latency vs. 41.2 ms ProtectAI DeBERTa (471x faster); 132.8 MB vs. 1.37 GB RAM (10.3x smaller); 0.00% UPAR across 6 regimes (R1-R6) & 5 HIL plants (HAI, BATADAL, NASA, SKAB, UCI).",
        "proof2": "Paper B v2 Stage 6 (P50 GenAI coupled): 9.4 KB ORT L3-AE at 3.4 us batch-1 (0.8416 AUROC), beating OneClassSVM (0.6715, 78 us), LOF (0.8061, 3,212 us), IsolationForest (0.8086, 3,440 us), and PCA (0.8243, 70 us).",
        "lineage": "same_machine_genai_copilot_benchmark_papers/ (7 PDFs, Tier S/A); journal_prop26/elsevier/ (Triad 6: 10+1+3 pp.); thesis_prop26 (95 pp.); real prompt corpora (ToxicChat, JailbreakBench, HarmBench, InjecAgent, PKU-SafeRLHF).",
        "buyer": "AI Engineering VPs, CISOs, and Robotics Platform Leads deploying agentic LLMs/MCP tools in manufacturing, energy, logistics, and industrial SaaS.",
        "champion": "Head of AI Platform / Agentic Security", "evaluator": "ML Security / Robotics Software Engineer",
        "economic": "CTO / CISO / AI Safety Sponsor", "blocker": "Needs live multi-model enterprise MCP red-teaming",
        "regs": [("EU AI Act Art. 15", "High-risk AI accuracy, robustness & safety", "Deterministic CBF + 0.00% UPAR log"),
                 ("NIST AI RMF", "Measure/manage physical risk", "6-regime red-team scorecard"),
                 ("IEC 62443", "Supervisory command gating", "Sidecar firewall before PLC/API"),
                 ("GDPR / Air-Gap", "On-prem prompt privacy", "Zero external guardrail API calls")],
        "comp": [("Lakera Guard", "Strong SaaS prompt sec.", "NLP/text focus; cloud-first", "No physical CBF", "Enterprise SaaS"),
                 ("ProtectAI (DeBERTa)", "Popular OSS model", "41.2 ms / 1.37 GB (471x slower)", "No unit/state CBF", "OSS + Ent."),
                 ("NVIDIA NeMo Guard.", "Ecosystem integration", "LLM-loop latency", "Not C++20 CBF", "OSS + HW tie"),
                 ("Guardrails AI", "Python schema checks", "Not sub-100 us inline", "No plant ODE", "OSS + SaaS"),
                 ("BoundAI (Aryorithm)", "87.37 us / 132.8 MB", "Physical unit + state CBF", "0.00% UPAR*", "Sidecar SDK")],
        "gtm": "Open-source a clean MCP unit-confusion + CBF policy validator for instant robotics/AI-dev adoption; convert regulated teams needing air-gapped SLAs, policy authoring, and audit logs to EUR 4K pilots and Team/Enterprise tiers.",
        "ops": "Zero-hardware Docker/gRPC sidecar container + Python/C++ SDK running inside customer VPCs or air-gapped clusters.",
        "pricing": [("Design-Partner Pilot", "EUR 4,000", "30-day POC", "1 agentic workflow + red-team"),
                    ("Team Tier", "EUR 2,000/mo", "Monthly SaaS/on-prem", "Single cluster / agent fleet"),
                    ("Enterprise Tier", "EUR 7,500/mo", "Annual SLA", "Multi-plant + custom CBF + audit")],
        "unit_price": 2000, "cogs_pct": 0.14, "y1_opex": 145000, "y2_opex": 340000, "y3_opex": 640000,
        "rev_base": (54500, 231000, 624000), "uof_target": 400000,
        "uof_split": [("MCP/Agentic SDK & Live Red-Teaming", 0.50, "Multi-model frontier-agent tests beyond 6 regimes"),
                      ("Design-Partner Pilots & OSS Community", 0.25, "Open-source checker + 2-3 robotics/industrial pilots"),
                      ("EU AI Act Mapping, Legal & Trademark", 0.15, "Spinout readiness, IP assignment, domain"),
                      ("GPU / API Red-Team Compute & Buffer", 0.10, "Automated adversarial evaluation farm")],
        "hires": "AI-Agent Security Engineer (MCP/LLM red-teaming) + Enterprise AI GTM Lead + founder.",
        "roadmap": [("Q1 (M1-M3)", "Package Docker/gRPC sidecar + OSS MCP unit-confusion checker", "OSS launch + 2 AI-accel apps"),
                    ("Q2 (M4-M6)", "Live multi-model red-team benchmark; onboard 2 design partners", "2 signed pilot evaluations"),
                    ("Q3-Q4 (M7-M12)", "Convert to Team/Enterprise tiers; evaluate separate VC seed", "EUR 4K-10K+ MRR target"),
                    ("Y2 H1-H2", "Scale robotics & industrial-copilot integrations", "7+ Team / 4+ Ent. accounts (Base)")],
        "risks": [("Crowded LLM-guardrail VC", "High / High", "Lakera/ProtectAI well funded", "Stay laser-focused on *physical/tool* agents"),
                  ("Narrow 6-regime benchmark", "Med / High", "VCs want live frontier-agent proof", "Run multi-model MCP red-team suite in Q2"),
                  ("FGSM/PGD L3 fragility", "Med / Med", "P50 drops 0.844 -> 0.739", "Keep deterministic CBF clamp mandatory"),
                  ("Zero external partners", "High / Med", "Pre-revenue today", "Use OSS MCP demo for inbound leads"),
                  ("Domain/trademark check", "Med / Low", "Unverified brand availability", "Screen BoundAI/GuardRail Physics/TRiSMGate"),
                  ("Policy authoring friction", "Med / Med", "Users must define physical bounds", "Ship pre-built SI-unit & industrial templates")],
        "artifact": "same_machine_genai_copilot_benchmark_papers/ + journal_prop26/elsevier/ + thesis_prop26_trism_cbf_copilot/",
    },
    {
        "id": 13, "name": "CalibEdge / PlattGuard / DriftProof AI", "tier": "Tier A",
        "verdict": "CONDITIONAL - Launch as ProtoProof Add-On Module First", "model_kind": "cond",
        "tagline": "9.4 KB calibrated TinyML anomaly QA, Theorem 1 rare-class guard, and FGSM/PGD audits",
        "mandate": "Help edge-AI and predictive-maintenance teams eliminate silent anomaly-model failures (synthetic overfitting, rare-class Platt inversion, drift, and excessive sklearn CPU latency) via opset-17 ONNX qualification.",
        "problem": "Anomaly detectors trained on synthetic data fail on real field telemetry, silently invert AUROC under rare-event (<1%) Platt calibration, and stall edge CPUs under heavy tree/density ensembles.",
        "cost_inaction": "Missed incipient faults in industrial assets, inverted alarm confidence, and missed real-time deadlines on low-power edge CPUs.",
        "arch": "Leak-free PyTorch->ONNX opset-17 exporter + ORT/OpenVINO parity check + Theorem 1 Wald sign-consistency guard (z < -1.96 AND n1_cal >= 100) + FGSM/PGD-10/drift/dropout stress suite.",
        "proof1": "Paper B Expanded v2: 100/100 single-file opset-17 ONNX models (9.4 KB ea., 962,600 B total, max |ORT-OV| <= 1.07e-6) across 11 real corpora; mean ECE cut 3.37x (0.23909->0.07102); Theorem 1 rescued 6/6 rare hai_86ch pillars (+0.3567 mean AUROC).",
        "proof2": "Stage 6 batch-1 ORT p50 (3.4-3.8 us, 9.4 KB): 19-21x faster than PCA-RE, 21-24x vs. OC-SVM, 861-997x vs. LOF, 932-1,012x vs. IsolationForest; beats IFo on 6/6 valid datasets & leads outright on BATADAL, GenAI, HDFS v1.",
        "lineage": "same_machine_real_l3_onnx_100pillar_papers/ (7/7 PASS, 8-16 pp., 0.0pt, 36 refs, 7 figs, stage0..6); ~/.sentinel/models/calibrated_real_v2/.",
        "buyer": "TinyML, predictive-maintenance, and industrial MLOps teams deploying anomaly models on edge CPUs.",
        "champion": "MLOps / Edge-AI Tech Lead", "evaluator": "ML Engineer checking ECE & latency",
        "economic": "VP Data Science / OEM Head of AI", "blocker": "Tight standalone budgets for calibration tools",
        "regs": [("EU AI Act Art. 15", "Accuracy, robustness & calibration logs", "ECE + FGSM/PGD + Theorem 1 JSON"),
                 ("ISO/IEC 24029", "Neural-network robustness assessment", "Noise/drift/dropout stress suite"),
                 ("No Point-Adjust", "Honest scientific V&V", "Point-wise AUROC/PR-AUC/F1/FPR95")],
        "comp": [("Arize / WhyLabs", "Cloud ML observability", "Heavy SaaS, cloud focus", "No 9.4 KB edge ONNX", "High SaaS"),
                 ("Evidently / Cleanlab", "Great data/tabular QA", "Python-heavy, no ORT/OV", "No Platt sign guard", "OSS + Ent."),
                 ("Giskard", "LLM/ML testing", "No industrial edge focus", "No sub-4 us bench", "OSS + Ent."),
                 ("CalibEdge (Module)", "Thm. 1 + 3.4 us ONNX", "11 real corpora tested", "Zero-leakage CLI", "EUR 1K-3K add-on")],
        "gtm": "Zero-CAC upsell inside ProtoProof: offer EUR 1K-3K TinyML Model Qualification whenever an OEM client also ships an onboard anomaly detector. Open-source Theorem 1 guard snippet for inbound leads.",
        "ops": "Dockerized Python CLI outputting verified .onnx + JSON ledger + PDF audit summary; zero customer data leaves local runner.",
        "pricing": [("ProtoProof Add-On Audit", "EUR 2,000 avg", "Fixed fee (1K-3K)", "Single model family QA"),
                    ("Future Dev CLI License", "EUR 99-499/mo", "Recurring (Phase 2)", "Automated CI calibration")],
        "unit_price": 2000, "cogs_pct": 0.14, "y1_opex": 18000, "y2_opex": 48000, "y3_opex": 95000,
        "rev_base": (4000, 14000, 42000), "uof_target": 55000,
        "uof_split": [("Automated CSV/Parquet Connectors", 0.45, "Replace per-dataset scripts with plug-and-play ingestion"),
                      ("CI Report & Dashboard CLI", 0.30, "Self-serve HTML/PDF calibration report"),
                      ("Theorem 1 OSS Package & Docs", 0.25, "PyPI/community lead-gen release")],
        "hires": "Part-time MLOps engineer only after >=5 paid add-ons.",
        "roadmap": [("Q1-Q2 Y1", "Submit Paper B v2 to IEEE TII/TIFS; bundle as ProtoProof add-on", "2 add-on sales"),
                    ("Q3-Q4 Y1", "Release OSS Theorem 1 Platt guard + generic CLI", "Community stars + inbound"),
                    ("Y2", "Consider standalone SaaS only if >=5 recurring teams demand it", "Spinout go/no-go gate")],
        "risks": [("Weak standalone budget", "High / High", "Hard to sell calibration alone", "Bundle strictly inside ProtoProof first"),
                  ("69/100 proxy models", "Med / Med", "No open nuclear/fusion telemetry", "Disclose honestly; test client's real data"),
                  ("MSL window-lag negative", "Low / Low", "0.5102 -> 0.3817 point-wise", "Honest documentation + domain-specific nets"),
                  ("PGD-10 vulnerability", "Med / Med", "Drops P31 to 0.3058", "Recommend L2 CBF shield alongside"),
                  ("No GUI / connectors", "Med / Low", "Script-based today", "Productize CLI before scaling"),
                  ("P25 single-class slice", "Low / Low", "First 2,500 rows uniform", "Always use stratified/full eval splits")],
        "artifact": "same_machine_real_l3_onnx_100pillar_papers/ + track2_paper_b_l3_onnx/",
    },
    {
        "id": 14, "name": "WaveCare / StillSense / ZeroCam Health", "tier": "Tier A",
        "verdict": "CONDITIONAL - Partner-Triggered Vertical Spinout Only", "model_kind": "cond",
        "tagline": "Camera-free, zero-disk-leak Wi-Fi CSI elder-care and fall/presence monitoring",
        "mandate": "Deliver dignified, privacy-preserving ambient presence and fall-risk monitoring in senior-living and hospital rooms using commodity Wi-Fi CSI with zero camera hardware and zero disk-persisted biometric PII.",
        "problem": "Elderly falls go undetected at night; wearables are forgotten, cameras are rejected in private bedrooms/bathrooms (GDPR/HIPAA/dignity), and naive RF sensing floods staff with false alarms under slow frailty drift.",
        "cost_inaction": "Delayed emergency response after falls, legal liability from camera leaks, and caregiver alarm fatigue.",
        "arch": "Project #4 Wi-Fi CSI pipeline (Zenodo 25020011 362k pkts + HF aselya9185 15k windows) + volatile RAM-only ShmRing (0.0 MB disk leak) + DC-shift equivariance + assistive jerk CBF + SKU #43.",
        "proof1": "Project #4: 16.01 ns volatile RAM-only ShmRing (0.0 MB disk leak); 12.83 ns assistive Nagumo CBF (-50.3% impact jerk); DC-shift equivariance collapses frailty-drift FQR 98.24% -> 0.53% (0.9889 Clean/Drift F1, 0.9944 RF Jamming F1).",
        "proof2": "Paper B v2 (15 WiFi CSI 64-subcarrier pillars): mean AUROC 0.9992 [0.9975, 0.9995], beating Stage 4 IsolationForest (0.5501) and PCA (0.6867).",
        "lineage": "same_machine_wifi_csi_health_papers/ (7 PDFs, Tier A, IEEE IoT-J / JBHI target); cached 2.7G CSI corpora; SKU #43.",
        "buyer": "Senior-living chains, nursing homes, home-health providers, hospitals, and ISP smart-home router partners.",
        "champion": "Director of Care Operations / Innovation", "evaluator": "Facility IT / Privacy Officer (DPO)",
        "economic": "CEO / Healthcare Group Procurement", "blocker": "90-180 day clinical pilots; router chipset access",
        "regs": [("GDPR Privacy", "Zero biometric disk storage", "Volatile RAM-only ShmRing (0 MB leak)"),
                 ("HIPAA", "Protected room-level health info", "SKU #43 non-video isolation"),
                 ("EU MDR (Risk)", "Medical-device classification", "Position non-diagnostic wellness first")],
        "comp": [("Origin Wireless / Cognitive", "Broad ISP WiFi Motion", "Less focus on drift FQR", "Closed cloud", "ISP bundle"),
                 ("Vayyar (60GHz radar)", "High fall accuracy", "Dedicated radar HW cost", "Per-room install", "Hardware+SaaS"),
                 ("Kami Vision (camera)", "Rich event video", "Privacy/camera rejection", "Cloud/PII risk", "Per-cam SaaS"),
                 ("WaveCare (Concept)", "RAM-only 0B leak", "0.53% drift FQR", "No camera needed", "EUR 10-35/rm/mo")],
        "gtm": "Do NOT run solo alongside OT security. Submit Project #4 to IEEE IoT-J/JBHI to attract healthcare-lab partners; trigger spinout ONLY with a signed facility LOI or AAL grant.",
        "ops": "Edge Wi-Fi mini-hub / router-SDK deployment; requires physical multi-room RF calibration per floorplan.",
        "pricing": [("Partner Pilot (5-10 rooms)", "EUR 3,000-5,000", "90-day trial", "Senior-living / university lab"),
                    ("Facility SaaS", "EUR 10-35/room/mo", "Annual per-room", "Multi-site care chains")],
        "unit_price": 240, "cogs_pct": 0.22, "y1_opex": 12000, "y2_opex": 95000, "y3_opex": 220000,
        "rev_base": (0, 24000, 144000), "uof_target": 150000,
        "uof_split": [("Physical Wi-Fi Chipset & Room Lab", 0.40, "ESP32-S3/AX200/Nexmon multi-room hardware trials"),
                      ("Clinical / Elder-Care PilotOps", 0.35, "Partner facility setup, staff feedback, ethics/IRB"),
                      ("Privacy/MDR Legal Classification", 0.15, "Confirm non-diagnostic wellness vs. Class I/IIa"),
                      ("Contingency", 0.10, "RF hardware spares & travel")],
        "hires": "Activate healthcare co-founder / IoT product lead ONLY upon signed LOI.",
        "roadmap": [("Q1-Q2 Y1", "Submit Project #4 to IEEE IoT-J/JBHI; keep dormant commercially", "Partner outreach via paper"),
                    ("Q3-Q4 Y1", "Go/no-go gate: signed facility LOI or AAL health grant?", "Spin out ONLY if YES"),
                    ("Y2", "Run 10-room physical pilot on commodity Wi-Fi chipsets", "Real-world FQR validation")],
        "risks": [("Unrelated sales motion", "High / High", "Completely different buyer from OT", "Keep dormant until partner leads"),
                  ("Chipset fragmentation", "High / Med", "CSI APIs vary by Wi-Fi silicon", "Standardize on 1 reference mini-hub"),
                  ("Medical-device MDR", "Med / High", "Diagnosis claims trigger heavy audit", "Strict non-diagnostic wellness copy"),
                  ("Multipath room drift", "Med / Med", "Furniture/pet movement noise", "Physical multi-room pilot required"),
                  ("No clinical trial yet", "High / Med", "Public datasets only today", "Require IRB/partner facility test"),
                  ("Founder distraction", "High / High", "Splits focus from Aryorithm", "Do not allocate solo cycles now")],
        "artifact": "same_machine_wifi_csi_health_papers/ + vision-guard/",
    },
    {
        "id": 15, "name": "OrbitLock / TeleShield (Space & UAV Licensing Label)", "tier": "Tier B",
        "verdict": "NO - OEM Licensing & Grant Label Only", "model_kind": "oem",
        "tagline": "External aerospace/UAV branding wrapper for ccsds-guard & Project #5 assets",
        "mandate": "Provide a clean sector-specific brand label when submitting Aryorithm aerospace R&D consortia (ESA, NATO DIANA) or negotiating ground-station OEM licenses—never an independent venture.",
        "problem": "Orbital and UAV telecommand links demand ultra-lightweight, fuzz-hardened protection against spoofing, replay, and invalid floating-point waypoints.",
        "cost_inaction": "Ground-station latency bottlenecks and unverified command ingestion pipelines.",
        "arch": "Wraps ccsds-guard (#5, 26.3 KB .so), ESA OPSSAT-AD/NASA MSL ONNX profiles, Project #5 rover-slip CBF, and SKUs #11-#17, #19-#20, #35.",
        "proof1": "9/9 unit tests; 5.9 ns/pkt -O3 .so (168.56 Mpps); 23.14M fuzz runs (0 findings); OPSSAT-AD 0.9444 mean AUROC.",
        "proof2": "22.68 ns CCSDS check vs. 158.5 us ccsdspy; 12.12 ns rover-slip CBF; 7-venue Project #5 suite (9-17 pp.).",
        "lineage": "ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/ + Paper B/C v2.",
        "buyer": "ESA/NATO DIANA grant officers, CubeSat primes, and tactical UAV integrators.",
        "champion": "Mission Security Engineer", "evaluator": "Flight/Ground Software Lead",
        "economic": "Program Director / Grant Panel", "blocker": "18-36 mo. procurement + ITAR/dual-use",
        "regs": [("ECSS / DO-178C", "Space/airborne assurance", "Pre-audit software verification only"),
                 ("EU Dual-Use / ITAR", "Export controls", "Legal review required prior to sale"),
                 ("CCSDS 132/133", "Space telecommand security", "Native anti-replay + header parser")],
        "comp": [("Internal Prime R&D", "Flight heritage", "Slow/expensive", "Bespoke", "Internal budget"),
                 ("ccsdspy", "OSS Python", "158.5 us (slow)", "Forensic only", "Free OSS"),
                 ("OrbitLock (Label)", "5.9 ns C++20", "23.1M fuzz runs", "OPSSAT 0.9444", "Grant/NRE")],
        "gtm": "Attach exclusively to non-dilutive ESA BIC / NATO DIANA / Horizon Space consortium bids under Aryorithm.",
        "ops": "Zero standalone infrastructure; shares ccsds-guard codebase completely.",
        "pricing": [("Consortium Grant WP", "EUR 50,000+", "Non-dilutive", "ESA / NATO DIANA"),
                    ("Ground-Station NRE", "EUR 25,000", "One-time fee", "OEM integration")],
        "unit_price": 25000, "cogs_pct": 0.20, "y1_opex": 5000, "y2_opex": 15000, "y3_opex": 30000,
        "rev_base": (0, 25000, 50000), "uof_target": 30000,
        "uof_split": [("Proposal Authoring & Legal", 0.50, "Grant bids + export-control check"),
                      ("ARM64 Ground-Station Port", 0.50, "Triggered only upon award")],
        "hires": "None without awarded grant.",
        "roadmap": [("Y1", "Keep as passive grant label under Aryorithm", "1-2 bids submitted"),
                    ("Y2", "Execute hardware tests only if grant/NRE awarded", "Partner SDR/UAV test")],
        "risks": [("Capital intensity", "High / High", "Space HW costs far exceed software", "Stay strictly ground-side & grant-funded"),
                  ("Export control", "Med / High", "Dual-use rules restrict buyers", "Screen jurisdictions legally"),
                  ("No flight heritage", "High / Med", "No orbital test logged", "Target ground stations first"),
                  ("Long cycles", "High / High", "18-36 mo. sales", "No standalone startup"),
                  ("NASA MSL raw score", "Low / Med", "0.6115 honest point-wise", "Disclose transparently"),
                  ("Brand overlap", "Low / Low", "Shares tech with #5", "Merge cleanly into Aryorithm appendix")],
        "artifact": "ccsds-guard/ + project5_aerospace_robotics_benchmark_papers/",
    },
    {
        "id": 16, "name": "SliceGuard / GridWire / QuantWire (OEM Label)", "tier": "Tier B",
        "verdict": "NO - Carrier / Appliance OEM Licensing Label Only", "model_kind": "oem",
        "tagline": "External telecom, substation-L2 & HFT branding wrapper for net-guard",
        "mandate": "Serve as the OEM licensing brand for SmartNIC, private-5G, digital-substation, and low-latency trading integrators licensing net-guard inside Aryorithm.",
        "problem": "GTP-U slice hopping, O-RAN E2 spoofing, IEC 61850 GOOSE/SV tampering, and HFT fat-finger orders evade slow DPI appliances.",
        "cost_inaction": "5G slice breach, false substation relay trip, or catastrophic trading error.",
        "arch": "Wraps net-guard (#6, 26.3 KB .so), OpenSSL 3.5.5 ML-KEM hooks, and SKUs #21-#28, #30.",
        "proof1": "10/10 unit tests; 6.1 ns/pkt -O3 .so (163.01 Mpps, 13.0 MB RSS); 25.29M fuzz runs (0 findings).",
        "proof2": "Paper B v2: BETH 0.9746 AUROC, HDFS v1 0.9879 (Stage 6 at 3.5 us).",
        "lineage": "net-guard/ + Paper C v2 + Paper B v2.",
        "buyer": "SmartNIC/DPU OEMs, private-5G campus vendors, substation IED makers.",
        "champion": "Network Appliance Architect", "evaluator": "DPDK/XDP Lead",
        "economic": "OEM VP Product", "blocker": "Carrier RFPs + missing physical DPU lab",
        "regs": [("3GPP / O-RAN WG11", "5G/E2 security", "GTP-U + SCTP parser"),
                 ("IEC 62351", "Grid L2 protection", "GOOSE/SV validators"),
                 ("NIST FIPS 203/204", "PQC readiness", "ML-KEM/ML-DSA integration")],
        "comp": [("Nokia / Ericsson", "Carrier scale", "Closed/high cost", "No HFT/GOOSE", "Bundle"),
                 ("Palo Alto 5G", "Enterprise brand", "Heavier footprint", "No L2 grid", "High ACV"),
                 ("SliceGuard (Label)", "6.1 ns / 26.3 KB", "5 protocols + PQC", "25.3M fuzz", "OEM NRE")],
        "gtm": "No standalone sales; feed leads via ProtoProof GTP-U/GOOSE/TLS parser audits into OEM SDK discussions.",
        "ops": "Shares net-guard codebase identically; zero extra maintenance cost.",
        "pricing": [("OEM NRE", "EUR 30,000", "One-time fee", "Appliance port"),
                    ("Royalty", "EUR 250-1,000/unit", "Per appliance", "Production shipments")],
        "unit_price": 30000, "cogs_pct": 0.18, "y1_opex": 5000, "y2_opex": 12000, "y3_opex": 25000,
        "rev_base": (0, 0, 60000), "uof_target": 30000,
        "uof_split": [("Hardware NIC Testbed", 0.70, "Partner/lab 25G/100G line-rate proof"),
                      ("SDK Docs & Examples", 0.30, "C API integration guide")],
        "hires": "None without OEM NRE.",
        "roadmap": [("Y1", "Keep dormant; sell GTP-U/GOOSE fuzzing via ProtoProof", "Audit pipeline"),
                    ("Y2", "Execute hardware NIC port only if partner signs NRE", "First royalty deal")],
        "risks": [("No DPU/SmartNIC locally", "High / Med", "No BlueField-3/IPU benchmark", "State honestly; use partner lab"),
                  ("Carrier RFP duration", "High / High", "12-24 mo. cycles", "No standalone company"),
                  ("Incumbent lock-in", "High / Med", "Deep telecom contracts", "Target boutique private-5G OEMs"),
                  ("HFT bar", "Med / Low", "Sub-us determinism audits", "Keep optional"),
                  ("Focus drag", "High / Med", "Splits founder focus", "Strict freeze"),
                  ("Brand duplication", "Low / Low", "Wraps #6", "Retain strictly as OEM label")],
        "artifact": "net-guard/ + same_machine_libfuzzer_dissectors_papers/",
    },
    {
        "id": 17, "name": "CobotBarrier / KinemaSafe (Robotics OEM Label)", "tier": "Tier B",
        "verdict": "NO - Embedded Robotics OEM Licensing Label Only", "model_kind": "oem",
        "tagline": "External robotics & auto branding wrapper for motion-guard + Prop #17 v2",
        "mandate": "Provide a focused brand label when licensing motion-guard and Prop #17 survival-TTB algorithms to robotics, AMR, automotive, or surgical OEMs who own physical safety certification.",
        "problem": "Dynamic kinematic hazards and malicious CAN-FD/EtherCAT commands outpace static emergency stops and torque clamps.",
        "cost_inaction": "Workplace collisions, equipment damage, and delayed ISO 10218/26262 approvals.",
        "arch": "Wraps motion-guard (#7, 22.1 KB .so) + ISO 15066 SSM + Prop #17 v2 survival TTB (-84.8% jerk attenuation across 5 Docker twins).",
        "proof1": "10/10 unit tests; 3.3 ns/pkt -O3 .so (303.73 Mpps); 30.65M fuzz runs (0 findings).",
        "proof2": "Prop #17 v2 (journal_prop17/elsevier_v2/, 13 pp., 52/55 Q1 refs; 111-pp. thesis): -84.8% jerk across 74,018 HW windows.",
        "lineage": "motion-guard/ + journal_prop17/elsevier_v2/ + thesis_prop17_integrated_5scenarios_v2/ + Project #5.",
        "buyer": "Cobot/AMR/mining/auto/surgical OEMs and robotics research labs.",
        "champion": "Functional Safety Lead", "evaluator": "Control/Motion Engineer",
        "economic": "VP Engineering / Safety Board", "blocker": "ISO cert cost & product liability",
        "regs": [("ISO 10218/15066", "Cobot speed/separation", "SSM software barrier"),
                 ("ISO/SAE 21434", "Auto CAN-FD cybersecurity", "30.6M+ fuzz proof"),
                 ("IEC 61508 / 26262", "Functional safety", "OEM-led external cert")],
        "comp": [("Beckhoff TwinSAFE", "HW safety cert", "Costly/fixed logic", "No ML TTB", "Safety HW"),
                 ("Pilz", "Trusted PLC brand", "Hardware bound", "Slow cyber patch", "PLC stack"),
                 ("CobotBarrier (Label)", "3.3 ns + -84.8% jerk", "30.6M fuzz runs", "RESS-ready paper", "OEM royalty")],
        "gtm": "Submit Triad 2 (Prop #17 v2) to Elsevier RESS; sell CAN-FD/EtherCAT audits via ProtoProof; engage robotics OEMs strictly via NRE/royalty.",
        "ops": "Shares motion-guard codebase completely; zero standalone burn.",
        "pricing": [("OEM SDK NRE", "EUR 25,000", "One-time fee", "Controller port"),
                    ("Per-Robot Royalty", "EUR 25-150/unit", "Volume production", "Embedded license")],
        "unit_price": 25000, "cogs_pct": 0.18, "y1_opex": 5000, "y2_opex": 12000, "y3_opex": 25000,
        "rev_base": (0, 0, 50000), "uof_target": 30000,
        "uof_split": [("Cobot/CAN-FD HIL Lab", 0.65, "Real motor/bus validation via uni partner"),
                      ("RESS Submission & Outreach", 0.35, "Academic credibility driving OEM inbound")],
        "hires": "None without OEM NRE.",
        "roadmap": [("Y1", "M.Sc. defense + submit Prop #17 v2 to Elsevier RESS", "Published Q1 paper"),
                    ("Y2", "Joint university robotics HIL pilot if partner commits", "HIL validation report")],
        "risks": [("Physical-injury liability", "Med / Critical", "High legal barrier", "OEM holds cert & insurance"),
                  ("No physical robot rig", "High / Med", "Docker/RK4 only locally", "Partner with uni robotics lab"),
                  ("Cert cost", "High / High", "Six-figure audit", "Never fund standalone"),
                  ("Long OEM cycles", "High / Med", "12-24 mo. design-ins", "Monetize audits via ProtoProof"),
                  ("Brand overlap", "Low / Low", "Wraps #7", "Keep inside Aryorithm appendix"),
                  ("Focus risk", "Med / Med", "Splits founder cycles", "Passive status only")],
        "artifact": "motion-guard/ + journal_prop17/elsevier_v2/ + thesis_prop17_integrated_5scenarios_v2/",
    },
    {
        "id": 18, "name": "TwinQual / CyberActuary (Assurance & Risk Lab)", "tier": "Tier B",
        "verdict": "NO - Grant / Consulting Unit Inside Aryorithm", "model_kind": "asset",
        "tagline": "Coupled RK4 digital-twin qualification and analytical cyber-risk advisory unit",
        "mandate": "Generate occasional non-dilutive R&D grant work-packages and bespoke assurance/insurer advisory engagements leveraging Aryorithm's 24 RK4 digital twins and deterministic P16 OpVaR formula.",
        "problem": "Cyber-insurers and regulators rely on qualitative IT questionnaires that cannot quantify physical-outage margin (min h(x)) across coupled CPS assets.",
        "cost_inaction": "Mispriced industrial cyber premiums and weak pre-audit assurance testing.",
        "arch": "sentinel-century-pillars (8/8 CTest, 24/24 RK4 twins, 2M zero-heap soaks) + P16 deterministic OpVaR formula + Sentinel-50-CPS / qual-v3 (50/50 PASS).",
        "proof1": "sentinel-century-pillars 8/8 CTest PASS (0.16s, -Werror, 24 RK4 twins); qual-v3 50/50 PASS (50/50 1-byte tamper caught).",
        "proof2": "preprint_industrial_qualification_v2 (23 pp.); planned Sentinel-78-CPS / qual-v4.0 (Directive #11).",
        "lineage": "sentinel-century-pillars/ + sentinel-cps-qual-v3/ + preprint_industrial_qualification_v2/.",
        "buyer": "Cyber-insurance research teams, national cert labs, regulators, and Horizon/EU grant consortia.",
        "champion": "Cyber Risk Modeler / Lab Director", "evaluator": "Actuarial / Testing Engineer",
        "economic": "Chief Underwriting Officer / Grant PI", "blocker": "P16 lacks historical claims calibration",
        "regs": [("EU NIS2", "Stress-testing & resilience audits", "RK4 fault-storm scenarios"),
                 ("Actuarial Standards", "Claims-backed loss calibration", "Gap: analytical model only today")],
        "comp": [("Kovrr / CyberCube", "Historical claims data", "IT-centric, less physics", "High SaaS", "Ent. SaaS"),
                 ("TUV / DNV Labs", "Accredited cert authority", "Slow/expensive custom", "Trusted brand", "Consulting"),
                 ("TwinQual (Unit)", "Runnable RK4 twins", "No claims dataset yet", "23-pp. preprint", "Bespoke/grant")],
        "gtm": "Opportunistic only: include as a work-package inside EU Horizon / Digital Europe / insurer research grants—never pursue VC funding as a standalone SaaS startup.",
        "ops": "Founder + university co-PIs delivering bespoke reports/code bundles inside project-based contracts.",
        "pricing": [("Bespoke Twin Assessment", "EUR 15,000-40,000", "Project fee", "Custom plant modeling"),
                    ("Grant Work-Package", "EUR 50,000+", "Non-dilutive", "EU/national consortium")],
        "unit_price": 20000, "cogs_pct": 0.30, "y1_opex": 8000, "y2_opex": 18000, "y3_opex": 30000,
        "rev_base": (0, 20000, 40000), "uof_target": 25000,
        "uof_split": [("Sentinel-78-CPS / v4.0 (Dir. #11)", 0.60, "Expand twin/capture library"),
                      ("Insurer Research Outreach", 0.40, "Whitepaper & consortium pitching")],
        "hires": "None; project-based contractors/students only if funded.",
        "roadmap": [("Y1", "Keep passive; include P16/twins in grant WPs if relevant", "1 joint proposal"),
                    ("Y2", "Execute Sentinel-78-CPS / v4.0 if grant or Scientific Data warrants", "v4.0 release")],
        "risks": [("No historical claims data", "High / High", "P16 is analytical only", "Never claim actuarial underwriting cert"),
                  ("Non-repeatable revenue", "High / Med", "Consulting-style work", "Keep inside Aryorithm as unit"),
                  ("VC mismatch", "High / High", "Not venture-scalable", "Do NOT pitch VCs standalone"),
                  ("Directive #11 deferred", "Med / Low", "v4.0 not built yet", "Deliver only if funded"),
                  ("Scope creep", "Med / Med", "Custom physics models take weeks", "Cap fixed-fee scope strictly"),
                  ("Accreditation gap", "Low / Med", "Not TUV/DNV accredited", "Position as pre-audit research lab")],
        "artifact": "sentinel-century-pillars/ + preprint_industrial_qualification_v2/",
    },
    {
        "id": 19, "name": "Extreme-Physics Pillar IP (P05-P99 Research Backlog)", "tier": "Tier B",
        "verdict": "NO - Long-Term Patent & Academic Research Backlog (NOT a Startup)", "model_kind": "asset",
        "tagline": "Compile-time catalog of analytical physical-safety invariants for frontier infrastructure",
        "mandate": "Preserve and selectively publish or patent analytical barrier predicates spanning fusion, nuclear MSR, EUV, quantum, hypersonic, and bio-safety domains—strictly as long-horizon research IP.",
        "problem": "Frontier-infrastructure systems lack reusable software representations linking classical physical safety inequalities (Kantrowitz, Sutton-Graves, Preston MRR, Coulomb stress, Monod, CHSH) to cyber monitoring.",
        "cost_inaction": "Loss of long-term IP differentiation and missed national-lab collaboration opportunities.",
        "arch": "Header-only C++20 tier0-tier4.hpp inside sentinel-century-pillars/ (static_assert 100/100 kPillarRegistry, -Werror, zero-heap) paired with 69 L3-DOMAIN-PROXY opset-17 ONNX models.",
        "proof1": "100/100 compile-time registry verified; 8/8 CTest PASS (0.16s, -Werror).",
        "proof2": "69/100 proxy ONNX models verified opset-17 in calibrated_real_v2/ (mean AUROC 0.7419, explicitly labeled L3-DOMAIN-PROXY in Paper B v2).",
        "lineage": "century_100_pillars_and_150_candidates.pdf (5 pp.); sentinel-century-pillars/; Paper B v2 Appendix Table A1/A2.",
        "buyer": "NOT a commercial customer market: national energy/nuclear/space labs, frontier-science grant committees, patent offices.",
        "champion": "National Lab PI / Control-Theory Professor", "evaluator": "Domain Physicist / Patent Counsel",
        "economic": "Long-horizon R&D grant / patent office", "blocker": "Zero physical rigs, real field data, or L4 solvers",
        "regs": [("Domain-Specific", "NRC / ITER / BSL-4 / FAA / EUV", "Strictly out of current commercial scope")],
        "comp": [("National Lab Control Groups", "Physical plant access", "Closed/domain-siloed", "No unified C++ ABI", "Public R&D"),
                 ("Academic CPS Labs", "Deep formal proofs", "Prototype MATLAB/Python", "No .so runtime", "Grant R&D"),
                 ("P05-P99 Catalog", "Unified 100-pillar ABI", "Header-only C++20", "Proxy ML only", "Research IP")],
        "gtm": "DO NOT pitch commercially to enterprise CISOs or seed VCs. Reference strictly in academic vision sections, patent disclosures, or national-lab R&D partnerships.",
        "ops": "Zero ongoing burn (header-only static repository); archive cleanly alongside monographs.",
        "pricing": [("Commercial Revenue", "EUR 0", "Not a commercial product", "Research IP only"),
                    ("Strategic Value", "Patents / Grants", "Long-horizon optionality", "National-lab partnerships")],
        "unit_price": 0, "cogs_pct": 0.0, "y1_opex": 1000, "y2_opex": 2000, "y3_opex": 3000,
        "rev_base": (0, 0, 0), "uof_target": 10000,
        "uof_split": [("Prior-Art / Provisional Patent Review", 0.70, "Select 1-2 strongest novel barrier encodings"),
                      ("Archival Monograph Maintenance", 0.30, "Academic DOI preservation")],
        "hires": "Zero commercial headcount.",
        "roadmap": [("Y1", "Keep cleanly archived; cite in academic appendix only", "Zero commercial distraction"),
                    ("Y2+", "Extract single pillar only if a national lab funds real plant HIL", "Opportunistic joint grant")],
        "risks": [("Credibility damage", "Critical / High", "Pitching fusion/nuclear startups w/o rigs fails", "NEVER pitch standalone commercially"),
                  ("Proxy ML caveat", "High / Med", "69/100 ONNX use proxy telemetry", "Always disclose L3-DOMAIN-PROXY"),
                  ("Missing L4 solvers", "Med / Med", "No Z3/dReal/Lean 4 locally", "Do not claim mechanized formal proof"),
                  ("No physical rigs", "Critical / Med", "No MSR/EUV/QKD/dilution fridge", "Academic analytical models only"),
                  ("Patent cost", "Med / Low", "Broad filings drain cash", "File only on partner-validated pillars"),
                  ("Scope creep", "High / High", "100 pillars can hijack founder focus", "Strict freeze until Wave-1 revenue")],
        "artifact": "sentinel-century-pillars/include/century/tier*.hpp + century_100_pillars_and_150_candidates.pdf",
    },
]


def calc_3yr(e: dict[str, Any]) -> list[tuple[str, str, int, int, int, int, int, int]]:
    """Returns deterministic (scenario, year, rev, cogs, gp, opex, ebit, cum_cash) rows."""
    r1, r2, r3 = e["rev_base"]
    o1, o2, o3 = e["y1_opex"], e["y2_opex"], e["y3_opex"]
    cogs_r = e["cogs_pct"]
    out = []
    for label, mult, omult in [("Conservative", 0.55, 0.90), ("Base", 1.00, 1.00), ("Upside", 1.65, 1.25)]:
        cum = 0
        for yr, rb, ob in [("Year 1", r1, o1), ("Year 2", r2, o2), ("Year 3", r3, o3)]:
            rev = int(round(rb * mult))
            cogs = int(round(rev * cogs_r))
            gp = rev - cogs
            opex = int(round(ob * omult))
            ebit = gp - opex
            cum += ebit
            out.append((label, yr, rev, cogs, gp, opex, ebit, cum))
    return out


def build_plan_md(e: dict[str, Any]) -> list[str]:
    fin_rows = calc_3yr(e)
    be_units = (
        "N/A (EUR 0 open/research asset)"
        if e["unit_price"] == 0
        else f"~{max(1, int(round(e['y1_opex'] / (e['unit_price'] * (1.0 - e['cogs_pct'])))))} units/yr @ {eur(e['unit_price'])}"
    )
    lines = [
        f"## Plan #{e['id']}: {e['name']}",
        f"**Tier:** {e['tier']} | **Standalone Startup Verdict:** `{e['verdict']}`  ",
        f"**Tagline:** *{e['tagline']}* | **Artifact:** `{e['artifact']}`",
        "",
        "### 1. Executive Summary & Viability Determination",
        f"{e['mandate']} Verdict: **{e['verdict']}**. Primary proof anchor: {e['proof1']}",
        "",
        "### 2. Strategic Mandate & Positioning",
        f"Core operational mandate inside the Blackbox Sentinel / Aryorithm ecosystem: {e['mandate']} This plan documents scope, technical architecture, verification lineage, realistic market positioning, revenue logic, and risk mitigation—without conflating internal SKUs or open datasets with standalone VC-backable companies.",
        "",
        "### 3. Problem Analysis & Cost of Inaction",
        f"**Problem:** {e['problem']}  ",
        f"**Cost of Inaction:** {e['cost_inaction']}",
        "",
        "### 4. Product & Technical Architecture Specification",
        e["arch"],
        "",
        "### 5. Empirical Verification & Sealed Evidence Ledger",
        f"- **Primary Proof:** {e['proof1']}",
        f"- **Secondary Proof & Baselines:** {e['proof2']}",
        f"- **Provenance & Lineage:** {e['lineage']}",
        "",
        "### 6. Market Segmentation, ICP & Buying Committee",
        f"**Target Market:** {e['buyer']}",
        "",
        "| Role | Persona | Key Objection / Gate |",
        "| :--- | :--- | :--- |",
        f"| Champion | {e['champion']} | Needs fast, verifiable technical proof |",
        f"| Technical Evaluator | {e['evaluator']} | Demands zero-regression & transparent benchmarks |",
        f"| Economic Buyer | {e['economic']} | Budget threshold, ROI, legal liability |",
        f"| Primary Blocker | Process / Compliance | {e['blocker']} |",
        "",
        "*Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to external investor submission—no speculative TAM billions are fabricated here.*",
        "",
        "### 7. Regulatory, Standards & Compliance Alignment",
        "",
        "| Standard / Regime | Requirement Focus | Ecosystem Evidence Produced |",
        "| :--- | :--- | :--- |",
    ]
    for a, b, c in e["regs"]:
        lines.append(f"| {a} | {b} | {c} |")

    lines.extend([
        "",
        "### 8. Competitive Landscape & Honest Positioning",
        "",
        "| Alternative | Key Strength | Limitation / Gap | Deployment / Scope | Cost Profile |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ])
    for row in e["comp"]:
        lines.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} |")

    lines.extend([
        "",
        "### 9. Go-to-Market Strategy, Channels & 90-Day Pilot Playbook",
        e["gtm"],
        "- **Days 1-30:** Identify 20-50 target accounts; send concise technical brief + redacted JSON ledger; offer 20-min scoping call under mutual NDA.",
        "- **Days 31-60:** Execute isolated proof (shadow TAP/SPAN, standalone fuzz harness, or consortium scope) with pre-agreed pass/fail criteria.",
        "- **Days 61-90:** Deliver executive PDF + raw JSON scorecard; request conversion to annual license/retainer or formal evaluation LoR.",
        "",
        "### 10. Operations, Engineering Workflow & Deployment",
        e["ops"],
        "",
        "### 11. Monetization, Pricing Tiers & Unit Economics",
        "",
        "| Tier / Line | Indicative Price | Structure | Target Segment |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for a, b, c, d in e["pricing"]:
        lines.append(f"| {a} | {b} | {c} | {d} |")

    lines.extend([
        "",
        f"**Indicative Year-1 Break-Even (Pre-Revenue Assumption):** {be_units}. Gross margin assumption: {int(round((1.0 - e['cogs_pct']) * 100))}%.",
        "",
        "### 12. Three-Year Illustrative Financial Model & Use of Funds",
        "*PRE-REVENUE PLANNING ASSUMPTIONS ONLY - NOT AUDITED FORECASTS.*",
        "",
        "| Scenario | Year | Revenue | Direct COGS | Gross Profit | OpEx | Net (EBIT) | Cumul. Cash |",
        "| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for sc, yr, rev, cogs, gp, opex, ebit, cum in fin_rows:
        lines.append(f"| {sc} | {yr} | {eur(rev)} | {eur(cogs)} | {eur(gp)} | {eur(opex)} | {eur(ebit)} | {eur(cum)} |")

    lines.extend([
        "",
        f"**Illustrative Capital / Budget Allocation (Target: {eur(e['uof_target'])}):**",
        "",
        "| Allocation Category | Share | Amount | Purpose |",
        "| :--- | :---: | ---: | :--- |",
    ])
    for cat, pct, desc in e["uof_split"]:
        lines.append(f"| {cat} | {int(round(pct * 100))}% | {eur(e['uof_target'] * pct)} | {desc} |")

    lines.extend([
        "",
        "### 13. Organization, Governance & 24-Month Execution Roadmap",
        f"**Founder:** Kamran Saberifard (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]` **Hiring Focus:** {e['hires']}",
        "",
        "| Phase | Key Engineering & Commercial Milestones | Concrete Exit Gate |",
        "| :--- | :--- | :--- |",
    ])
    for ph, ms, ex in e["roadmap"]:
        lines.append(f"| {ph} | {ms} | {ex} |")

    lines.extend([
        "",
        "### 14. Comprehensive Risk Register & Honest Maturity Boundaries",
        "",
        "| Risk Factor | Prob. / Impact | Honest Current State | Concrete Mitigation |",
        "| :--- | :---: | :--- | :--- |",
    ])
    for rk in e["risks"]:
        lines.append(f"| {rk[0]} | {rk[1]} | {rk[2]} | {rk[3]} |")

    lines.extend([
        "",
        "*Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4). Verify trademarks and domain availability prior to external launch.*",
        "",
        "---",
        "",
    ])
    return lines


def build_plan_tex(e: dict[str, Any]) -> str:
    fin_rows = calc_3yr(e)
    be_units = (
        "N/A (EUR 0 open/research asset)"
        if e["unit_price"] == 0
        else f"~{max(1, int(round(e['y1_opex'] / (e['unit_price'] * (1.0 - e['cogs_pct'])))))} units/yr at {eur(e['unit_price'])}"
    )

    reg_tex = "\n".join(f"{tex_esc(a)} & {tex_esc(b)} & {tex_esc(c)} \\\\" for a, b, c in e["regs"])
    comp_tex = "\n".join(" & ".join(tex_esc(x) for x in r) + " \\\\" for r in e["comp"])
    pr_tex = "\n".join(f"{tex_esc(a)} & {tex_esc(b)} & {tex_esc(c)} & {tex_esc(d)} \\\\" for a, b, c, d in e["pricing"])
    fin_tex = "\n".join(
        f"{sc} & {yr} & {eur(rev)} & {eur(cogs)} & {eur(gp)} & {eur(opex)} & {eur(ebit)} & {eur(cum)} \\\\"
        for sc, yr, rev, cogs, gp, opex, ebit, cum in fin_rows
    )
    uof_tex = "\n".join(
        f"{tex_esc(cat)} & {int(round(pct * 100))}\\% & {eur(e['uof_target'] * pct)} & {tex_esc(desc)} \\\\"
        for cat, pct, desc in e["uof_split"]
    )
    rm_tex = "\n".join(f"{tex_esc(a)} & {tex_esc(b)} & {tex_esc(c)} \\\\" for a, b, c in e["roadmap"])
    rk_tex = "\n".join(" & ".join(tex_esc(x) for x in r) + " \\\\" for r in e["risks"])

    safe_title = tex_esc(e["name"])
    return (
        f"\\section{{Plan \\#{e['id']}: {safe_title}}}\n"
        f"{{\\footnotesize\\textbf{{Tier:}} {tex_esc(e['tier'])} $\\cdot$ \\textbf{{Standalone Startup Verdict:}} {tex_esc(e['verdict'])}\\\\\n"
        f"\\textbf{{Tagline:}} \\emph{{{tex_esc(e['tagline'])}}}\\\\\n"
        f"\\textbf{{Artifact Reference:}} \\nolinkurl{{{e['artifact']}}}}}\\vspace{{4pt}}\\hrule\\vspace{{4pt}}\n\n"
        f"\\subsection*{{1. Executive Summary \\& Viability Determination}}\n"
        f"{{\\small {tex_esc(e['mandate'])} \\textbf{{Verdict:}} {tex_esc(e['verdict'])}. \\textbf{{Primary Proof:}} {tex_esc(e['proof1'])}}}\n\n"
        f"\\subsection*{{2. Strategic Mandate \\& Scope}}\n"
        f"{{\\small Inside the Blackbox Sentinel / Aryorithm ecosystem, this plan documents the mandate, architecture, verification evidence, realistic buyer persona, financial assumptions, and risk controls for {safe_title}---explicitly distinguishing viable ventures from internal SKUs, open datasets, consulting arms, and long-horizon research IP.}}\n\n"
        f"\\subsection*{{3. Problem Analysis \\& Cost of Inaction}}\n"
        f"{{\\small\\textbf{{Problem:}} {tex_esc(e['problem'])}\\\\[2pt]\n\\textbf{{Cost of Inaction:}} {tex_esc(e['cost_inaction'])}}}\n\n"
        f"\\subsection*{{4. Product \\& Technical Architecture Specification}}\n"
        f"{{\\small {tex_esc(e['arch'])}}}\n\n"
        f"\\subsection*{{5. Empirical Verification \\& Sealed Evidence Ledger}}\n"
        f"{{\\small\\begin{{itemize}}[leftmargin=12pt,itemsep=1.2pt,topsep=1pt]\n"
        f"  \\item \\textbf{{Primary Proof:}} {tex_esc(e['proof1'])}\n"
        f"  \\item \\textbf{{Secondary Proof \\& Baselines:}} {tex_esc(e['proof2'])}\n"
        f"  \\item \\textbf{{Provenance \\& Lineage:}} {tex_esc(e['lineage'])}\n"
        f"\\end{{itemize}}}}\n\n"
        f"\\subsection*{{6. Market Segmentation, ICP \\& Buying Committee}}\n"
        f"{{\\small\\textbf{{Target Segment:}} {tex_esc(e['buyer'])}}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{3.2cm}} L{{5.5cm}} L{{7.8cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Role}} & \\textbf{{Persona}} & \\textbf{{Key Objection / Gate}} \\\\\\midrule\n"
        f"Champion & {tex_esc(e['champion'])} & Needs fast, verifiable technical proof \\\\\n"
        f"Technical Evaluator & {tex_esc(e['evaluator'])} & Demands zero-regression \\& transparent benchmarks \\\\\n"
        f"Economic Buyer & {tex_esc(e['economic'])} & Budget threshold, ROI, legal liability \\\\\n"
        f"Primary Blocker & Process / Compliance & {tex_esc(e['blocker'])} \\\\\n"
        f"\\bottomrule\\end{{tabular}}}}\\end{{table}}\n"
        f"{{\\scriptsize\\emph{{Note: Insert verified country-level buyer counts from official registries (e.g., Eurostat/NIS2) prior to investor submission; zero speculative TAM billions are fabricated.}}}}\n\n"
        f"\\subsection*{{7. Regulatory, Standards \\& Compliance Mapping}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{3.2cm}} L{{5.8cm}} L{{7.5cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Standard / Regime}} & \\textbf{{Requirement Focus}} & \\textbf{{Ecosystem Evidence Produced}} \\\\\\midrule\n"
        f"{reg_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n\n"
        f"\\subsection*{{8. Competitive Landscape \\& Honest Positioning}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{3.4cm}} L{{3.2cm}} L{{3.8cm}} L{{3.2cm}} L{{2.9cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Alternative}} & \\textbf{{Strength}} & \\textbf{{Limitation / Gap}} & \\textbf{{Scope / Model}} & \\textbf{{Cost Profile}} \\\\\\midrule\n"
        f"{comp_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n\n"
        f"\\subsection*{{9. Go-to-Market Strategy \\& 90-Day Pilot Playbook}}\n"
        f"{{\\small {tex_esc(e['gtm'])}\n"
        f"\\begin{{enumerate}}[leftmargin=13pt,itemsep=1pt,topsep=1pt]\n"
        f"  \\item \\textbf{{Days 1--30 (Prospecting):}} Identify 20--50 target accounts; send technical brief + redacted JSON ledger; schedule 20-min scoping call under mutual NDA.\n"
        f"  \\item \\textbf{{Days 31--60 (Isolated POC):}} Execute shadow TAP/SPAN test, standalone fuzz harness, or consortium scope against pre-agreed pass/fail criteria.\n"
        f"  \\item \\textbf{{Days 61--90 (Conversion):}} Deliver executive PDF + raw JSON scorecard; propose annual license, quarterly retainer, or formal LoR/grant consortium.\n"
        f"\\end{{enumerate}}}}\n\n"
        f"\\subsection*{{10. Operations, Engineering Workflow \\& Deployment}}\n"
        f"{{\\small {tex_esc(e['ops'])}}}\n\n"
        f"\\subsection*{{11. Monetization, Pricing Tiers \\& Unit Economics}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{4.0cm}} L{{3.0cm}} L{{3.8cm}} L{{5.7cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Tier / Line}} & \\textbf{{Indicative Price}} & \\textbf{{Billing Structure}} & \\textbf{{Target Segment}} \\\\\\midrule\n"
        f"{pr_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n"
        f"{{\\footnotesize\\textbf{{Indicative Year-1 Break-Even:}} {tex_esc(be_units)}. \\textbf{{Assumed Gross Margin:}} {int(round((1.0 - e['cogs_pct']) * 100))}\\%.}}\n\n"
        f"\\subsection*{{12. Three-Year Illustrative Financials \\& Use of Funds}}\n"
        f"{{\\scriptsize\\emph{{PRE-REVENUE PLANNING ASSUMPTIONS ONLY --- NOT AUDITED FORECASTS OR GUARANTEED RESULTS.}}}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}l c r r r r r r@{{}}}}\\toprule\n"
        f"\\textbf{{Scenario}} & \\textbf{{Year}} & \\textbf{{Revenue}} & \\textbf{{COGS}} & \\textbf{{Gross Profit}} & \\textbf{{OpEx}} & \\textbf{{Net (EBIT)}} & \\textbf{{Cumul.\\ Cash}} \\\\\\midrule\n"
        f"{fin_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\caption*{{Illustrative Allocation / Budget Target: {eur(e['uof_target'])}}}\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{4.5cm}} c r L{{8.0cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Allocation Category}} & \\textbf{{Share}} & \\textbf{{Amount}} & \\textbf{{Purpose}} \\\\\\midrule\n"
        f"{uof_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n\n"
        f"\\subsection*{{13. Organization, Governance \\& 24-Month Execution Roadmap}}\n"
        f"{{\\small\\textbf{{Founder:}} Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran). \\textbf{{Co-Founders / Advisors:}} \\nolinkurl{{[TO BE VERIFIED - signed commitments only]}}. \\textbf{{Hiring Plan:}} {tex_esc(e['hires'])}}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{2.6cm}} L{{8.4cm}} L{{5.5cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Phase}} & \\textbf{{Key Milestones}} & \\textbf{{Concrete Exit Gate}} \\\\\\midrule\n"
        f"{rm_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n\n"
        f"\\subsection*{{14. Risk Register \\& Honest Maturity Boundaries}}\n"
        f"\\begin{{table}}[!htbp]\\centering\\footnotesize\n"
        f"\\resizebox{{\\textwidth}}{{!}}{{\\begin{{tabular}}{{@{{}}L{{3.6cm}} c L{{5.2cm}} L{{5.8cm}}@{{}}}}\\toprule\n"
        f"\\textbf{{Risk Factor}} & \\textbf{{Prob./Imp.}} & \\textbf{{Honest Current State}} & \\textbf{{Concrete Mitigation}} \\\\\\midrule\n"
        f"{rk_tex}\\bottomrule\\end{{tabular}}}}\\end{{table}}\n"
        f"{{\\scriptsize\\emph{{Local VMware boundary: no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean~4). Verify trademarks and domain availability prior to external registration.}}}}\n"
        f"\\clearpage\n"
    )


def main() -> int:
    ROOT.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Aryorithm / Blackbox Sentinel - All 19 Full Institutional Business Plans",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Format:** Single Consolidated Compendium (19 Full 14-Section Business Plans)  ",
        "**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0` (CC-BY-4.0)",
        "",
        "> **Strict Financial & Engineering Honesty Notice:** The ecosystem is **pre-revenue** with zero audited paid invoices logged to date. Every revenue, pricing, OpEx, gross-margin, and break-even table is a deterministic Python-computed **illustrative planning assumption**—NOT historical performance or guaranteed forecasts. Items tagged `NO` (e.g., `#5-#9`, `#15-#19`, including `Sentinel-50-CPS`) are NOT recommended as standalone VC startups; their full operational/licensing/asset plans are included for completeness. Local VMware verification excludes physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 formal provers (Z3, dReal, Lean 4).",
        "",
        "## Master Index (All 19 Full 14-Section Plans)",
        "",
        "| # | Entity / Project | Tier | Standalone Startup? | Model Type | Y1 Base Rev.* |",
        "| :---: | :--- | :---: | :--- | :--- | ---: |",
    ]
    for e in ENTITIES:
        md_lines.append(f"| {e['id']} | {e['name']} | {e['tier']} | {e['verdict']} | {e['model_kind']} | {eur(e['rev_base'][0])} |")
    md_lines.extend(["", "*Illustrative planning assumptions only; EUR 0 for open/deferred lines.*", "", "---", ""])

    tex_parts = [
        r"""\documentclass[10pt,letterpaper]{article}
\usepackage[top=0.58in,bottom=0.56in,left=0.58in,right=0.58in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url,enumitem}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2.8pt}
\setlength{\intextsep}{5pt}
\setlength{\textfloatsep}{6pt}
\renewcommand{\arraystretch}{1.12}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[4pt]
\large Complete Compendium of All 19 Full Institutional Business Plans\\[2pt]
\normalsize\normalfont 14 Detailed Sections per Project $\cdot$ Verified Baselines $\cdot$ Python-Computed 3-Year Planning Models}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Strict Financial \& Engineering Honesty Notice.} This single pure black-and-white compendium contains \textbf{19 complete, 14-section institutional business plans} covering every entity, product line, spinout candidate, dataset asset, OEM licensing label, and research backlog in the ecosystem. The ecosystem is currently \textbf{pre-revenue} with zero audited paid invoices logged to date; all financial figures are \textbf{deterministic illustrative planning assumptions}---not historical revenue or guaranteed forecasts. Items tagged \textbf{NO} (including \nolinkurl{Sentinel-50-CPS}, internal SKUs, consulting units, and Extreme-Physics \nolinkurl{P05--P99}) are explicitly \emph{not} recommended as standalone VC startups. Local VMware verification contains no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean~4).

\section*{Master Index (All 19 Full 14-Section Business Plans)}
{\footnotesize
\begin{longtable}{@{}L{0.55cm} L{6.2cm} L{1.2cm} L{5.8cm} r@{}}
\toprule
\textbf{\#} & \textbf{Entity / Project} & \textbf{Tier} & \textbf{Standalone Startup Verdict} & \textbf{Y1 Base Rev.*} \\
\midrule
\endhead
\bottomrule
\endfoot
"""
    ]
    for e in ENTITIES:
        tex_parts.append(
            f"{e['id']} & {tex_esc(e['name'])} & {tex_esc(e['tier'])} & {tex_esc(e['verdict'])} & {eur(e['rev_base'][0])} \\\\\n"
        )
    tex_parts.append(r"""\end{longtable}}
{\scriptsize *Illustrative pre-revenue planning assumptions only (EUR 0 for open datasets and deferred/grant-gated lines).}
\clearpage
\tableofcontents
\clearpage
""")

    for e in ENTITIES:
        md_lines.extend(build_plan_md(e))
        tex_parts.append(build_plan_tex(e))

    tex_parts.append(r"\end{document}" + "\n")
    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    OUT_TEX.write_text("".join(tex_parts), encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = OUT_PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    print("=== COMPILING ALL 19 FULL BUSINESS PLANS (SINGLE PDF + SINGLE MD) ===", flush=True)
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
        for i in range(1, 20):
            if f"Plan #{i}:" not in pt.stdout:
                missing.append(f"Plan #{i}")

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks and not missing
    print(
        f"=== ALL 19 FULL BUSINESS PLANS: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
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

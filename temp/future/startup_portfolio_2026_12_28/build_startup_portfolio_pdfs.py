#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/future/startup_portfolio_2026_12_28/build_startup_portfolio_pdfs.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Builds two clean, minimalist, plot-free, chart-free, black-and-white PDFs:
#   1. startup_portfolio_master_table/main.pdf  (landscape longtable, all
#      implemented & potential startups + Tier S/A/B rationale + 50 SKUs)
#   2. protoproof_offer_sheet/main.pdf          (portrait, exact 1-page
#      commercial offer sheet for Offer B: ProtoProof / FuzzForge OT)
# Runs automated pdftotext checks (zero blank pages, exact 1-page offer sheet,
# zero overfull >10pt).
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/kami/sentinel-docs/temp/future/startup_portfolio_2026_12_28")
MASTER_DIR = ROOT / "startup_portfolio_master_table"
OFFER_DIR = ROOT / "protoproof_offer_sheet"

MASTER_TEX = r"""\documentclass[9pt,letterpaper,landscape]{article}
\usepackage[margin=0.45in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{7pt}
\renewcommand{\arraystretch}{1.14}
\emergencystretch=2.5em \sloppy

\begin{document}

\begin{center}
{\Large\bfseries Aryorithm / Blackbox Sentinel --- Master Startup, Product-Line \& Spinout Table (December 28, 2026)}\\[2pt]
{\small Kamran Saberifard --- Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran}\\[1pt]
{\footnotesize \nolinkurl{https://www.aryorithm.com} $|$ \nolinkurl{kamran.saberifard@aryorithm.com} $|$ \nolinkurl{kamran.saberifard@stu.mehrastan.ac.ir} $|$ Preprints: \nolinkurl{ssrn.7753821} $|$ \nolinkurl{zenodo.23598779}}
\end{center}
\vspace{2pt}
\hrule
\vspace{4pt}

{\footnotesize\textbf{Honesty \& Legal Scope Note:} Trademark clearance and domain availability for any proposed new brand name are not verified here and must be checked before incorporation. All maturity labels reflect live local VMware verification only: no physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean~4) are attached locally.}

\subsection*{Table 0. Commercial Readiness Tier Rubric (Why Each Tier Was Assigned)}
{\footnotesize
\begin{longtable}{@{}L{2.3cm} L{4.6cm} L{17.6cm}@{}}
\toprule
\textbf{Tier} & \textbf{Commercial Stage} & \textbf{Objective Criteria Used for Assignment} \\
\midrule
\endhead
\bottomrule
\endfoot
Tier S (Launch Now) & Revenue-ready flagship entity or pure-software B2B wedge & Verified working code/tests today, clear paying buyer with urgent regulatory/operational pain, strong same-machine margin over incumbent tools, and minimal hardware dependency to run a 14--30 day paid pilot. \\
Tier A (High-Value Spinout) & Venture-attractive brand or focused vertical SKU line & Strong research moat and verified public-dataset benchmarks, clear distinct buyer persona (e.g., AI-safety VCs, Edge-AI teams, healthcare/elder-care), needing packaging polish or 1--2 design-partner pilots before standalone incorporation. \\
Tier B (Long-Horizon / SKU) & Licensing, research lab, or partner-dependent roadmap line & Valuable deep-tech IP best retained inside Aryorithm as a SKU catalog, grant/certification arm, or OEM licensing line because of long carrier/aerospace/medical certification cycles or physical hardware/HIL dependencies. \\
\end{longtable}}

\subsection*{Table 1. Already Implemented Umbrella Entity \& Active Ecosystem Product Lines}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{3.2cm} L{1.3cm} L{2.8cm} L{2.1cm} L{6.0cm} L{6.9cm}@{}}
\toprule
\textbf{\#} & \textbf{Entity / Product Line} & \textbf{Tier} & \textbf{Status} & \textbf{Primary Buyer} & \textbf{Verified Live Proof on Disk} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Aryorithm (\nolinkurl{aryorithm.com}) & Tier S & Existing Umbrella Brand & Grants, visas, enterprise IP licensors & Sole parent holding entity across Estonia/Finland/NL/Canada kits; 10 seven-venue suites (70 PDFs), 92 active CTests. & Consolidating all IP, invoices, and papers inside one legal entity avoids premature fragmentation and maximizes committee/investor weight. \\
\addlinespace[2pt]
2 & Blackbox Sentinel (Core + \nolinkurl{aryo}) & Tier S & Implemented (\nolinkurl{v1.0.0}) & Utilities, critical infra, defense & 84/84 core CTests; 90/90 Docker scenarios; 43.4\,ns eBPF/XDP drop; 100\% sync W$\oplus$X SIGKILL; 62 CLI recipes in \nolinkurl{/usr/local/bin/aryo}. & Flagship technical asset with direct peer-reviewed lineage (\nolinkurl{ssrn.7753821}, \nolinkurl{zenodo.23598779}) and live passive shadow-pilot LOI kit ready. \\
\addlinespace[2pt]
3 & Sovereign Air-Gapped SOC (\nolinkurl{sentinel-soc-enterprise}) & Tier S & Implemented (9/9 CTest) & Defense, banks, energy, hospitals & 9/9 CTest (3.51\,s), zero-symlink \nolinkurl{sentinel-fs}, offline INF-03 Qwen2.5-1.5B INT4 SLM (1.45\,s load, 8.8\,tok/s CPU), Scenario 05 3/3 quorum, refreshed Triad 1. & Ready to deploy on-premises for organizations strictly prohibited from shipping logs to cloud SIEMs; immediate €2.5K--€10K pilot fit. \\
\addlinespace[2pt]
4 & \nolinkurl{ics-guard} (SKUs \#01--\#10) & Tier S & Implemented (.so + CTest) & Power, water, oil/gas, rail, manufacturing & 10/10 tests; 547.5\,ns unsafe PLC cmd block (Suricata 16.67\%, Zeek 0\%); 4.8\,ns -O3 .so; 30.6M+ fuzz runs (0 findings). & Strongest immediate critical-infrastructure wedge; plugs directly into passive 14--30 day shadow-mode OT audits with existing playbooks. \\
\addlinespace[2pt]
5 & \nolinkurl{ccsds-guard} (SKUs \#11--\#17, \#19--\#20, \#35) & Tier B & Implemented (.so + CTest) & Satcom, UAV OEMs, defense labs & 9/9 tests; 22.68\,ns CCSDS vs.\ 158.5\,us ccsdspy; 5.9\,ns -O3 .so; OPSSAT-AD 0.9444 mean AUROC; 23.1M+ fuzz runs. & Strong software, yet aerospace procurement and flight certification (DO-178C/space-flight heritage) impose 12--36 month sales cycles; keep as SKU line. \\
\addlinespace[2pt]
6 & \nolinkurl{net-guard} (SKUs \#21--\#28, \#30) & Tier B & Implemented (.so + CTest) & Telecoms, private 5G, substations, HFT & 10/10 tests; GTP-U, O-RAN E2, GOOSE/SV, ITCH, PQC ML-KEM; 6.1\,ns -O3 .so; 25.3M+ fuzz runs. & Production-grade software core, but carrier/exchange qualification cycles are lengthy; monetize initially via OEM licensing inside Aryorithm. \\
\addlinespace[2pt]
7 & \nolinkurl{motion-guard} (SKUs \#18, \#31--\#34, \#36--\#40) & Tier B & Implemented (.so + CTest) & Robotics, automotive, surgical OEMs & 10/10 tests; 3.3\,ns -O3 .so (303.73\,Mpps); 3.28\,us 1\,kHz cobot loop; 30.6M+ fuzz runs (0 findings). & Fastest inline engine, but physical safety liability requires HIL rigs and ISO 10218-15066 / ISO 26262 certification partners before standalone launch. \\
\addlinespace[2pt]
8 & \nolinkurl{vision-guard} (SKUs \#29, \#41--\#50) & Tier B & Implemented (.so + CTest) & Smart factories, transit, med-tech & 9/9 tests; 5.2\,ns -O3 .so; RAM-only ShmRing (\nolinkurl{VIS1}/\nolinkurl{DMS1}); 24.9M+ fuzz runs; 0 findings. & Useful multi-vertical SDK module; lacks domain-specific public EUV/surgical imagery (proxy-evaluated), best bundled with partner pilots. \\
\addlinespace[2pt]
9 & \nolinkurl{Sentinel-50-CPS} \& \nolinkurl{qual-v3} & Tier A & Released (\nolinkurl{CC-BY-4.0}) & Insurers, labs, OEM QA teams & 50 captures (47.31\,MB), \nolinkurl{qual-v3} 50/50 PASS, 50/50 1-byte tamper caught, 24/24 SHA-256 artifacts. & Strong credibility multiplier and potential paid certification/dataset asset; natural foundation for a cyber-assurance testing arm (Table 3). \\
\end{longtable}}

\subsection*{Table 2. Highest-Priority Proposed New Startup / Spinout Brands}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{3.2cm} L{1.3cm} L{2.8cm} L{2.1cm} L{6.0cm} L{6.9cm}@{}}
\toprule
\textbf{\#} & \textbf{Proposed Brand Titles} & \textbf{Tier} & \textbf{Business Model} & \textbf{Target Buyer} & \textbf{Powered By (Verified Tech)} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
10 & ProtoProof / FuzzForge OT / ParserShield & Tier S & Pure-software B2B CI/CD SaaS + paid audit reports (€1.5K--€5K) & PLC, drone, auto, med-device \& telecom OEMs (CRA, IEC 62443, ISO 21434) & Paper C Expanded v2: 134.60M Clang 21 libFuzzer+ASan+UBSan runs (0 findings), +91.0\% dict gain on \nolinkurl{ics}, 3.3--6.1\,ns -O3 .so, TShark/Zeek/Suricata diff, RTLD\_NODELETE CI check. & Fastest path to first pure-software revenue (14--45 days): zero plant hardware risk, deploys directly in OEM CI/CD, and monetizes mandatory EU Cyber Resilience Act / IEC 62443 deadlines. \\
\addlinespace[2pt]
11 & SigPatch / ZeroReboot / HotRune & Tier A & Per-node runtime agent + signed \nolinkurl{.spkg} feed & Cloud-native infra, telecoms, critical Linux fleets & Track 1 (Paper A): 37/37 signed CO-RE eBPF + Rust \nolinkurl{#![no_std]} Wasm3 \nolinkurl{.spkg} (425--720\,B), Linux 7.0 verifier (10.89--14.79\,ms), 2.5M \nolinkurl{libm3.a} runs, vs.\ Suricata/Zeek/nftables. & High-value enterprise runtime-security brand; rated Tier A rather than S purely as a *standalone* company because cloud-native buyers compare directly against well-funded eBPF incumbents (Cilium/Falco/Isovalent). \\
\addlinespace[2pt]
12 & BoundAI / GuardRail Physics / TRiSMGate & Tier A & Sidecar proxy / SDK per endpoint or seat & Enterprises linking LLM agents to SCADA, APIs, or robotics (EU AI Act Art.\ 15) & Project \#2 / Prop \#26: 87.37\,us vs.\ 41.2\,ms ProtectAI DeBERTa ($471\times$), $10.3\times$ lower RAM, 0.00\% UPAR; 6 prompt regimes, 5 HIL plants. & Hottest 2026--2027 VC/accelerator narrative; cleanly separates AI-safety fundraising from traditional OT/SOC sales. Requires live-LLM enterprise design partners before spinning out legally. \\
\addlinespace[2pt]
13 & CalibEdge / PlattGuard / DriftProof AI & Tier A & Developer CLI / model-qualification license & Edge-AI / TinyML teams shipping anomaly detectors & Paper B Expanded v2: 100/100 opset-17 ONNX (9.4\,KB), 11 real datasets, ECE $3.37\times$ drop, live Thm.~1 rescue (+0.3567 on rare \nolinkurl{hai_86ch}), 3.4--3.8\,us ($19\times$--$1{,}012\times$ vs.\ ML baselines), FGSM/PGD stress. & Strong niche MLOps/assurance product directly solving silent inversion under rare events; works best initially as an add-on module inside ProtoProof or standalone developer tool. \\
\addlinespace[2pt]
14 & WaveCare / StillSense / ZeroCam Health & Tier A & Per-room software license on Wi-Fi/router gear & Senior-living facilities, hospitals refusing cameras & Project \#4: Zenodo 25020011 + HF aselya9185, 16.01\,ns RAM-only ShmRing (0\,MB disk leak), 0.53\% drift FQR, 0.9889 F1, assistive jerk CBF + SKU \#43. & Compelling privacy-first health narrative, yet clinical/facility pilots take 90--180 days; keep as partner-triggered spinout until a hospital or elder-care operator signs an LOI. \\
\end{longtable}}

\subsection*{Table 3. Potential Long-Horizon Deep-Tech / Strategic Licensing Lines}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{3.2cm} L{1.3cm} L{2.8cm} L{2.1cm} L{6.0cm} L{6.9cm}@{}}
\toprule
\textbf{\#} & \textbf{Concept / Candidate Titles} & \textbf{Tier} & \textbf{Monetization} & \textbf{Target Partner} & \textbf{Underlying Ecosystem Assets} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
15 & OrbitLock / TeleShield (Space \& UAV) & Tier B & OEM IP licensing + R\&D grants & Satellite constellations, CubeSat \& UAV makers & \nolinkurl{ccsds-guard}, Project \#5, ESA OPSSAT-AD (0.9444), NASA MSL (0.6115), SKUs \#11--\#20, \#35. & Requires flight-heritage hardware trials, ground-station integration, and aerospace partner sponsorship; not suited for bootstrapped standalone launch. \\
\addlinespace[2pt]
16 & SliceGuard / GridWire / QuantWire & Tier B & Carrier/exchange appliance licensing & Telecoms, private-5G campuses, HV substations, HFT & \nolinkurl{net-guard}, SKUs \#21--\#28, \#30, PQC FIPS 203 ML-KEM-768/1024 \& FIPS 204 ML-DSA-65. & Technically mature C++20 core, but carrier/substation procurement runs 12--24 months and requires field hardware appliances (NIC/DPU partners). \\
\addlinespace[2pt]
17 & CobotBarrier / KinemaSafe (Robotics) & Tier B & Embedded SDK royalty per robot & Industrial/surgical cobot, AMR, mining OEMs & \nolinkurl{motion-guard}, Project \#5, SKUs \#18, \#31--\#34, \#36--\#40, Prop \#17 v2 survival TTB. & Requires physical robot testbeds, liability insurance, and functional-safety certification (ISO 10218-15066 / IEC 61508). \\
\addlinespace[2pt]
18 & TwinQual / CyberActuary (Assurance Lab) & Tier B & Testing, benchmark \& insurer consulting & National labs, cyber-insurers, regulators & \nolinkurl{sentinel-century-pillars} (24 RK4 twins), \nolinkurl{P16} OpVaR quote formula, \nolinkurl{Sentinel-50-CPS}, planned \nolinkurl{Sentinel-78-CPS} / v4.0. & Best run as a non-dilutive grant and assurance-consulting unit under Aryorithm rather than a VC-backed product startup. \\
\addlinespace[2pt]
19 & Extreme-Physics Pillar IP (\nolinkurl{P05--P99}) & Tier B & Long-term patent / research grants & Nuclear, fusion, EUV fab, biotech, quantum labs & Header-only C++20 analytical barriers + 69 \nolinkurl{L3-DOMAIN-PROXY} models (honestly tagged; no open field captures). & Conceptually broad strategic moat, but physical plant rigs, QKD-014, dilution fridges, and Z3/Lean~4 L4 provers are absent locally; research IP only. \\
\end{longtable}}

\subsection*{Table 4. Existing 50-Product SKU Mapping Inside the Five Cartridges (\nolinkurl{03-portfolio-50-products.md})}
{\footnotesize
\begin{longtable}{@{}L{2.6cm} L{2.2cm} L{11.4cm} L{7.9cm}@{}}
\toprule
\textbf{Cartridge} & \textbf{SKU Count} & \textbf{Included Deployable SKUs (Verbatim Titles Condensed)} & \textbf{Maps To Startup / Brand} \\
\midrule
\endhead
\bottomrule
\endfoot
\nolinkurl{ics-guard} & 10 (\#01--\#10) & Substation Busbar Trip, S7 PLC Runaway, Modbus Interlock, PMU Harmonics, Water Dosing, Nuclear Cooling, Pipeline SIS, LNG Compressor, Rail Traction, Smelter Thermal & Aryorithm --- Blackbox Sentinel (OT Gate) + ProtoProof audits \\
\nolinkurl{ccsds-guard} & 10 (\#11--\#17, \#19--\#20, \#35) & UAV STANAG, CCSDS 133 Auth, Swarm Kinematic, GPS Anti-Spoof, Downlink RS, Missile Actuator Air-Gap, GCS Desync, CubeSat Separation, RF Jamming, Rover Slip & OrbitLock / TeleShield (SKU line under Aryorithm) \\
\nolinkurl{net-guard} & 9 (\#21--\#28, \#30) & 5G UPF Slice, GOOSE L2, SV Anti-Tamper, NASDAQ ITCH, O-RAN E2AP, PQC TLS 1.3, BGP Fast-Drop, DNS Tunnel, SIP/RTP Hijack & SliceGuard / GridWire (SKU line under Aryorithm) \\
\nolinkurl{motion-guard} & 10 (\#18, \#31--\#34, \#36--\#40) & Surgical Clamp, Cobot EtherCAT, Mining CAN-FD, AMR LiDAR, Brake-by-Wire, AGV Anti-Collision, Surgical TSN Jitter, CNC Spindle, Crane Sway, Exoskeleton Torque & CobotBarrier / KinemaSafe (SKU line under Aryorithm) \\
\nolinkurl{vision-guard} & 11 (\#29, \#41--\#50) & DMS Gaze, Perimeter RTSP, GigE GVCP Lock, HIPAA RAM ToF, Optical Dazzle, Thermal Overheat, ANPR Tamper, Conveyor Defect, Drone Landing, Cold-Aisle, Subway Eye & WaveCare (\#43 + CSI) \& Vision SDK line under Aryorithm \\
\end{longtable}}

\subsection*{Table 5. Existing Commercial, Visa, Pilot \& Media Assets Already on Disk}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{4.3cm} L{2.4cm} L{8.6cm} L{7.9cm}@{}}
\toprule
\textbf{\#} & \textbf{Asset Group} & \textbf{Readiness} & \textbf{Exact Path} & \textbf{Action / Due-Diligence Note} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Startup Visa \& Incorporation Guides & Drafted & \nolinkurl{direction6_launch_kit/01_visa_and_incorporation/} (EE, FI, NL BV, CA) & Refresh proof numbers with Dec 27 results (134.60M fuzz, 3.3--6.1\,ns, 100 ONNX, 37 .spkg). \\
2 & Accelerator \& Grant Applications & Drafted & \nolinkurl{direction6_launch_kit/03_accelerators_and_grants/accelerators_and_grants_submissions.md} & Align claims to verified VMware proofs; inspect before submitting. \\
3 & 30-Day Shadow Pilot LOI \& PI Letters & Compiled PDF & \nolinkurl{direction6_launch_kit/02_outreach_and_pilots/30day_shadow_pilot_loi.pdf} (+ collab letter) & Ready to pair with Aryorithm Offer A (€2.5K--€5K passive OT pilot). \\
4 & 5 Master Demo Videos + SRTs & Rendered MP4 & \nolinkurl{direction6_launch_kit/04_demo_runners/output/*.mp4} & Reuse for Intel Liftoff, NVIDIA Inception, NATO DIANA, LinkedIn. \\
5 & Registration Roadmap & Needs 1 Edit & \nolinkurl{temp/09-archive-business-and-research/startup_kits/roadmap_to_register.md} & \textbf{Fix line 10:} soften ``physical TPM 2.0 attestation'' to ``hardware-ready TPM 2.0 interface (Ed25519 software-attested on VM).'' \\
6 & Industrial Dossiers (Suite PDFs) & Compiled PDF & 10$\times$ \nolinkurl{industrial_dossier/main.pdf} + \nolinkurl{sentinel_soc_enterprise/industrial_dossier/} & Attach selectively to pilot outreach (keep outside peer-reviewed journals). \\
\end{longtable}}

\subsection*{Table 6. Recommended Corporate Structure, Wedge Offers \& Execution Waves}
{\footnotesize
\begin{longtable}{@{}L{2.8cm} L{7.0cm} L{14.8cm}@{}}
\toprule
\textbf{Wave / Rule} & \textbf{Brand / Legal Vehicle} & \textbf{Concrete Action \& Positioning} \\
\midrule
\endhead
\bottomrule
\endfoot
Corporate Rule & 1 Entity (\textbf{Aryorithm}) & Incorporate one entity first (O\"U / Oy / BV / Corp.) so all grants, patents, papers, and pilot invoices accumulate under one company. Keep SKUs \#01--\#50 underneath it. \\
Wave 1 (Fast Cash) & \textbf{ProtoProof / FuzzForge OT} (Offer B, €1.5K--€5K) & Sell automated Clang 21 \nolinkurl{libFuzzer+ASan+UBSan} + dictionary + TShark/Zeek/Suricata differential parser-audit reports to OT/IoT/auto OEMs facing EU CRA / IEC 62443 / ISO 21434. \\
Wave 1 (Flagship) & \textbf{Aryorithm --- Blackbox Sentinel} (Offer A, €2.5K--€5K) & Sell 14--30 day passive shadow-mode OT + sovereign air-gapped SOC pilots (\nolinkurl{ics-guard} + offline INF-03 SLM + signed \nolinkurl{.spkg}) using existing LOI PDF. \\
Wave 2 (VC Track) & \textbf{BoundAI / GuardRail Physics} (AI-Safety Brand) & Deploy as the dedicated brand for AI-safety accelerators and seed VCs (EU AI Act Art.\ 15, 87.37\,us CBF clamp vs.\ 41.2\,ms DeBERTa). \\
Wave 3 (Partner-Led) & \textbf{SigPatch}, \textbf{CalibEdge}, \textbf{WaveCare} & Launch only after pilot demand: keep SigPatch as enterprise feed, CalibEdge as ProtoProof add-on, WaveCare pending a clinical/elder-care LOI. \\
\end{longtable}}

\end{document}
"""

OFFER_TEX = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.52in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,tabularx,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\renewcommand{\arraystretch}{1.16}
\pagestyle{empty}
\emergencystretch=2.5em \sloppy

\begin{document}

\begin{center}
{\Large\bfseries ProtoProof \textit{(by Aryorithm)} --- OT / CPS Protocol Parser Assurance}\\[2pt]
{\normalsize Automated \nolinkurl{libFuzzer} + ASan/UBSan + Differential Testing Audit for EU CRA, IEC 62443 \& ISO 21434}\\[2pt]
{\footnotesize Kamran Saberifard --- \nolinkurl{kamran.saberifard@aryorithm.com} $|$ \nolinkurl{https://www.aryorithm.com} $|$ Research Lineage: \nolinkurl{ssrn.7753821} $|$ \nolinkurl{zenodo.23598779}}
\end{center}
\vspace{2pt}\hrule\vspace{6pt}

\textbf{The Problem.} Industrial, aerospace, automotive, medical, and telecom OEMs ship binary C/C++ protocol parsers (Modbus TCP, S7Comm, IEC 60870-5-104, IEEE C37.118, CAN-FD, EtherCAT, CCSDS, GOOSE/SV, GTP-U, GigE Vision, RTSP) that parse untrusted wire bytes directly. A single length-lie, truncated TLV, or teardown fault creates remote crash/UB risk---and blocks procurement under the \textbf{EU Cyber Resilience Act (CRA)}, \textbf{IEC 62443-4-1}, and \textbf{ISO/SAE 21434}.

\textbf{Our Offer: Zero-Hardware, 100\% Software Parser Audit.} Send us a parser library, API header, or sample protocol specification (under NDA). Within \textbf{7--14 business days}, we deliver an isolated, CMake/CTest-managed continuous fuzzing suite, differential PCAP benchmark, sanitizer-clean reproducer pack, and an executive engineering report---with zero modifications to your production repository.

\vspace{4pt}
\textbf{Proven Track Record (Live Same-Machine Proof --- Paper C Expanded v2, December 27, 2026)}
\begin{tabularx}{\textwidth}{@{}L{4.8cm} L{4.2cm} X@{}}
\toprule
\textbf{Verified Metric} & \textbf{Measured Result} & \textbf{Customer Benefit} \\
\midrule
Live Sanitized Fuzz Executions & \textbf{134,599,343 runs} (0 crashes/UB) & Deep dynamic coverage under Clang 21.1.8 \nolinkurl{libFuzzer + ASan + UBSan} (595K--1.02M exec/s). \\
Protocol Dictionary Breakthrough & \textbf{+91.0\% edge gain} (\nolinkurl{ics-guard}) & Custom magic-byte dictionaries pierce \nolinkurl{TPKT}, \nolinkurl{IEC-104}, \nolinkurl{CART}, and \nolinkurl{RTSP} framing gates (+172 edges). \\
Real Integration Faults Caught & \textbf{2 concrete issues surfaced} & Flagged Ubuntu AppArmor dotfile restriction + transitive OpenVINO/TBB \nolinkurl{dlclose()} crash (\nolinkurl{RTLD_NODELETE} fix). \\
Differential World-Parser Suite & \textbf{33-pkt \& 10,000-pkt PCAPs} & Side-by-side comparison vs.\ \textbf{TShark 4.6.4}, \textbf{Zeek 9.0.2}, and \textbf{Suricata 8.0.3} (8/33 naive header lies caught). \\
Production Hot-Path Reference & \textbf{3.3--6.1\,ns/pkt} (13.0\,MB RSS) & Optional sub-microsecond C++20 hardening blueprint (163--304\,Mpps in-memory per guard; 5M calls). \\
Automated CI/CD Regression & \textbf{6/6 CTest passing} (0.11\,s) & Ready-to-run CMake/CTest replay suite locks every discovered seed/reproducer permanently against regressions. \\
\bottomrule
\end{tabularx}

\vspace{4pt}
\textbf{Supported Protocols Out of the Box (21+ Industrial, Aerospace, Telco, Motion \& Vision Formats)}\\
{\small Modbus TCP (:502) $\cdot$ Siemens S7Comm/COTP (:102) $\cdot$ IEC 60870-5-104 (:2404) $\cdot$ IEEE C37.118 $\cdot$ STANAG 4586 DLI $\cdot$ CCSDS 132/133 $\cdot$ IEC 61850 GOOSE (\nolinkurl{0x88B8}) \& SV (\nolinkurl{0x88BA}) $\cdot$ 3GPP 5G GTP-U/PFCP (:2152) $\cdot$ O-RAN E2 (SCTP) $\cdot$ NASDAQ ITCH $\cdot$ PQC TLS ClientHello $\cdot$ EtherCAT (\nolinkurl{0x88A4}) $\cdot$ SocketCAN / CAN-FD $\cdot$ TSN/ShmRing $\cdot$ V4L2/MIPI-CSI2 $\cdot$ GigE Vision GVCP (:3956) $\cdot$ RTSP/ONVIF (:8554/:3702).}

\vspace{4pt}
\textbf{Fixed-Fee Engagement Packages (Zero Lock-In)}
\begin{tabularx}{\textwidth}{@{}L{3.5cm} L{2.2cm} L{2.2cm} X@{}}
\toprule
\textbf{Package} & \textbf{Price (EUR)} & \textbf{Turnaround} & \textbf{Deliverables} \\
\midrule
\textbf{1. Rapid Parser Audit} & \textbf{1,500} & 5--7 days & 1 protocol parser; Clang \nolinkurl{libFuzzer+ASan+UBSan} harness; custom token dictionary; golden + malformed seed corpus; CTest regression target; 4--6\,pp.\ PDF report + JSON ledgers. \\
\textbf{2. Multi-Protocol CRA Pack} & \textbf{3,500} & 10--14 days & Up to 4 parsers; dictionary vs.\ undirected ablation; differential PCAP benchmark vs.\ TShark/Zeek/Suricata; ABI-preserving patch guidance for discovered bugs; executive compliance summary. \\
\textbf{3. Enterprise CI Retainer} & \textbf{5,000 / qtr} & Ongoing & Quarterly multi-hour persistent campaigns, new CVE/polyglot seed updates, \nolinkurl{-O3} latency/RSS profiling, and continuous pre-audit documentation refresh. \\
\bottomrule
\end{tabularx}

\vspace{4pt}
\textbf{Scope & Engineering Honesty.} ProtoProof delivers \textbf{dynamic sanitized verification} (L2/L3 assurance: \nolinkurl{libFuzzer}, \nolinkurl{ASan}, \nolinkurl{UBSan}, differential PCAP testing, and CTest regression replay). It does \emph{not} claim exhaustive mathematical proof (L4 formal methods such as Z3, Lean~4, or Coq) or accredited legal certification; findings serve as reproducible pre-audit engineering evidence for your internal QA team and external certifiers. All customer source code stays strictly confidential under mutual NDA.

\vspace{6pt}\hrule\vspace{4pt}
\textbf{Start a 7-Day Rapid Parser Audit:} Email \nolinkurl{kamran.saberifard@aryorithm.com} with your protocol name(s) and build system (CMake/Make/Meson) to schedule a 20-minute scoping call and mutual NDA.

\end{document}
"""


def compile_and_check(tdir: Path, tex_src: str, exact_pages: int | None = None, check_markers: list[str] | None = None) -> bool:
    tdir.mkdir(parents=True, exist_ok=True)
    tp = tdir / "main.tex"
    pp = tdir / "main.pdf"
    tp.write_text(tex_src.lstrip(), encoding="utf-8")
    for ext in ("main.aux", "main.out", "main.toc"):
        p = tdir / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)
    r3 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (tdir / "main.log").read_text(errors="replace") if (tdir / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blank_pages = []
    missing_markers = []
    if pp.exists():
        pi = subprocess.run(["pdfinfo", str(pp)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(pp), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blank_pages.append(idx)
        for mk in (check_markers or []):
            if mk not in pt.stdout:
                missing_markers.append(mk)

    kb = round(pp.stat().st_size / 1024.0, 1) if pp.exists() else 0.0
    pg_ok = (exact_pages is None) or (pages == str(exact_pages))
    ok = pp.exists() and r3.returncode == 0 and len(overfull) == 0 and len(blank_pages) == 0 and len(missing_markers) == 0 and pg_ok
    print(
        f"  [{'PASS' if ok else 'WARN'}] {tdir.name:32s} exit={r3.returncode} pages={pages} size={kb:6.1f} KB "
        f"overfull>10pt={len(overfull)} (max={max(overfull) if overfull else 0.0:.1f}pt) "
        f"blanks={blank_pages} missing={missing_markers}"
    )
    print(f"         PDF: {pp}")
    return ok


def main() -> int:
    print("=== BUILDING STARTUP PORTFOLIO MASTER TABLE & PROTOPROOF OFFER SHEET ===")
    ok1 = compile_and_check(
        MASTER_DIR,
        MASTER_TEX,
        exact_pages=None,
        check_markers=["Aryorithm", "ProtoProof", "BoundAI", "OrbitLock", "Extreme-Physics", "Table 6."],
    )
    ok2 = compile_and_check(
        OFFER_DIR,
        OFFER_TEX,
        exact_pages=1,
        check_markers=["ProtoProof", "134,599,343", "1,500", "3,500", "5,000"],
    )
    print(f"\n=== ALL_CLEAN={ok1 and ok2} ===")
    return 0 if (ok1 and ok2) else 1


if __name__ == "__main__":
    sys.exit(main())
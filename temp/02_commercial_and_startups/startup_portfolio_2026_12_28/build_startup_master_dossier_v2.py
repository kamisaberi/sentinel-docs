#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_startup_master_dossier_v2.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Expands startup_portfolio_master_table/main.pdf into a pure black-and-white,
# color-free, box-free, plot-free, paper-grade Master Startup Dossier featuring:
#   * Part I : Landscape longtable matrices (Tables 0-6) with explicit
#              "Standalone Startup?" verdict (YES / CONDITIONAL / NO)
#   * Part II: Two-column detailed expert profiles for ALL 19 items (#1-#19)
#              covering problem, proof, candid viability, revenue, competition,
#              honest risks/gaps, and pitch-deck / business-plan readiness.
# Archives prior table-only tex non-destructively to main_v1_table_only.tex.
# ==============================================================================

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

MASTER_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/startup_portfolio_master_table")
TEX_PATH = MASTER_DIR / "main.tex"
PDF_PATH = MASTER_DIR / "main.pdf"

DOSSIER_TEX = r"""\documentclass[9pt,letterpaper,landscape]{article}
\usepackage[top=0.45in,bottom=0.44in,left=0.44in,right=0.44in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,multicol,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{7pt}
\setlength{\columnsep}{0.26in}
\renewcommand{\arraystretch}{1.13}
\emergencystretch=3.0em \sloppy

\newcommand{\prof}[8]{%
  % #1 title, #2 verdict line, #3 desc, #4 buyer/prob, #5 why yes/no, #6 rev/comp, #7 risks, #8 deck action
  \vspace{5pt}%
  {\hrule height 0.5pt}\vspace{2.5pt}%
  {\small\bfseries #1}\\[1pt]%
  {\scriptsize\textit{#2}}\\[2pt]%
  {\footnotesize
  \textbf{Description \& Verified Proof.} #3\par\vspace{1.2pt}%
  \textbf{Buyer \& Problem.} #4\par\vspace{1.2pt}%
  \textbf{Startup Viability Assessment.} #5\par\vspace{1.2pt}%
  \textbf{Monetization \& Competition.} #6\par\vspace{1.2pt}%
  \textbf{Risks, Gaps \& Honest Boundaries.} #7\par\vspace{1.2pt}%
  \textbf{Pitch-Deck / Business-Plan Action.} #8\par}%
  \vspace{2pt}%
}

\begin{document}

\begin{center}
{\Large\bfseries Aryorithm / Blackbox Sentinel --- Complete Startup, Product-Line \& Asset Dossier (v2)}\\[2pt]
{\small Kamran Saberifard --- Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran}\\[1pt]
{\footnotesize December 28, 2026 $|$ \nolinkurl{https://www.aryorithm.com} $|$ \nolinkurl{kamran.saberifard@aryorithm.com} $|$ Preprints: \nolinkurl{ssrn.7753821} $|$ \nolinkurl{zenodo.23598779}}
\end{center}
\vspace{2pt}\hrule\vspace{4pt}

{\footnotesize\textbf{Purpose \& Scope Note.} This document evaluates all 19 implemented and proposed entries in the ecosystem—explicitly separating \emph{viable standalone startups} from \emph{internal product SKUs, open datasets, assurance labs, and long-horizon IP}—so the subsequent pitch-deck and business-plan phase invests effort strictly in fundable, revenue-capable ventures. Trademark clearance and domain availability for any proposed new brand must be checked prior to incorporation. Local VMware verification contains no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal solvers (Z3, dReal, Lean~4).}

\section*{Part I. Master Portfolio & Viability Matrices}

\subsection*{Table 0. Commercial Readiness & Startup-Viability Rubric}
{\footnotesize
\begin{longtable}{@{}L{2.3cm} L{3.1cm} L{18.7cm}@{}}
\toprule
\textbf{Tier / Verdict} & \textbf{Commercial Stage} & \textbf{Objective Criteria Used for Assignment} \\
\midrule
\endhead
\bottomrule
\endfoot
Tier S (Launch Now) & YES --- Core entity / wedge & Verified working code/tests today, urgent paying buyer, clear same-machine margin over incumbent tools, and minimal hardware dependency for a 14--30 day paid pilot. \\
Tier A (Spinout) & YES / CONDITIONAL & Strong research moat and verified public-dataset benchmarks with a distinct buyer persona, needing packaging polish or 1--2 design-partner pilots prior to separate incorporation. \\
Tier B (SKU / Asset) & NO --- Not standalone & Valuable software module, dataset, certification asset, or deep-tech IP best kept \emph{inside} Aryorithm as a SKU, open credibility magnet, consulting unit, or licensing catalog—not a separate startup. \\
\end{longtable}}

\subsection*{Table 1. Implemented Umbrella Entity \& Active Ecosystem Product Lines (\#1--\#9)}
{\footnotesize
\begin{longtable}{@{}L{0.45cm} L{3.55cm} L{1.2cm} L{2.15cm} L{2.4cm} L{2.15cm} L{10.6cm}@{}}
\toprule
\textbf{\#} & \textbf{Entity / Product Line} & \textbf{Tier} & \textbf{Startup?} & \textbf{Status} & \textbf{Primary Buyer} & \textbf{Headline Verified Proof \& Summary Role} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Aryorithm (\nolinkurl{aryorithm.com}) & Tier S & YES (Parent Co.) & Existing umbrella & Grants, visas, enterprise & Sole parent holding entity across EE/FI/NL/CA kits; 10 seven-venue suites (70 PDFs), 92 active CTests, 50 SKU playbooks. \\
2 & Blackbox Sentinel (Core + \nolinkurl{aryo}) & Tier S & YES (Flagship Suite) & Implemented v1.0.0 & Utilities, defense, infra & 84/84 core CTests; 90/90 Docker scenarios; 43.4\,ns eBPF/XDP drop; 100\% sync W$\oplus$X SIGKILL; 62 CLI recipes. \\
3 & Sovereign Air-Gapped SOC\newline{\scriptsize\nolinkurl{sentinel-soc-enterprise}} & Tier S & YES (Core Line) & Implemented (9/9) & Defense, banks, energy & Zero-symlink \nolinkurl{sentinel-fs}; offline INF-03 Qwen2.5-1.5B INT4 SLM (1.45\,s load, 8.8\,tok/s CPU); Scenario 05 3/3 quorum. \\
4 & \nolinkurl{ics-guard} (SKUs \#01--\#10) & Tier S & YES (Core Wedge) & Implemented (.so) & Power, water, oil/gas, rail & 10/10 tests; 547.5\,ns unsafe PLC block (Suricata 16.67\%, Zeek 0\%); 4.8\,ns -O3 .so; 30.6M+ fuzz runs (0 findings). \\
5 & \nolinkurl{ccsds-guard} (10 SKUs) & Tier B & NO (SKU Line) & Implemented (.so) & Satcom, UAV OEMs & 9/9 tests; 22.68\,ns CCSDS vs.\ 158.5\,us ccsdspy; 5.9\,ns -O3 .so; OPSSAT-AD 0.9444 AUROC; 23.1M+ fuzz runs. \\
6 & \nolinkurl{net-guard} (9 SKUs) & Tier B & NO (SKU Line) & Implemented (.so) & Telcos, 5G, HFT, grid & 10/10 tests; GTP-U, O-RAN E2, GOOSE/SV, ITCH, PQC ML-KEM; 6.1\,ns -O3 .so; 25.3M+ fuzz runs. \\
7 & \nolinkurl{motion-guard} (10 SKUs) & Tier B & NO (SKU Line) & Implemented (.so) & Robotics, auto, surgical & 10/10 tests; 3.3\,ns -O3 .so (303.73\,Mpps); 3.28\,us 1\,kHz cobot loop; 30.6M+ fuzz runs (0 findings). \\
8 & \nolinkurl{vision-guard} (11 SKUs) & Tier B & NO (SKU Line) & Implemented (.so) & Factories, transit, med & 9/9 tests; 5.2\,ns -O3 .so; RAM-only ShmRing (\nolinkurl{VIS1}/\nolinkurl{DMS1}); 24.9M+ fuzz runs (0 findings). \\
9 & \nolinkurl{Sentinel-50-CPS} \& \nolinkurl{qual-v3} & Tier B & NO (Data Asset) & Released CC-BY-4.0 & Labs, insurers, auditors & 50 captures (47.31\,MB), qual-v3 50/50 PASS, 50/50 1-byte tamper caught, 24/24 SHA-256 artifacts. \\
\end{longtable}}

\subsection*{Table 2. Proposed New Startup / Spinout Brands (\#10--\#14)}
{\footnotesize
\begin{longtable}{@{}L{0.45cm} L{3.55cm} L{1.2cm} L{2.15cm} L{2.4cm} L{2.15cm} L{10.6cm}@{}}
\toprule
\textbf{\#} & \textbf{Proposed Brand Titles} & \textbf{Tier} & \textbf{Startup?} & \textbf{Business Model} & \textbf{Target Buyer} & \textbf{Headline Verified Proof \& Summary Role} \\
\midrule
\endhead
\bottomrule
\endfoot
10 & ProtoProof / FuzzForge OT / ParserShield & Tier S & YES (Best New) & B2B SaaS + fixed-fee audit (EUR 1.5K--5K) & OT/IoT/auto/med OEMs & Paper C v2: 134.60M Clang 21 sanitized runs (0 findings), +91.0\% dict \nolinkurl{ics} gain, 3.3--6.1\,ns -O3, TShark/Zeek/Suricata diff. \\
11 & SigPatch / ZeroReboot / HotRune & Tier A & CONDITIONAL & Per-node agent + signed \nolinkurl{.spkg} feed & Cloud/edge Linux fleets & Track 1: 37/37 Ed25519/Merkle CO-RE eBPF + Rust \nolinkurl{#![no_std]} Wasm3 (425--720\,B), Linux 7.0 verifier, 2.5M \nolinkurl{libm3.a} runs. \\
12 & BoundAI / GuardRail Physics / TRiSMGate & Tier A & YES (VC Spinout) & Sidecar proxy / SDK per endpoint & Agentic AI + OT enterprises & Proj.\ \#2 / Prop \#26: 87.37\,us vs.\ 41.2\,ms DeBERTa ($471\times$), $10.3\times$ lower RAM, 0.00\% UPAR; EU AI Act Art.\ 15 fit. \\
13 & CalibEdge / PlattGuard / DriftProof AI & Tier A & CONDITIONAL & Dev CLI / QA license (add-on) & Edge-AI / TinyML teams & Paper B v2: 100/100 ONNX (9.4\,KB), 11 real corpora, ECE $3.37\times$, Thm.~1 rescue (+0.3567 HAI), 3.4--3.8\,us ($19\times$--$1{,}012\times$). \\
14 & WaveCare / StillSense / ZeroCam Health & Tier A & CONDITIONAL & Per-room Wi-Fi software license & Elder-care, hospitals & Proj.\ \#4: Zenodo 25020011 + HF aselya9185; 16.01\,ns RAM-only ShmRing (0\,MB leak), 0.53\% drift FQR, 0.9889 F1. \\
\end{longtable}}

\subsection*{Table 3. Long-Horizon Deep-Tech, Licensing \& Research Lines (\#15--\#19)}
{\footnotesize
\begin{longtable}{@{}L{0.45cm} L{3.55cm} L{1.2cm} L{2.15cm} L{2.4cm} L{2.15cm} L{10.6cm}@{}}
\toprule
\textbf{\#} & \textbf{Concept / Candidate Titles} & \textbf{Tier} & \textbf{Startup?} & \textbf{Monetization} & \textbf{Target Partner} & \textbf{Underlying Assets \& Summary Role} \\
\midrule
\endhead
\bottomrule
\endfoot
15 & OrbitLock / TeleShield (Space \& UAV) & Tier B & NO (OEM License) & IP royalty + grants & Satcom, CubeSat, UAV & \nolinkurl{ccsds-guard}, Proj.\ \#5, ESA OPSSAT-AD (0.9444), NASA MSL (0.6115), SKUs \#11--\#20, \#35. \\
16 & SliceGuard / GridWire / QuantWire & Tier B & NO (OEM License) & Appliance / OEM license & Telcos, 5G, substations, HFT & \nolinkurl{net-guard}, SKUs \#21--\#28, \#30, PQC FIPS 203 ML-KEM-768/1024 \& FIPS 204 ML-DSA-65. \\
17 & CobotBarrier / KinemaSafe (Robotics) & Tier B & NO (OEM License) & Per-robot SDK royalty & Cobot, AMR, mining OEMs & \nolinkurl{motion-guard}, Proj.\ \#5, SKUs \#18, \#31--\#34, \#36--\#40, Prop \#17 v2 survival TTB. \\
18 & TwinQual / CyberActuary (Assurance Lab) & Tier B & NO (Consult/Grant) & Audits, benchmarks, grants & Labs, insurers, regulators & 24 RK4 twins, \nolinkurl{P16} OpVaR formula, \nolinkurl{Sentinel-50-CPS}, planned \nolinkurl{Sentinel-78-CPS} / qual-v4.0. \\
19 & Extreme-Physics Pillar IP (\nolinkurl{P05--P99}) & Tier B & NO (Research IP) & Patents / R\&D grants & Nuclear, fusion, EUV, bio & Header-only C++20 barriers + 69 \nolinkurl{L3-DOMAIN-PROXY} models; no local plant rigs/L4 provers. \\
\end{longtable}}

\subsection*{Table 4. Complete 50-Product SKU Mapping Across Five Cartridges (\nolinkurl{03-portfolio-50-products.md})}
{\footnotesize
\begin{longtable}{@{}L{2.5cm} L{2.2cm} L{11.6cm} L{7.4cm}@{}}
\toprule
\textbf{Cartridge} & \textbf{SKU Count} & \textbf{Deployable SKUs (Titles Condensed)} & \textbf{Commercial Home} \\
\midrule
\endhead
\bottomrule
\endfoot
\nolinkurl{ics-guard} & 10 (\#01--\#10) & Substation Busbar Trip, S7 PLC Runaway, Modbus Interlock, PMU Harmonics, Water Dosing, Nuclear Cooling, Pipeline SIS, LNG Compressor, Rail Traction, Smelter Thermal & Aryorithm --- Blackbox Sentinel (OT Gate) + ProtoProof audits \\
\nolinkurl{ccsds-guard} & 10 (\#11--\#17, \#19--\#20, \#35) & UAV STANAG, CCSDS 133 Auth, Swarm Kinematic, GPS Anti-Spoof, Downlink RS, Missile Actuator Air-Gap, GCS Desync, CubeSat Separation, RF Jamming, Rover Slip & OrbitLock / TeleShield (licensing SKU under Aryorithm) \\
\nolinkurl{net-guard} & 9 (\#21--\#28, \#30) & 5G UPF Slice, GOOSE L2, SV Anti-Tamper, NASDAQ ITCH, O-RAN E2AP, PQC TLS 1.3, BGP Fast-Drop, DNS Tunnel, SIP/RTP Hijack & SliceGuard / GridWire (licensing SKU under Aryorithm) \\
\nolinkurl{motion-guard} & 10 (\#18, \#31--\#34, \#36--\#40) & Surgical Clamp, Cobot EtherCAT, Mining CAN-FD, AMR LiDAR, Brake-by-Wire, AGV Anti-Collision, Surgical TSN Jitter, CNC Spindle, Crane Sway, Exoskeleton Torque & CobotBarrier / KinemaSafe (licensing SKU under Aryorithm) \\
\nolinkurl{vision-guard} & 11 (\#29, \#41--\#50) & DMS Gaze, Perimeter RTSP, GigE GVCP Lock, HIPAA RAM ToF, Optical Dazzle, Thermal Overheat, ANPR Tamper, Conveyor Defect, Drone Landing, Cold-Aisle, Subway Eye & WaveCare (\#43 + CSI) \& Vision SDK line under Aryorithm \\
\end{longtable}}

\subsection*{Table 5. Existing Commercial, Visa, Pilot \& Media Assets on Disk}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{4.2cm} L{2.3cm} L{8.2cm} L{8.1cm}@{}}
\toprule
\textbf{\#} & \textbf{Asset Group} & \textbf{Status} & \textbf{Exact Path} & \textbf{Readiness / Remaining Check} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Startup Visa Guides & Updated Dec 28 & \nolinkurl{direction6_launch_kit/}\allowbreak{}\nolinkurl{01_visa_and_incorporation/} (EE, FI, NL BV, CA) & NL pitch updated (\nolinkurl{.bak-2026-12-28}); verify real co-founders \& office address before filing. \\
2 & Accelerators \& Grants & Updated Dec 28 & \nolinkurl{direction6_launch_kit/}\allowbreak{}\nolinkurl{03_accelerators_and_grants/}\allowbreak{}\nolinkurl{accelerators_and_grants_submissions.md} & Dec 27--28 proof addendum + honest AVX2/AVX-VNNI wording added; EU Digital Europe due Jan 14, 2027. \\
3 & 30-Day Shadow Pilot LOI & Compiled PDF & \nolinkurl{direction6_launch_kit/}\allowbreak{}\nolinkurl{02_outreach_and_pilots/}\allowbreak{}\nolinkurl{30day_shadow_pilot_loi.pdf} & Ready to attach directly to Aryorithm Offer A outreach. \\
4 & 5 Master Demo Videos + SRT & Rendered MP4 & \nolinkurl{direction6_launch_kit/04_demo_runners/output/*.mp4} & Reuse in pitch decks, Intel Liftoff, NVIDIA Inception, NATO DIANA. \\
5 & Registration Roadmap & Updated Dec 28 & \nolinkurl{temp/09-archive-business-and-research/}\allowbreak{}\nolinkurl{startup_kits/roadmap_to_register.md} & Lines 10 \& 146 corrected to honest hardware-ready TPM 2.0 wording. \\
6 & ProtoProof Technical Brief & PASS (2 pp.) & \nolinkurl{startup_portfolio_2026_12_28/protoproof_offer_sheet/main.pdf} & Pure B\&W two-column audit brief (436.8\,KB, 0.0\,pt overfull) ready for OEM outreach. \\
\end{longtable}}

\subsection*{Table 6. Next-Phase Pitch-Deck \& Business-Plan Build Queue}
{\footnotesize
\begin{longtable}{@{}L{1.8cm} L{5.4cm} L{5.2cm} L{11.7cm}@{}}
\toprule
\textbf{Priority} & \textbf{Venture / Brand} & \textbf{Deliverables to Generate Next} & \textbf{Why Build / Do Not Build Standalone Company} \\
\midrule
\endhead
\bottomrule
\endfoot
Priority 1 & \textbf{Aryorithm --- Blackbox Sentinel} (Items \#1--\#4 + \#9, \#11 as modules) & Full 12-slide Pitch Deck + 15-pp.\ Business Plan + Financial Model + Shadow-Pilot Deck & Sole legal entity housing OT active defense, Sovereign Air-Gapped SOC, `.spkg` hot-patching, and `Sentinel-50-CPS` as trust proof. Maximizes Estonia/Finland/NL/EU grant eligibility. \\
Priority 2 & \textbf{ProtoProof / FuzzForge OT} (Item \#10; optional \#13 add-on) & 10-slide Sales/Seed Deck + Lean Business Plan + Outbound OEM Email Kit & Fastest pure-software B2B revenue wedge (EUR 1.5K--5K). Zero hardware risk; pairs cleanly with the sealed 2-page technical brief. \\
Priority 3 & \textbf{BoundAI / GuardRail Physics} (Item \#12) & 10-slide AI-Safety VC Deck + 1-page Memo & Dedicated narrative for AI-safety accelerators and seed VCs (EU AI Act Art.\ 15). Separate from OT procurement messaging. \\
Defer & \textbf{SigPatch (\#11), CalibEdge (\#13), WaveCare (\#14)} & 1-page Product Spec Sheets only (for now) & Hold full business plans until a design partner or pilot LOI confirms standalone willingness to pay; bundle #11 in Aryorithm and #13 in ProtoProof initially. \\
Do Not Spin Out & \textbf{Items \#5--\#9, \#15--\#19} & 1-paragraph Capability Slides inside Aryorithm's Appendix & Keep strictly as SKU catalogs, open credibility assets (`Sentinel-50-CPS`), consulting/grant arms, or future OEM licensing lines. \\
\end{longtable}}

\clearpage
\section*{Part II. Detailed Expert Profiles of All 19 Items (Pitch-Deck \& Business-Plan Reference)}
\begin{multicols}{2}

\prof{Item \#1. Aryorithm (\nolinkurl{aryorithm.com})}{Tier S --- Standalone Startup Verdict: YES (Parent Legal Entity / Holding Company)}
{Aryorithm is the sole existing umbrella R\&D company and IP holding vehicle uniting all 15 compiled C++20/eBPF/AI repositories, 10 seven-venue academic suites (70 PDFs), 7 Elsevier submission triads, 6 M.Sc.\ thesis monographs (576\,pp.), 92 active CTests, and 50 deployable product playbooks. It anchors the Estonia (O\"U), Finland (Oy), Netherlands (BV), and Canada Startup Visa packages.}
{European/global deep-tech accelerators, startup-visa committees, defense/dual-use grant agencies (NATO DIANA, EU Digital Europe), and enterprise procurement departments requiring a single contracted counterparty with clear IP ownership.}
{Strong YES as the \emph{single incorporated entity}. Creating multiple separate legal companies before first revenue multiplies accounting, IP-assignment, banking, and compliance costs while diluting committee trust. One parent entity carries the cumulative weight of all benchmarks and papers.}
{Parent invoices pilots, grants, software licenses, and OEM royalties across all active product lines below. Competes at the platform level with fragmented point-solution vendors (e.g., Nozomi/Claroty for passive OT, Wazuh/Splunk for SIEM, Cilium/Falco for eBPF). Differentiator: unified, zero-cloud-egress C++20 stack.}
{Single-founder bandwidth risk; placeholder team/address entries inside legacy visa drafts must be verified/replaced before filing; no audited commercial revenue history yet. Local verification excludes physical TPM~2.0, DPUs, and L4 formal provers.}
{BUILD FULL 12-SLIDE MASTER PITCH DECK + 15-PP.\ BUSINESS PLAN + FINANCIAL PROJECTIONS FIRST.}

\prof{Item \#2. Blackbox Sentinel (Core + \nolinkurl{aryo} CLI)}{Tier S --- Standalone Startup Verdict: YES (Flagship Product Suite under Aryorithm)}
{The core sovereign runtime platform providing driver-level eBPF/XDP filtering (43.4\,ns/pkt drop, $1{,}024\times$ faster than Suricata), synchronous in-kernel $W\!\oplus\!X$ \nolinkurl{SIGKILL} (0.0\% exploit survival vs.\ 100\% on Falco/Tetragon), signed \nolinkurl{.spkg} hot-patching, \nolinkurl{blackbox-essential}, \nolinkurl{sentinel-nexus} (gRPC \nolinkurl{:50051}), and 62 turnkey CLI recipes installed at \nolinkurl{/usr/local/bin/aryo}.}
{Critical-infrastructure operators, sovereign Linux administrators, and defense integrators needing deterministic, zero-reboot runtime defense without trusting external clouds or userspace-only detection daemons.}
{YES as the flagship product brand inside Aryorithm (not a separate legal company). It gives buyers one cohesive technical story tying together kernel drops, CBF safety barriers, and plugin dispatch.}
{Annual per-node or per-site subscription (indicative EUR 1,200--5,000/site/yr plus EUR 2,500--5,000 pilot). Competes with Falco, Tetragon, CrowdStrike Falcon, and OS firewalls; differentiates via synchronous in-kernel exploit termination and physics-aware inline guards.}
{Requires production Linux kernel 5.15+/6.x/7.0+ with BTF/BPF-LSM enabled; enterprise EDR incumbents have massive sales teams. Residual \nolinkurl{HttpServer.cpp} cleanup (Directive~\#1) and multi-VM HA testing (Directive~\#10) remain deferred.}
{INCLUDE AS CORE PRODUCT PILLARS (SLIDES 3--6) INSIDE THE ARYORYTHM MASTER DECK.}

\prof{Item \#3. Sovereign Air-Gapped SOC (\nolinkurl{sentinel-soc-enterprise})}{Tier S --- Standalone Startup Verdict: YES (Primary Enterprise Revenue Line)}
{Self-contained on-premises SOC platform reading directly from decoupled zero-symlink \nolinkurl{sentinel-fs} (\nolinkurl{registry/} 189\,MB, \nolinkurl{ir_registry/} 894\,MB), verified 9/9 CTest (3.51\,s), featuring immutable \nolinkurl{.slab} tamper-evident storage, Scenario~05 3/3 edge quorum, and an offline \nolinkurl{INF-03} Qwen2.5-1.5B INT4 SLM copilot (909.9\,MB, 1.45\,s CPU load, 113.7\,ms/tok, 8.8\,tok/s CPU-only, \nolinkurl{XINFER_OFFLINE=1}). Refreshed Triad~1 (9+1+2\,pp.) is submission-ready.}
{Defense ministries, central banks, energy grids, water utilities, and hospitals legally forbidden from transmitting telemetry or prompts to US/public cloud SIEMs or LLM APIs.}
{YES as a flagship revenue-bearing line under Aryorithm. Air-gapped sovereignty is a booming 2026--2027 European/NATO buying trigger with concrete budgets and minimal direct competition from cloud-native SIEMs (Datadog, Panther, SentinelOne).}
{On-premises appliance/virtual-machine license (EUR 15K--60K/yr per SOC cluster plus EUR 5K--10K deployment pilot). Competes with Splunk Enterprise, IBM QRadar, Elastic Security, and Wazuh; differentiates via zero cloud egress, offline INT4 SLM triage, and 4,009.8$\times$ alert compression (Project~\#6).}
{CPU-only 1.5B SLM inference (~8.8\,tok/s) suits concise alert triage rather than massive multi-document RAG without GPU hardware; multi-VM cluster HA rollout (Directive~\#10) is not yet field-tested.}
{INCLUDE AS DEDICATED ENTERPRISE REVENUE TRACK + 2 SLIDES INSIDE ARYORYTHM DECK.}

\prof{Item \#4. \nolinkurl{ics-guard} (SKUs \#01--\#10)}{Tier S --- Standalone Startup Verdict: YES (Strongest OT Wedge Product)}
{Production C++20 shared-object dissector (\nolinkurl{ics_guard_dissector_plugin.so}, 21.8\,KB) validating Modbus TCP, Siemens S7Comm/COTP, IEC~60870-5-104, IEEE~C37.118, and \nolinkurl{CART/HVDC/SYNC} frames with native \nolinkurl{P02} CBF certificates. Verified 10/10 unit tests, 547.5\,ns unsafe RFC-compliant command blocking (vs.\ Suricata 16.67\%, Zeek 0\%), 4.8\,ns/pkt amortized \nolinkurl{-O3} compute, and 30.6M+ live sanitized fuzz runs (0 findings; +91.0\% dict edge gain).}
{Municipal water treatment (*Waterschappen*), grid substations, oil/gas pipelines, LNG compressors, rail interlocks, and smelters running legacy unauthenticated PLC protocols.}
{YES as the sharp initial OT commercial wedge inside Aryorithm. Passive OT monitoring fails to stop valid-looking malicious writes; inline deterministic blocking solves an urgent CISO/plant-engineer nightmare and connects cleanly to your existing 30-day shadow-pilot LOI PDF.}
{Per-substation/cell license (EUR 3K--15K/yr) entered via a EUR 2.5K--5K passive 14-day shadow-mode audit. Competes with Claroty, Nozomi Networks, Dragos, and Tofino/Fortinet OT firewalls; differentiates via sub-microsecond semantic physics gating instead of passive alerts.}
{Asset owners strongly resist putting \emph{any} inline blocker in front of live PLCs without long shadow-mode proof; initial pilots must start strictly read-only/passive via TAP/SPAN ports. Real hardware PLC/HIL validation is still needed beyond Docker/PCAP fixtures.}
{LEAD VERTICAL SLIDE + PILOT CASE STUDY INSIDE ARYORYTHM DECK AND OFFER A.}

\prof{Item \#5. \nolinkurl{ccsds-guard} (SKUs \#11--\#17, \#19--\#20, \#35)}{Tier B --- Standalone Startup Verdict: NO (Internal SKU / Licensing Module Only)}
{Aerospace/UAV C++20 plugin (26.3\,KB) dissecting NATO STANAG~4586 DLI + IEEE-754 3D waypoints and CCSDS~132/133 telecommand security frames. Verified 9/9 tests, 22.68\,ns validation vs.\ 158.5\,us \nolinkurl{ccsdspy}, 5.9\,ns \nolinkurl{-O3} compute, 0.9444 mean AUROC on ESA OPSSAT-AD, and 23.1M+ sanitized fuzz runs (0 findings).}
{Defense UAV integrators, ground-station operators, CubeSat startups, and national space agencies.}
{NO as a standalone startup today. Although the C++20 code is technically excellent, aerospace buyers require flight heritage, radiation-hardened board testing, and DO-178C / ECSS assurance—resulting in 18--36 month sales cycles unsuitable for an early standalone startup.}
{Retain inside Aryorithm for R\&D grant consortia (ESA, NATO DIANA) and OEM SDK licensing (EUR 10K--50K NRE + per-unit royalty). Few direct open-source competitors target inline sub-30\,ns STANAG/CCSDS enforcement.}
{No physical UAV, flight controller, or ground-station radio hardware tested locally; NASA MSL single-point AUROC is modest (0.6115) without specialized sequence modeling.}
{KEEP AS 1-LINE CAPABILITY BULLET / APPENDIX SLIDE IN ARYORYTHM DECK (NO SEPARATE DECK).}

\prof{Item \#6. \nolinkurl{net-guard} (SKUs \#21--\#28, \#30)}{Tier B --- Standalone Startup Verdict: NO (Internal SKU / Licensing Module Only)}
{Multi-protocol telecom, substation-L2, and fintech plugin (26.3\,KB) validating IEC~61850 GOOSE (\nolinkurl{0x88B8}), SV (\nolinkurl{0x88BA}), 3GPP 5G GTP-U/PFCP, O-RAN E2 SCTP, NASDAQ ITCH, and PQC TLS (FIPS~203 ML-KEM). Verified 10/10 tests, 6.1\,ns \nolinkurl{-O3} compute, and 25.3M+ sanitized fuzz runs (0 findings).}
{Tier-1 mobile carriers, private-5G campus operators, HV digital substations, and low-latency trading venues.}
{NO as a standalone startup. Telecom carriers and stock exchanges maintain stringent vendor-qualification gates (12--24 mo.) and favor incumbent appliance vendors or hardware-offload SmartNIC partners (DPDK/BlueField).}
{OEM SDK licensing or co-packaged with hardware appliance partners under Aryorithm. Competes with Nokia/Ericsson security suites, Palo Alto 5G, and custom FPGA/SmartNIC firewalls.}
{No physical SmartNIC/DPU (BlueField-3/IPU) or live 5G radio core hardware available locally; high-throughput NIC line-rate validation remains future hardware work.}
{KEEP AS 1-LINE CAPABILITY BULLET / APPENDIX SLIDE IN ARYORYTHM DECK (NO SEPARATE DECK).}

\prof{Item \#7. \nolinkurl{motion-guard} (SKUs \#18, \#31--\#34, \#36--\#40)}{Tier B --- Standalone Startup Verdict: NO (Internal SKU / Licensing Module Only)}
{Real-time robotics and automotive safety plugin (22.1\,KB) handling EtherCAT (\nolinkurl{0x88A4}), SocketCAN/CAN-FD, surgical TSN (\nolinkurl{SURG}), and POSIX ShmRing (\nolinkurl{MOT1}). Fastest guard on disk: 3.3\,ns/pkt amortized \nolinkurl{-O3} (303.73\,Mpps, 18\,ns p50), 3.28\,us 1\,kHz cobot loop (0\% miss), and 30.6M+ sanitized fuzz runs (0 findings).}
{Collaborative-robot, AMR/AGV, mining-vehicle, brake-by-wire, and surgical-robotics OEMs.}
{NO as a standalone startup without an industrial OEM partner. Physical human-safety liability triggers ISO~10218/15066, ISO~26262, or IEC~62304 functional-safety certification—far beyond bootstrapped early-stage software budgets.}
{Embedded SDK royalty per robot/vehicle or ProtoProof parser-audit entry point (CAN-FD/EtherCAT fuzzing). Competes with safety PLCs (Beckhoff TwinSAFE, Pilz) and certified RTOS stacks (QNX, Green Hills).}
{No physical robot arm, CAN bus transceiver, EtherCAT master rig, or real-time PREEMPT\_RT kernel certification performed locally.}
{POSITION CAN-FD/ETHERCAT AS PROTOPROOF AUDIT CAPABILITY; KEEP RUNTIME SDK IN APPENDIX.}

\prof{Item \#8. \nolinkurl{vision-guard} (SKUs \#29, \#41--\#50)}{Tier B --- Standalone Startup Verdict: NO (Internal SKU / Licensing Module Only)}
{Air-gapped vision/privacy plugin (22.1\,KB) validating V4L2/MIPI-CSI2 pixel buffers, RAM-only \nolinkurl{VIS1}/\nolinkurl{DMS1} ShmRing headers, GigE Vision GVCP (\nolinkurl{:3956}), and RTSP/ONVIF (\nolinkurl{:8554/:3702}) traversal/polyglot vectors. Verified 9/9 tests, 5.2\,ns \nolinkurl{-O3} compute, and 24.9M+ sanitized fuzz runs (0 findings).}
{Factory automation integrators, transit authorities, hospitals, and camera OEMs.}
{NO as a standalone startup. Most vision SKUs (\#41--\#50) are narrow vertical features rather than a standalone platform, and specialized EUV/surgical/DMS vision datasets are not publicly available locally (evaluated via cross-domain proxy telemetry in Paper~B).}
{Bundle as privacy/RTSP hardening module inside Aryorithm or monetize GigE/RTSP parser auditing via ProtoProof. Competes with Milestone/Genetec ecosystems and camera-vendor firmware.}
{No physical GigE/MIPI cameras or clinical/fab video corpora verified locally; RTSP/GVCP fuzzing is solid, whereas ML defect accuracy needs real domain images.}
{KEEP AS MODULE / PROTOPROOF TARGET; ROUTE PRIVACY HEALTH TO ITEM \#14 (WAVECARE).}

\prof{Item \#9. \nolinkurl{Sentinel-50-CPS} \& \nolinkurl{qual-v3}}{Tier B --- Standalone Startup Verdict: NO (Open Dataset \& Credibility Asset --- NOT a Startup)}
{Open CC-BY-4.0 benchmark dataset (50 \nolinkurl{.slab/.pcap/.csv} captures, 47.31\,MB) paired with \nolinkurl{sentinel-cps-qual-v3} (50/50 PASS, 50/50 1-byte \nolinkurl{.slab} tamper caught, 24/24 SHA-256 sealed artifacts) and \nolinkurl{preprint_industrial_qualification_v2} (23\,pp.).}
{Academic researchers, university labs, defense evaluators, cyber-insurers, and prospective enterprise buyers seeking independent proof of integrity.}
{EXPLICITLY NO --- you are right to question this. An open CC-BY-4.0 dataset of 50 captures has zero defensible recurring SaaS revenue on its own and cannot sustain a venture-backed startup. Its true value is as a \emph{trust multiplier, citation engine, lead-generation magnet, and procurement QA harness} validating Aryorithm and ProtoProof.}
{Direct revenue: EUR 0 (open CC-BY-4.0). Indirect value: accelerates paid pilots, satisfies Artifact Evaluation badges, unlocks \emph{Data in Brief} (or \emph{Scientific Data} if expanded to \nolinkurl{Sentinel-78-CPS} / v4.0), and supports grant proposals.}
{No real customers pay for a 50-capture static benchmark; competitive ecosystems (MITRE, SWaT/WADI, HAI) are non-profit/academic. Keeping it open maximizes PR and backlink authority.}
{DO NOT CREATE A PITCH DECK OR BUSINESS PLAN. USE AS 1 CREDIBILITY/TRACTION SLIDE.}

\prof{Item \#10. ProtoProof / FuzzForge OT / ParserShield}{Tier S --- Standalone Startup Verdict: YES (Best Near-Term Pure-Software Startup)}
{Dedicated B2B DevSecOps service and CI/CD product built directly on \textbf{Paper~C Expanded v2}: isolated CMake/CTest \nolinkurl{Clang 21.1.8 libFuzzer+ASan+UBSan} harnesses, protocol-specific magic-token dictionaries, differential PCAP testing against \nolinkurl{TShark 4.6.4}, \nolinkurl{Zeek 9.0.2}, and \nolinkurl{Suricata 8.0.3}, and optional \nolinkurl{-O3} hot-path profiling. Already verified with 134,599,343 live runs (0 findings), +91.0\% dict edge gain on \nolinkurl{ics-guard}, and 2 real bugs caught (AppArmor + \nolinkurl{RTLD_NODELETE}). Clean 2-pp.\ B\&W technical brief is sealed.}
{PLC, RTU, drone, automotive ECU, medical-device, and telecom OEMs shipping C/C++ binary parsers who must supply reproducible robustness/fuzzing artifacts for the \textbf{EU Cyber Resilience Act (CRA)}, \textbf{IEC~62443-4-1}, and \textbf{ISO/SAE~21434}.}
{STRONG YES --- highest probability of fast first revenue (14--45 days). Requires zero plant access, zero hardware shipping, zero safety liability, and converts mandatory European compliance deadlines into fixed-fee audits and recurring CI retainers.}
{Rapid Audit EUR 1,500 (5--7 d); Multi-Protocol CRA Pack EUR 3,500 (10--14 d); CI Retainer EUR 5,000/qtr. Competes with Code Intelligence (CI Fuzz), Mayhem (ForAllSecure), Defensics (Black Duck/Synopsys), and manual consultancies; differentiates via pre-built 21-protocol OT/aero dictionaries, differential world-analyzer benchmarks, and transparent fixed-fee pricing.}
{Dynamic L2/L3 fuzzing is not L4 formal proof or accredited legal certification; scaling beyond consulting requires building a self-serve web/CLI SaaS wrapper and securing 3 paying pilot logos. Check trademark/domain availability first.}
{BUILD FULL 10-SLIDE SALES/SEED DECK + LEAN BUSINESS PLAN + OUTBOUND OEM SEQUENCE.}

\prof{Item \#11. SigPatch / ZeroReboot / HotRune}{Tier A --- Standalone Startup Verdict: CONDITIONAL (Strong Feature; Crowded Standalone Market)}
{Cryptographic signed hot-patching platform built on \textbf{Track~1} (\nolinkurl{.spkg} \nolinkurl{ARYOSPKG} 4-way Merkle SHA-256 + Ed25519): 12/12 CO-RE eBPF programs passing live Linux 7.0 \nolinkurl{bpftool} verifier (10.89--14.79\,ms, 100\% tamper rejected) plus 25/25 panic-elided Rust \nolinkurl{#![no_std]} Wasm3 modules (425--720\,B after 862$\times$--1,109$\times$ shrink; 37.9--61.3\,ns pinned vs.\ 16.6--18.2\,ns native; 2.5M \nolinkurl{libm3.a} runs).}
{Cloud-native SREs, telecom edge operators, and air-gapped Linux fleets requiring zero-reboot, cryptographically verified micro-patches and sandboxed packet dissectors.}
{CONDITIONAL. The technology is Tier~S engineering, but as a \emph{standalone} venture company it faces formidable well-funded cloud-security incumbents (Cilium/Isovalent/Cisco, Falco/Sysdig, TuxCare, Canonical Livepatch). Much stronger initially as a core enterprise differentiator inside Aryorithm.}
{Per-node subscription (EUR 5--20/node/mo) plus signed rule/vaccine feed. Differentiator: tiny Wasm3 panic-elided plugins (425--720\,B) plus Ed25519/Merkle supply-chain binding across both eBPF and Wasm artifacts.}
{Linux kernel version heterogeneity across customer fleets demands broad CO-RE compatibility testing (5.10--7.x); 50\,us Wasm watchdog requires k-of-n hysteresis under hypervisor jitter.}
{KEEP INSIDE ARYORYTHM DECK (1 STRONG SLIDE). ONLY SPIN OUT AFTER ENTERPRISE DEMAND.}

\prof{Item \#12. BoundAI / GuardRail Physics / TRiSMGate}{Tier A --- Standalone Startup Verdict: YES (Best Standalone VC / AI-Safety Spinout)}
{Sub-millisecond deterministic physical guardrail for LLM agents and industrial copilots built on \textbf{Project~\#2 / Prop~\#26}: enforces TRiSM+CBF safety clamps in 87.37\,us ($471\times$ faster than ProtectAI DeBERTa at 41.2\,ms, $10.3\times$ lower RAM) with 0.00\% Unsafe Physical Action Rate (UPAR) across 6 prompt-injection/unit-confusion regimes and 5 HIL plants.}
{Enterprises, robotics companies, and energy/manufacturing vendors connecting agentic LLMs or MCP tools to SCADA historians, control APIs, or physical actuators—facing \textbf{EU AI Act Article~15} robustness obligations.}
{YES if pursuing AI-focused seed VCs or accelerators. Investors evaluate AI-safety companies completely differently from OT firewall vendors; a clean standalone brand captures 2026--2027 agentic-AI budgets that Aryorithm's industrial pitch might miss.}
{Sidecar/SDK pricing (EUR 0.50--5 per million guarded calls or EUR 2K--10K/mo enterprise tier). Competes with Lakera Guard, ProtectAI, NVIDIA NeMo Guardrails, Guardrails AI; differentiates via physical-unit/CBF deterministic clamping at sub-100\,us rather than slow NLP-only text classifiers.}
{Benchmarks currently cover 6 structured prompt regimes rather than massive live multi-model enterprise red-teaming (e.g., frontier API agents under multi-turn tool chains). Needs 1--2 live enterprise design partners before legal spinout.}
{BUILD 10-SLIDE AI-SAFETY VC DECK + 1-PAGE MEMO (PARALLEL TO ARYORYTHM).}

\prof{Item \#13. CalibEdge / PlattGuard / DriftProof AI}{Tier A --- Standalone Startup Verdict: CONDITIONAL (Best as ProtoProof Module First)}
{TinyML calibration, adversarial stress-testing, and edge ONNX qualification toolkit built on \textbf{Paper~B Expanded v2}: 100/100 single-file opset-17 \nolinkurl{[1,32]->[1,32]} ONNX models (9.4\,KB), 11 real public datasets (incl.\ ESA OPSSAT-AD, NASA MSL, HAI, BATADAL, BETH), ECE cut 3.37$\times$ (0.23909$\to$0.07102), live Theorem~1 Wald sign-guard rescuing 6/6 ultra-rare \nolinkurl{hai_86ch} pillars (+0.3567 mean AUROC), FGSM/PGD-10 audits, and 3.4--3.8\,us batch-1 ORT latency ($19\times$--$1{,}012\times$ faster than PCA/OC-SVM/LOF/IsolationForest).}
{Edge-AI, TinyML, predictive-maintenance, and industrial MLOps teams deploying anomaly detectors under extreme class imbalance ($<1\%$ faults) and drift.}
{CONDITIONAL. The rare-class Platt sign-inversion catch is genuinely novel and valuable, yet standalone anomaly-calibration tools often struggle to earn independent CISO budgets—better sold initially as an \emph{AI-Model Qualification add-on} inside ProtoProof (EUR 1K--3K upsell) before spinning out.}
{CLI/SDK license or bundled audit fee. Competes with Arize, WhyLabs, Evidently AI, Cleanlab; differentiates via sub-4\,us edge ONNX footprint, adversarial FGSM/PGD reporting, and rare-class mathematical sign protection.}
{69/100 ecosystem models rely on cross-domain proxy telemetry; real customer data onboarding connectors and automated feature-selection UI are not yet productized.}
{ADD AS 1 UPSELL SLIDE INSIDE PROTOPROOF DECK; DEFER STANDALONE BUSINESS PLAN.}

\prof{Item \#14. WaveCare / StillSense / ZeroCam Health}{Tier A --- Standalone Startup Verdict: CONDITIONAL (Partner-Triggered Vertical Spinout)}
{Privacy-first, camera-free ambient RF elder-care and fall/presence monitoring built on \textbf{Project~\#4} Wi-Fi CSI (\nolinkurl{Zenodo 25020011}, \nolinkurl{HF aselya9185}): volatile RAM-only \nolinkurl{ShmRing} (16.01\,ns, 0.0\,MB disk leak), DC-shift equivariance cutting frailty-drift false quarantines from 98.24\% to 0.53\% (0.9889 F1), and assistive jerk CBF (-50.3\% impact jerk), complemented by SKU~\#43.}
{Senior-living operators, nursing homes, hospitals, and home-health providers barred from installing cameras in bedrooms and bathrooms due to privacy/HIPAA/GDPR resistance.}
{CONDITIONAL. Very clear consumer/healthcare narrative, but completely unrelated to Aryorithm's core cybersecurity buyers—and elder-care hardware/clinical pilots require 90--180 day facility trials and medical regulatory vetting. Do not spend solo founder cycles here unless a healthcare partner commits an LOI.}
{Per-room monthly SaaS (EUR 10--35/room/mo) running on commodity Wi-Fi chipsets/routers. Competes with Origin Wireless, Cognitive Systems, Kami Vision, FallCall; differentiates via zero-disk-leak RAM-only isolation and mathematical drift invariance.}
{No physical multi-room clinical trial or CE/FDA medical-device clearance completed yet; Wi-Fi chipset firmware access varies by router vendor.}
{HOLD AS OPTIONAL PARTNER DECK; DO NOT WRITE FULL BUSINESS PLAN YET.}

\prof{Item \#15. OrbitLock / TeleShield (Space \& UAV)}{Tier B --- Standalone Startup Verdict: NO (OEM Licensing / Defense Grant Line)}
{External commercial label for \nolinkurl{ccsds-guard} + Project~\#5 aerospace assets (STANAG~4586, CCSDS~132/133, 22.68\,ns parsing, 12.12\,ns rover slip CBF, OPSSAT-AD 0.9444, SKUs \#11--\#20, \#35).}
{Satellite constellation operators, tactical UAV manufacturers, and defense primes.}
{NO as a standalone startup. Capital-intensive sales cycles, export-control hurdles (ITAR/EU dual-use), and flight-qualification costs require operating inside an established R\&D umbrella or defense consortium.}
{Grant-funded R\&D + OEM licensing (EUR 20K--100K NRE per integration).}
{Zero physical flight tests or radiation-tolerant silicon benchmarks locally.}
{NO SEPARATE DECK; REFERENCE ONLY FOR ESA / NATO DIANA APPLICATIONS.}

\prof{Item \#16. SliceGuard / GridWire / QuantWire}{Tier B --- Standalone Startup Verdict: NO (Carrier / Appliance Licensing Line)}
{External commercial label for \nolinkurl{net-guard} (5G GTP-U, O-RAN E2, IEC~61850 GOOSE/SV, NASDAQ ITCH, PQC FIPS~203/204 TLS, SKUs \#21--\#28, \#30).}
{Private-5G integrators, mobile network operators, digital-substation vendors, and HFT infrastructure teams.}
{NO as a standalone startup. Requires hardware offload partners (Intel/AMD/NVIDIA SmartNICs) and 12--24 month carrier RFP cycles. Stronger as an OEM module licensed through Aryorithm.}
{Per-appliance or per-port OEM royalty via systems integrators.}
{No SmartNIC/DPU or live 5G core testbed locally.}
{NO SEPARATE DECK; INCLUDE AS ROADMAP MODULE IN ARYORYTHM APPENDIX.}

\prof{Item \#17. CobotBarrier / KinemaSafe (Robotics)}{Tier B --- Standalone Startup Verdict: NO (Embedded Robotics OEM Licensing)}
{External commercial label for \nolinkurl{motion-guard} + Project~\#5 cobot loop (3.28\,us 1\,kHz, 0\% miss) + Prop~\#17 v2 survival TTB (-84.8\% jerk) + SKUs \#18, \#31--\#34, \#36--\#40.}
{Industrial cobot, warehouse AMR, mining-vehicle, and surgical-robot manufacturers.}
{NO as a standalone startup without hardware OEM backing. Functional safety certification (ISO~10218-15066, ISO~26262, IEC~61508) and physical liability insurance dwarf early-stage software economics.}
{Per-unit embedded SDK royalty or NRE co-development with robotics OEMs.}
{No physical cobot/AMR rig, EtherCAT servo drive, or safety-certified RTOS proof locally.}
{NO SEPARATE DECK; KEEP CAN-FD/ETHERCAT AUDITS INSIDE PROTOPROOF.}

\prof{Item \#18. TwinQual / CyberActuary (Assurance Lab)}{Tier B --- Standalone Startup Verdict: NO (Consulting / Grant / Insurer Unit)}
{Combines \nolinkurl{sentinel-century-pillars} (24 coupled RK4 digital twins), \nolinkurl{P16} deterministic OpVaR actuarial quote formula, \nolinkurl{Sentinel-50-CPS}, and future \nolinkurl{Sentinel-78-CPS} / Qualification v4.0 (Directive~\#11).}
{Cyber-insurance underwriters, national cybersecurity testing labs, regulators, and university consortia.}
{NO as a VC-scalable startup. Actuarial risk-scoring formulas and digital-twin qualification rigs sell as bespoke consulting, research grants, and certification projects—not high-margin repeatable SaaS.}
{Non-dilutive R\&D grants, bespoke assessment contracts (EUR 10K--50K), and insurer advisory retainers.}
{\nolinkurl{P16} OpVaR is a deterministic analytical model lacking calibrated historical insurer claims data; \nolinkurl{Sentinel-78-CPS} / v4.0 is deferred.}
{NO SEPARATE DECK; USE AS NON-DILUTIVE GRANT CONCEPT NOTE UNDER ARYORYTHM.}

\prof{Item \#19. Extreme-Physics Pillar IP (\nolinkurl{P05--P99})}{Tier B --- Standalone Startup Verdict: NO (Long-Term Patent / Research Backlog)}
{Header-only C++20 analytical invariant checks spanning fusion MHD, molten-salt reactors, hypersonic scramjets, EUV lithography, quantum gravimeters, dilution refrigerators, DNA k-mer screening, and BSL-4 pressure cascades—paired with 69 honestly tagged \nolinkurl{L3-DOMAIN-PROXY} ONNX models.}
{National energy/nuclear/space laboratories, semiconductor equipment makers, and frontier-science grant bodies.}
{EXPLICITLY NO as a startup. Broad visionary IP demonstrates architectural generality, yet pitching fusion/nuclear/quantum startups without physical rigs, domain customers, or real field datasets hurts founder credibility with serious investors.}
{Long-term strategic patent filings, academic publications, or joint national-lab research grants only.}
{Zero physical plant rigs, QKD-014 optical links, TDX/SEV-SNP enclaves, or L4 formal provers (Z3, dReal, Lean~4) exist locally; all 69 ML models use cross-domain proxy telemetry.}
{DO NOT INCLUDE IN COMMERCIAL STARTUP PITCHES (KEEP IN ACADEMIC APPENDIX ONLY).}

\end{multicols}

\end{document}
"""


def main() -> int:
    MASTER_DIR.mkdir(parents=True, exist_ok=True)
    if TEX_PATH.exists() and not (MASTER_DIR / "main_v1_table_only.tex").exists():
        shutil.copy2(TEX_PATH, MASTER_DIR / "main_v1_table_only.tex")
    TEX_PATH.write_text(DOSSIER_TEX.lstrip(), encoding="utf-8")

    for ext in ("main.aux", "main.out", "main.toc"):
        p = MASTER_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)
    r3 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (MASTER_DIR / "main.log").read_text(errors="replace") if (MASTER_DIR / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    per_page = []
    missing_items = []
    if PDF_PATH.exists():
        pi = subprocess.run(["pdfinfo", str(PDF_PATH)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF_PATH), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            cl = len(ch.strip())
            per_page.append(cl)
            if cl < 20:
                blanks.append(idx)
        for i in range(1, 20):
            if f"Item #{i}." not in pt.stdout:
                missing_items.append(f"Item #{i}.")

    kb = round(PDF_PATH.stat().st_size / 1024.0, 1) if PDF_PATH.exists() else 0.0
    ok = PDF_PATH.exists() and r3.returncode == 0 and len(overfull) == 0 and len(blanks) == 0 and len(missing_items) == 0
    print(
        f"=== MASTER STARTUP DOSSIER v2: [{'PASS' if ok else 'WARN'}] exit={r3.returncode} "
        f"pages={pages} size={kb:.1f} KB overfull>10pt={len(overfull)} "
        f"(max={max(overfull) if overfull else 0.0:.1f}pt) blanks={blanks} missing={missing_items} ==="
    )
    print(f"    chars_per_page={per_page}")
    print(f"    PDF: {PDF_PATH}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
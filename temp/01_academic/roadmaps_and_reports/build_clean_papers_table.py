#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/01_academic/roadmaps_and_reports/build_clean_papers_table.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Clean, minimalist, plot-free, chart-free, landscape booktabs LaTeX PDF
# using longtable (zero blank pages, zero clipped rows, repeating headers),
# explicit Tier-Classification Rubric, per-paper "Why This Tier" rationale,
# 10x7 multi-venue matrix (70 PDFs), thesis monographs, and automated
# pdftotext verification confirming zero blank pages and row #16 presence.
# ==============================================================================

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints")
OUT_DIR = BASE / "publication_venue_ranking_and_stratification_v2_2026_12_27"
TEX_PATH = OUT_DIR / "main.tex"
PDF_PATH = OUT_DIR / "main.pdf"

SUITES = [
    ("Project \\#0: Unified OT/CPS Wire Benchmark", "same_machine_ot_cps_benchmark_papers", "Tier S"),
    ("Project \\#1: Kernel eBPF/XDP \\& W$\\oplus$X", "same_machine_kernel_ebpf_benchmark_papers", "Tier S"),
    ("Track 1 (Paper A): .spkg eBPF/Wasm3 Hot-Patch", "same_machine_spkg_bytecode_hotpatch_papers", "Tier S"),
    ("Paper C v2: libFuzzer + 10K -O3 Dissectors", "same_machine_libfuzzer_dissectors_papers", "Tier S"),
    ("Project \\#2: GenAI Copilot TRiSM+CBF", "same_machine_genai_copilot_benchmark_papers", "Tier S/A"),
    ("Paper B v2: 100-Pillar Real L3 ONNX", "same_machine_real_l3_onnx_100pillar_papers", "Tier A+"),
    ("Project \\#3: Sub-50 us Real-Time XAI", "same_machine_realtime_xai_benchmark_papers", "Tier A"),
    ("Project \\#4: Wi-Fi CSI Cyber-Health", "same_machine_wifi_csi_health_papers", "Tier A"),
    ("Project \\#5: Space CCSDS \\& Cobot Safety", "project5_aerospace_robotics_benchmark_papers", "Tier A"),
    ("Project \\#6: Sovereign SOC/SIEM \\& .slab", "same_machine_soc_siem_benchmark_papers", "Tier A"),
]


def build_matrix_rows() -> tuple[str, int]:
    rows = []
    total = 0
    for i, (title, folder, tier) in enumerate(SUITES, start=1):
        mp = BASE / folder / "publication_manifest.json"
        pgs = {k: "-" for k in ("elsevier", "ieee", "acm", "usenix", "mdpi", "springer", "industrial_dossier")}
        if mp.exists():
            data = json.loads(mp.read_text(encoding="utf-8"))
            if isinstance(data, list):
                for item in data:
                    d = item.get("dir", "")
                    if d in pgs:
                        pgs[d] = str(item.get("pages", "?"))
                        total += 1
        rows.append(
            f"{i} & {title} & {tier} & {pgs['elsevier']} & {pgs['ieee']} & {pgs['acm']} & "
            f"{pgs['usenix']} & {pgs['mdpi']} & {pgs['springer']} & {pgs['industrial_dossier']} \\\\"
        )
    return "\n".join(rows), total


def build_tex() -> str:
    matrix_rows, total_pdfs = build_matrix_rows()
    return r"""\documentclass[9pt,letterpaper,landscape]{article}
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
\setlength{\LTpost}{8pt}
\renewcommand{\arraystretch}{1.12}
\emergencystretch=2.5em \sloppy

\begin{document}

\begin{center}
{\Large\bfseries Blackbox Sentinel / Aryorithm --- Master Publication Table \& Tier Rationale (December 27, 2026)}\\[2pt]
{\small Kamran Saberifard --- Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran}\\[1pt]
{\footnotesize \nolinkurl{kamran.saberifard@stu.mehrastan.ac.ir} $|$ \nolinkurl{kamran.saberifard@aryorithm.com} $|$ Preprints: \nolinkurl{ssrn.7753821} $|$ \nolinkurl{zenodo.23598779} $|$ Dataset: \nolinkurl{Sentinel-50-CPS v1.0.0}}
\end{center}
\vspace{2pt}
\hrule
\vspace{4pt}

{\footnotesize\textbf{Portfolio Summary:} """ + str(total_pdfs) + r""" compiled PDFs across 10 seven-venue suites (7 Dec 20 + 3 new Dec 27), 7 Elsevier submission triads (main + graphical abstract + cover letter/highlights), 7 companion journal PDFs, 1 qualification preprint (23\,pp.), 6 M.Sc.\ thesis monographs (576\,pp.\ total), and 1 defense deck (14 slides).}

\subsection*{Table 0. Tier-Classification Rubric (How Each Tier Was Assigned)}
{\footnotesize
\begin{longtable}{@{}L{2.0cm} L{4.6cm} L{17.6cm}@{}}
\toprule
\textbf{Tier} & \textbf{Typical Target Venues} & \textbf{Objective Criteria Used for Assignment} \\
\midrule
\endhead
\bottomrule
\endfoot
Tier S & USENIX Security, ACM CCS, IEEE S\&P, NDSS, IEEE TDSC, ACM TOPS & Breakthrough systems/security mechanism with decisive same-machine margins over established production engines (Suricata, Zeek, TShark, Falco, Tetragon, nftables), strong artifact verifiability, and broad cross-community impact. \\
Tier S/A \& A+ & Top-4 borderline or flagship IEEE/Elsevier Q1 (IEEE TII, TIFS, EAAI, COSE) & Strong novelty and rigorous empirical evidence matching Q1 flagship standards, with one specific caveat preventing an unambiguous Big-4 conference rating (e.g., proxy telemetry scope, narrow focus, or needing longer campaigns/external red-teaming). \\
Tier A & Elsevier RESS, MSSP, COSE, JISA, EAAI; IEEE T-RO, TAES, IoT-J, JBHI, TNNLS, TNSM & Solid Q1/Q2 domain-focused contribution featuring verified real benchmarks, honest limitations, reproducible pipelines, and clear alignment with a specialized engineering or security journal audience. \\
Tier B & MDPI Sensors/Electronics/Aerospace, Data in Brief, SoftwareX, SSRN/Zenodo, LinkedIn & Rapid open-access backup alternatives (sharing content with a primary Tier A triad), dataset or software descriptors, procurement/qualification technical reports, planned early-stage roadmap items, or non-peer-reviewed executive dossiers. \\
\end{longtable}}

\subsection*{Table 1. Tier S Papers (Elite Top-4 Conferences \& Flagship Transactions)}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{3.1cm} L{1.15cm} L{2.85cm} L{1.05cm} L{6.45cm} L{7.8cm}@{}}
\toprule
\textbf{\#} & \textbf{Paper / Track} & \textbf{Tier} & \textbf{Primary / Backup Venue} & \textbf{pp.} & \textbf{Folder \& Key Verified Proof} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Project \#0: Unified OT Wire, Flow/ASDU \& HIL CPS & Tier S & ACM CCS / IEEE S\&P \newline (Alt: IEEE TIFS) & 10--19 & \nolinkurl{same_machine_ot_cps_benchmark_papers/} --- 100\% unsafe command block (547.5\,ns vs.\ Suricata 16.67\%, Zeek 0\%); HAI, BATADAL, SKAB, IEC-104. & Directly exposes a severe semantic blind spot in widely deployed OT IDSs using real public datasets and isolated single-core profiling; flagship Big-4 conference fit. \\
\addlinespace[2pt]
2 & Project \#1: Kernel eBPF/XDP \& Sync W$\oplus$X & Tier S & USENIX Security / NDSS \newline (Alt: IEEE TDSC) & 8--14 & \nolinkurl{same_machine_kernel_ebpf_benchmark_papers/} --- 43.4\,ns/pkt drop ($1{,}024\times$ vs.\ Suricata); 100\% sync SIGKILL vs.\ Falco/Tetragon; BETH 1.14M rows. & Solves a concrete OS/runtime race (fileless exploit survival under async userspace daemons) with live in-kernel proof; top-4 systems-security PCs strongly favor this evidence. \\
\addlinespace[2pt]
3 & Track 1 (Paper A): .spkg eBPF + Rust Wasm3 Hot-Patch & Tier S & USENIX Security / ACM CCS \newline (Alt: IEEE TDSC, COSE) & 8--15 & \nolinkurl{same_machine_spkg_bytecode_hotpatch_papers/} --- New Dec 27, 7/7 PASS, 0 $>$10pt; 37/37 .spkg; Linux 7.0 verifier; 2.5M libm3.a runs; vs.\ Suricata/Zeek/nftables. & Combines cryptographic supply-chain signing, panic-elided \nolinkurl{#![no_std]} Wasm3 (862$\times$--1,109$\times$ shrink), and live Linux 7.0 eBPF verification with direct world-baseline latency comparisons. \\
\addlinespace[2pt]
4 & Paper C v2: libFuzzer + 10K -O3 Dissectors & Tier S & IEEE TDSC / ACM TOPS \newline (Alt: COSE, RAID, ESORICS) & 9--16 & \nolinkurl{same_machine_libfuzzer_dissectors_papers/} --- New Dec 27, 7/7 PASS, 0.0\,pt; 134.60M sanitized runs (0 findings, +91\% dict ics); 3.3--6.1\,ns -O3 vs.\ TShark/Zeek/Suricata. & Rare dual proof: 134.60M real sanitized Clang 21 fuzz runs (incl.\ dictionary ablation and real AppArmor/RTLD\_NODELETE bugs caught) plus 5M production -O3 calls vs.\ three real analyzers. Extend to multi-hour fuzzing for USENIX/S\&P. \\
\addlinespace[2pt]
5 & Base Preprint: Blackbox Sentinel Core & Tier S & IEEE TDSC / IEEE TII \newline (Cite from child papers) & --- & Published: \nolinkurl{ssrn.7753821}, \nolinkurl{zenodo.23598779}. Foundational BPF-LSM, CBF, sovereign CPS architecture. & Serves as the overarching architectural anchor uniting all child tracks; appropriate for a flagship journal revision after pruning overlap with Track 1, Paper B, and Paper C. \\
\addlinespace[2pt]
6 & Project \#2 / Prop \#26: GenAI TRiSM+CBF Copilot & Tier S/A & ACM CCS / IEEE TDSC \newline (Alt: Elsevier EAAI, COSE) & 8--15 & \nolinkurl{same_machine_genai_copilot_benchmark_papers/} + \nolinkurl{journal_prop26/elsevier/} (10+1+3\,pp.). $471\times$ vs.\ ProtectAI DeBERTa; 0.00\% UPAR; 6 regimes, 5 HIL plants. & Placed S/A borderline because the topic (physical LLM guardrails + EU AI Act) and DeBERTa margin are elite, while reviewers at Big-4 venues may ask for larger live-LLM red-team evaluations beyond 6 regimes. \\
\end{longtable}}

\subsection*{Table 2. Tier A Papers (Premier Q1 / Q2 Journals \& Specialized Venues)}
{\footnotesize
\begin{longtable}{@{}L{0.5cm} L{3.1cm} L{1.15cm} L{2.85cm} L{1.05cm} L{6.45cm} L{7.8cm}@{}}
\toprule
\textbf{\#} & \textbf{Paper / Triad} & \textbf{Tier} & \textbf{Primary / Backup Venue} & \textbf{pp.} & \textbf{Folder \& Key Verified Proof} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
7 & Paper B v2: 100-Pillar Real L3 ONNX + Thm.~1 & Tier A+ & IEEE TII / IEEE TIFS \newline (Alt: Elsevier EAAI, COSE) & 8--16 & \nolinkurl{same_machine_real_l3_onnx_100pillar_papers/} --- New Dec 27, 7/7 PASS, 0.0\,pt; 100/100 ONNX (9.4\,KB), 11 real datasets; ECE $3.37\times$; +0.3567 HAI rescue; 3.4--3.8\,us ($19\times$--$1{,}012\times$ vs.\ ML). & Borderline Tier S for Q1 industrial-AI journals due to live Theorem~1 proof, honest no-point-adjust rigor, and massive batch-1 speedups. Held at A+ because 69/100 pillars remain domain proxies (no open nuclear/fusion/EUV telemetry). \\
\addlinespace[2pt]
8 & Triad 2 (Prop \#17 v2): Survival TTB \& Jerk CBF & Tier A & Elsevier RESS \newline (Alt: IEEE TII, IEEE TAC) & 13 (+1+3) & \nolinkurl{journal_prop17/elsevier_v2/} --- 5 live Docker twins, 74,018 HW windows, $-84.8\%$ jerk, 52/55 Q1 refs. Immediate journal priority. & Best possible scope fit with RESS (reliability, barrier survival, risk forecasting) and highest bibliographic maturity (52 verified refs). Domain-specific safety scope suits a premier Q1 journal better than general security Big-4. \\
\addlinespace[2pt]
9 & Triad 5 (Prop \#22): Disentangled Physics $\beta$-VAE & Tier A & Elsevier MSSP \newline (Alt: Elsevier EAAI) & 10 (+1+3) & \nolinkurl{journal_prop22/elsevier/} --- RBF-HSIC wear vs.\ attack isolation: 0.9827 macro-F1, 2.81\% FQR, 42.10\,us ONNX. & Strong methodological contribution separating mechanical wear from cyber tampering; ideal for condition-monitoring and signal-processing Q1 reviewers (MSSP) rather than broad security PCs. \\
\addlinespace[2pt]
10 & Project \#4: Wi-Fi CSI Elderly Cyber-Health & Tier A & IEEE IoT-J / IEEE JBHI \newline (Alt: Elsevier COSE) & 6--11 & \nolinkurl{same_machine_wifi_csi_health_papers/} --- Zenodo 25020011 + HF aselya9185; 16.01\,ns RAM-only ShmRing; 0.53\% drift FQR; 0.9889 F1. & Real ambient RF datasets with strong privacy-by-design and assistive-CBF metrics; targets flagship IoT/health-informatics journals directly. Short IEEE/ACM drafts (6--7\,pp.) fit journal expansion best. \\
\addlinespace[2pt]
11 & Project \#3 / Prop \#04: Sub-50 us Neural Shapley & Tier A & IEEE TII / IEEE TNNLS \newline (Alt: Elsevier COSE) & 7--13 & \nolinkurl{same_machine_realtime_xai_benchmark_papers/} + \nolinkurl{journal_prop04/elsevier/} (9\,pp.). $2{,}215.4\times$ vs.\ KernelSHAP; 100\% CBF-feasible CF (6.97\,us). & Solves real-time latency bottlenecks in edge XAI and counterfactual recourse with dramatic speedups; focused ML/XAI-for-control scope aligns naturally with IEEE TII / TNNLS. \\
\addlinespace[2pt]
12 & Project \#5: Space CCSDS \& Cobot Safety & Tier A & IEEE T-RO / IEEE TAES \newline (Alt: Elsevier MSSP) & 9--17 & \nolinkurl{project5_aerospace_robotics_benchmark_papers/} --- 22.68\,ns CCSDS vs.\ 158.5\,us ccsdspy; 3.28\,us 1\,kHz cobot (0\% miss); 12.12\,ns rover slip. & High-value real NASA/robotics benchmarks and deterministic loop deadlines; tailored to aerospace and robotics flagship transactions rather than generalist cybersecurity conferences. \\
\addlinespace[2pt]
13 & Project \#6 / Triad 1: Sovereign SOC / SIEM & Tier A & Elsevier COSE / JISA \newline (Alt: IEEE TNSM, Comp.\ Net.) & 9 (+1+2) & \nolinkurl{same_machine_soc_siem_benchmark_papers/} + refreshed \nolinkurl{journal_sentinel_sovereign_soc/} (Dec 26). $4{,}009.8\times$ compression; 4.39\,us SOAR; offline INF-03 SLM. & Strong end-to-end engineering evaluation (Loghub BGL/HDFS + Suricata alerts + offline SLM); rated Tier A rather than Tier S because alert correlation/SOAR systems are judged primarily as solid applied Q1 engineering. \\
\addlinespace[2pt]
14 & Triad 3 (Prop \#05): Shannon OOD HoneyNet & Tier A & Elsevier COSE \newline (Alt: Elsevier JISA) & 10 (+1+3) & \nolinkurl{journal_prop05/elsevier/} --- 0.9961 AUROC, 1.40\% FPR95 on zero-day exploits; coupled RK4 decoys. & Cohesive zero-day triage plus physical-decoy integration; fits applied security journals well, though narrower than platform-wide Tier S breakthroughs. \\
\addlinespace[2pt]
15 & Triad 4 (Prop \#21): Counterfactual CBF Recovery & Tier A & Elsevier EAAI \newline (Alt: Elsevier COSE) & 10 (+1+3) & \nolinkurl{journal_prop21/elsevier/} --- NASA 18650, SKAB, UCI robot counterfactual safe recovery. & Good multi-dataset validation of safe recourse on real physical benchmarks; naturally suited to applied-AI engineering journals (EAAI). \\
\addlinespace[2pt]
16 & Triad 7: Unified SoK (Projects 0--6 Survey) & Tier A & ACM CSUR / IEEE COMST \newline (Alt: COSE, ESORICS SoK) & 6 (+1+3) & \nolinkurl{sok_projects0_to_6_and_sovereign_cps/} --- Expand to 25--35\,pp.\ if targeting CSUR/COMST. & Cross-cutting systematization unifying seven suites. Rated Tier A with expansion caveat because 6\,pp.\ is currently short for full survey journals (suitable as-is only for workshop/short SoK tracks). \\
\end{longtable}}

\subsection*{Table 3. Tier B Papers (Open-Access Alternatives, Descriptors, Preprints \& Dossiers)}
{\footnotesize
\begin{longtable}{@{}L{0.85cm} L{3.15cm} L{1.1cm} L{2.85cm} L{1.05cm} L{6.2cm} L{7.7cm}@{}}
\toprule
\textbf{\#} & \textbf{Artifact / Paper} & \textbf{Tier} & \textbf{Venue / Channel} & \textbf{pp.} & \textbf{Folder \& Overlap Note} & \textbf{Why This Tier Was Chosen} \\
\midrule
\endhead
\bottomrule
\endfoot
17--21 & Prop \#04, \#05, \#21, \#22, \#26 MDPI Companions & Tier B & MDPI Sensors / Electronics & 10--11 & \nolinkurl{journal_prop04/05/21/22/26_mdpi/} --- Sequential backups only; never co-submit with matching Elsevier Triad. & Open-access formatting variants of existing Tier A manuscripts designed for fast 4--8 week turnaround if rapid publication is required (lower prestige than RESS/MSSP/IEEE TII). \\
\addlinespace[2pt]
22 & Industrial Qualification Preprint v2 & Tier B & SSRN / Zenodo / SoftwareX & 23 & \nolinkurl{preprint_industrial_qualification_v2/} --- Procurement / AE badge / technical report. & Primarily qualification evidence and harness documentation rather than a new algorithmic research paper; best positioned as a software/assurance report or AE package. \\
\addlinespace[2pt]
23 & Sentinel-50-CPS Dataset Descriptor & Tier B & Data in Brief (Elsevier) & 50 cap. & \nolinkurl{temp/sentinel_50_cps_release/} --- CC-BY-4.0 (47.31\,MB). Upgrade to 78-CPS/v4.0 for \emph{Scientific Data} (Tier A). & Pure dataset descriptors belong in data journals rather than research transactions; 50 captures fit \emph{Data in Brief} cleanly today, while broader Sentinel-78-CPS unlocks Tier A \emph{Scientific Data}. \\
\addlinespace[2pt]
24 & Century 100 Pillars \& 150 Candidates & Tier B & Zenodo Institutional Report & 5 & \nolinkurl{temp/future/century_100_pillars_and_150_candidates.pdf} --- Strategic roadmap monograph. & Architectural vision and backlog catalog without comparative experimental evaluation; appropriate strictly as a cited institutional technical report. \\
\addlinespace[2pt]
25 & 10$\times$ Industrial Dossiers (Suite PDFs) & Tier B & LinkedIn / Aryorithm / Partners & 7--12 ea. & Inside each suite's \nolinkurl{industrial_dossier/main.pdf}. & Executive/commercial summaries mirroring the peer-reviewed suites; must remain outside journal submission queues to avoid duplicate publication. \\
\addlinespace[2pt]
26 & Prop \#01 / \#03 (Planned Roadmap) & Tier B & IEEE L-CSS / SAFECOMP & Planned & Neuro-symbolic INT8 CBFs \& white-box PGD-40/C\&W futility proofs (not yet triad-packaged). & Concise, focused theoretical notes rather than expansive multi-corpus studies; well matched to short letters (L-CSS) or safety workshops (SAFECOMP). \\
\end{longtable}}

\subsection*{Table 4. Complete 10-Suite $\times$ 7-Template Page Matrix (""" + str(total_pdfs) + r""" Verified PDFs)}
{\footnotesize
\begin{longtable}{@{}L{0.55cm} L{7.6cm} L{1.45cm} r r r r r r r@{}}
\toprule
\textbf{\#} & \textbf{Multi-Venue Suite} & \textbf{Tier} & \textbf{Elsevier} & \textbf{IEEE} & \textbf{ACM} & \textbf{USENIX} & \textbf{MDPI} & \textbf{Springer} & \textbf{Ind.\ Dossier} \\
\midrule
\endhead
\bottomrule
\endfoot
""" + matrix_rows + r"""
\end{longtable}}
{\footnotesize Each row lists formatting variants of the same manuscript. Submit strictly one venue directory per paper at a time.}

\subsection*{Table 5. M.Sc.\ Thesis Monographs, Defense Deck \& Superseded / Archived Files}
{\footnotesize
\begin{longtable}{@{}L{0.55cm} L{5.2cm} L{1.6cm} L{2.1cm} L{14.2cm}@{}}
\toprule
\textbf{\#} & \textbf{Document} & \textbf{Pages} & \textbf{Size (Bytes)} & \textbf{Path \& Status} \\
\midrule
\endhead
\bottomrule
\endfoot
1 & Prop \#17 v2 Integrated Thesis Monograph & 111 & 1,020,797 & \nolinkurl{thesis_prop17_integrated_5scenarios_v2/main.pdf} --- Primary M.Sc.\ defense thesis. \\
2 & Prop \#17 v2 M.Sc.\ Defense Presentation & 14 slides & 371,156 & \nolinkurl{thesis_prop17_integrated_5scenarios_v2/defense_prop17_mehrastan.pdf} --- Active deck. \\
3 & Prop \#04 XAI Water Thesis Monograph & 91 & 1,032,285 & \nolinkurl{thesis_prop04_xai_water/main.pdf} --- Complete monograph. \\
4 & Prop \#05 OOD HoneyNet Thesis Monograph & 93 & 978,768 & \nolinkurl{thesis_prop05_ood_honeynet/main.pdf} --- Complete monograph. \\
5 & Prop \#21 Counterfactual CBF Thesis Monograph & 94 & 965,514 & \nolinkurl{thesis_prop21_counterfactual_cbf/main.pdf} --- Complete monograph. \\
6 & Prop \#22 Disentangled $\beta$-VAE Thesis Monograph & 92 & 1,011,121 & \nolinkurl{thesis_prop22_disentangled_bvae/main.pdf} --- Complete monograph. \\
7 & Prop \#26 TRiSM CBF Copilot Thesis Monograph & 95 & 1,077,091 & \nolinkurl{thesis_prop26_trism_cbf_copilot/main.pdf} --- Complete monograph. \\
8 & Prop \#17 Journal v1 (Superseded) & 10 & --- & \nolinkurl{journal_prop17/archive_v1_elsevier/main.pdf} --- Superseded by \nolinkurl{journal_prop17/elsevier_v2/} (13\,pp.). \\
9 & Sovereign SOC Triad (Dec 20 Backup) & 9+1+2 & --- & \nolinkurl{archive/journal_sentinel_sovereign_soc-2026-12-20/} --- Superseded by Dec 26 refresh. \\
10 & Prior Venue Stratification Report (Dec 20) & 3 & 419,448 & \nolinkurl{publication_venue_ranking_and_stratification/main.pdf} --- Preserved baseline. \\
\end{longtable}}
{\footnotesize Additional historical sub-theses on disk: \nolinkurl{thesis_prop17_bess_survival/} (and \nolinkurl{.zip}), \nolinkurl{thesis_prop17_integrated_5scenarios/}, \nolinkurl{thesis_prop17_sub1}--\nolinkurl{sub4/}.}

\subsection*{Submission Order \& Non-Overlap Rules}
{\footnotesize
\begin{longtable}{@{}L{3.1cm} L{21.8cm}@{}}
\toprule
\textbf{Rule / Wave} & \textbf{Action} \\
\midrule
\endhead
\bottomrule
\endfoot
Wave 1 (Submit Now) & Track 1 (\nolinkurl{.spkg} hot-patch), Paper C v2 (\nolinkurl{libFuzzer} + \nolinkurl{-O3}), Paper B v2 (100-pillar real L3 ONNX), and Triad 2 (Prop \#17 v2, Elsevier RESS). All four have disjoint primary contributions. \\
Wave 2 (Staggered) & Project \#1 (eBPF W$\oplus$X), Project \#0 (OT/ASDU wire), Triad 1 (Sovereign SOC, Dec 26 refresh), and Triad 5 (Prop \#22, Elsevier MSSP). \\
Wave 3 (Domain Q1/Q2) & Project \#4 (Wi-Fi CSI), Project \#5 (CCSDS/Cobot), Triad 3 (Prop \#05), Triad 4 (Prop \#21), Triad 6 (Prop \#26), and Project \#3 (Real-Time XAI). \\
Wave 4 (Data / OA) & \nolinkurl{Sentinel-50/78-CPS} dataset descriptor, \nolinkurl{preprint_industrial_qualification_v2}, expanded Triad 7 SoK, and M.Sc.\ defense. \\
Overlap Guard & Never co-submit: (a) two wrappers of the same 7-venue suite; (b) an Elsevier Triad and its \nolinkurl{journal_propXX_mdpi/} backup; (c) Project \#2 and Triad 6; (d) Project \#3 and \nolinkurl{journal_prop04_*}; (e) Project \#6 and Triad 1; (f) any \nolinkurl{industrial_dossier/} to a peer-reviewed journal. \\
\end{longtable}}

\end{document}
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX_PATH.write_text(build_tex().lstrip(), encoding="utf-8")
    for ext in ("main.aux", "main.out", "main.toc"):
        p = OUT_DIR / ext
        if p.exists():
            p.unlink()

    # longtable requires up to 3 passes to stabilize column widths
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r3 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (OUT_DIR / "main.log").read_text(errors="replace") if (OUT_DIR / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blank_pages = []
    has_row_16 = False
    has_row_26 = False
    if PDF_PATH.exists():
        pi = subprocess.run(["pdfinfo", str(PDF_PATH)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF_PATH), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        # Ignore trailing empty chunk after final form feed
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blank_pages.append(idx)
        has_row_16 = ("Triad 7: Unified SoK" in pt.stdout)
        has_row_26 = ("Prop #01 / #03" in pt.stdout)

    kb = round(PDF_PATH.stat().st_size / 1024.0, 1) if PDF_PATH.exists() else 0.0
    ok = (
        PDF_PATH.exists()
        and r3.returncode == 0
        and len(overfull) == 0
        and len(blank_pages) == 0
        and has_row_16
        and has_row_26
    )
    print(
        f"=== CLEAN LONGTABLE REPORT: [{'PASS' if ok else 'WARN'}] exit={r3.returncode} "
        f"pages={pages} size={kb} KB overfull>10pt={len(overfull)} "
        f"(max={max(overfull) if overfull else 0.0:.1f}pt) blank_pages={blank_pages} "
        f"has_#16={has_row_16} has_#26={has_row_26} ==="
    )
    print(f"    PDF: {PDF_PATH}")
    print(f"    TEX: {TEX_PATH}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
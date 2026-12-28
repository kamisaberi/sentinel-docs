#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/01_academic/roadmaps_and_reports/build_master_publication_report.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# BUILDS THE CONSOLIDATED DEC 27, 2026 MASTER TIER S / A / B PUBLICATION
# PORTFOLIO & VENUE STRATIFICATION REPORT (LaTeX -> PDF, 0 Overfull >10pt).
# Preserves the Dec 20 baseline folder untouched inside sibling v2 directory.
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

SUITE_ORDER = [
    ("Project #0 (OT/CPS Wire)", "same_machine_ot_cps_benchmark_papers", "Tier S"),
    ("Project #1 (eBPF/XDP W^X)", "same_machine_kernel_ebpf_benchmark_papers", "Tier S"),
    ("Track 1 / Paper A (.spkg)", "same_machine_spkg_bytecode_hotpatch_papers", "Tier S"),
    ("Paper C v2 (libFuzzer/O3)", "same_machine_libfuzzer_dissectors_papers", "Tier S"),
    ("Project #2 (GenAI Copilot)", "same_machine_genai_copilot_benchmark_papers", "Tier S/A"),
    ("Paper B v2 (100-Pillar ONNX)", "same_machine_real_l3_onnx_100pillar_papers", "Tier A+"),
    ("Project #3 (Real-Time XAI)", "same_machine_realtime_xai_benchmark_papers", "Tier A"),
    ("Project #4 (Wi-Fi CSI Health)", "same_machine_wifi_csi_health_papers", "Tier A"),
    ("Project #5 (Aero/Robotics)", "project5_aerospace_robotics_benchmark_papers", "Tier A"),
    ("Project #6 (SOC/SIEM Logs)", "same_machine_soc_siem_benchmark_papers", "Tier A"),
]


def load_suite_matrix_rows() -> tuple[str, int, str]:
    rows = []
    total_pdfs = 0
    pgf_coords_els = []
    for idx, (label, folder, tier) in enumerate(SUITE_ORDER, start=1):
        mp = BASE / folder / "publication_manifest.json"
        pgs = {d: "-" for d in ("elsevier", "ieee", "acm", "usenix", "mdpi", "springer", "industrial_dossier")}
        if mp.exists():
            data = json.loads(mp.read_text(encoding="utf-8"))
            if isinstance(data, list):
                for item in data:
                    dn = item.get("dir", "")
                    if dn in pgs:
                        pgs[dn] = str(item.get("pages", "?"))
                        total_pdfs += 1
        badge = r"\tierS{" + tier + "}" if tier == "Tier S" else (r"\tierSA{" + tier + "}" if "S/" in tier or "A+" in tier else r"\tierA{" + tier + "}")
        rows.append(
            f"{idx} & {label.replace('#', r'\#').replace('^', r'$\oplus$')} & {badge} & "
            f"{pgs['elsevier']} & {pgs['ieee']} & {pgs['acm']} & {pgs['usenix']} & "
            f"{pgs['mdpi']} & {pgs['springer']} & {pgs['industrial_dossier']} \\\\"
        )
        short = f"S{idx}"
        els_n = pgs["elsevier"] if pgs["elsevier"].isdigit() else "0"
        pgf_coords_els.append(f"({short},{els_n})")
    return "\n".join(rows), total_pdfs, "".join(pgf_coords_els)


def build_tex() -> str:
    matrix_rows, total_pdfs, pgf_els = load_suite_matrix_rows()
    return r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.62in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,tabularx,url,xcolor,colortbl}
\usepackage{tikz,pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric}
\usepackage[colorlinks=true,linkcolor=navy,citecolor=steel,urlcolor=steel]{hyperref}

\definecolor{navy}{RGB}{24,44,72}
\definecolor{steel}{RGB}{47,100,151}
\definecolor{ice}{RGB}{238,244,250}
\definecolor{crimson}{RGB}{158,42,43}
\definecolor{amber}{RGB}{180,104,20}
\definecolor{tealx}{RGB}{31,111,120}
\definecolor{slateg}{RGB}{92,107,115}

\newcommand{\tierS}[1]{\colorbox{crimson!14}{\textcolor{crimson}{\textbf{\scriptsize #1}}}}
\newcommand{\tierSA}[1]{\colorbox{amber!16}{\textcolor{amber!90!black}{\textbf{\scriptsize #1}}}}
\newcommand{\tierA}[1]{\colorbox{tealx!14}{\textcolor{tealx}{\textbf{\scriptsize #1}}}}
\newcommand{\tierB}[1]{\colorbox{slateg!14}{\textcolor{slateg}{\textbf{\scriptsize #1}}}}
\newcommand{\kpicard}[2]{%
  \fcolorbox{navy!30}{ice}{\begin{minipage}[t]{0.225\textwidth}\centering\vspace{4pt}%
  {\Large\bfseries\color{navy} #1}\\[2pt]{\scriptsize\color{slateg} #2}\vspace{4pt}\end{minipage}}%
}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\emergencystretch=3.0em \sloppy

\title{\color{navy}\textbf{Blackbox Sentinel / Aryorithm Research Ecosystem}\\[4pt]
\Large Master Academic Publication Portfolio, Tier S / A / B Ranking \& Venue Stratification Report (v2)}
\author{\textbf{Kamran Saberifard} --- Chief Systems Architect \& Principal Author\\
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\
\nolinkurl{kamran.saberifard@stu.mehrastan.ac.ir} $|$ \nolinkurl{kamran.saberifard@aryorithm.com}}
\date{December 27, 2026 \quad (Supersedes Dec 20 Baseline; Original Folder Preserved Untouched)}

\begin{document}
\maketitle

\begin{center}
\kpicard{""" + str(total_pdfs) + r""" PDFs}{10 Seven-Venue Suites\\(Up from 49 on Dec 20)}\hfill
\kpicard{7 Triads (21p+)}{Ready Elsevier Packages\\(Main + GA + Cover/HL)}\hfill
\kpicard{6 Monographs}{576 pp.\ M.Sc.\ Theses\\+ 14-Slide Defense Deck}\hfill
\kpicard{0 Overfull}{Dec 27 Suites Verified\\(Track 1, Paper B \& C)}
\end{center}
\vspace{6pt}

\begin{abstract}
\noindent This master report consolidates the complete verified publication portfolio of the \textbf{Blackbox Sentinel / Aryorithm} cyber-physical defense ecosystem as of \textbf{December 27, 2026}, merging the recovered December~20 venue stratification (\nolinkurl{docs/09-ai-research/24_publication_venue_stratification.md} and \nolinkurl{academic_master_provenance_manifest.json}) with all three newly completed December~27 multi-venue suites (\textbf{Track~1} \nolinkurl{.spkg} hot-patching, \textbf{Paper~B Expanded v2} 100-pillar real-dataset L3 ONNX calibration, and \textbf{Paper~C Expanded v2} 134.60M-run \nolinkurl{libFuzzer} + 10K-PCAP \nolinkurl{-O3} dissector qualification). Every manuscript is ranked strictly into \tierS{Tier S} (Elite Top-4 / Flagship Transactions), \tierA{Tier A} (Premier Q1/Q2 Journals), or \tierB{Tier B} (Fast Open-Access, Data/Software Descriptors, Qualification Preprints, and Industry Dossiers), accompanied by exact on-disk paths, verified PDF page counts, overlap/duplicate-submission safeguards, and a disciplined four-wave execution schedule.
\end{abstract}

\section{Executive Overview \& Baseline Reconciliation}

On December~20, 2026, the ecosystem held \textbf{7} multi-venue benchmark suites (Projects \#0--\#6, \textbf{49} PDFs), \textbf{7} Elsevier submission triads (\textbf{21} PDFs), \textbf{5} companion MDPI Sensors manuscripts, \textbf{2} earlier standalone Elsevier PDFs (\nolinkurl{prop04}, \nolinkurl{prop17 v1}), \textbf{1} industrial qualification preprint (23\,pp.), and \textbf{6} M.Sc.\ thesis monographs (576\,pp.\ combined) plus the 14-slide defense deck. Between December~26 and December~27, 2026, three major seven-venue suites were added (\textbf{+21 PDFs}) and \nolinkurl{journal_sentinel_sovereign_soc/} was refreshed (Dec~20 copy archived), bringing the active multi-venue suite total to \textbf{10 suites / """ + str(total_pdfs) + r""" PDFs}.

\begin{figure}[h]
\centering
\resizebox{0.96\textwidth}{!}{%
\begin{tikzpicture}
\begin{axis}[
  ybar, bar width=18pt,
  width=12.5cm, height=4.5cm,
  ymin=0, ymax=14,
  ylabel={Verified Manuscripts / Artifacts},
  symbolic x coords={TierS,TierSA,TierA,TierB,Theses,InstReports},
  xtick=data,
  xticklabels={Tier S (Elite),Tier S/A Borderline,Tier A (Q1/Q2),Tier B (OA/Data/Ind),M.Sc.\ Theses,Institutional/Preprint},
  x tick label style={font=\scriptsize,align=center},
  nodes near coords,
  every node near coord/.append style={font=\small\bfseries},
  ymajorgrids=true, grid style=dashed
]
\addplot[fill=steel!85] coordinates {(TierS,5)(TierSA,3)(TierA,11)(TierB,10)(Theses,6)(InstReports,3)};
\end{axis}
\end{tikzpicture}}
\caption{Portfolio inventory by strategic publication tier (counting distinct primary manuscripts, companion OA alternatives, thesis monographs, and institutional/preprint artifacts; non-overlapping wave discipline required prior to submission).}
\label{fig:tierdist}
\end{figure}

\noindent\textbf{Scholarly Lineage Anchors:} CERN/Zenodo Preprint \nolinkurl{10.5281/zenodo.23598779}; Elsevier SSRN \nolinkurl{10.2139/ssrn.7753821}; Open Dataset \nolinkurl{Sentinel-50-CPS v1.0.0} (50 captures, 47.31\,MB, CC-BY-4.0); Industrial Qualification \nolinkurl{sentinel-cps-qual-v3} (\textbf{50/50 [PASS]}); Core Ecosystem CTests (\textbf{84/84} + 2 Track~1 + 6 Paper~C = \textbf{92 active CTests}).

\noindent\textbf{Tier Definitions:}
\begin{itemize}
  \item \tierS{Tier S} \textbf{(Elite Top-4 Security/Systems Conferences \& Flagship Transactions):} Breakthrough systems performance, novel defensive invariants, massive real-world empirical rigor, and direct same-machine dominance over established engines (\emph{USENIX Security}, \emph{ACM CCS}, \emph{IEEE S\&P}, \emph{NDSS}, \emph{IEEE TDSC}, \emph{IEEE TIFS}, \emph{ACM TOPS}).
  \item \tierA{Tier A} \textbf{(Premier Q1/Q2 Domain Journals \& Top Specialized Conferences):} Deep empirical benchmarking, honest negative results, reproducible artifacts, and focused domain impact (\emph{Elsevier RESS}, \emph{Elsevier COSE}, \emph{Elsevier EAAI}, \emph{Elsevier MSSP}, \emph{Elsevier JISA}, \emph{IEEE TII}, \emph{IEEE IoT-J}, \emph{IEEE T-RO}, \emph{IEEE TAES}, \emph{IEEE JBHI}, \emph{ESORICS/RAID}).
  \item \tierB{Tier B} \textbf{(Fast Open-Access, Data/Software Descriptors, Qualification Preprints \& Industry Dossiers):} Rapid-turnaround open-access journals (\emph{MDPI Sensors}, \emph{Aerospace}), dataset/tooling descriptors (\emph{Data in Brief}, \emph{SoftwareX}, \emph{JOSS}), SSRN/Zenodo archival technical reports, and executive LinkedIn/partner dossiers.
\end{itemize}

\section{Tier S --- Elite Top-4 Conferences \& Flagship Transactions}

Table~\ref{tab:tierS} catalogs the strongest flagship manuscripts in the entire ecosystem—each grounded in verifiable same-machine breakthroughs against production world baselines.

\begin{table}[h]
\centering
\caption{Tier S Portfolio: Elite Flagship Manuscripts and Target Publication Venues.}
\label{tab:tierS}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}p{3.0cm}p{4.3cm}p{3.3cm}p{1.8cm}p{4.4cm}@{}}
\toprule
\textbf{Manuscript / Suite} & \textbf{Core Empirical Moat (Verbatim)} & \textbf{Primary / Backup Venues} & \textbf{Tier} & \textbf{On-Disk Status / Readiness} \\
\midrule
\textbf{Project \#1}\\Kernel eBPF/XDP \& $W\!\oplus\!X$ & In-kernel drops at 43.4\,ns/pkt ($1{,}024\times$ vs.\ Suricata); 100.0\% sync $W\!\oplus\!X$ \nolinkurl{SIGKILL} vs.\ Falco/Tetragon; \nolinkurl{BETH} 1.14M rows & \emph{USENIX Security} / \emph{NDSS}\\(Alt: \emph{IEEE TDSC}) & \tierS{Tier S} & Ready 7-venue suite (8--14\,pp.); AE scripts preserved \\
\addlinespace
\textbf{Project \#0}\\Unified OT/ASDU Wire & 100.0\% RFC-compliant unsafe command block in 547.5\,ns (Suricata 16.67\%, Zeek 0\%); \nolinkurl{HAI 23.05}, \nolinkurl{BATADAL}, \nolinkurl{ELECTRON IEC-104} & \emph{ACM CCS} / \emph{IEEE S\&P}\\(Alt: \emph{IEEE TIFS}) & \tierS{Tier S} & Ready 7-venue suite (10--19\,pp.); largest suite on disk \\
\addlinespace
\textbf{Track 1 / Paper A}\\.spkg Bytecode Hot-Patch & 37/37 CO-RE eBPF + Rust \nolinkurl{#![no_std]} Wasm3 \nolinkurl{.spkg}; Linux 7.0 verifier (10.89--14.79\,ms); 2.5M \nolinkurl{libm3.a} runs (37.9--61.3\,ns); vs.\ Suricata/Zeek/nftables & \emph{USENIX Security} / \emph{ACM CCS}\\(Alt: \emph{IEEE TDSC}, \emph{COSE}) & \tierS{Tier S} & \textbf{NEW Dec 27}: 7/7 PASS (8--15\,pp., 0 $>$10pt); 8 JSON ledgers \\
\addlinespace
\textbf{Paper C Expanded v2}\\\nolinkurl{libFuzzer} + 10K \nolinkurl{-O3} & \textbf{134,599,343} sanitized Clang 21 runs (0 crashes/UB; +91.0\% dict \nolinkurl{ics} gain); \textbf{3.3--6.1\,ns} \nolinkurl{-O3 .so} (13\,MB RSS) vs.\ TShark/Zeek/Suricata & \emph{IEEE TDSC} / \emph{ACM TOPS}\\(Alt: \emph{COSE}, \emph{RAID/ESORICS})* & \tierS{Tier S} & \textbf{NEW Dec 27}: 7/7 PASS (9--16\,pp., 0.0\,pt, 36 refs, 7 figs, \nolinkurl{stage0..6}) \\
\addlinespace
\textbf{Base Preprint Flagship}\\Blackbox Sentinel Core & Foundational BPF-LSM, CBF, sovereign CPS defense architecture (\nolinkurl{ssrn.7753821}, \nolinkurl{zenodo.23598779}) & \emph{IEEE TDSC} / \emph{IEEE TII}\\(Cite from all child papers) & \tierS{Tier S} & Published preprint; avoid duplicate text in new submissions \\
\addlinespace
\textbf{Project \#2 / Prop \#26}\\GenAI TRiSM+CBF Copilot & $471\times$ faster than ProtectAI DeBERTa (87.37\,$\mu$s vs.\ 41.2\,ms), $10.3\times$ lower RAM, 0.00\% UPAR; 6 prompt regimes, 5 HIL plants & \emph{ACM CCS} / \emph{IEEE TDSC}\\(Alt: \emph{Elsevier EAAI/COSE}) & \tierSA{Tier S/A} & Ready 7-venue suite (8--15\,pp.) \textbf{+} Elsevier Triad 6 (10+1+3\,pp.) \\
\bottomrule
\multicolumn{5}{l}{\tiny *For \emph{USENIX Security}/\emph{IEEE S\&P} submission of Paper C, extend fuzzing budgets from 12--20\,s to multi-hour persistent OSS-Fuzz-style campaigns.}
\end{tabular}}
\end{table}

\section{Tier A --- Premier Q1 / Q2 Domain Journals \& Specialized Venues}

Table~\ref{tab:tierA} lists all premier Q1/Q2 manuscripts spanning reliability engineering, industrial informatics, edge AI calibration, IoT cyber-health, robotics/space telecommand, explainable AI, SOC/SIEM, and disentangled fault isolation.

\begin{table}[h]
\centering
\caption{Tier A Portfolio: Premier Q1/Q2 Journals, Elsevier Triads, and Target Venues.}
\label{tab:tierA}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}p{3.1cm}p{4.3cm}p{3.2cm}p{1.6cm}p{4.4cm}@{}}
\toprule
\textbf{Manuscript / Triad} & \textbf{Core Empirical Anchor (Verbatim)} & \textbf{Primary / Backup Venues} & \textbf{Tier} & \textbf{On-Disk Status} \\
\midrule
\textbf{Paper B Expanded v2}\\100-Pillar Real L3 ONNX & 100/100 opset-17 ONNX (9.4\,KB), 11 real datasets (incl.\ OPSSAT-AD, NASA MSL); ECE $3.37\times$ drop; \textbf{Thm.~1 rescue (+0.3567 \nolinkurl{hai})}; 3.4--3.8\,$\mu$s ($19\times$--$1{,}012\times$ vs.\ ML baselines) & \emph{IEEE TII} / \emph{IEEE TIFS}\\(Alt: \emph{Elsevier EAAI/COSE}) & \tierSA{Tier A+} & \textbf{NEW Dec 27}: 7/7 PASS (8--16\,pp., 0.0\,pt, 36 refs, 7 figs, \nolinkurl{stage0..6}) \\
\addlinespace
\textbf{Triad 2: Prop \#17 v2}\\Survival TTB \& Jerk CBF & 5 live Docker twins (59--63), 74,018 HW windows, $-84.8\%$ jerk attenuation, 52/55 Q1 citations & \emph{Elsevier RESS}\\(Alt: \emph{IEEE TII / TAC}) & \tierA{Tier A} & Ready Elsevier Triad (13+1+3\,pp.); immediate journal priority \\
\addlinespace
\textbf{Triad 5: Prop \#22}\\Disentangled $\beta$-VAE & RBF-HSIC wear vs.\ cyber-attack isolation: 0.9827 macro-F1, 2.81\% FQR, 42.10\,$\mu$s ONNX & \emph{Elsevier MSSP}\\(Alt: \emph{Elsevier EAAI}) & \tierA{Tier A} & Ready Elsevier Triad (10+1+3\,pp.) \\
\addlinespace
\textbf{Project \#4}\\Wi-Fi CSI Cyber-Health & \nolinkurl{Zenodo 25020011} (362k pkts), \nolinkurl{HF aselya9185}; 16.01\,ns RAM-only \nolinkurl{ShmRing} (0\,MB leak), 0.53\% drift FQR, 0.9889 F1 & \emph{IEEE IoT-J} / \emph{IEEE JBHI}\\(Alt: \emph{Elsevier COSE}) & \tierA{Tier A} & Ready 7-venue suite (6--11\,pp.) \\
\addlinespace
\textbf{Project \#3 / Prop \#04}\\Sub-50\,$\mu$s Neural Shapley & $2{,}215.4\times$ faster than \nolinkurl{KernelSHAP} (22.37\,$\mu$s vs.\ 45.68\,ms); 100\% CBF-feasible CF in 6.97\,$\mu$s & \emph{IEEE TII} / \emph{IEEE TNNLS}\\(Alt: \emph{Elsevier COSE}) & \tierA{Tier A} & Ready 7-venue suite (7--13\,pp.) \textbf{+} standalone \nolinkurl{journal_prop04/elsevier} (9p) \\
\addlinespace
\textbf{Project \#5}\\Space CCSDS \& Cobot CBF & 22.68\,ns CCSDS vs.\ 158.5\,$\mu$s \nolinkurl{ccsdspy}; 3.28\,$\mu$s 1\,kHz cobot loop (0\% miss); 12.12\,ns rover slip CBF & \emph{IEEE T-RO} / \emph{IEEE TAES}\\(Alt: \emph{Elsevier MSSP}) & \tierA{Tier A} & Ready 7-venue suite (9--17\,pp.) \\
\addlinespace
\textbf{Project \#6 / Triad 1}\\Sovereign SOC / SIEM & $4{,}009.8\times$ alert compression, 2.62M EPS \nolinkurl{.slab}, 4.39\,$\mu$s C++20 SOAR; offline \nolinkurl{INF-03} SLM, 9/9 CTest & \emph{Elsevier COSE} / \emph{JISA}\\(Alt: \emph{IEEE TNSM}, \emph{Comp.\ Net.}) & \tierA{Tier A} & Ready 7-venue suite (8--15\,pp.) \textbf{+} refreshed Triad 1 (9+1+2\,pp.) \\
\addlinespace
\textbf{Triad 3: Prop \#05}\\Shannon OOD HoneyNet & 0.9961 AUROC, 1.40\% FPR95 on unseen zero-day exploits; coupled RK4 physical decoys & \emph{Elsevier COSE}\\(Alt: \emph{Elsevier JISA}) & \tierA{Tier A} & Ready Elsevier Triad (10+1+3\,pp.) \\
\addlinespace
\textbf{Triad 4: Prop \#21}\\Counterfactual CBF Recov. & Real NASA 18650, SKAB, UCI robot counterfactual safe recovery & \emph{Elsevier EAAI}\\(Alt: \emph{Elsevier COSE}) & \tierA{Tier A} & Ready Elsevier Triad (10+1+3\,pp.) \\
\addlinespace
\textbf{Triad 7: Unified SoK}\\Projects 0--6 Survey & Cross-cutting Systematization of Knowledge across sovereign CPS stack & \emph{ACM CSUR} / \emph{IEEE COMST}*\\(Alt: \emph{COSE} short survey) & \tierA{Tier A} & Ready Triad (6+1+3\,pp.); expand page depth for full \emph{CSUR}/\emph{COMST} \\
\bottomrule
\multicolumn{5}{l}{\tiny *Triad 7 currently stands at 6\,pp.\ main text; target \emph{ESORICS/COSE} SoK as-is or expand to 25--35\,pp.\ prior to \emph{ACM CSUR}/\emph{IEEE COMST}.}
\end{tabular}}
\end{table}

\section{Tier B --- Fast Open-Access, Data/Software Papers \& Industry Dossiers}

Table~\ref{tab:tierB} groups rapid-turnaround open-access options, data/software descriptors, procurement preprints, and non-peer-reviewed executive dossiers. \textbf{Crucial rule:} each \nolinkurl{journal_propXX_mdpi/} manuscript is an alternative formatting of its corresponding Elsevier Triad—never submit both simultaneously.

\begin{table}[h]
\centering
\caption{Tier B Portfolio: Open-Access Alternatives, Descriptors, Preprints, and Non-Peer-Reviewed Dossiers.}
\label{tab:tierB}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}p{3.6cm}p{2.3cm}p{3.6cm}p{1.6cm}p{5.1cm}@{}}
\toprule
\textbf{Artifact / Folder} & \textbf{Pages} & \textbf{Target Venue / Channel} & \textbf{Tier} & \textbf{Role \& Overlap Note} \\
\midrule
\nolinkurl{journal_prop04/mdpi} & 10\,pp. & \emph{MDPI Sensors} / \emph{Electronics} & \tierB{Tier B} & Rapid OA alternative to \nolinkurl{journal_prop04/elsevier} (9p) / Proj.\ \#3 \\
\nolinkurl{journal_prop05/mdpi} & 11\,pp. & \emph{MDPI Sensors} & \tierB{Tier B} & Rapid OA alternative to Triad 3 (\nolinkurl{journal_prop05/elsevier}) \\
\nolinkurl{journal_prop21/mdpi} & 11\,pp. & \emph{MDPI Sensors} & \tierB{Tier B} & Rapid OA alternative to Triad 4 (\nolinkurl{journal_prop21/elsevier}) \\
\nolinkurl{journal_prop22/mdpi} & 11\,pp. & \emph{MDPI Sensors} & \tierB{Tier B} & Rapid OA alternative to Triad 5 (\nolinkurl{journal_prop22/elsevier}) \\
\nolinkurl{journal_prop26/mdpi} & 11\,pp. & \emph{MDPI Sensors} & \tierB{Tier B} & Rapid OA alternative to Triad 6 (\nolinkurl{journal_prop26/elsevier}) \\
\nolinkurl{preprint_industrial_qualification_v2} & 23\,pp. & SSRN / Zenodo / \emph{SoftwareX} & \tierB{Tier B} & Industrial qualification evidence, AE badge, procurement report \\
\nolinkurl{Sentinel-50-CPS v1.0.0} (Dataset) & 50 captures & \emph{Data in Brief} / \emph{Scientific Data}* & \tierB{Tier B} & CC-BY-4.0 (47.31\,MB); upgradeable to Tier~A with \nolinkurl{Sentinel-78-CPS} \\
\nolinkurl{century_100_pillars_and_150_candidates} & 5\,pp. & Zenodo / Institutional Monograph & \tierB{Tier B} & Strategic 100-pillar roadmap (not a journal submission) \\
10$\times$ \nolinkurl{industrial_dossier/main.pdf} & 7--12\,pp.\ ea. & LinkedIn / Aryorithm / Partners & \tierB{Tier B} & Executive engineering dossiers (non-peer-reviewed companion) \\
\nolinkurl{Prop #01 / #03} (Neuro-Sym.\ / Adv.) & Roadmap & \emph{IEEE L-CSS} / \emph{SAFECOMP} & \tierB{Tier B} & Concise theoretical barrier proofs (white-box PGD-40/C\&W futility) \\
\bottomrule
\multicolumn{5}{l}{\tiny *Upgrade \nolinkurl{Sentinel-50-CPS} to \nolinkurl{Sentinel-78-CPS} + Qualification v4.0 (Directive \#11) to target \emph{Nature Scientific Data} (Tier~A).}
\end{tabular}}
\end{table}

\section{Complete 10-Suite $\times$ 7-Template Verified Page Matrix (""" + str(total_pdfs) + r""" PDFs)}

Table~\ref{tab:matrix} reproduces the exact page counts parsed directly from all ten \nolinkurl{publication_manifest.json} files on disk.

\begin{table}[h]
\centering
\caption{Exact Page Counts Across All Ten Seven-Venue Suites (""" + str(total_pdfs) + r""" Official-Template PDFs Verified on Disk).}
\label{tab:matrix}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}cllrrrrrrr@{}}
\toprule
\textbf{\#} & \textbf{Suite / Track} & \textbf{Tier} & \textbf{Elsevier} & \textbf{IEEE} & \textbf{ACM} & \textbf{USENIX} & \textbf{MDPI} & \textbf{Springer} & \textbf{Ind.\ Dossier} \\
\midrule
""" + matrix_rows + r"""
\bottomrule
\end{tabular}}
\end{table}

\begin{figure}[h]
\centering
\resizebox{0.96\textwidth}{!}{%
\begin{tikzpicture}
\begin{axis}[
  ybar, bar width=15pt,
  width=12.5cm, height=4.4cm,
  ymin=0, ymax=18,
  ylabel={Elsevier PDF Pages},
  symbolic x coords={S1,S2,S3,S4,S5,S6,S7,S8,S9,S10},
  xtick=data,
  xticklabels={P\#0,P\#1,Trk1,PapC,P\#2,PapB,P\#3,P\#4,P\#5,P\#6},
  nodes near coords,
  every node near coord/.append style={font=\footnotesize\bfseries},
  ymajorgrids=true, grid style=dashed
]
\addplot[fill=navy!80] coordinates {""" + pgf_els + r"""};
\end{axis}
\end{tikzpicture}}
\caption{Elsevier \nolinkurl{elsarticle} main-manuscript page counts across all ten active multi-venue benchmark suites (all 10--15\,pp.\ except \nolinkurl{P\#4} at 9\,pp.).}
\label{fig:elspages}
\end{figure}

\section{M.Sc.\ Thesis Monographs, Defense Deck \& Superseded Archives}

\begin{table}[h]
\centering
\caption{Verified M.Sc.\ Thesis Monographs, Defense Deck, and Archived Baseline Artifacts (\nolinkurl{academic_master_provenance_manifest.json}).}
\label{tab:theses}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}llrrl@{}}
\toprule
\textbf{Artifact Name} & \textbf{Directory / File} & \textbf{Pages} & \textbf{Bytes} & \textbf{Status / Note} \\
\midrule
Prop \#17 v2 Integrated Thesis & \nolinkurl{thesis_prop17/integrated_5scenarios_v2/main.pdf} & 111 & 1,020,797 & Primary M.Sc.\ defense monograph \\
Prop \#17 v2 Defense Slides & \nolinkurl{defense_prop17_mehrastan.pdf} & 14 slides & 371,156 & Mehr Astan University deck \\
Prop \#04 XAI Water Thesis & \nolinkurl{thesis_prop04_xai_water/main.pdf} & 91 & 1,032,285 & Complete monograph \\
Prop \#05 OOD HoneyNet Thesis & \nolinkurl{thesis_prop05_ood_honeynet/main.pdf} & 93 & 978,768 & Complete monograph \\
Prop \#21 Counterfactual CBF Thesis & \nolinkurl{thesis_prop21_counterfactual_cbf/main.pdf} & 94 & 965,514 & Complete monograph \\
Prop \#22 Disentangled $\beta$-VAE Thesis & \nolinkurl{thesis_prop22_disentangled_bvae/main.pdf} & 92 & 1,011,121 & Complete monograph \\
Prop \#26 TRiSM CBF Copilot Thesis & \nolinkurl{thesis_prop26_trism_cbf_copilot/main.pdf} & 95 & 1,077,091 & Complete monograph \\
\midrule
\multicolumn{5}{l}{\scriptsize \textbf{Archived / Superseded (Do Not Submit):} \nolinkurl{journal_prop17/archive_v1_elsevier/} (v1, 10p; superseded by \nolinkurl{v2} 13p), \nolinkurl{archive/journal_sentinel_sovereign_soc-2026-12-20/}, Dec 20 stratification PDF (3p).} \\
\bottomrule
\end{tabular}}
\end{table}

\section{Anti-Overlap Safeguards \& Four-Wave Submission Roadmap}

Because several Elsevier Triads share empirical lineages with the Projects \#0--\#6 seven-venue suites, enforcing strict **one-venue-per-paper, zero-duplicate** discipline prevents desk rejections and self-plagiarism flags:

\begin{itemize}
  \item \textbf{Pair 1 (\nolinkurl{Project #2} vs.\ \nolinkurl{Triad 6 Prop #26}):} Both investigate TRiSM+CBF GenAI copilot guardrails. Submit \emph{either} \nolinkurl{Project #2} (\emph{ACM CCS / IEEE TDSC}) \emph{or} \nolinkurl{Triad 6} (\emph{Elsevier EAAI})—do not submit both simultaneously with identical tables.
  \item \textbf{Pair 2 (\nolinkurl{Project #3} vs.\ \nolinkurl{journal_prop04/elsevier / mdpi}):} Consolidate into one submission per review cycle (*IEEE TII / TNNLS* or *MDPI Sensors*).
  \item \textbf{Pair 3 (\nolinkurl{Project #6} vs.\ \nolinkurl{Triad 1 Sovereign SOC}):} Treat \nolinkurl{Triad 1} (Dec 26 refreshed, offline \nolinkurl{INF-03} SLM) as the authoritative journal submission (*Elsevier JISA / COSE*) and keep \nolinkurl{Project #6}'s \nolinkurl{industrial_dossier} non-peer-reviewed.
  \item \textbf{Pair 4 (Elsevier vs.\ MDPI Companions):} For \nolinkurl{Prop #05, #21, #22, #26}, treat \nolinkurl{journal_propXX_mdpi} strictly as a \textbf{sequential backup} if an Elsevier journal rejects or requires rapid open-access turnaround.
  \item \textbf{Independence of Dec 27 Suites:} \textbf{Track 1} (\nolinkurl{.spkg} eBPF+Wasm3 hot-patching), \textbf{Paper B v2} (100-pillar real L3 ONNX + Theorem~1 Platt guard), and \textbf{Paper C v2} (134.60M-run \nolinkurl{libFuzzer} + 10K \nolinkurl{-O3} dissectors) have \textbf{disjoint experimental contributions} and can all be submitted \textbf{in parallel} in Wave~1 while explicitly citing \nolinkurl{ssrn.7753821} / \nolinkurl{zenodo.23598779}.
\end{itemize}

\begin{figure}[h]
\centering
\resizebox{0.98\textwidth}{!}{%
\begin{tikzpicture}[
  w/.style={draw=navy, rounded corners=4pt, fill=ice, minimum width=3.4cm, minimum height=2.2cm, align=left, font=\scriptsize, thick},
  arr/.style={-{Stealth[length=2.5mm]}, very thick, color=steel}
]
  \node[w] (w1) at (0,0) {\textbf{\color{crimson}WAVE 1 (Immediate)}\\{\color{navy}\rule{3.1cm}{0.5pt}}\\\textbullet\ Track 1 (\nolinkurl{.spkg}) --- Tier S\\\textbullet\ Paper C v2 (\nolinkurl{libFuzzer}) --- Tier S\\\textbullet\ Paper B v2 (L3 ONNX) --- Tier A+\\\textbullet\ Triad 2 (Prop \#17 v2) --- RESS};
  \node[w] (w2) at (4.1,0) {\textbf{\color{tealx}WAVE 2 (Staggered Q1)}\\{\color{navy}\rule{3.1cm}{0.5pt}}\\\textbullet\ Proj.\ \#1 (eBPF $W\!\oplus\!X$) --- Tier S\\\textbullet\ Proj.\ \#0 (OT/ASDU) --- Tier S\\\textbullet\ Triad 1 (Sov.\ SOC) --- JISA/COSE\\\textbullet\ Triad 5 (Prop \#22) --- MSSP};
  \node[w] (w3) at (8.2,0) {\textbf{\color{amber!90!black}WAVE 3 (Domain Q1/Q2)}\\{\color{navy}\rule{3.1cm}{0.5pt}}\\\textbullet\ Proj.\ \#4 (Wi-Fi CSI) --- IoT-J\\\textbullet\ Proj.\ \#5 (CCSDS/Cobot) --- TAES\\\textbullet\ Triad 3/4/6 (COSE/EAAI)\\\textbullet\ Proj.\ \#3 (XAI) --- TII/TNNLS};
  \node[w] (w4) at (12.3,0) {\textbf{\color{slateg}WAVE 4 (Data/OA/Defense)}\\{\color{navy}\rule{3.1cm}{0.5pt}}\\\textbullet\ \nolinkurl{Sentinel-50/78-CPS} Data\\\textbullet\ \emph{SoftwareX} / \emph{JOSS}\\\textbullet\ Triad 7 SoK (Expanded)\\\textbullet\ M.Sc.\ Defense (111p+14sl)};
  \draw[arr] (w1) -- (w2);
  \draw[arr] (w2) -- (w3);
  \draw[arr] (w3) -- (w4);
\end{tikzpicture}}
\caption{Recommended four-wave, zero-overlap dissemination sequence from immediate Wave~1 flagship submissions through Wave~4 data, software, and thesis milestones.}
\label{fig:waves}
\end{figure}

\section{Prioritized Action Checklist}
\begin{enumerate}
  \item \textbf{Submit Triad 2 (\nolinkurl{journal_prop17/elsevier_v2/}) to \emph{Elsevier RESS}:} All triad files (\nolinkurl{main.pdf} 13p, \nolinkurl{graphical_abstract.pdf} 1p, \nolinkurl{submission_cover_letter_and_highlights.pdf} 3p) are verified SHA-256 clean.
  \item \textbf{Select Primary Venue Wrapper for Each Disjoint Dec 27 Suite:} Track~1 (\nolinkurl{usenix/} or \nolinkurl{elsevier/}), Paper~B v2 (\nolinkurl{ieee/} for \emph{TII/TIFS} or \nolinkurl{elsevier/} for \emph{EAAI/COSE}), Paper~C v2 (\nolinkurl{elsevier/} for \emph{COSE} or \nolinkurl{ieee/} for \emph{TDSC}; run multi-hour persistent fuzzing if targeting \emph{USENIX Security}/\emph{S\&P}).
  \item \textbf{Deploy Non-Peer-Reviewed Executive Dossiers:} Publish \nolinkurl{industrial_dossier/main.pdf} copies from Track~1, Paper~B v2, Paper~C v2, and \nolinkurl{sentinel_soc_enterprise/} to LinkedIn/Aryorithm with explicit preprint/dataset DOI links.
  \item \textbf{Verify Older Single-Track Checks Before Wave~2:} Confirm \nolinkurl{project5}, \nolinkurl{project4}, and \nolinkurl{project0/1} PDFs carry updated citations to \nolinkurl{ssrn.7753821} and \nolinkurl{zenodo.23598779}.
  \item \textbf{Upgrade Dataset Paper (Directive \#11):} Expand \nolinkurl{Sentinel-50-CPS} to \nolinkurl{Sentinel-78-CPS} / Qualification v4.0 to elevate the descriptor paper from \emph{Data in Brief} (Tier~B) to \emph{Nature Scientific Data} (Tier~A).
\end{enumerate}

\end{document}
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX_PATH.write_text(build_tex().lstrip(), encoding="utf-8")

    # Clean stale aux/out
    for ext in ("main.aux", "main.out", "main.toc"):
        p = OUT_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (OUT_DIR / "main.log").read_text(errors="replace") if (OUT_DIR / "main.log").exists() else ""
    overfull_gt10 = [
        float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt)
        if float(m) > 10.0
    ]
    pages = "0"
    if PDF_PATH.exists():
        pi = subprocess.run(["pdfinfo", str(PDF_PATH)], capture_output=True, text=True, errors="replace", check=False)
        for line in pi.stdout.splitlines():
            if line.startswith("Pages:"):
                pages = line.split(":", 1)[1].strip()
    kb = round(PDF_PATH.stat().st_size / 1024.0, 1) if PDF_PATH.exists() else 0.0
    ok = PDF_PATH.exists() and r2.returncode == 0 and len(overfull_gt10) == 0
    print(f"=== MASTER PUBLICATION REPORT: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} pages={pages} size={kb} KB overfull>10pt={len(overfull_gt10)} (max={max(overfull_gt10) if overfull_gt10 else 0.0:.1f}pt) ===")
    print(f"    PDF: {PDF_PATH}")
    print(f"    TEX: {TEX_PATH}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
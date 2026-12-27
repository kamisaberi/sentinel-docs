#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/future/build_clean_papers_table.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Generates a clean, minimalist, plot-free, chart-free, landscape booktabs
# LaTeX PDF listing ALL papers across Tier S, Tier A, Tier B, the 10x7
# multi-venue matrix (70 PDFs), and all M.Sc. thesis monographs / archives.
# ==============================================================================

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/academic_thesis_and_preprints")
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
\usepackage[margin=0.5in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,tabularx,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\renewcommand{\arraystretch}{1.22}
\emergencystretch=2.5em \sloppy

\begin{document}

\begin{center}
{\Large\bfseries Blackbox Sentinel / Aryorithm --- Master Publication Table (December 27, 2026)}\\[3pt]
{\small Kamran Saberifard --- Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran}\\[1pt]
{\footnotesize \nolinkurl{kamran.saberifard@stu.mehrastan.ac.ir} $|$ \nolinkurl{kamran.saberifard@aryorithm.com} $|$ Preprints: \nolinkurl{ssrn.7753821} $|$ \nolinkurl{zenodo.23598779} $|$ Dataset: \nolinkurl{Sentinel-50-CPS v1.0.0}}
\end{center}
\vspace{4pt}
\hrule
\vspace{6pt}

{\small\textbf{Summary:} """ + str(total_pdfs) + r""" compiled PDFs across 10 seven-venue suites (7 older + 3 new Dec 27), 7 Elsevier submission triads (main + graphical abstract + cover letter/highlights), 7 companion journal PDFs, 1 qualification preprint (23\,pp.), 6 M.Sc.\ thesis monographs (576\,pp.\ total), and 1 defense deck (14 slides).}

\section*{Table 1. Tier S Papers (Elite Top-4 Conferences \& Flagship Transactions)}
\begin{tabularx}{\textwidth}{@{}L{0.5cm} L{4.2cm} L{1.5cm} L{3.6cm} L{3.0cm} L{1.5cm} X@{}}
\toprule
\textbf{\#} & \textbf{Paper / Track} & \textbf{Tier} & \textbf{Primary Venue} & \textbf{Backup Venue} & \textbf{Main pp.} & \textbf{Folder \& Key Proof} \\
\midrule
1 & Project \#0: Unified OT Wire, Flow/ASDU \& HIL CPS & Tier S & ACM CCS / IEEE S\&P & IEEE TIFS & 10--19 & \nolinkurl{same_machine_ot_cps_benchmark_papers/} --- 100\% unsafe command block (547.5\,ns vs.\ Suricata 16.67\%, Zeek 0\%); HAI, BATADAL, IEC-104. \\
2 & Project \#1: Kernel eBPF/XDP \& Sync W$\oplus$X & Tier S & USENIX Security / NDSS & IEEE TDSC & 8--14 & \nolinkurl{same_machine_kernel_ebpf_benchmark_papers/} --- 43.4\,ns/pkt drop ($1{,}024\times$ vs.\ Suricata); 100\% sync SIGKILL vs.\ Falco/Tetragon; BETH 1.14M rows. \\
3 & Track 1 (Paper A): .spkg eBPF + Rust Wasm3 Hot-Patch & Tier S & USENIX Security / ACM CCS & IEEE TDSC / COSE & 8--15 & \nolinkurl{same_machine_spkg_bytecode_hotpatch_papers/} --- New Dec 27, 7/7 PASS, 0 $>$10pt; 37/37 .spkg payloads; 2.5M libm3.a runs; vs.\ Suricata/Zeek/nftables. \\
4 & Paper C v2: libFuzzer + 10K -O3 Dissectors & Tier S & IEEE TDSC / ACM TOPS & COSE / RAID / ESORICS & 9--16 & \nolinkurl{same_machine_libfuzzer_dissectors_papers/} --- New Dec 27, 7/7 PASS, 0.0\,pt; 134.60M sanitized runs (0 findings, +91\% dict ics); 3.3--6.1\,ns -O3 vs.\ TShark/Zeek/Suricata. \\
5 & Base Preprint: Blackbox Sentinel Core & Tier S & IEEE TDSC / IEEE TII & Cite from child papers & --- & Published: \nolinkurl{ssrn.7753821}, \nolinkurl{zenodo.23598779}. Foundational BPF-LSM, CBF, sovereign CPS architecture. \\
6 & Project \#2 / Prop \#26: GenAI TRiSM+CBF Copilot & Tier S/A & ACM CCS / IEEE TDSC & Elsevier EAAI / COSE & 8--15 & \nolinkurl{same_machine_genai_copilot_benchmark_papers/} + \nolinkurl{journal_prop26_elsevier/} (10+1+3\,pp.). $471\times$ faster than ProtectAI DeBERTa; 0.00\% UPAR. \\
\bottomrule
\end{tabularx}
{\footnotesize Note: For \emph{USENIX Security} / \emph{IEEE S\&P} submission of Paper C v2, extend fuzzing duration from 12--20\,s to multi-hour persistent campaigns.}

\section*{Table 2. Tier A Papers (Premier Q1 / Q2 Journals \& Specialized Venues)}
\begin{tabularx}{\textwidth}{@{}L{0.5cm} L{4.2cm} L{1.5cm} L{3.6cm} L{3.0cm} L{1.5cm} X@{}}
\toprule
\textbf{\#} & \textbf{Paper / Triad} & \textbf{Tier} & \textbf{Primary Venue} & \textbf{Backup Venue} & \textbf{Main pp.} & \textbf{Folder \& Key Proof} \\
\midrule
7 & Paper B v2: 100-Pillar Real L3 ONNX + Thm.~1 & Tier A+ & IEEE TII / IEEE TIFS & Elsevier EAAI / COSE & 8--16 & \nolinkurl{same_machine_real_l3_onnx_100pillar_papers/} --- New Dec 27, 7/7 PASS, 0.0\,pt; 100/100 ONNX (9.4\,KB), 11 real datasets; ECE $3.37\times$; +0.3567 HAI rescue; 3.4--3.8\,us ($19\times$--$1{,}012\times$ vs.\ ML). \\
8 & Triad 2 (Prop \#17 v2): Survival TTB \& Jerk CBF & Tier A & Elsevier RESS & IEEE TII / IEEE TAC & 13 (+1+3) & \nolinkurl{journal_prop17_elsevier_v2/} --- 5 live Docker twins, 74,018 HW windows, $-84.8\%$ jerk, 52/55 Q1 refs. Immediate journal priority. \\
9 & Triad 5 (Prop \#22): Disentangled Physics $\beta$-VAE & Tier A & Elsevier MSSP & Elsevier EAAI & 10 (+1+3) & \nolinkurl{journal_prop22_elsevier/} --- RBF-HSIC wear vs.\ attack isolation: 0.9827 macro-F1, 2.81\% FQR, 42.10\,us ONNX. \\
10 & Project \#4: Wi-Fi CSI Elderly Cyber-Health & Tier A & IEEE IoT-J / IEEE JBHI & Elsevier COSE & 6--11 & \nolinkurl{same_machine_wifi_csi_health_papers/} --- Zenodo 25020011 + HF aselya9185; 16.01\,ns RAM-only ShmRing; 0.53\% drift FQR; 0.9889 F1. \\
11 & Project \#3 / Prop \#04: Sub-50 us Neural Shapley & Tier A & IEEE TII / IEEE TNNLS & Elsevier COSE & 7--13 & \nolinkurl{same_machine_realtime_xai_benchmark_papers/} + \nolinkurl{journal_prop04_elsevier/} (9\,pp.). $2{,}215.4\times$ vs.\ KernelSHAP; 100\% CBF-feasible CF (6.97\,us). \\
12 & Project \#5: Space CCSDS \& Cobot Safety & Tier A & IEEE T-RO / IEEE TAES & Elsevier MSSP & 9--17 & \nolinkurl{project5_aerospace_robotics_benchmark_papers/} --- 22.68\,ns CCSDS vs.\ 158.5\,us ccsdspy; 3.28\,us 1\,kHz cobot (0\% miss); 12.12\,ns rover slip. \\
13 & Project \#6 / Triad 1: Sovereign SOC / SIEM & Tier A & Elsevier COSE / JISA & IEEE TNSM / Comp.\ Net. & 9 (+1+2) & \nolinkurl{same_machine_soc_siem_benchmark_papers/} + refreshed \nolinkurl{journal_sentinel_sovereign_soc/} (Dec 26). $4{,}009.8\times$ compression; 4.39\,us SOAR; offline INF-03 SLM. \\
14 & Triad 3 (Prop \#05): Shannon OOD HoneyNet & Tier A & Elsevier COSE & Elsevier JISA & 10 (+1+3) & \nolinkurl{journal_prop05_elsevier/} --- 0.9961 AUROC, 1.40\% FPR95 on zero-day exploits; coupled RK4 decoys. \\
15 & Triad 4 (Prop \#21): Counterfactual CBF Recovery & Tier A & Elsevier EAAI & Elsevier COSE & 10 (+1+3) & \nolinkurl{journal_prop21_elsevier/} --- NASA 18650, SKAB, UCI robot counterfactual safe recovery. \\
16 & Triad 7: Unified SoK (Projects 0--6 Survey) & Tier A & ACM CSUR / IEEE COMST & COSE / ESORICS SoK & 6 (+1+3) & \nolinkurl{sok_projects0_to_6_and_sovereign_cps/} --- Expand to 25--35\,pp.\ if targeting CSUR/COMST. \\
\bottomrule
\end{tabularx}

\section*{Table 3. Tier B Papers (Open-Access Alternatives, Descriptors, Preprints \& Dossiers)}
\begin{tabularx}{\textwidth}{@{}L{0.5cm} L{4.6cm} L{1.5cm} L{3.6cm} L{1.5cm} X@{}}
\toprule
\textbf{\#} & \textbf{Artifact / Paper} & \textbf{Tier} & \textbf{Target Venue / Channel} & \textbf{Pages} & \textbf{Folder \& Overlap Note} \\
\midrule
17 & Prop \#04 MDPI Companion & Tier B & MDPI Sensors / Electronics & 10 & \nolinkurl{journal_prop04_mdpi/} --- Backup OA option for Prop \#04 / Project \#3 (do not co-submit). \\
18 & Prop \#05 MDPI Companion & Tier B & MDPI Sensors & 11 & \nolinkurl{journal_prop05_mdpi/} --- Backup OA option for Triad 3 (\nolinkurl{journal_prop05_elsevier/}). \\
19 & Prop \#21 MDPI Companion & Tier B & MDPI Sensors & 11 & \nolinkurl{journal_prop21_mdpi/} --- Backup OA option for Triad 4 (\nolinkurl{journal_prop21_elsevier/}). \\
20 & Prop \#22 MDPI Companion & Tier B & MDPI Sensors & 11 & \nolinkurl{journal_prop22_mdpi/} --- Backup OA option for Triad 5 (\nolinkurl{journal_prop22_elsevier/}). \\
21 & Prop \#26 MDPI Companion & Tier B & MDPI Sensors & 11 & \nolinkurl{journal_prop26_mdpi/} --- Backup OA option for Triad 6 (\nolinkurl{journal_prop26_elsevier/}). \\
22 & Industrial Qualification Preprint v2 & Tier B & SSRN / Zenodo / SoftwareX & 23 & \nolinkurl{preprint_industrial_qualification_v2/} --- Procurement / AE badge / technical report. \\
23 & Sentinel-50-CPS Dataset Descriptor & Tier B & Data in Brief (Elsevier) & 50 cap. & \nolinkurl{temp/sentinel_50_cps_release/} --- CC-BY-4.0 (47.31\,MB); target \emph{Scientific Data} (Tier A) after v4.0 / 78-CPS. \\
24 & Century 100 Pillars \& 150 Candidates & Tier B & Zenodo Institutional Report & 5 & \nolinkurl{temp/future/century_100_pillars_and_150_candidates.pdf} --- Strategic roadmap monograph. \\
25 & 10$\times$ Industrial Dossiers (Suite PDFs) & Tier B & LinkedIn / Aryorithm / Partners & 7--12 ea. & Inside each suite's \nolinkurl{industrial_dossier/main.pdf} --- Non-peer-reviewed executive briefs. \\
26 & Prop \#01 / \#03 (Planned Roadmap) & Tier B & IEEE L-CSS / SAFECOMP & Planned & Neuro-symbolic INT8 CBFs \& white-box PGD-40/C\&W futility proofs (not yet packaged as triad). \\
\bottomrule
\end{tabularx}

\clearpage

\section*{Table 4. Complete 10-Suite $\times$ 7-Template Page Matrix (""" + str(total_pdfs) + r""" Verified PDFs)}
\begin{tabularx}{\textwidth}{@{}L{0.6cm} X L{1.5cm} r r r r r r r@{}}
\toprule
\textbf{\#} & \textbf{Multi-Venue Suite} & \textbf{Tier} & \textbf{Elsevier} & \textbf{IEEE} & \textbf{ACM} & \textbf{USENIX} & \textbf{MDPI} & \textbf{Springer} & \textbf{Ind.\ Dossier} \\
\midrule
""" + matrix_rows + r"""
\bottomrule
\end{tabularx}
{\footnotesize Each row represents formatting variants of the same manuscript. Submit strictly one venue directory per paper at a time.}

\section*{Table 5. M.Sc.\ Thesis Monographs, Defense Deck \& Superseded / Archived Files}
\begin{tabularx}{\textwidth}{@{}L{0.6cm} L{5.4cm} L{1.7cm} L{2.2cm} X@{}}
\toprule
\textbf{\#} & \textbf{Document} & \textbf{Pages} & \textbf{Size (Bytes)} & \textbf{Path \& Status} \\
\midrule
1 & Prop \#17 v2 Integrated Thesis Monograph & 111 & 1,020,797 & \nolinkurl{thesis_prop17_integrated_5scenarios_v2/main.pdf} --- Primary M.Sc.\ defense thesis. \\
2 & Prop \#17 v2 M.Sc.\ Defense Presentation & 14 slides & 371,156 & \nolinkurl{thesis_prop17_integrated_5scenarios_v2/defense_prop17_mehrastan.pdf} --- Active deck. \\
3 & Prop \#04 XAI Water Thesis Monograph & 91 & 1,032,285 & \nolinkurl{thesis_prop04_xai_water/main.pdf} --- Complete monograph. \\
4 & Prop \#05 OOD HoneyNet Thesis Monograph & 93 & 978,768 & \nolinkurl{thesis_prop05_ood_honeynet/main.pdf} --- Complete monograph. \\
5 & Prop \#21 Counterfactual CBF Thesis Monograph & 94 & 965,514 & \nolinkurl{thesis_prop21_counterfactual_cbf/main.pdf} --- Complete monograph. \\
6 & Prop \#22 Disentangled $\beta$-VAE Thesis Monograph & 92 & 1,011,121 & \nolinkurl{thesis_prop22_disentangled_bvae/main.pdf} --- Complete monograph. \\
7 & Prop \#26 TRiSM CBF Copilot Thesis Monograph & 95 & 1,077,091 & \nolinkurl{thesis_prop26_trism_cbf_copilot/main.pdf} --- Complete monograph. \\
8 & Prop \#17 Journal v1 (Superseded) & 10 & --- & \nolinkurl{journal_prop17_elsevier/main.pdf} --- Superseded by \nolinkurl{journal_prop17_elsevier_v2/} (13\,pp.). \\
9 & Sovereign SOC Triad (Dec 20 Backup) & 9+1+2 & --- & \nolinkurl{archive/journal_sentinel_sovereign_soc-2026-12-20/} --- Superseded by Dec 26 refresh. \\
10 & Prior Venue Stratification Report (Dec 20) & 3 & 419,448 & \nolinkurl{publication_venue_ranking_and_stratification/main.pdf} --- Preserved baseline. \\
\bottomrule
\end{tabularx}
{\footnotesize Additional historical sub-theses on disk: \nolinkurl{thesis_prop17_bess_survival/} (and \nolinkurl{.zip}), \nolinkurl{thesis_prop17_integrated_5scenarios/}, \nolinkurl{thesis_prop17_sub1}--\nolinkurl{sub4/}.}

\section*{Submission Order \& Non-Overlap Rules}
\begin{tabularx}{\textwidth}{@{}L{2.8cm} X@{}}
\toprule
\textbf{Rule / Wave} & \textbf{Action} \\
\midrule
Wave 1 (Submit Now) & Track 1 (\nolinkurl{.spkg} hot-patch), Paper C v2 (\nolinkurl{libFuzzer} + \nolinkurl{-O3}), Paper B v2 (100-pillar real L3 ONNX), and Triad 2 (Prop \#17 v2, Elsevier RESS). All four are disjoint in contribution. \\
Wave 2 (Staggered) & Project \#1 (eBPF W$\oplus$X), Project \#0 (OT/ASDU wire), Triad 1 (Sovereign SOC, Dec 26 refresh), and Triad 5 (Prop \#22, Elsevier MSSP). \\
Wave 3 (Domain Q1/Q2) & Project \#4 (Wi-Fi CSI), Project \#5 (CCSDS/Cobot), Triad 3 (Prop \#05), Triad 4 (Prop \#21), Triad 6 (Prop \#26), and Project \#3 (Real-Time XAI). \\
Wave 4 (Data / OA) & \nolinkurl{Sentinel-50/78-CPS} dataset descriptor, \nolinkurl{preprint_industrial_qualification_v2}, expanded Triad 7 SoK, and M.Sc.\ defense. \\
Overlap Guard & Do not co-submit: (a) two wrappers of the same 7-venue suite; (b) Elsevier Triad and its \nolinkurl{journal_propXX_mdpi/} backup; (c) Project \#2 and Triad 6; (d) Project \#3 and \nolinkurl{journal_prop04_*}; (e) Project \#6 and Triad 1; (f) any \nolinkurl{industrial_dossier/} to a peer-reviewed journal. \\
\bottomrule
\end{tabularx}

\end{document}
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX_PATH.write_text(build_tex().lstrip(), encoding="utf-8")
    for ext in ("main.aux", "main.out", "main.toc"):
        p = OUT_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (OUT_DIR / "main.log").read_text(errors="replace") if (OUT_DIR / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]
    pages = "0"
    if PDF_PATH.exists():
        pi = subprocess.run(["pdfinfo", str(PDF_PATH)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
    kb = round(PDF_PATH.stat().st_size / 1024.0, 1) if PDF_PATH.exists() else 0.0
    ok = PDF_PATH.exists() and r2.returncode == 0 and len(overfull) == 0
    print(f"=== CLEAN TABLE REPORT: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} pages={pages} size={kb} KB overfull>10pt={len(overfull)} (max={max(overfull) if overfull else 0.0:.1f}pt) ===")
    print(f"    PDF: {PDF_PATH}")
    print(f"    TEX: {TEX_PATH}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
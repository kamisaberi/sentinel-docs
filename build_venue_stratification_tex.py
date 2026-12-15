#!/usr/bin/env python3
"""
Builds the standalone Overleaf-ready LaTeX venue stratification dossier inside:
  /home/kami/sentinel-docs/temp/academic_thesis_and_preprints/publication_venue_ranking_and_stratification/main.tex
Author: Kamran Saberifard — Mehr Astan University (kamran.saberifard@stu.mehrastan.ac.ir)
"""

from pathlib import Path

OUT_DIR = Path(
    "/home/kami/sentinel-docs/temp/academic_thesis_and_preprints"
    "/publication_venue_ranking_and_stratification"
)
TEX_FILE = OUT_DIR / "main.tex"

LATEX_SOURCE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.62in,top=0.72in,bottom=0.72in]{geometry}
\usepackage{microtype}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{xcolor}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{hyperref}
\usepackage{tcolorbox}
\usepackage{amsmath,amssymb}
\usepackage{textcomp}

\definecolor{primary}{RGB}{12, 32, 60}     % Deep Institutional Navy
\definecolor{secondary}{RGB}{0, 110, 160}  % Technical Cyan
\definecolor{darkgray}{RGB}{50, 54, 58}
\definecolor{lightgray}{RGB}{246, 248, 251}
\definecolor{bordercolor}{RGB}{205, 212, 222}
\definecolor{success}{RGB}{16, 124, 65}    % Audit Pass Green

\setlist{nosep, leftmargin=1.15em}
\titleformat{\section}{\large\bfseries\color{primary}}{\thesection.}{0.4em}{}[\titlerule]
\titleformat{\subsection}{\normalsize\bfseries\color{secondary}}{\thesubsection}{0.4em}{}
\titlespacing*{\section}{0pt}{5pt}{3pt}
\titlespacing*{\subsection}{0pt}{4pt}{2pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}
\fancyhead[L]{\footnotesize\textbf{\color{primary}BLACKBOX SENTINEL RESEARCH ECOSYSTEM} \textbar\ Academic Publication Stratification}
\fancyhead[R]{\footnotesize\color{darkgray}DOIs: \href{https://doi.org/10.5281/zenodo.23598779}{10.5281/zenodo.23598779} $\bullet$ \href{https://dx.doi.org/10.2139/ssrn.7753821}{10.2139/ssrn.7753821}}
\fancyfoot[L]{\scriptsize\color{darkgray}Mehr Astan University $\bullet$ Faculty of Computer Engineering \& IT $\bullet$ Academic Dissemination Strategy}
\fancyfoot[R]{\scriptsize\textbf{Page \thepage\ of \pageref{LastPage}}}

\hypersetup{
    colorlinks=true,
    linkcolor=secondary,
    urlcolor=secondary,
    citecolor=secondary
}

\begin{document}

% ==============================================================================
% HEADER BLOCK
% ==============================================================================
\begin{tcolorbox}[colback=lightgray, colframe=primary, arc=1.5mm, boxrule=1pt, top=3pt, bottom=3pt, left=6pt, right=6pt]
\begin{center}
    {\Large\textbf{\color{primary}BLACKBOX SENTINEL \textbar\ ACADEMIC PUBLICATION PORTFOLIO}}\\[2pt]
    {\normalsize\textbf{Peer-Reviewed Venue Stratification, Journal Ranking (Q1/S-Tier) \& Submission Roadmap}}\\[3pt]
    \footnotesize
    \textbf{Author \& Principal Architect:} Kamran Saberifard $\bullet$ \textbf{Affiliation:} Mehr Astan University (Astaneh-ye Ashrafiyeh, Iran)\\
    \textbf{Institutional Contact:} \texttt{kamran.saberifard@stu.mehrastan.ac.ir} $\bullet$ \texttt{kamran.saberifard@aryorithm.com} $\bullet$ \texttt{kamisaberi@gmail.com}\\
    \textbf{Scholarly Lineage:} CERN/Zenodo \href{https://doi.org/10.5281/zenodo.23598779}{\texttt{10.5281/zenodo.23598779}} $\bullet$ SSRN \href{https://dx.doi.org/10.2139/ssrn.7753821}{\texttt{10.2139/ssrn.7753821}} $\bullet$ \texttt{Sentinel-50-CPS v1.0.0} $\bullet$ \textbf{\color{success}Qual v3.0: 50/50 PASS}
\end{center}
\end{tcolorbox}

\vspace{-4pt}
\section{Strategic Dissemination Rationale \& Academic Prestige Hierarchy}
In cybersecurity, computer systems engineering, and cyber-physical control, publication prestige follows a bifurcated model that differs substantially from pure natural sciences:
\begin{itemize}
    \item \textbf{Tier S (Elite Top-Tier Venues --- Above Standard Q1):} In computer systems and security, the premier global conferences---the ``Big Four'' (\textbf{USENIX Security}, \textbf{ACM CCS}, \textbf{IEEE S\&P / Oakland}, and \textbf{NDSS})---represent the pinnacle of academic prestige. They feature double-blind reviews, low acceptance rates ($12\%\text{--}18\%$), and rigorous artifact evaluation (AE). In parallel, flagship IEEE/ACM Transactions (\textbf{IEEE TDSC}, \textbf{IEEE TIFS}, \textbf{IEEE TAC}, and \textbf{Automatica}) represent the theoretical upper bound for archival journal literature.
    \item \textbf{Tier A (Premier Q1 Flagship Journals --- Top 5\%--10\% WoS / Scopus):} Domain-leading journals commanding high impact factors ($7.0\text{--}12.0+$) and high citation half-lives, such as \textbf{Elsevier Reliability Engineering \& System Safety (RESS)}, \textbf{IEEE Transactions on Industrial Informatics (TII)}, \textbf{IEEE Internet of Things Journal (IoT-J)}, and \textbf{Elsevier Computers \& Security (COSE)}.
    \item \textbf{Tier B (Standard Q1 / High Q2 Outlets \& Rapid Dissemination Tracks):} High-throughput Q1/Q2 journals such as \textbf{MDPI Sensors}, \textbf{Elsevier Journal of Systems Architecture (JSA)}, and competitive Springer LNCS conferences (\textbf{ESORICS}, \textbf{SAFECOMP}), optimal for near-term defense deadlines or rapid initial priority establishment.
\end{itemize}

\vspace{-4pt}
\section{Master Manuscript Stratification Matrix}

\begin{table}[h!]
\centering
\scriptsize
\begin{tabularx}{\textwidth}{@{}p{1.9cm}p{3.2cm}p{2.8cm}p{1.7cm}X@{}}
\toprule
\textbf{Manuscript / Track} & \textbf{Research Scope \& Evaluated Corpora} & \textbf{Recommended Target Venue} & \textbf{Venue Tier} & \textbf{Strategic Technical Rationale \& Empirical Moat} \\
\midrule
\textbf{Project \#1} & \textbf{Kernel eBPF/XDP, Synchronous $W\oplus X$ \& Immutable \texttt{.slab} CAS} (\texttt{BETH} 1.14M, 120k XDP, 500k vault) & \textbf{USENIX Security 2027} / \textbf{NDSS 2027} \newline \textit{(Alt: IEEE TDSC)} & \textbf{Tier S} \newline \textit{(Elite Top-4)} & Evaluates real driver-mode drops at $\mathbf{43.4\,\text{ns/pkt}}$ ($1{,}024\times$ faster than Suricata) and proves $\mathbf{100.0\%}$ synchronous $W\oplus X$ \texttt{SIGKILL} ($\mathbf{0.0\%}$ exploit survival vs.\ $100.0\%$ on Auditd/Falco/Tetragon). Top-tier systems security conferences strongly prioritize definitive kernel defensive breakthroughs. \\
\midrule
\textbf{Project \#0} & \textbf{Unified OT Wire, Flow/ASDU \& HIL CPS Benchmark} (\texttt{HAI 23.05}, \texttt{BATADAL}, \texttt{4SICS}, \texttt{IEC-104}) & \textbf{ACM CCS 2027} / \textbf{IEEE S\&P 2027} \newline \textit{(Alt: IEEE TIFS)} & \textbf{Tier S} \newline \textit{(Elite Top-4)} & Solves the semantic blind spot: intercepts $\mathbf{100.0\%}$ of RFC-valid unsafe commands in $\mathbf{547.5\,\text{ns}}$ ($1.52\%$ FPR vs.\ $16.67\%$ Suricata / $0\%$ Zeek) and establishes \textbf{\#1 Point-F1} on \texttt{BATADAL} ($0.4868$) and unseen-regime \texttt{HAI test2} ($0.3036$, $p=0.03125$). \\
\midrule
\textbf{Prop \#17 (v2)} & \textbf{Deep Cyber-Physical Survival $\text{TTB}$ \& Jerk Mitigation} (5 Twins, 74k HW, 52/55 Q1 Refs) & \textbf{Elsevier RESS} \newline \textit{(Alt: IEEE TII / IEEE TAC)} & \textbf{Tier A} \newline \textit{(Premier Q1)} & Exceptional alignment with \textit{Reliability Engineering \& System Safety} (IF $\approx 9.4$). Features 52/55 verified peer-reviewed citations across 4 literature streams, 5 live Docker twins (\texttt{Scenarios 59--63}), $74{,}018$ physical windows, and an empirical $\mathbf{-84.8\%}$ mechanical jerk reduction. \\
\midrule
\textbf{Project \#2 / Prop \#26} & \textbf{Industrial GenAI Copilot TRiSM+CBF Guardrails} (6 Regimes, 5 Physical Plants) & \textbf{ACM CCS 2027} / \textbf{IEEE TDSC} \newline \textit{(Alt: Elsevier COSE)} & \textbf{Tier S / A} \newline \textit{(Borderline)} & Outperforms ProtectAI DeBERTa by $\mathbf{471\times}$ in latency ($87.37\,\mu\text{s}$ vs.\ $41.2\,\text{ms}$) and $\mathbf{10.3\times}$ in RAM ($132.8\,\text{MB}$ vs.\ $1.37\,\text{GB}$) with $\mathbf{0.00\%}$ UPAR across physical unit-confusion, state hazards, and prompt injection. Highly timely under EU AI Act mandates. \\
\midrule
\textbf{Project \#4} & \textbf{Sovereign Contactless Wi-Fi CSI Elderly Cyber-Health} (\texttt{Zenodo} 362k, \texttt{HF} 15k) & \textbf{IEEE IoT-J} / \textbf{IEEE JBHI} \newline \textit{(Alt: Elsevier COSE)} & \textbf{Tier A} \newline \textit{(Premier Q1)} & Replaces privacy-invasive video surveillance with ambient RF: volatile RAM-only \texttt{ShmRing} ($16.01\,\text{ns}$, $\mathbf{0.0\,\text{MB}}$ disk leak), $12.83\,\text{ns}$ Nagumo CBF ($-50.3\%$ jerk), and DC-shift equivariance collapsing frailty-drift False Quarantines from $98.24\%$ to $\mathbf{0.53\%}$ ($0.9889$ F1). \\
\midrule
\textbf{Project \#3 / Prop \#04} & \textbf{Sub-50\,$\mu$s Amortized Neural Shapley \& CBF Counterfactuals} (86/111/128/570-ch) & \textbf{IEEE TII} / \textbf{IEEE TNNLS} \newline \textit{(Alt: Elsevier COSE)} & \textbf{Tier A} \newline \textit{(Premier Q1)} & Achieves $\mathbf{2{,}215.4\times}$ speedup over \texttt{Captum KernelSHAP} ($22.37\,\mu\text{s}$ vs.\ $45.68\,\text{ms}$) and guarantees $\mathbf{100.0\%}$ CBF feasibility in $\mathbf{6.97\,\mu\text{s}}$ ($3{,}453\times$ faster than Wachter/DiCE at $0\%$). Resolves the deadline-miss crisis in real-time edge XAI. \\
\midrule
\textbf{Project \#5} & \textbf{Space Telecommand (CCSDS/STANAG) \& Cobot Safety} (\texttt{Europa Clipper}, \texttt{MSL}, Rover) & \textbf{IEEE T-RO} / \textbf{IEEE TAES} \newline \textit{(Alt: Elsevier MSSP)} & \textbf{Tier A} \newline \textit{(Premier Q1)} & Sub-30 ns native space packet validation ($22.68\,\text{ns}$ vs.\ $158.5\,\mu\text{s}$ \texttt{ccsdspy}), $3.28\,\mu\text{s}$ 1\,kHz cobot safety loop ($0.0\%$ deadline miss), and pure C++20 Mars rover slip CBF ($12.12\,\text{ns}$, $0.0\%$ rollover breach). High leverage in aerospace/robotics. \\
\midrule
\textbf{Project \#6} & \textbf{Sovereign SOC / SIEM, \texttt{.slab} Vault \& HoneyNet Deception} (\texttt{BGL} 4.75M, \texttt{HDFS} 11.18M) & \textbf{Elsevier COSE} \newline \textit{(Alt: IEEE TNSM / ESORICS)} & \textbf{Tier A / B} \newline \textit{(Solid Q1)} & Demonstrates $\mathbf{4{,}009.8\times}$ kill-chain alert compression ($24{,}059 \to 6$ tickets), $2.62\text{M EPS}$ \texttt{.slab} CAS ingestion, and $\mathbf{4.39\,\mu\text{s}}$ synchronous C++20 SOAR ($110\times$ faster than Wazuh Active Response with $0\%$ command leak). \\
\midrule
\textbf{Prop \#22} & \textbf{Disentangled Physics $\beta$-VAE for Wear vs.\ Cyber Deception} (Twin 76) & \textbf{Elsevier MSSP} \newline \textit{(Alt: IEEE TIM)} & \textbf{Tier A} \newline \textit{(Premier Q1)} & Employs RBF-HSIC kernel regularization to decouple benign mechanical degradation from cyber-injected sensor biases ($0.9827$ macro-F1, $2.81\%$ FQR, $42.10\,\mu\text{s}$ ONNX). Highly valued in condition monitoring and signal processing. \\
\midrule
\textbf{Prop \#05} & \textbf{Calibrated Shannon Entropy OOD Zero-Day Triage \& SCADA HoneyNet} & \textbf{Elsevier COSE} \newline \textit{(Alt: MDPI Sensors)} & \textbf{Tier A / B} \newline \textit{(Solid Q1)} & Attains $0.9961$ AUROC and $1.40\%$ FPR95 on unseen zero-day exploits, steering hostile sessions seamlessly into coupled RK4 physical decoys. \\
\midrule
\textbf{Prop \#01 / \#03} & \textbf{Neuro-Symbolic INT8 CBFs \& White-Box Adversarial Futility} & \textbf{IEEE L-CSS} / \textbf{SAFECOMP} & \textbf{Tier B} \newline \textit{(Solid Q1 / Q2)} & Formal mathematical proof that an inline differential CBF dominator renders white-box PGD-40 and Carlini-Wagner adversarial evasions physically futile ($0.00\%$ breaches). Focused, theoretical contributions. \\
\bottomrule
\end{tabularx}
\end{table}

\newpage
% ==============================================================================
% PAGE 2: DEEP-DIVE STRATEGIC TRACKS & THESIS SEQUENCING
% ==============================================================================

\section{Detailed Strategic Submission Tracks}

\subsection{Track 1: Premier Systems Security Conference Track (Tier S --- ``Beyond Standard Q1'')}
\begin{itemize}
    \item \textbf{Target Conferences:} \textbf{USENIX Security 2027} (Deadlines: Spring / Summer / Fall) or \textbf{ACM Conference on Computer and Communications Security (CCS 2027)}.
    \item \textbf{Primary Candidate:} \textbf{Project \#1 (In-Kernel eBPF/XDP, $W\oplus X$ \& Immutable \texttt{.slab} Vault)}.
    \item \textbf{Why It Qualifies for Tier S:} Program committees for the Big-4 security conferences reject purely derivative machine-learning applications on standard network logs. Project \#1 delivers a decisive systems-level breakthrough: demonstrating that asynchronous user-space security agents (\texttt{Linux Auditd}, \texttt{CNCF Falco}, and \texttt{Cilium Tetragon v1.8}) suffer a catastrophic $\mathbf{100.0\%}$ exploit survival window ($61.4\text{--}61.6\,\text{ms}$) during fileless memory corruption, whereas Blackbox Sentinel's in-kernel eBPF LSM delivers an instantaneous, synchronous \texttt{SIGKILL} in under $\mathbf{1.0\,\mu\text{s}}$ ($\mathbf{0.0\%}$ exploit survival). Backed by single-core $\mathbf{43.4\,\text{ns/pkt}}$ driver drops ($1{,}024\times$ faster than Suricata) and mathematical CAS tamper detection ($100.0\%$), this manuscript provides the exact empirical depth required for an elite conference acceptance.
    \item \textbf{Artifact Readiness:} Full bash reproduction harnesses, pinned Docker configurations, and kernel BPF bytecode are preserved on disk for seamless Artifact Evaluation (AE) badge awards.
\end{itemize}

\subsection{Track 2: Flagship Academic Journal Track (Tier A --- Premier Q1 Journals)}
\begin{itemize}
    \item \textbf{Target Journal \#1 (Primary Thesis Publication):} \textbf{Elsevier Reliability Engineering \& System Safety (RESS)} (CiteScore: $15.8$, Impact Factor: $\approx 9.4$, Q1 in Industrial \& Manufacturing Engineering / Safety Research).
    \begin{itemize}
        \item \textbf{Primary Manuscript:} \textbf{Proposition \#17 (Version 2)} --- \textit{Predicting the Exact Millisecond of Physical Safety Violation: Coupling Physics-Guided Deep Survival Forecasting with Conformalized Control Barrier Functions}.
        \item \textbf{Strategic Fit:} RESS specializes in mathematical failure forecasting, hazard rate modeling, and safety-critical control under epistemic uncertainty. The upgraded Version 2 manuscript (\texttt{13 pages}, \texttt{589 KB}, $\mathbf{52/55}$ verified peer-reviewed citations across four literature streams, five live Docker digital twins, and $74{,}018$ physical hardware windows from NASA and SKAB) addresses the core scope of RESS directly.
    \end{itemize}
    \item \textbf{Target Journal \#2:} \textbf{IEEE Transactions on Industrial Informatics (TII)} or \textbf{IEEE Internet of Things Journal (IoT-J)} (Impact Factors: $11.7$ and $8.2$).
    \begin{itemize}
        \item \textbf{Primary Manuscripts:} \textbf{Project \#2 / Prop \#26 (Industrial GenAI TRiSM+CBF)} or \textbf{Project \#4 (Contactless Wi-Fi CSI Cyber-Health)}.
        \item \textbf{Strategic Fit:} IEEE TII and IoT-J actively prioritize edge-native, sub-millisecond AI architectures designed for industrial automation and smart cyber-health enclaves.
    \end{itemize}
\end{itemize}

\subsection{Track 3: Rapid Academic Dissemination Track (Standard Q1 / High Q2)}
\begin{itemize}
    \item \textbf{Target Journals:} \textbf{MDPI Sensors} (Special Issue on Industrial IoT Security) or \textbf{Elsevier Computers \& Security (COSE)}.
    \item \textbf{Primary Candidates:} \textbf{Project \#6 (Sovereign SOC / SIEM)}, \textbf{Prop \#05 (Shannon OOD HoneyNet)}, or \textbf{Project \#4 (Wi-Fi CSI Cyber-Health)}.
    \item \textbf{Strategic Fit:} When university administrative deadlines (e.g., formal defense eligibility or degree conferral requirements) necessitate rapid peer-reviewed acceptance within $4\text{--}8$ weeks, these fully validated benchmark packages exceed standard Q1 empirical requirements and can be deployed rapidly with minimal friction.
\end{itemize}

\vspace{-4pt}
\section{Actionable Publication \& Defense Sequencing Strategy}
\begin{enumerate}
    \item \textbf{Phase 1 (Immediate Thesis Submission):} Submit \textbf{Proposition \#17 Version 2} to \textbf{Elsevier RESS}. The official Elsevier template package (\texttt{journal\_prop17\_elsevier\_v2/main.pdf}) is compiled, fully verified, and ready for supervisor sign-off.
    \item \textbf{Phase 2 (Master and Doctoral Defense Alignment):} Defend the M.Sc.\ thesis based on the comprehensive 111-page monograph (\texttt{thesis\_prop17\_integrated\_5scenarios\_v2/main.pdf}) and official Form No.~2 proposals (English and Persian versions, $42$ references each), citing the companion RESS submission and the seven comparative benchmark suites as supporting industrial proof of generalizability.
    \item \textbf{Phase 3 (Top-4 Systems Conference Execution):} Format \textbf{Project \#1} into the official two-column USENIX Security template (\texttt{same\_machine\_kernel\_ebpf\_benchmark\_papers/usenix/main.pdf}) and submit to the upcoming USENIX Security 2027 review cycle, backed by the portable \texttt{Sentinel-CPS-Qual v3.0} artifact package.
\end{enumerate}

\vspace{6pt}
\begin{tcolorbox}[colback=lightgray, colframe=primary, arc=1.5mm, boxrule=0.8pt, top=3pt, bottom=3pt, left=6pt, right=6pt]
\footnotesize
\textbf{Academic Inquiries \& Institutional Verification:} \\
\textbf{Kamran Saberifard} \textbar\ Faculty of Computer Engineering \& Information Technology \textbar\ \textbf{Mehr Astan University} \\
\textbf{Institutional Email:} \texttt{kamran.saberifard@stu.mehrastan.ac.ir} \quad\textbar\quad \textbf{Personal/Research:} \texttt{kamran.saberifard@aryorithm.com} $\bullet$ \texttt{kamisaberi@gmail.com} \\
\textbf{Research DOIs:} CERN/Zenodo \href{https://doi.org/10.5281/zenodo.23598779}{\texttt{10.5281/zenodo.23598779}} $\bullet$ SSRN \href{https://dx.doi.org/10.2139/ssrn.7753821}{\texttt{10.2139/ssrn.7753821}}
\end{tcolorbox}

\end{document}
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX_FILE.write_text(LATEX_SOURCE, encoding="utf-8")
    print(f"[OK] Generated standalone LaTeX file at: {TEX_FILE}")


if __name__ == "__main__":
    main()
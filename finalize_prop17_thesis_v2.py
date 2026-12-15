#!/usr/bin/env python3
"""
Finalizes thesis_prop17_integrated_5scenarios_v2/:
  1. Replaces stale label `tab:nasa_sota` -> `tab:real_meta_hw` in ch08_industrial_deployment_and_safety_case.tex
  2. Expands Appendix PRISMA matrix (19 foundational anchors + 36 newly integrated Q1 domain studies = 55)
     inside chapters/appendix.tex while preserving label `tab:app_prisma24` and leaving v1 untouched.
"""

from pathlib import Path

THESIS_V2 = Path("/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/thesis_prop17_integrated_5scenarios_v2")
CH08 = THESIS_V2 / "chapters/ch08_industrial_deployment_and_safety_case.tex"
APPX = THESIS_V2 / "chapters/appendix.tex"

NEW_APPX_PRISMA = r"""\section{PRISMA~2020 55-Study Literature Extraction Matrix}
\label{app:prisma_matrix}
\Cref{tab:app_prisma24,tab:app_prisma36} catalog all $55$ core peer-reviewed studies and technical baselines synthesized during the PRISMA~2020 screening process in \cref{sec:prisma}, partitioned into $19$ foundational theoretical/methodological anchors (\cref{tab:app_prisma24}) and $36$ domain-specific Q1 studies spanning control theory, ICS security, PHM/survival, and Li-ion thermal runaway (\cref{tab:app_prisma36}).

\begin{table}[htbp]
\centering
\caption{Foundational theoretical, statistical, and methodological anchors ($19$ core studies) in the PRISMA~2020 corpus.}
\label{tab:app_prisma24}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}llllp{5.5cm}@{}}
\toprule
\textbf{Study / Reference} & \textbf{Domain} & \textbf{Method} & \textbf{Censoring} & \textbf{Identified Gap Addressed by Prop~17} \\ \midrule
Ames et al.\ (2017) \cite{ames2017cbf} & Control & CBF-QP & No & Reactive instantaneous boundary; no $\text{TTB}$ look-ahead \\
Nagumo (1942) \cite{nagumo1942uber} & Math/ODE & Tangent Cone & No & Continuous-time invariance without ML precursors \\
Cox (1972) \cite{cox1972regression} & Survival & CoxPH & Yes & Log-linear hazard fails under $I^2 R$ \& Arrhenius \\
Harrell et al.\ (1982) \cite{harrell1982evaluating} & Survival & C-Index & Yes & Evaluation metric; no predictive architecture \\
Graf et al.\ (1999) \cite{graf1999assessment} & Survival & IBS & Yes & Calibration metric; no conformal bounds \\
Katzman et al.\ (2018) \cite{katzman2018deepsurv} & Survival & DeepSurv MLP & Yes & Single-step input; misses thermal lag \\
Lee et al.\ (2018) \cite{lee2018deephit} & Survival & DeepHit PMF & Yes & Discrete bins without physics skip or CBF loop \\
Romano et al.\ (2019) \cite{romano2019conformalized} & Uncertainty & CQR & No & Not coupled to right-censored survival or CBFs \\
Bai et al.\ (2018) \cite{bai2018tcn} & Sequence & Causal TCN & No & Point forecasting without survival hinge \\
Nie et al.\ (2023) \cite{nie2023patchtst} & Sequence & PatchTST & No & Quadratic attention cost; uncalibrated \\
Gu \& Dao (2023) \cite{gu2023mamba} & Sequence & Selective SSM & No & Strong on long horizons; lacks CQR safety gate \\
Saha \& Goebel (2007) \cite{saha2007nasa} & BESS & NASA PCoE Data & No & Benchmark dataset; no cyber-attack regimes \\
Feng et al.\ (2018) \cite{feng2018thermal} & BESS & Thermal ODEs & No & Physical modeling without real-time XDP defense \\
Falliere et al.\ (2011) \cite{falliere2011w32stuxnet} & ICS & Stuxnet Analysis & No & Forensic dossier; no automated mitigation \\
Shin et al.\ (2020) \cite{shin2020hai} & ICS & HAI HIL Dataset & No & Anomaly labels without $\text{TTB}$ countdown \\
Saberifard (2026) \cite{saberifard2026sentinel} & CPS/XDR & Sentinel Stack & No & Sub-$30\,\text{ns}$ CBFs; lacked survival look-ahead \\
Hevner et al.\ (2004) \cite{hevner2004design} & Method & DSRM & N/A & Research framework adapted for CPS engineering \\
Studer et al.\ (2021) \cite{studer2021crispmlq} & Method & CRISP-ML(Q) & N/A & Quality assurance lifecycle for ML models \\
Page et al.\ (2021) \cite{page2021prisma} & Method & PRISMA~2020 & N/A & Systematic review reporting protocol \\
\bottomrule
\end{tabular}
}
\end{table}

\begin{table}[htbp]
\centering
\caption{Domain-specific Q1 studies ($36$ additional primary studies across Streams 1--4) completing the $55$-study PRISMA~2020 corpus.}
\label{tab:app_prisma36}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}llllp{5.5cm}@{}}
\toprule
\textbf{Study / Reference} & \textbf{Stream} & \textbf{Method} & \textbf{Censoring} & \textbf{Identified Gap Addressed by Prop~17} \\ \midrule
Tanwani \& Yufereva (2020) \cite{tanwani2020automatica} & Control & Suboptimal Filter Bounds & No & Estimation bounds without predictive TTB clamping \\
Clark (2021) \cite{clark2021automatica} & Control & Stochastic CBF & No & Reactive barrier at $h \to 0$; high switching jerk \\
Saoud et al.\ (2021) \cite{saoud2021automatica} & Control & Assume-Guarantee & No & Compositional contracts without ML drift look-ahead \\
Chen et al.\ (2026) \cite{chen2026automatica} & Control & CBF Equilibria Invariance & No & Stability decoupling without adversarial countdown \\
Yu et al.\ (2024) \cite{yu2024sysconle} & Control & Markov FT Observers & No & Fault state estimation without conformalized TTB \\
Alanazi et al.\ (2023) \cite{alanazi2023scada} & ICS Sec. & SCADA Attack Survey & No & Taxonomy of attack surfaces; no closed-loop guard \\
Kravchik et al.\ (2022) \cite{kravchik2022poisoning} & ICS Sec. & ICS Poisoning Eval. & No & Shows drift vulnerability; lacks physics-skip CBF \\
Katzef et al.\ (2022) \cite{katzef2022arcontrol} & ICS Sec. & Decentralized GAN & No & Anomaly scoring without ms-to-breach horizon \\
Evangelou \& Adams (2020) \cite{evangelou2020cose} & ICS Sec. & Statistical Cyber IDS & No & Offline alert triage; uncoupled from actuator ODEs \\
Liu et al.\ (2021) \cite{liu2021cose} & ICS Sec. & Bayesian Security Game & No & Static risk quantification; no sub-ms control \\
Tang et al.\ (2023) \cite{tang2023cose} & ICS Sec. & Interpretable GRU IDS & No & Scalar anomaly output; lacks conformal coverage \\
Cen et al.\ (2024) \cite{cen2024cose} & ICS Sec. & Zero-Shot Detection & No & File/endpoint focus; no physical barrier dynamics \\
Aldweesh et al.\ (2020) \cite{aldweesh2020kbs} & ICS Sec. & Deep IDS Survey & No & Catalogs binary classifiers without physical TTB \\
Adiban et al.\ (2023) \cite{adiban2023neucom} & ICS Sec. & Multi-Generator GAN & No & Detection-only without graded CBF actuation \\
Deng et al.\ (2023) \cite{deng2023apm} & PHM/RUL & Physics-Informed PHM & Partial & Cycle-level prognostics; not $10\,\text{ms}$ PLC control \\
S{\'a}nchez \& Costa (2025) \cite{sanchez2025eaai} & PHM/RUL & Freq.-Domain ESN & No & Data imputation without right-censored survival \\
Xia et al.\ (2021) \cite{xia2021ress} & PHM/RUL & Opportunistic Maint. & Partial & Coarse maintenance scheduling; no real-time trip \\
Lee \& Mitici (2022) \cite{lee2022ress} & PHM/RUL & GP Adaptive Sampling & No & Aircraft maintenance planning; non-adversarial \\
Zhang et al.\ (2022) \cite{zhang2022ress} & PHM/RUL & Wind LSTM-SDAE & No & Turbine diagnosis without conformal safety bounds \\
Li et al.\ (2023) \cite{li2023ress} & PHM/RUL & Knowledge-Fused RUL & No & Engine cycle prediction; not $<15\,\mu\text{s}$ edge inference \\
Lee \& Mitici (2023) \cite{lee2023ress} & PHM/RUL & DRL Probabilistic Maint. & Partial & Macro-scale scheduling; no jerk-mitigated CBF \\
Mitici \& de Pater (2023) \cite{mitici2023ress} & PHM/RUL & Multi-Comp. Prob. RUL & Partial & Component replacement horizon vs.\ ms-level safety \\
Cheng et al.\ (2023) \cite{cheng2023ress} & PHM/RUL & Dynamic Transfer RUL & No & Degradation transfer without CQR survival hinge \\
Teixeira et al.\ (2024) \cite{teixeira2024ress} & PHM/RUL & Incremental Reliability & No & Parameter updating without adversarial guard \\
Cuesta et al.\ (2025) \cite{cuesta2025ress} & PHM/RUL & Wind PHM Review & No & Survey of cycle-scale PHM; lacks inline CBFs \\
S{\'a}nchez et al.\ (2025) \cite{sanchez2025ress} & PHM/RUL & Phys.-Informed ESN & No & Scarcity modeling without censoring-aware TTB \\
Chan et al.\ (2026) \cite{chan2026ress} & PHM/RUL & Foundation Distill. RUL & No & Capacity fade vs.\ millisecond cyber-thermal trips \\
Chen et al.\ (2023) \cite{chen2023mssp} & PHM/RUL & Transfer Bearing RUL & No & Bearing degradation review without CBF actuation \\
Romano et al.\ (2020) \cite{romano2020adaptive} & Uncertainty & Adaptive Conformal & No & Classification coverage; lacks survival censoring \\
Qin et al.\ (2021) \cite{qin2021thermal} & BESS & Thermal/Venting Abuse & No & Experimental runaway characterization; no cyber guard \\
Chen et al.\ (2021) \cite{chen2021apenergy} & BESS & Thermal Resistance Net & No & Passive thermal network without active mitigation \\
Ren et al.\ (2021) \cite{ren2021ensm} & BESS & Internal Short-Circuit & No & Mechanistic abuse model; no real-time TTB guard \\
Zhao et al.\ (2022) \cite{zhao2022est} & BESS & BLS-LSTM Capacity/RUL & No & Long-term capacity forecast; no contactor jerk cut \\
Zhang et al.\ (2025) \cite{zhang2025est} & BESS & Low-Temp Hotspot Ign. & No & Hotspot physics without conformalized interception \\
Seger et al.\ (2022) \cite{seger2022jpowsour} & BESS & Second-Life Ageing & No & Pack ageing uncertainty; not real-time PLC control \\
Xu et al.\ (2024) \cite{xu2024psep} & BESS & NCM622 Propagation & No & Gas/propagation physics without eBPF/CBF defense \\
\bottomrule
\end{tabular}
}
\end{table}"""


def main() -> None:
    # 1. Fix stale label in ch08
    ch08_txt = CH08.read_text(encoding="utf-8")
    if "tab:nasa_sota" not in ch08_txt:
        raise RuntimeError("Expected tab:nasa_sota not found in ch08")
    ch08_txt = ch08_txt.replace("tab:nasa_sota", "tab:real_meta_hw")
    CH08.write_text(ch08_txt, encoding="utf-8")
    print(f"[OK] Updated tab:nasa_sota -> tab:real_meta_hw in {CH08}")

    # 2. Expand PRISMA matrix in appendix.tex (24 -> 55 studies)
    appx_txt = APPX.read_text(encoding="utf-8")
    start_marker = r"\section{PRISMA~2020 24-Study Literature Extraction Matrix}"
    end_marker = r"\end{table}"
    s_idx = appx_txt.find(start_marker)
    if s_idx == -1:
        raise RuntimeError("Expected PRISMA section marker not found in appendix.tex")
    e_idx = appx_txt.find(end_marker, s_idx)
    if e_idx == -1:
        raise RuntimeError("Expected \\end{table} not found in appendix.tex")
    e_idx += len(end_marker)
    APPX.write_text(appx_txt[:s_idx] + NEW_APPX_PRISMA + appx_txt[e_idx:], encoding="utf-8")
    print(f"[OK] Upgraded PRISMA 2020 extraction matrix to 55 studies in {APPX}")


if __name__ == "__main__":
    main()
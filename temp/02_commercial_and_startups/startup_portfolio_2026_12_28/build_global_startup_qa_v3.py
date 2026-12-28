#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_global_startup_qa_v3.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Expands global_startup_committee_qa_and_requirements.{tex,pdf,md} to v3:
#   * Part I  : 18-Jurisdiction Matrix + 55 Country & KYC Q&As (from v2)
#   * Part II : 19-Title Global Jurisdiction-Fit Matrix
#   * Part III: 19 x 6 = 114 Startup-Specific Committee Q&As (169 total Q&As)
# Pure black-and-white article PDF + single Markdown, 0.0pt overfull, 0 blanks.
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
sys.path.insert(0, str(OUT_DIR))

import build_global_startup_qa_v2 as v2  # noqa: E402
import build_all_19_full_business_plans as bp  # noqa: E402

OUT_TEX = OUT_DIR / "global_startup_committee_qa_and_requirements.tex"
OUT_PDF = OUT_DIR / "global_startup_committee_qa_and_requirements.pdf"
OUT_MD = OUT_DIR / "global_startup_committee_qa_and_requirements.md"

COUNTRY_FIT: dict[int, tuple[str, str]] = {
    1: ("Estonia (OÜ), Netherlands (w/ RVO facilitator), France (French Tech), Portugal, Spain, DE (C-Corp + O-1A), NATO DIANA", "Finland (solo blocked), Canada SUV (paused Jun 2026), Japan (JPY 30M Year-2)"),
    2: ("Estonia, Netherlands (YES!Delft/HSD), France, Germany (§21), NATO DIANA", "Finland (solo blocked), Sweden (64-wk wait), Japan"),
    3: ("Netherlands (HSD), France, Germany, UK, UAE (Hub71 / Golden Visa), NATO DIANA", "Finland (solo), Sweden, Canada SUV (paused)"),
    4: ("Netherlands (WaterCampus/HSD), Germany (Mittelstand), Portugal, Spain, Estonia", "Finland (solo), Japan (JPY 30M), Canada SUV (paused)"),
    5: ("Attach ONLY inside Aryorithm to ESA BIC / NATO DIANA / Australia NIV (defence/space) grants", "Any standalone founder startup visa (18-36 mo. aerospace cycle)"),
    6: ("Attach inside Aryorithm to EU/US/SG/KR telecom/SmartNIC OEM NRE deals", "Any standalone founder startup visa (carrier RFP lag)"),
    7: ("Attach inside Aryorithm to DE/AT/JP/KR automotive & robotics OEM NRE or ProtoProof CAN-FD", "Standalone pre-revenue consumer/SMB visas (ISO 26262/10218 liability)"),
    8: ("Route RTSP/GVCP audits to ProtoProof; route privacy to WaveCare; bundle inside Aryorithm", "Any standalone startup visa (fragmented vertical SKUs)"),
    9: ("Open CC-BY-4.0 repository (Zenodo/SSRN); Data in Brief / Scientific Data", "ALL commercial startup visas (EUR 0 open dataset - NOT a company)"),
    10: ("Estonia (OÜ), Portugal (StartUP), Spain (ENISA), Germany (Mittelstand), UK, South Korea (OASIS)", "Finland (solo blocked), Canada SUV (paused)"),
    11: ("Bundle inside Aryorithm (EE/NL/FR/DE/DIANA); spin out only if >=3 fleet buyers pull", "Standalone UK/SG/DE visas today (crowded Cilium/TuxCare market)"),
    12: ("UK (Innovator Founder), France (Station F), US (DE C-Corp + O-1A), Singapore, South Korea", "Slow heavy-industry-only routes; Finland (if solo)"),
    13: ("Bundle inside ProtoProof (EE/PT/ES/DE/KR OASIS IP) first; spin out after >=5 recurring teams", "Standalone heavy-capital visas (AT EUR 30k / IT EUR 50k / JP JPY 30M)"),
    14: ("Activate in PT, NL, UK, or EU AAL/Horizon ONLY with signed elder-care facility LOI", "Solo founder security pitches (completely different healthcare buyer)"),
    15: ("NATO DIANA / ESA BIC / Australia NIV critical-tech grant appendix under Aryorithm", "Any standalone startup registration (export-control & HW barrier)"),
    16: ("OEM licensing appendix under Aryorithm (SG/KR/DE/US SmartNIC partners)", "Any standalone startup registration"),
    17: ("Elsevier RESS / DE & AT university robotics HIL consortium grants under Aryorithm", "Any standalone startup registration (physical injury liability)"),
    18: ("EU Horizon / insurer advisory work-packages under Aryorithm", "VC pitches & startup visas (consulting/grant unit, not scalable SaaS)"),
    19: ("Academic papers, patent disclosures & national-lab R&D grants ONLY", "ALL commercial startup visas & VC pitches (TRL 2-4 research backlog)"),
}


def build_entity_qas(e: dict[str, Any]) -> list[tuple[str, str, str]]:
    eid = e["id"]
    short = e["name"].split("(")[0].strip()
    best_c, avoid_c = COUNTRY_FIT[eid]
    k = e["model_kind"]

    if k in ("parent", "product"):
        q4_q = "Why won't incumbent OT/EDR vendors or slow utility sales crush an early team?"
        q4_a = f"We avoid direct head-to-head replacement on Day 1: every pilot starts passive/read-only under mutual NDA (zero plant risk), while ProtoProof generates fast Day-14 OEM cash flow alongside longer {short} utility cycles."
    elif k == "protoproof":
        q4_q = "Why won't OEMs just run raw Clang libFuzzer themselves or buy Defensics?"
        q4_a = "Generic fuzzing stalls behind OT magic headers (our custom dictionary unlocked +91.0% edge coverage on ics-guard) and misses integration bugs like AppArmor/dlclose(). Fixed EUR 1.5K-3.5K turnaround beats expensive Defensics licenses."
    elif k == "boundai":
        q4_q = "Why won't OpenAI, Lakera, or ProtectAI make a physical guardrail redundant?"
        q4_a = "Text classifiers run in 40+ ms and miss unit-confusion and physical-state transients. BoundAI clamps tool calls deterministically in 87.37 us (471x faster than ProtectAI DeBERTa) with 0.00% UPAR across R1-R6."
    elif k == "cond":
        q4_q = "Why is this marked CONDITIONAL rather than ready for standalone incorporation today?"
        q4_a = f"{e['risks'][0][2]}. Launching initially as a bundled capability or upsell inside Aryorithm/ProtoProof eliminates standalone CAC until >=3-5 paying design partners confirm independent pull."
    elif k == "oem":
        q4_q = "Why should a committee NOT treat this as an independent venture-backed startup?"
        q4_a = f"Because {e['blocker']} and {e['risks'][0][2]}. Keeping it inside Aryorithm for NRE/OEM royalties and dual-use grants protects capital efficiency and founder focus."
    else:
        q4_q = "Why is this explicitly marked NO (Not a Startup), and why include it here?"
        q4_a = f"{e['risks'][0][2]}. Committees reject disguised non-commercial assets; presenting it honestly as an open credibility/grant/research asset inside Aryorithm strengthens overall diligence trust."

    return [
        (f"T{eid}.1", f"Plain-English 2-sentence pitch for {short} (non-technical panel):", f"{e['tagline']}. Specifically, {e['problem'].split('.')[0].strip()}—and {short} addresses this via {e['arch'].split(';')[0].strip()}."),
        (f"T{eid}.2", f"What verified proof separates {short} from idea-stage slides?", f"Primary: {e['proof1']} Secondary: {e['proof2']}"),
        (f"T{eid}.3", f"Which countries fit {short} best—and which should we avoid?", f"Best Fit: {best_c}. Avoid / Hold: {avoid_c}."),
        (f"T{eid}.4", q4_q, q4_a),
        (f"T{eid}.5", f"What is the realistic revenue model and first 90-day milestone?", f"Pricing/Model: {'; '.join(f'{p[0]} ({p[1]})' for p in e['pricing'][:3])}. 90-Day Gate: {e['roadmap'][0][1]} -> Exit: {e['roadmap'][0][2]}."),
        (f"T{eid}.6", f"What are the honest engineering/legal boundaries for {short}?", f"Verdict: {e['verdict']}. Primary boundary: {e['risks'][0][2]} (mitigation: {e['risks'][0][3]}). Local VMware excludes physical TPM 2.0, DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, and L4 provers."),
    ]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    te = v2.tex_esc

    md_lines = [
        "# Global Startup Registration, Committee & Due-Diligence Q&A Bank (v3: 18 Jurisdictions x All 19 Titles)",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Coverage:** 18 Global Jurisdictions + All 19 Ecosystem Startup / Asset Titles  ",
        "**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0`",
        "",
        "> **Operational & Honesty Disclaimer:** This compendium provides operational, technical, and committee-interview preparation—NOT formal legal, tax, or immigration advice. Verify 2026/2027 statutory fees, export controls, and permit rules with qualified counsel. Titles marked `NO` (`#5-#9`, `#15-#19`) are explicitly candidly positioned as SKUs, open assets, consulting arms, or research IP—not standalone visa companies.",
        "",
        "## Part I. 2026 Global Jurisdiction & Program Comparison Matrix (19 Rows)",
        "",
        "| Jurisdiction / Program | 2026 Status | Core Committee / Gate Rule | Key Capital / Fee Benchmarks | Strategic Fit Note |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for row in v2.COUNTRY_SUMMARY:
        md_lines.append("| " + " | ".join(row) + " |")
    md_lines.extend(["", "---", ""])

    tex_parts = [
        r"""\documentclass[10pt,letterpaper]{article}
\usepackage[top=0.55in,bottom=0.54in,left=0.54in,right=0.54in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2.6pt}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{7pt}
\renewcommand{\arraystretch}{1.13}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[4pt]
\large Global Startup Committee, Visa \& Due-Diligence Q\&A Bank (v3)\\[2pt]
\normalsize\normalfont 18 Global Jurisdictions $\cdot$ All 19 Ecosystem Startup \& Asset Titles $\cdot$ 169 Structured Q\&As}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Operational \& Honesty Disclaimer.} This single pure black-and-white compendium compiles \textbf{55 global/country committee Q\&As} across \textbf{18 jurisdictions/programs} plus \textbf{114 title-specific Q\&As} across \textbf{all 19 ecosystem titles} (\textbf{169 Q\&As total}). It provides operational and interview preparation---not formal legal, tax, or immigration advice. All metrics honor verified local December 2026 baselines (pre-revenue today; no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 solvers locally). Titles marked \textbf{NO} (\nolinkurl{#5--#9}, \nolinkurl{#15--#19}) are candidly framed as internal SKUs, open assets, consulting units, or research IP rather than standalone visa companies.

\section*{Part I. 2026 Global Jurisdiction \& Program Comparison Matrix}
{\footnotesize
\begin{longtable}{@{}L{2.9cm} L{1.9cm} L{3.9cm} L{3.7cm} L{3.7cm}@{}}
\toprule
\textbf{Jurisdiction / Program} & \textbf{2026 Status} & \textbf{Core Committee / Gate} & \textbf{Capital / Fee Benchmarks} & \textbf{Strategic Fit Note} \\
\midrule
\endhead
\bottomrule
\endfoot
"""
    ]
    for row in v2.COUNTRY_SUMMARY:
        tex_parts.append(" & ".join(te(c) for c in row) + " \\\\\n")
    tex_parts.append(r"""\end{longtable}}
\clearpage
\tableofcontents
\clearpage
""")

    total_q = 0
    # Part I: 10 Global & Country Sections from v2 (55 Q&As)
    for sec_title, sec_desc, qas in v2.SECTIONS:
        total_q += len(qas)
        md_lines.extend([f"## {sec_title}", f"*{sec_desc}*", "", "| ID | Potential Committee / Buyer / KYC Question | Tailored, Honest Evidence-Backed Answer |", "| :---: | :--- | :--- |"])
        for qid, qtxt, atxt in qas:
            md_lines.append(f"| {qid} | {qtxt} | {atxt} |")
        md_lines.extend(["", "---", ""])

        tex_parts.append(f"\\section{{{te(sec_title)}}}\n{{\\small\\emph{{{te(sec_desc)}}}}}\n")
        tex_parts.append(
            "{\\footnotesize\\begin{longtable}{@{}L{1.65cm} L{4.7cm} L{10.0cm}@{}}\\toprule\n"
            "\\textbf{ID} & \\textbf{Potential Question} & \\textbf{Tailored, Honest Evidence-Backed Answer} \\\\\\midrule\\endhead\\bottomrule\\endfoot\n"
        )
        for qid, qtxt, atxt in qas:
            tex_parts.append(f"{te(qid)} & \\textbf{{{te(qtxt)}}} & {te(atxt)} \\\\\n\\addlinespace[2pt]\n")
        tex_parts.append("\\end{longtable}}\n\\clearpage\n")

    # Part II: 19-Title Global Jurisdiction Fit Matrix
    md_lines.extend([
        "## Part II. All 19 Startup & Asset Titles: Global Country-Fit Matrix",
        "",
        "| # | Title / Brand | Tier | Standalone? | Best-Fit Countries / Programs | Avoid / Hold |",
        "| :---: | :--- | :---: | :--- | :--- | :--- |",
    ])
    tex_parts.append("\\section{Part II. All 19 Startup \\& Asset Titles: Global Country-Fit Matrix}\n")
    tex_parts.append(
        "{\\footnotesize\\begin{longtable}{@{}L{0.55cm} L{3.6cm} L{1.15cm} L{2.4cm} L{4.8cm} L{3.8cm}@{}}\\toprule\n"
        "\\textbf{\\#} & \\textbf{Title / Brand} & \\textbf{Tier} & \\textbf{Standalone?} & \\textbf{Best-Fit Countries / Programs} & \\textbf{Avoid / Hold} \\\\\\midrule\\endhead\\bottomrule\\endfoot\n"
    )
    for e in bp.ENTITIES:
        bc, ac = COUNTRY_FIT[e["id"]]
        md_lines.append(f"| {e['id']} | {e['name']} | {e['tier']} | {e['verdict']} | {bc} | {ac} |")
        tex_parts.append(
            f"{e['id']} & {te(e['name'])} & {te(e['tier'])} & {te(e['verdict'])} & {te(bc)} & {te(ac)} \\\\\n\\addlinespace[2pt]\n"
        )
    md_lines.extend(["", "---", ""])
    tex_parts.append("\\end{longtable}}\n\\clearpage\n")

    # Part III: Dedicated 6-Question Playbooks for ALL 19 Titles (114 Q&As)
    md_lines.extend(["## Part III. Dedicated Committee & Visa Q&A Playbooks for All 19 Titles (114 Q&As)", ""])
    tex_parts.append("\\section{Part III. Dedicated Q\\&A Playbooks for All 19 Startup \\& Asset Titles}\n")

    for e in bp.ENTITIES:
        qas = build_entity_qas(e)
        total_q += len(qas)
        md_lines.extend([
            f"### Title #{e['id']}: {e['name']} ({e['tier']} | {e['verdict']})",
            "",
            "| ID | Committee / Investor / Visa Question | Tailored, Honest Evidence-Backed Answer |",
            "| :---: | :--- | :--- |",
        ])
        for qid, qtxt, atxt in qas:
            md_lines.append(f"| {qid} | {qtxt} | {atxt} |")
        md_lines.extend(["", "---", ""])

        tex_parts.append(
            f"\\subsection{{Title \\#{e['id']}: {te(e['name'])}}}\n"
            f"{{\\footnotesize\\textbf{{Tier:}} {te(e['tier'])} $\\cdot$ \\textbf{{Standalone Verdict:}} {te(e['verdict'])}}}\n"
        )
        tex_parts.append(
            "{\\footnotesize\\begin{longtable}{@{}L{1.35cm} L{4.8cm} L{10.2cm}@{}}\\toprule\n"
            "\\textbf{ID} & \\textbf{Potential Question} & \\textbf{Tailored, Honest Evidence-Backed Answer} \\\\\\midrule\\endhead\\bottomrule\\endfoot\n"
        )
        for qid, qtxt, atxt in qas:
            tex_parts.append(f"{te(qid)} & \\textbf{{{te(qtxt)}}} & {te(atxt)} \\\\\n\\addlinespace[2pt]\n")
        tex_parts.append("\\end{longtable}}\n")
        if e["id"] % 2 == 0:
            tex_parts.append("\\clearpage\n")

    tex_parts.append("\\end{document}\n")
    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    OUT_TEX.write_text("".join(tex_parts), encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = OUT_PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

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
        for idx, ch in enumerate(pt.stdout.split("\f")[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)
        for i in range(1, 20):
            if f"Title #{i}:" not in pt.stdout:
                missing.append(f"Title #{i}")

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks and not missing
    print(
        f"=== GLOBAL STARTUP Q&A COMPENDIUM v3 (18 JURISDICTIONS x 19 TITLES): [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
        f"questions={total_q} pages={pages} pdf={kb:.1f}KB md={md_kb:.1f}KB "
        f"overfull>10pt={len(ov)} (max={max(ov) if ov else 0.0:.1f}pt) errs={len(errs)} blanks={blanks} missing={missing} ==="
    )
    if errs:
        print("    ERRS:", errs[:5])
    print(f"    PDF: {OUT_PDF}")
    print(f"    MD : {OUT_MD}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
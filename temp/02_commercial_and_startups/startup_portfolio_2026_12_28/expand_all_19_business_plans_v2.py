#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/expand_all_19_business_plans_v2.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Expands all 19 Business Plans from v1 (64 pp.) to v2 (~125-145 pp.) inside
# ONE pure black-and-white paper-grade PDF AND ONE Markdown file by importing
# the verified v1 knowledge base and appending substantive Sections 15-20:
#   15. 12-Month Year-1 Monthly Cash-Flow Schedule (exact reconciliation)
#   16. 3-Year Unit-Economics & Pricing Sensitivity Matrix (3x3 = 9 cells)
#   17. Buyer-Objection Handling & Due-Diligence Q&A Table (6 objections)
#   18. Technical Integration, NDA & Pilot-Acceptance Checklist (10 gates)
#   19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds
#   20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda
# Leaves the 64-page v1 PDF/MD untouched.
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
sys.path.insert(0, str(ROOT))
import build_all_19_full_business_plans as v1  # noqa: E402

OUT_TEX = ROOT / "all_19_full_business_plans_v2_2026_12_28.tex"
OUT_PDF = ROOT / "all_19_full_business_plans_v2_2026_12_28.pdf"
OUT_MD = ROOT / "all_19_full_business_plans_v2_2026_12_28.md"

# Weights sum strictly to 1.00 so sum(M1..M12) reconciles to Y1 Base verbatim
MONTHLY_WEIGHTS = [0.00, 0.00, 0.02, 0.03, 0.05, 0.07, 0.09, 0.11, 0.13, 0.15, 0.17, 0.18]


def monthly_cashflow(e: dict[str, Any]) -> list[tuple[str, int, int, int, int, int, int]]:
    y1_rev = int(e["rev_base"][0])
    y1_opex = int(e["y1_opex"])
    cogs_r = float(e["cogs_pct"])
    # Distribute revenue with exact residual placed on M12
    revs = [int(round(y1_rev * w)) for w in MONTHLY_WEIGHTS]
    revs[-1] += y1_rev - sum(revs)
    # Slightly front-load setup OpEx in M1-M2? Keep uniform clean monthly burn (exact residual M12)
    opex_m = y1_opex // 12
    opexs = [opex_m] * 12
    opexs[-1] += y1_opex - sum(opexs)
    rows = []
    cum = 0
    for i in range(12):
        r = revs[i]
        c = int(round(r * cogs_r))
        gp = r - c
        o = opexs[i]
        net = gp - o
        cum += net
        rows.append((f"M{i+1:02d}", r, c, gp, o, net, cum))
    return rows


def sensitivity_3x3(e: dict[str, Any]) -> list[tuple[str, str, int, int, int, int]]:
    y3_rev_base = int(e["rev_base"][2])
    y3_opex = int(e["y3_opex"])
    cogs_r = float(e["cogs_pct"])
    out = []
    for p_lbl, pm in [("Price -30%", 0.70), ("Price Base", 1.00), ("Price +30%", 1.30)]:
        for v_lbl, vm in [("Vol -25%", 0.75), ("Vol Base", 1.00), ("Vol +25%", 1.25)]:
            rev = int(round(y3_rev_base * pm * vm))
            cogs = int(round(rev * cogs_r))
            gp = rev - cogs
            ebit = gp - y3_opex
            out.append((p_lbl, v_lbl, rev, gp, y3_opex, ebit))
    return out


def objections_for(e: dict[str, Any]) -> list[tuple[str, str]]:
    k = e["model_kind"]
    if k == "protoproof":
        return [
            ("We already run unit tests and basic ASan.", "Unit tests validate expected paths; dictionary-guided libFuzzer explores malformed length lies and teardown paths (e.g., our +91.0% edge jump on ics-guard and real dlclose() SIGSEGV)."),
            ("Can we share proprietary firmware C code safely?", "Yes. Engagements run under mutual NDA inside isolated offline containers, with written post-handoff purge—or via a customer-side Docker runner you control."),
            ("Does this replace accredited IEC 62443 / CRA certification?", "No. We state honestly that ProtoProof delivers reproducible L2/L3 dynamic pre-audit evidence to accelerate internal QA and external Notified Body review."),
            ("Our targets are ARM64 / bare-metal MCUs, not x86_64.", "We compile portable C/C++ harnesses on x86_64 first and support QEMU/cross-toolchain runners when you supply the target SDK."),
            ("Why fixed fee instead of Defensics / Mayhem licenses?", "Fixed EUR 1.5K-3.5K packs remove annual seat lock-in and deliver immediate CTest regression targets + differential TShark/Zeek/Suricata reports in 5-14 days."),
            ("What if zero crashes are found?", "A clean sanitizer-verified ledger showing millions of executions, edge-coverage growth, dictionary ablation, and differential PCAP behavior is itself high-value compliance evidence."),
        ]
    if k == "boundai":
        return [
            ("We already use Lakera / ProtectAI / OpenAI moderation.", "Those focus on NLP toxicity/jailbreaks and run in tens of ms. BoundAI adds sub-100 us deterministic physical-unit and state-dependent CBF clamping (87.37 us vs. 41.2 ms DeBERTa)."),
            ("How do you handle novel multi-turn prompt injections?", "Deterministic CBF bounds enforce h(x) >= 0 regardless of how the prompt bypassed text classifiers—giving 0.00% UPAR across tested regimes R1-R6."),
            ("Will an extra proxy break our agent latency budget?", "87.37 us adds <0.1 ms—imperceptible next to 500-2,000 ms LLM token generation."),
            ("Do prompts leave our air-gapped VPC?", "No. The C++20/ONNX sidecar executes locally with zero external API calls."),
            ("Why are current benchmarks only 6 regimes?", "We disclose that honestly; Q2 design-partner work expands live multi-model enterprise MCP red-teaming."),
            ("Who writes the physical safety bounds?", "We ship SI-unit and common industrial templates; your domain engineer approves every hard operational limit before enforcement."),
        ]
    if k in ("parent", "product"):
        return [
            ("We cannot put an inline blocker in front of a live PLC/server.", "Every pilot starts strictly read-only/passive via TAP/SPAN ports or dry-run audit mode—zero inline interception until you authorize promotion."),
            ("We already deployed Claroty / Nozomi / Splunk / Falco.", "We complement discovery and cloud/async tools by closing the deterministic inline physics gap (547.5 ns vs. Suricata 16.67% / Zeek 0%) and synchronous W+X gap (0.0% vs. 100% survival)."),
            ("Is your company too early / pre-revenue?", "Yes, we disclose pre-revenue status plainly. Our 92 active CTests, 134.60M fuzz runs, 100 real-dataset ONNX models, and 70 compiled PDFs de-risk the technology far beyond typical MVPs."),
            ("What about physical TPM 2.0 / DPU hardware?", "The interface is hardware-ready and Ed25519 VM-attested today; physical TPM 2.0 and SmartNIC benchmarks are scoped explicitly for pilot hardware."),
            ("Does the offline SLM require expensive GPUs?", "No. INF-03 Qwen2.5-1.5B INT4 loads in 1.45 s and runs CPU-only (~8.8 tok/s) for concise triage inside air-gapped VLANs; GPU is optional for heavier RAG."),
            ("What if an ML model is attacked via FGSM/PGD?", "We measured PGD-10 degradation openly (e.g., P31: 0.569 -> 0.306). Deterministic L2 CBFs stay strictly beneath L3 ML so neural evasion cannot breach physical limits."),
        ]
    if k == "oem":
        return [
            ("Why not launch this as a standalone venture startup?", "Long 12-36 month certification/procurement cycles and physical-hardware liability make OEM licensing inside Aryorithm far more capital-efficient."),
            ("Who owns DO-178C / ISO 26262 / carrier certification?", "The OEM partner retains system certification; we supply fuzz-hardened C++20 reference code, unit tests, and pre-audit verification artifacts."),
            ("Has this run on our exact target silicon/hardware?", "Local benchmarks ran on x86_64 Linux 7.0+ VMware guest; ARM64/RTOS/SmartNIC ports execute strictly under funded NRE."),
            ("How do you protect against memory corruption in the SDK?", "Zero-heap hot-path design paired with tens of millions of live Clang 21 libFuzzer+ASan+UBSan runs and zero findings."),
            ("What licensing structure do you offer?", "One-time NRE integration fee covering porting/interoperability plus modest per-unit or per-appliance production royalties."),
            ("How can we test quality before signing NRE?", "Start with a 5-14 day ProtoProof parser audit against your existing protocol stack."),
        ]
    if k == "cond":
        return [
            ("Why is this marked CONDITIONAL instead of YES?", "Because standalone customer budgets or buyer channels are less proven today than Aryorithm OT/SOC, ProtoProof, or BoundAI—bundling lowers CAC."),
            ("What concrete trigger unlocks a standalone spinout?", "At least 3-5 paying pilots/LOIs or a dedicated partner/grant funding independent productization."),
            ("Can we still pilot this capability today?", "Yes—bundled inside Aryorithm (.spkg), ProtoProof (CalibEdge), or partner-sponsored facility testing (WaveCare)."),
            ("What technical gaps remain?", "Explicitly documented in Section 14 (e.g., multi-kernel CO-RE matrix, automated CSV/UI connectors, or physical multi-room RF trials)."),
            ("Does it use real public datasets or synthetic waves?", "Verified real public corpora (HAI, BATADAL, OPSSAT-AD, BETH, Loghub, Zenodo WiFi CSI); proxy models are tagged honestly."),
            ("How is licensing structured during validation?", "Simple fixed-fee pilot or add-on module under Aryorithm's existing entity—zero multi-company friction."),
        ]
    # asset
    return [
        ("Why is this NOT recommended as a standalone startup?", "Open CC-BY-4.0 datasets, bespoke consulting formulas, and TRL 2-4 research catalogs lack repeatable high-margin SaaS revenue on their own."),
        ("Then why include a full business plan here?", "To document operational maintenance, grant/citation ROI, honest boundaries, and cost governance inside Aryorithm without misleading investors."),
        ("Can third parties verify or reuse the asset?", "Yes where open-licensed (Sentinel-50-CPS CC-BY-4.0); research headers remain governed by repository license and DOI citations."),
        ("Does this claim physical nuclear/fusion/EUV proof?", "No. Zero physical rigs, QKD-014, or L4 solvers exist locally; extreme-physics models are explicitly analytical/L3-DOMAIN-PROXY."),
        ("How does it generate value for Aryorithm?", "Builds academic citations, supports Artifact Evaluation badges, anchors EU/national grant bids, and accelerates enterprise pilot trust."),
        ("When would you invest more capital here?", "Only when a national lab, insurer, or grant consortium funds concrete deliverables (e.g., Sentinel-78-CPS / Qualification v4.0)."),
    ]


def checklist_for(e: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    k = e["model_kind"]
    return [
        ("01", "Pre-Pilot", "Execute mutual NDA + explicit L2/L3 vs. L4 scope addendum", "Founder / Legal", "Signed PDF on file"),
        ("02", "Pre-Pilot", "Confirm real target environment (OS/kernel/CPU/build system)", "Customer Eng.", "Written spec sheet"),
        ("03", "Isolation", "Provision isolated VM/container or read-only TAP/SPAN feed", "Ops / Customer", "Zero prod write path"),
        ("04", "Integrity", "Record SHA-256 baseline hashes of input code/data/configs", "Aryorithm QA", "MANIFEST.json sealed"),
        ("05", "Execution", "Run automated CMake/CTest or leak-free Python verification", "Aryorithm Eng.", "100% reproducible exit=0"),
        ("06", "Ablation", "Capture baseline-vs-hardened or before-vs-after metrics", "Aryorithm Eng.", "Verbatim JSON ledger"),
        ("07", "Review", "Log real defects, false alarms, and honest negative findings", "Both Teams", "Signed findings triage"),
        ("08", "Handoff", "Deliver PDF technical report + raw JSON + regression suite", "Aryorithm", "Checksummed archive"),
        ("09", "Privacy", "Purge confidential customer source/PCAPs if requested", "Aryorithm Ops", "Written purge confirm"),
        ("10", "Closeout", "Convert to annual license/retainer OR capture academic LoR", "Founder / Sponsor",
         "Invoice/LOI or LoR" if k != "asset" else "DOI/citation logged"),
    ]


def kpis_for(e: dict[str, Any]) -> list[tuple[str, str, str, str, str, str]]:
    k = e["model_kind"]
    if k == "asset":
        return [
            ("External Citations / DOIs", "2+", "5+", "15+", ">=20/yr -> fund v4.0", "0 interest -> archive"),
            ("Grant Consortium Bids", "1", "2", "3", "Award >= EUR 50K", "No fit -> freeze"),
            ("Artifact Integrity Checks", "100%", "100%", "100%", "Automated CI green", "Any hash drift -> halt"),
            ("Inbound Pilot Assists", "1", "2", "5", "Supports Aryorithm POs", "Unused -> prune"),
            ("Annual Maintenance Cost", "<=EUR 1K", "<=EUR 2K", "<=EUR 5K", "Stay grant-neutral", "Over budget -> cap"),
            ("Honesty / Scope Compliance", "100%", "100%", "100%", "Zero overclaims", "Any ambiguity -> revise"),
        ]
    return [
        ("Qualified Discovery Calls", "6", "15", "40", ">=25% call-to-pilot", "<10% -> tighten ICP"),
        ("Signed Paid Pilots / Audits", "1-2", "3-4", "8-12+", "Positive cash payback", "0 after 60 calls -> pivot"),
        ("Pilot-to-Recurring Conv.", "N/A", "40%", "60%+", ">=60% -> hire sales", "<25% -> revisit pricing"),
        ("Gross Margin (Est.)", ">=80%", ">=82%", ">=85%", "Software-level margin", "<65% -> automate delivery"),
        ("CTest / Sanitizer Pass Rate", "100%", "100%", "100%", "Zero crash regressions", "Any fail -> block ship"),
        ("Honest Scope Disclosure", "100%", "100%", "100%", "Signed SOW alignment", "Any overclaim -> revise"),
    ]


def outbound_template(e: dict[str, Any]) -> tuple[str, str]:
    short = e["name"].split("(")[0].strip()
    if e["model_kind"] == "asset":
        subj = f"Open CPS benchmark & qualification collaboration: {short}"
        body = (
            f"Hello [Name], I am Kamran Saberifard (Mehr Astan University / Aryorithm). "
            f"We maintain {short} ({e['lineage'].split(';')[0].strip()})—a compact, checksum-sealed "
            f"research and verification resource. Would you be open to a 15-minute call to explore "
            f"artifact evaluation, joint benchmarking, or a grant work-package? "
            f"No commercial sales pitch; full transparency on local VMware/L1-L3 boundaries."
        )
    else:
        subj = f"20-min technical scoping: {short} ({e['tier']})"
        body = (
            f"Hello [Name], I am Kamran Saberifard, Chief Systems Architect at Aryorithm. "
            f"We built {short} to solve a specific problem: {e['problem'].split(';')[0].strip()}. "
            f"Verified locally (Dec 2026): {e['proof1'].split(';')[0].strip()}. "
            f"We start strictly zero-risk under mutual NDA (read-only/isolated harness, no production edits, "
            f"honest L2/L3 scope). May I send a 2-page technical brief and redacted JSON ledger ahead of a "
            f"20-minute scoping call?"
        )
    return subj, body


def agenda_20min() -> list[tuple[str, str]]:
    return [
        ("00-03 min", "Context & mutual role confirmation; state honest maturity & NDA posture upfront."),
        ("03-08 min", "Customer pain diagnosis: current tools, protocol/model stack, compliance deadline."),
        ("08-14 min", "Targeted evidence walkthrough: relevant live JSON ledger, benchmark, or demo clip."),
        ("14-18 min", "Isolated POC / audit scope: exact inputs, pass/fail criteria, turnaround, fixed fee."),
        ("18-20 min", "Clear next step: send mutual NDA + SOW draft within 24 hours and lock kickoff date."),
    ]


def build_annex_md(e: dict[str, Any]) -> list[str]:
    mc = monthly_cashflow(e)
    sens = sensitivity_3x3(e)
    objs = objections_for(e)
    chk = checklist_for(e)
    kpis = kpis_for(e)
    subj, body = outbound_template(e)
    ag = agenda_20min()

    lines = [
        "### 15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)",
        "*Reconciles verbatim to Section 12 Year-1 Base totals; pre-revenue planning assumptions only.*",
        "",
        "| Month | Revenue | Direct COGS | Gross Profit | OpEx | Net Cash | Cumul. Cash |",
        "| :---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for m, r, c, gp, o, net, cum in mc:
        lines.append(f"| {m} | {v1.eur(r)} | {v1.eur(c)} | {v1.eur(gp)} | {v1.eur(o)} | {v1.eur(net)} | {v1.eur(cum)} |")

    lines.extend([
        "",
        "### 16. Year-3 Unit-Economics & Pricing Sensitivity Matrix (3x3)",
        "",
        "| Price Mult. | Volume Mult. | Est. Y3 Revenue | Est. Gross Profit | Y3 OpEx | Est. Y3 EBIT |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ])
    for pl, vl, rv, gp, op, eb in sens:
        lines.append(f"| {pl} | {vl} | {v1.eur(rv)} | {v1.eur(gp)} | {v1.eur(op)} | {v1.eur(eb)} |")

    lines.extend([
        "",
        "### 17. Buyer-Objection Handling & Due-Diligence Q&A",
        "",
        "| Realistic Objection / Question | Honest, Evidence-Backed Response |",
        "| :--- | :--- |",
    ])
    for q, a in objs:
        lines.append(f"| {q} | {a} |")

    lines.extend([
        "",
        "### 18. Technical Integration, Mutual NDA & Pilot-Acceptance Checklist",
        "",
        "| # | Phase | Mandatory Verification Gate | Owner | Pass Criterion |",
        "| :---: | :--- | :--- | :--- | :--- |",
    ])
    for num, ph, gt, ow, pc in chk:
        lines.append(f"| {num} | {ph} | {gt} | {ow} | {pc} |")

    lines.extend([
        "",
        "### 19. Quarterly Board KPI Scorecard & Stop / Pivot / Scale Thresholds",
        "",
        "| KPI | Q1 | Q2 | Q4 | Scale Trigger | Stop / Pivot Trigger |",
        "| :--- | :---: | :---: | :---: | :--- | :--- |",
    ])
    for kp in kpis:
        lines.append(f"| {kp[0]} | {kp[1]} | {kp[2]} | {kp[3]} | {kp[4]} | {kp[5]} |")

    lines.extend([
        "",
        "### 20. Ready-to-Send Outbound Template & 20-Minute Scoping-Call Agenda",
        f"**Subject:** `{subj}`  ",
        f"**Body:** {body}",
        "",
        "| Slot | Agenda Item |",
        "| :---: | :--- |",
    ])
    for sl, it in ag:
        lines.append(f"| {sl} | {it} |")
    lines.extend(["", "---", ""])
    return lines


def build_annex_tex(e: dict[str, Any]) -> str:
    mc = monthly_cashflow(e)
    sens = sensitivity_3x3(e)
    objs = objections_for(e)
    chk = checklist_for(e)
    kpis = kpis_for(e)
    subj, body = outbound_template(e)
    ag = agenda_20min()
    te = v1.tex_esc

    mc_rows = "\n".join(
        f"{m} & {v1.eur(r)} & {v1.eur(c)} & {v1.eur(gp)} & {v1.eur(o)} & {v1.eur(net)} & {v1.eur(cum)} \\\\"
        for m, r, c, gp, o, net, cum in mc
    )
    sn_rows = "\n".join(
        f"{te(pl)} & {te(vl)} & {v1.eur(rv)} & {v1.eur(gp)} & {v1.eur(op)} & {v1.eur(eb)} \\\\"
        for pl, vl, rv, gp, op, eb in sens
    )
    ob_rows = "\n".join(f"{te(q)} & {te(a)} \\\\" for q, a in objs)
    ck_rows = "\n".join(f"{num} & {te(ph)} & {te(gt)} & {te(ow)} & {te(pc)} \\\\" for num, ph, gt, ow, pc in chk)
    kp_rows = "\n".join(" & ".join(te(x) for x in kp) + " \\\\" for kp in kpis)
    ag_rows = "\n".join(f"{te(sl)} & {te(it)} \\\\" for sl, it in ag)

    return (
        "\\subsection*{15. Year-1 Monthly Cash-Flow Schedule (Base Assumptions, Python-Verified)}\n"
        "{\\scriptsize\\emph{Reconciles verbatim to Section~12 Year-1 Base totals; illustrative pre-revenue assumptions only.}}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}c r r r r r r@{}}\\toprule\n"
        "\\textbf{Mo.} & \\textbf{Revenue} & \\textbf{COGS} & \\textbf{Gross Profit} & \\textbf{OpEx} & \\textbf{Net Cash} & \\textbf{Cumul.\\ Cash} \\\\\\midrule\n"
        + mc_rows + "\\bottomrule\\end{tabular}}\\end{table}\n\n"
        "\\subsection*{16. Year-3 Unit-Economics \\& Pricing Sensitivity Matrix (3$\\times$3)}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}l l r r r r@{}}\\toprule\n"
        "\\textbf{Price Mult.} & \\textbf{Volume Mult.} & \\textbf{Est.\\ Y3 Revenue} & \\textbf{Gross Profit} & \\textbf{Y3 OpEx} & \\textbf{Est.\\ Y3 EBIT} \\\\\\midrule\n"
        + sn_rows + "\\bottomrule\\end{tabular}}\\end{table}\n\n"
        "\\subsection*{17. Buyer-Objection Handling \\& Due-Diligence Q\\&A}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}L{5.2cm} L{11.4cm}@{}}\\toprule\n"
        "\\textbf{Realistic Objection / Question} & \\textbf{Honest, Evidence-Backed Response} \\\\\\midrule\n"
        + ob_rows + "\\bottomrule\\end{tabular}}\\end{table}\n\n"
        "\\subsection*{18. Technical Integration, Mutual NDA \\& Pilot-Acceptance Checklist}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}c L{2.0cm} L{7.4cm} L{2.8cm} L{3.6cm}@{}}\\toprule\n"
        "\\textbf{\\#} & \\textbf{Phase} & \\textbf{Mandatory Verification Gate} & \\textbf{Owner} & \\textbf{Pass Criterion} \\\\\\midrule\n"
        + ck_rows + "\\bottomrule\\end{tabular}}\\end{table}\n\n"
        "\\subsection*{19. Quarterly Board KPI Scorecard \\& Stop / Pivot / Scale Thresholds}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}L{3.8cm} c c c L{3.8cm} L{3.8cm}@{}}\\toprule\n"
        "\\textbf{KPI} & \\textbf{Q1} & \\textbf{Q2} & \\textbf{Q4} & \\textbf{Scale Trigger} & \\textbf{Stop / Pivot Trigger} \\\\\\midrule\n"
        + kp_rows + "\\bottomrule\\end{tabular}}\\end{table}\n\n"
        "\\subsection*{20. Ready-to-Send Outbound Template \\& 20-Minute Scoping-Call Agenda}\n"
        f"{{\\small\\textbf{{Subject:}} {te(subj)}\\\\[2pt]\n"
        f"\\textbf{{Body:}} {te(body)}}}\n"
        "\\begin{table}[!htbp]\\centering\\footnotesize\n"
        "\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}c L{14.2cm}@{}}\\toprule\n"
        "\\textbf{Slot} & \\textbf{Agenda Item} \\\\\\midrule\n"
        + ag_rows + "\\bottomrule\\end{tabular}}\\end{table}\n"
        "\\clearpage\n"
    )


def main() -> int:
    ROOT.mkdir(parents=True, exist_ok=True)
    md_lines = [
        "# Aryorithm / Blackbox Sentinel - All 19 Full Institutional Business Plans (Expanded v2)",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Scope:** 19 Complete 20-Section Business Plans (incl. Monthly Cash Flows, 3x3 Sensitivity, Objections, Checklists, KPIs & Outbound Scripts)  ",
        "**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0` (CC-BY-4.0)",
        "",
        "> **Strict Financial & Engineering Honesty Notice:** The ecosystem is **pre-revenue** with zero audited paid invoices logged to date. Every revenue, OpEx, cash-flow, sensitivity, and break-even table is a Python-computed **illustrative planning assumption**—NOT historical results or guaranteed forecasts. Items tagged `NO` (incl. `Sentinel-50-CPS`, SKUs `#5-#8/#15-#17`, `TwinQual`, `P05-P99`) are NOT recommended as standalone VC startups. No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers (Z3, dReal, Lean 4) exist locally.",
        "",
        "## Master Index (All 19 Full 20-Section Plans)",
        "",
        "| # | Entity / Project | Tier | Standalone Startup? | Y1 Base Rev.* | Y3 Base Rev.* |",
        "| :---: | :--- | :---: | :--- | ---: | ---: |",
    ]
    for e in v1.ENTITIES:
        md_lines.append(f"| {e['id']} | {e['name']} | {e['tier']} | {e['verdict']} | {v1.eur(e['rev_base'][0])} | {v1.eur(e['rev_base'][2])} |")
    md_lines.extend(["", "---", ""])

    tex_parts = [
        r"""\documentclass[10pt,letterpaper]{article}
\usepackage[top=0.58in,bottom=0.56in,left=0.56in,right=0.56in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url,enumitem}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2.8pt}
\setlength{\intextsep}{5.5pt}
\setlength{\textfloatsep}{6.5pt}
\renewcommand{\arraystretch}{1.14}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[4pt]
\large Complete Expanded Compendium of All 19 Full Business Plans (v2)\\[2pt]
\normalsize\normalfont 20 Detailed Sections per Project $\cdot$ Monthly Cash Flows $\cdot$ 3$\times$3 Sensitivity $\cdot$ Playbooks \& KPIs}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Strict Financial \& Engineering Honesty Notice.} This single pure black-and-white compendium expands every one of the \textbf{19 institutional business plans} to \textbf{20 full sections} (Sections~1--14 strategy, architecture, evidence, market, competition, 3-year financials, roadmap, and risks; Sections~15--20 monthly cash flows, 3$\times$3 sensitivity, objection handling, acceptance checklist, KPI scorecard, and outreach/scoping scripts). The ecosystem is currently \textbf{pre-revenue} with zero audited paid invoices logged to date; all monetary figures are \textbf{deterministic illustrative planning assumptions}. Items tagged \textbf{NO} (including \nolinkurl{Sentinel-50-CPS}) are candidly documented as non-standalone assets, SKUs, licensing labels, or research IP. Local VMware verification contains no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 solvers (Z3, dReal, Lean~4).

\section*{Master Index (All 19 Full 20-Section Business Plans)}
{\footnotesize
\begin{longtable}{@{}L{0.55cm} L{5.7cm} L{1.2cm} L{5.3cm} r r@{}}
\toprule
\textbf{\#} & \textbf{Entity / Project} & \textbf{Tier} & \textbf{Standalone Startup Verdict} & \textbf{Y1 Base*} & \textbf{Y3 Base*} \\
\midrule
\endhead
\bottomrule
\endfoot
"""
    ]
    for e in v1.ENTITIES:
        tex_parts.append(
            f"{e['id']} & {v1.tex_esc(e['name'])} & {v1.tex_esc(e['tier'])} & {v1.tex_esc(e['verdict'])} & {v1.eur(e['rev_base'][0])} & {v1.eur(e['rev_base'][2])} \\\\\n"
        )
    tex_parts.append(r"""\end{longtable}}
{\scriptsize *Illustrative pre-revenue planning assumptions only (EUR 0 for open datasets and deferred/grant-gated lines).}
\clearpage
\tableofcontents
\clearpage
""")

    for e in v1.ENTITIES:
        base_md = v1.build_plan_md(e)
        # Strip trailing --- divider before appending Sections 15-20
        while base_md and base_md[-1].strip() in ("", "---"):
            base_md.pop()
        md_lines.extend(base_md)
        md_lines.append("")
        md_lines.extend(build_annex_md(e))

        base_tex = v1.build_plan_tex(e)
        if base_tex.rstrip().endswith(r"\clearpage"):
            base_tex = base_tex.rstrip()[: -len(r"\clearpage")].rstrip() + "\n\n"
        tex_parts.append(base_tex)
        tex_parts.append(build_annex_tex(e))

    tex_parts.append("\\end{document}\n")
    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    OUT_TEX.write_text("".join(tex_parts), encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = OUT_PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    print("=== COMPILING ALL 19 FULL BUSINESS PLANS v2 (20 SECTIONS EACH, SINGLE PDF + MD) ===", flush=True)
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
        if "20. Ready-to-Send Outbound Template" not in pt.stdout:
            missing.append("Section 20")

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks and not missing
    print(
        f"=== ALL 19 FULL BUSINESS PLANS v2: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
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
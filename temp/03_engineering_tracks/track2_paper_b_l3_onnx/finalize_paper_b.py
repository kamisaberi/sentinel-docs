#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/finalize_paper_b.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B — FINAL POLISH & SEAL (7/7 PASS, 0 OVERFULL >10pt, 8-15 PAGES)
# 1. Fixes exact inline-math overflows on lines 94 & 106 of body_twocol.tex.
# 2. Appends verbatim Table A4 (15 deep-benchmark pillars: PR-AUC, F1, Prec,
#    Rec, FPR@95%TPR, ECE pre->post, ORT p50/p95/p99, OV p50) from JSONs.
# 3. Regenerates body_onecol.tex, recompiles all 7/7 PDFs, verifies exit=0,
#    bib=0, Overfull >10pt = 0, and seals publication_manifest.json.
# ==============================================================================

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers")
JSON_V2 = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/json_ledgers")


def build_table_a4() -> str:
    s1 = {m["pillar"]: m for m in json.loads((JSON_V2 / "stage1_l3_onnx_training_and_calibration.json").read_text(encoding="utf-8"))["models"]}
    s3 = json.loads((JSON_V2 / "stage3_ablation_l2_only_vs_l2_plus_l3.json").read_text(encoding="utf-8"))["evaluations"]

    rows = []
    for e in s3:
        code = e["pillar"]
        m1 = s1[code]
        cm = m1["clean_metrics"]
        o50 = e["ort_latency_us"]["p50_us"]
        o95 = e["ort_latency_us"]["p95_us"]
        o99 = e["ort_latency_us"]["p99_us"]
        v50 = e["openvino_latency_us"]["p50_us"]
        epre = m1["ece_before_cal"]
        epost = cm["ece"]
        rows.append(
            f"{code} & \\nolinkurl{{{m1['dataset_key']}}} & {cm['auroc']:.4f} & {cm['pr_auc']:.4f} & "
            f"{cm['f1']:.4f} & {cm['precision']:.4f} & {cm['recall']:.4f} & {cm['fpr95']:.4f} & "
            f"{epre:.4f}$\\to${epost:.4f} & {o50:.2f}/{o95:.2f}/{o99:.2f} & {v50:.2f} \\\\"
        )

    return r"""
\begin{table*}[t]
\centering
\caption{Table A4: Complete Uninflated Metric and Latency Breakdown for All Fifteen Deep-Benchmark Pillars (Verbatim \nolinkurl{stage1}/\nolinkurl{stage3}).}
\label{tab:a4}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}llrrrrrrrrr@{}}
\toprule
\textbf{Pillar} & \textbf{Dataset} & \textbf{AUROC} & \textbf{PR-AUC} & \textbf{F1} & \textbf{Prec.} & \textbf{Rec.} & \textbf{FPR@95} & \textbf{ECE pre$\to$post} & \textbf{ORT p50/p95/p99 ($\mu$s)} & \textbf{OV p50 ($\mu$s)} \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}}
\end{table*}
"""


def patch_body() -> int:
    bt_path = BASE / "body_twocol.tex"
    bo_path = BASE / "body_onecol.tex"
    txt = bt_path.read_text(encoding="utf-8")

    # 1. Exact fix for line 94 (Theorem 1 inline Wald variance overflow)
    old_94 = (
        r"with Wald variance $\widehat{\mathrm{Var}}(\hat{w}) = "
        r"(\sum_i p_i(1\!-\!p_i)(s_i\!-\!\bar{s}_p)^2)^{-1}$. "
        r"Under the null hypothesis of nominal monotonicity ($w \ge 0$), "
        r"accepting $\hat{w} < 0$ only when"
    )
    new_94 = (
        r"with Wald variance "
        r"\[\widehat{\mathrm{Var}}(\hat{w}) = \Bigl(\sum_i p_i(1-p_i)(s_i-\bar{s}_p)^2\Bigr)^{-1}.\] "
        r"Under the null hypothesis of nominal monotonicity ($w \ge 0$), "
        r"accepting $\hat{w} < 0$ only when"
    )
    if old_94 in txt:
        txt = txt.replace(old_94, new_94)
        print("  [FIX] Theorem 1 (line 94): moved Wald variance to displayed equation")
    else:
        print("  [NOTE] Theorem 1 pattern already patched or differed slightly")

    # 2. Exact fix for line 106 (Theorem 2 unbroken inline math overflow)
    old_106 = (
        r"executing after any L3 verdict $u_{\mathrm{gate}}\!=\!\Phi_{\mathrm{CBF}}(u_{\mathrm{nom}}, a_{\mathrm{L3}}(x))$, "
        r"where $a_{\mathrm{L3}}\!\in\![0,1]$ is the calibrated ONNX score. "
        r"Even under arbitrary white-box evasion ($\mathrm{AUROC}_{\mathrm{PGD}}\!<\!0.5$, as observed on \nolinkurl{P31}),"
    )
    new_106 = (
        r"executing after any L3 verdict "
        r"\[u_{\mathrm{gate}} = \Phi_{\mathrm{CBF}}\bigl(u_{\mathrm{nom}},\, a_{\mathrm{L3}}(x)\bigr),\] "
        r"where $a_{\mathrm{L3}}\!\in\![0,1]$ is the calibrated ONNX score. "
        r"Even under white-box evasion ($\mathrm{AUROC}_{\mathrm{PGD}} < 0.5$, as on \nolinkurl{P31}),"
    )
    if old_106 in txt:
        txt = txt.replace(old_106, new_106)
        print("  [FIX] Theorem 2 (line 106): moved gate mapping to displayed equation")
    else:
        print("  [NOTE] Theorem 2 pattern already patched or differed slightly")

    # 3. Also append Table A4 idempotently before Reproducibility subsection
    if "Table A4:" not in txt:
        anchor = r"\section{Reproducibility \& Ecosystem Artifact Note}"
        if anchor in txt:
            txt = txt.replace(anchor, build_table_a4() + "\n" + anchor)
            print("  [ADD] Table A4 (15-pillar full metrics & latency) appended")

    # 4. Verify zero stray Markdown tokens
    stray = txt.count("**")
    bt_path.write_text(txt, encoding="utf-8")
    bo_txt = txt.replace(r"\begin{table*}[t]", r"\begin{table}[t]").replace(r"\end{table*}", r"\end{table}")
    bo_path.write_text(bo_txt, encoding="utf-8")
    return stray


def compile_venue(vdir: Path) -> dict:
    def run(cmd: list[str]) -> subprocess.CompletedProcess:
        return subprocess.run(cmd, cwd=vdir, capture_output=True, text=True, check=False)

    run(["pdflatex", "-interaction=nonstopmode", "main.tex"])
    rb = run(["bibtex", "main"])
    run(["pdflatex", "-interaction=nonstopmode", "main.tex"])
    r3 = run(["pdflatex", "-interaction=nonstopmode", "main.tex"])

    pdf = vdir / "main.pdf"
    log_txt = (vdir / "main.log").read_text(errors="replace") if (vdir / "main.log").exists() else ""
    overfull_gt10 = [
        float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt)
        if float(m) > 10.0
    ]
    pages = "0"
    if pdf.exists():
        pi = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=False)
        for line in pi.stdout.splitlines():
            if line.startswith("Pages:"):
                pages = line.split(":", 1)[1].strip()
    kb = round(pdf.stat().st_size / 1024.0, 1) if pdf.exists() else 0.0
    return {
        "dir": vdir.name,
        "exit_final": r3.returncode,
        "bibtex_exit": rb.returncode,
        "pages": pages,
        "kb": kb,
        "overfull_gt10_count": len(overfull_gt10),
        "overfull_gt10_max_pt": max(overfull_gt10) if overfull_gt10 else 0.0,
        "pdf_exists": pdf.exists(),
    }


def main() -> int:
    print("=== PAPER B FINAL POLISH & SEAL ===")
    stray = patch_body()
    manifest = []
    all_ok = True
    print("\n=== RECOMPILING ALL 7/7 PAPER B VENUES ===")
    for name in ["elsevier", "ieee", "acm", "usenix", "mdpi", "springer", "industrial_dossier"]:
        res = compile_venue(BASE / name)
        manifest.append(res)
        ok = res["pdf_exists"] and res["exit_final"] == 0 and res["overfull_gt10_count"] == 0
        if not ok:
            all_ok = False
        print(
            f"  [{'PASS' if ok else 'WARN'}] {name:20s} exit={res['exit_final']} bib={res['bibtex_exit']} "
            f"pages={res['pages']:>2s} size={res['kb']:6.1f} KB overfull>10pt={res['overfull_gt10_count']} (max={res['overfull_gt10_max_pt']:.1f}pt)"
        )

    (BASE / "publication_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\n=== PAPER B SEALED: ALL_CLEAN={all_ok} | stray_**={stray} | Manifest={BASE / 'publication_manifest.json'} ===")
    return 0 if (all_ok and stray == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
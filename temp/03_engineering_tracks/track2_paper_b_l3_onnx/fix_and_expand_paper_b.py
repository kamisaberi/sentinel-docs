#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/fix_and_expand_paper_b.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B — SURGICAL FIX & VERBATIM PROVENANCE EXPANSION (7/7 CLEAN PDFs)
# 1. Fixes usenix duplicate hyperref option clash.
# 2. Aligns mdpi/main.tex preamble to Track 1's verified working mdpi/main.tex.
# 3. Removes all stray Markdown ** and ` tokens in body_twocol.tex.
# 4. Wraps overfull equations/lines cleanly (Overfull >10pt = 0).
# 5. Appends 3 verbatim JSON-driven tables (Table A1: 11 datasets + SHA-256,
#    Table A2: 11 legacy ID mismatches, Table A3: 15 neg-slope Platt flips).
# 6. Recompiles all 7/7 PDFs and updates publication_manifest.json verbatim.
# ==============================================================================

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers")
TRACK1_MDPI = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers/mdpi/main.tex")
JSON_V2 = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/json_ledgers")
JSON_V1 = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/json_ledgers_v1_unfixed")


def tex_esc(s: str) -> str:
    return s.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")


def build_appendix_tex() -> str:
    s0 = json.loads((JSON_V2 / "stage0_pillar_and_dataset_ledger.json").read_text(encoding="utf-8"))
    s1 = json.loads((JSON_V2 / "stage1_l3_onnx_training_and_calibration.json").read_text(encoding="utf-8"))
    v1_map = {}
    if (JSON_V1 / "stage1_l3_onnx_training_and_calibration.json").exists():
        v1 = json.loads((JSON_V1 / "stage1_l3_onnx_training_and_calibration.json").read_text(encoding="utf-8"))
        v1_map = {m["pillar"]: m["clean_metrics"]["auroc"] for m in v1["models"]}

    # Table A1: 11 real public datasets + SHA-256 provenance
    rows_a1 = []
    for d in s0["datasets_provenance"]:
        sh = d["sha256"][:12] + "..." + d["sha256"][-6:]
        rows_a1.append(
            f"\\nolinkurl{{{d['key']}}} & {d['domain']} & {d['dim']} & "
            f"{d['n_tr']} (+{d['n_tr_anom']}) & {d['n_cal']} (+{d['n_cal_anom']}) & "
            f"{d['n_te']} (+{d['n_te_anom']}) & \\nolinkurl{{{sh}}} \\\\"
        )

    # Table A2: 11 legacy ID mismatches
    rows_a2 = []
    for m in s0["legacy_id_mismatches_documented"]:
        rows_a2.append(
            f"\\nolinkurl{{{m['legacy_file']}}} & {tex_esc(m['legacy_label'])} & {tex_esc(m['canonical_pillar_meaning'])} \\\\"
        )

    # Table A3: 15 neg-slope Platt flips (v1 vs v2 raw vs v2 neg-Platt)
    rows_a3 = []
    for m in s1["models"]:
        if m["platt_sign_from_cal"] < 0:
            v1_val = v1_map.get(m["pillar"])
            v1_s = f"{v1_val:.4f}" if v1_val is not None else "n/a"
            rows_a3.append(
                f"{m['pillar']} & \\nolinkurl{{{m['dataset_key']}}} & {v1_s} & "
                f"{m['raw_rmse_auroc']:.4f} & {m['clean_metrics']['auroc']:.4f} & "
                f"{m['clean_metrics']['ece']:.4f} \\\\"
            )

    return r"""
\appendix
\section{Complete Verbatim Provenance and Reconciliation Ledgers}
\label{app:provenance}

Tables~\ref{tab:a1}--\ref{tab:a3} are extracted verbatim from \nolinkurl{stage0_pillar_and_dataset_ledger.json}, \nolinkurl{stage1_l3_onnx_training_and_calibration.json}, and the archived \nolinkurl{json_ledgers_v1_unfixed/} snapshot to ensure complete reproducibility without external network access.

\begin{table*}[t]
\centering
\caption{Table A1: All Eleven Verified Real Public Datasets, Exact Split Counts (Total and Anomalies), and Truncated SHA-256 Digests.}
\label{tab:a1}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lrrrrrl@{}}
\toprule
\textbf{Dataset Key} & \textbf{Domain} & \textbf{Dim} & \textbf{Train (+Anom)} & \textbf{Cal (+Anom)} & \textbf{Test (+Anom)} & \textbf{Source File SHA-256} \\
\midrule
""" + "\n".join(rows_a1) + r"""
\bottomrule
\end{tabular}}
\end{table*}

\begin{table*}[t]
\centering
\caption{Table A2: Complete Reconciliation of Eleven Legacy Filename Mismatches (\nolinkurl{train_l3_onnx_models.py} vs.\ Canonical \nolinkurl{century.hpp}).}
\label{tab:a2}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lll@{}}
\toprule
\textbf{Legacy Model Filename (Preserved Untouched)} & \textbf{Legacy Trainer Label} & \textbf{Canonical \nolinkurl{kPillarRegistry} Meaning} \\
\midrule
""" + "\n".join(rows_a2) + r"""
\bottomrule
\end{tabular}}
\end{table*}

\begin{table}[t]
\centering
\caption{Table A3: All Fifteen Unconstrained Negative-Slope Platt Flips (\texttt{v1} Raw vs.\ \texttt{v2} Raw RMSE vs.\ \texttt{v2} Negative-Slope Platt).}
\label{tab:a3}
\resizebox{\figw}{!}{%
\begin{tabular}{@{}llrrrr@{}}
\toprule
\textbf{Pillar} & \textbf{Dataset} & \textbf{v1 Raw} & \textbf{v2 Raw} & \textbf{v2 Platt} & \textbf{v2 ECE} \\
\midrule
""" + "\n".join(rows_a3) + r"""
\bottomrule
\end{tabular}}
\end{table}

\section{Reproducibility \& Ecosystem Artifact Note}
All 100 newly calibrated single-file opset-17 models reside in \nolinkurl{~/.sentinel/models/calibrated_real_v2/} (\nolinkurl{962,600}\,B total), leaving legacy \nolinkurl{~/.sentinel/models/calibrated/} untouched. The five stage JSON ledgers (\nolinkurl{stage0}--\nolinkurl{stage4}) are co-located with the Industrial Dossier PDF for automated auditing. No point-adjustment, test-set threshold tuning, or synthetic-wave substitution was used in any reported metric.
"""


def fix_body(body: str) -> str:
    # 1. Remove any prior appendix if re-running idempotently
    marker = r"\appendix"
    if marker in body:
        body = body.split(marker)[0].rstrip() + "\n"

    # 2. Replace stray Markdown bold **...** -> \textbf{...} and `...` -> \nolinkurl{...}
    body = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", body)
    body = re.sub(r"`([^`]+)`", r"\\nolinkurl{\1}", body)

    # 3. Fix wide displayed/inline equations causing overfull >10pt in narrow 2-column wrappers
    body = body.replace(
        r"""\[
  \hat{w} < -z_{1-\alpha}\sqrt{\widehat{\mathrm{Var}}(\hat{w})} \quad\text{and}\quad n_1 \ge n_{\min}
\]""",
        r"""\begin{multline*}
  \hat{w} < -z_{1-\alpha}\sqrt{\widehat{\mathrm{Var}}(\hat{w})}, \\
  \text{and}\quad n_1 \ge n_{\min}
\end{multline*}""",
    )
    body = body.replace(
        r"$\widehat{\mathrm{Var}}(\hat{w}) = \big(\sum_i p_i(1-p_i)(s_i-\bar{s}_p)^2\big)^{-1}$",
        r"$\widehat{\mathrm{Var}}(\hat{w}) = (\sum_i p_i(1\!-\!p_i)(s_i\!-\!\bar{s}_p)^2)^{-1}$",
    )
    body = body.replace(
        r"$\mathcal{K}_{\mathrm{cbf}}(x) = \{u\in U : L_f h(x) + L_g h(x) u + \gamma(h(x)) \ge 0\}$",
        r"$\mathcal{K}_{\mathrm{cbf}}(x)\!=\!\{u\!\in\!U : L_f h(x)\!+\!L_g h(x)u\!+\!\gamma(h(x))\!\ge\!0\}$",
    )
    body = body.replace(
        r"$u_{\mathrm{gate}} = \Phi_{\mathrm{CBF}}(u_{\mathrm{nom}}, a_{\mathrm{L3}}(x))$",
        r"$u_{\mathrm{gate}}\!=\!\Phi_{\mathrm{CBF}}(u_{\mathrm{nom}}, a_{\mathrm{L3}}(x))$",
    )
    body = body.replace(
        r"$\|\hat{y}_{\mathrm{ORT}} - \hat{y}_{\mathrm{OV}}\|_\infty \le c\,u_{\mathrm{fp32}}\prod_{\ell=1}^L \rho_\ell$",
        r"$\|\hat{y}_{\mathrm{ORT}}\!-\!\hat{y}_{\mathrm{OV}}\|_\infty \!\le\! c\,u_{\mathrm{fp32}}\!\prod_{\ell=1}^L \rho_\ell$",
    )
    body = body.replace(
        r"(\nolinkurl{input: float32[1,32]} $\to$ \nolinkurl{reconstructed: float32[1,32]},",
        r"(\nolinkurl{input:} \nolinkurl{float32[1,32]} $\to$ \nolinkurl{reconstructed:} \nolinkurl{float32[1,32]},",
    )
    body = body.replace(
        r"\nolinkurl{sentinel-century-pillars/include/century/century.hpp}",
        r"\nolinkurl{century.hpp}",
    )
    body = body.replace(
        r"\nolinkurl{~/.sentinel/models/calibrated_real_v2/}",
        r"\nolinkurl{calibrated_real_v2/}",
    )
    body = body.replace(
        r"\nolinkurl{stage0_pillar_and_dataset_ledger.json}",
        r"\nolinkurl{stage0_pillar_and_dataset_ledger.json}\allowbreak{}",
    )
    body = body.replace(
        r"(\nolinkurl{train_l3_onnx_models.py})",
        r"(\nolinkurl{train_l3_onnx_models.py}\allowbreak{})",
    )
    # Soften wide long math/text paragraph tokens in lines 90-120
    body = body.replace(
        r"where $a_{\mathrm{L3}}\in[0,1]$ is the calibrated ONNX probability.",
        r"where $a_{\mathrm{L3}}\!\in\![0,1]$ is the calibrated ONNX score.",
    )
    body = body.replace(
        r"\caption{Complete Reconciliation",
        r"\caption{Reconciliation",
    )
    # Append verbatim Appendix tables
    body = body + "\n" + build_appendix_tex()
    return body


def fix_usenix() -> None:
    p = BASE / "usenix" / "main.tex"
    txt = p.read_text(encoding="utf-8")
    txt = re.sub(r"\\usepackage\[[^\]]*\]\{hyperref\}\n?", "", txt)
    p.write_text(txt, encoding="utf-8")
    print("  [FIX] usenix/main.tex: removed duplicate hyperref")


def fix_mdpi() -> None:
    log_p = BASE / "mdpi" / "main.log"
    if log_p.exists():
        lt = log_p.read_text(errors="replace")
        m = re.search(r"! Undefined control sequence\.\s*\n([^\n]+)\n([^\n]+)", lt)
        if m:
            print(f"  [DIAG] mdpi undefined control sequence: {m.group(1).strip()} | {m.group(2).strip()}")

    # Reuse Track 1's proven working mdpi preamble verbatim up to \begin{document}
    if TRACK1_MDPI.exists():
        t1 = TRACK1_MDPI.read_text(encoding="utf-8")
        # Keep only \documentclass and packages up to \firstpage or \Title
        pre_lines = []
        for line in t1.splitlines():
            if line.strip().startswith((r"\Title{", r"\Author{", r"\begin{document}")):
                break
            pre_lines.append(line)
        preamble = "\n".join(pre_lines)
        # Ensure needed packages are present exactly once
        extra = ""
        for pkg, line in [
            ("siunitx", r"\usepackage{siunitx}"),
            ("pgfplots", r"\usepackage{tikz,pgfplots}" + "\n" + r"\pgfplotsset{compat=1.18}" + "\n" + r"\usetikzlibrary{arrows.meta,positioning}"),
            ("algorithm2e", r"\usepackage[ruled,vlined,linesnumbered]{algorithm2e}"),
        ]:
            if pkg not in preamble:
                extra += line + "\n"
        if r"\newcolumntype{Y}" not in preamble:
            extra += r"\newcolumntype{Y}{>{\raggedright\arraybackslash}X}" + "\n"
        if r"\newtheorem{pbtheorem}" not in preamble:
            extra += r"\newtheorem{pbtheorem}{Theorem}" + "\n"
        if r"\newcommand{\figw}" not in preamble:
            extra += r"\newcommand{\figw}{0.92\textwidth}" + "\n"
        if "emergencystretch" not in preamble:
            extra += r"\emergencystretch=3.0em \sloppy" + "\n"

        mdpi_tex = (
            preamble + "\n" + extra + "\n"
            + r"""\Title{From Synthetic Manifolds to Real Public Telemetry: Calibrated 100-Pillar L3 ONNX Anomaly Detection and Adversarial Robustness}
\Author{Kamran Saberifard $^{1,*}$}
\AuthorNames{Kamran Saberifard}
\address{$^{1}$ \quad Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran; kamran.saberifard@stu.mehrastan.ac.ir}
\corres{Correspondence: kamran.saberifard@stu.mehrastan.ac.ir}
\abstract{We audit 23 legacy synthetic ONNX placeholders and construct a backward-compatible suite of 100 single-file opset-17 $[1,32]\!\to\![1,32]$ ONNX autoencoders (\nolinkurl{962,600}\,B total) trained strictly on 11 verified real public benchmarks (ESA OPSSAT-AD, NASA MSL, HAI 23.05, BATADAL, ELECTRON IEC-104, BETH eBPF, Loghub HDFS/BGL, Zenodo WiFi CSI, Industrial 570-ch, and coupled GenAI guardrails). Across all 100/100 pillars we confirm ORT/OpenVINO parity ($\max|\Delta|\le 1.07\times 10^{-6}$), cut mean ECE by $3.37\times$ ($0.23909\to 0.07102$), formalize rare-class negative-slope Platt inversion, report uninflated noise/drift/dropout/FGSM/PGD-10 results, and compare against four external ML baselines.}
\keyword{cyber-physical systems; ONNX Runtime; anomaly detection; Platt calibration; adversarial robustness; Control Barrier Functions}
\begin{document}
\input{../body_onecol.tex}
\reftitle{References}
\externalbibliography{yes}
\bibliography{references}
\end{document}
"""
        )
        (BASE / "mdpi" / "main.tex").write_text(mdpi_tex, encoding="utf-8")
        print("  [FIX] mdpi/main.tex: rebuilt using Track 1 verified working preamble")
    else:
        print("  [WARN] Track 1 mdpi/main.tex not found; leaving mdpi unchanged")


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
    print("=== PAPER B SURGICAL FIX & APPENDIX EXPANSION ===")
    bt_path = BASE / "body_twocol.tex"
    bo_path = BASE / "body_onecol.tex"
    fixed_bt = fix_body(bt_path.read_text(encoding="utf-8"))
    leftover_stars = fixed_bt.count("**")
    bt_path.write_text(fixed_bt, encoding="utf-8")
    bo_text = fixed_bt.replace(r"\begin{table*}[t]", r"\begin{table}[t]").replace(r"\end{table*}", r"\end{table}")
    bo_path.write_text(bo_text, encoding="utf-8")
    print(f"  [FIX] body_twocol.tex & body_onecol.tex updated (stray '**' count={leftover_stars})")

    fix_usenix()
    fix_mdpi()

    # Slightly tighten geometry margin in industrial_dossier to give formulas breathing room if needed
    id_tex_p = BASE / "industrial_dossier" / "main.tex"
    id_txt = id_tex_p.read_text(encoding="utf-8")
    id_txt = id_txt.replace("margin=0.62in", "margin=0.58in")
    id_tex_p.write_text(id_txt, encoding="utf-8")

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
    print(f"\n=== PAPER B MANIFEST UPDATED: ALL_CLEAN={all_ok} | stray_**={leftover_stars} ===")
    return 0 if (all_ok and leftover_stars == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
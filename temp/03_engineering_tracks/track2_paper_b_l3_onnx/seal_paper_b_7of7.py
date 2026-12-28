#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/seal_paper_b_7of7.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers")


def main() -> int:
    bt_p = BASE / "body_twocol.tex"
    bo_p = BASE / "body_onecol.tex"
    txt = bt_p.read_text(encoding="utf-8")

    replacements = [
        (
            r"\begin{pbtheorem}[Rare-Class Platt Sign-Consistency Guard]",
            r"\begin{pbtheorem}[Platt Sign Guard]",
        ),
        (
            r"\begin{pbtheorem}[Forward Invariance Under Fallible L3 ML]",
            r"\begin{pbtheorem}[CBF Invariance]",
        ),
        (
            r"\begin{pbtheorem}[Cross-Runtime Opset-17 Parity Bound]",
            r"\begin{pbtheorem}[Opset-17 Parity]",
        ),
    ]
    for old, new in replacements:
        if old in txt:
            txt = txt.replace(old, new)
            print(f"  [FIX] {old} -> {new}")

    bt_p.write_text(txt, encoding="utf-8")
    bo_p.write_text(
        txt.replace(r"\begin{table*}[t]", r"\begin{table}[t]").replace(r"\end{table*}", r"\end{table}"),
        encoding="utf-8",
    )

    manifest = []
    all_ok = True
    print("\n=== FINAL 7/7 PAPER B COMPILE CHECK ===")
    for name in ["elsevier", "ieee", "acm", "usenix", "mdpi", "springer", "industrial_dossier"]:
        vdir = BASE / name
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=vdir, capture_output=True, text=True, check=False)
        rb = subprocess.run(["bibtex", "main"], cwd=vdir, capture_output=True, text=True, check=False)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=vdir, capture_output=True, text=True, check=False)
        r3 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=vdir, capture_output=True, text=True, check=False)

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
        ok = pdf.exists() and r3.returncode == 0 and len(overfull_gt10) == 0
        if not ok:
            all_ok = False
        manifest.append({
            "dir": name,
            "exit_final": r3.returncode,
            "bibtex_exit": rb.returncode,
            "pages": pages,
            "kb": kb,
            "overfull_gt10_count": len(overfull_gt10),
            "overfull_gt10_max_pt": max(overfull_gt10) if overfull_gt10 else 0.0,
            "pdf_exists": pdf.exists(),
        })
        print(
            f"  [{'PASS' if ok else 'WARN'}] {name:20s} exit={r3.returncode} bib={rb.returncode} "
            f"pages={pages:>2s} size={kb:6.1f} KB overfull>10pt={len(overfull_gt10)} (max={max(overfull_gt10) if overfull_gt10 else 0.0:.1f}pt)"
        )

    (BASE / "publication_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\n=== PAPER B FINAL SEAL: ALL_CLEAN={all_ok} | Manifest={BASE / 'publication_manifest.json'} ===")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
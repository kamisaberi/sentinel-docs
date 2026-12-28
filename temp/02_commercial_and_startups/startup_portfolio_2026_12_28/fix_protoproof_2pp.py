#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/fix_protoproof_2pp.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

OFFER_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/protoproof_offer_sheet")
TEX = OFFER_DIR / "main.tex"
PDF = OFFER_DIR / "main.pdf"


def main() -> int:
    txt = TEX.read_text(encoding="utf-8")

    # 1. Remove undefined \SI{0.10}{\second} (no siunitx dependency needed)
    txt = txt.replace(r"\SI{0.10}{\second}", r"0.10\,s")

    # 2. Tighten margins & set true 8.8pt body so standard article.cls hits exact 2 balanced pages
    txt = txt.replace(
        r"\documentclass[9.5pt,letterpaper,twocolumn]{article}",
        r"\documentclass[10pt,letterpaper,twocolumn]{article}",
    )
    txt = txt.replace(
        r"\usepackage[top=0.58in,bottom=0.55in,left=0.56in,right=0.56in,columnsep=0.26in]{geometry}",
        r"\usepackage[top=0.45in,bottom=0.44in,left=0.46in,right=0.46in,columnsep=0.22in]{geometry}",
    )
    txt = txt.replace(
        r"\begin{document}" + "\n" + r"\maketitle",
        r"\begin{document}" + "\n" + r"\fontsize{8.7}{10.6}\selectfont" + "\n" + r"\maketitle" + "\n" + r"\vspace{-12pt}",
    )
    # Compact section spacing slightly without extra packages
    txt = txt.replace(r"\renewcommand{\arraystretch}{1.12}", r"\renewcommand{\arraystretch}{1.08}")

    TEX.write_text(txt, encoding="utf-8")

    for ext in ("main.aux", "main.out", "main.toc"):
        p = OFFER_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OFFER_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OFFER_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (OFFER_DIR / "main.log").read_text(errors="replace") if (OFFER_DIR / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    missing = []
    if PDF.exists():
        pi = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)
        for mk in ("ProtoProof", "134,599,343", "1,500", "3,500", "5,000", "References"):
            if mk not in pt.stdout:
                missing.append(mk)

    kb = round(PDF.stat().st_size / 1024.0, 1) if PDF.exists() else 0.0
    ok = PDF.exists() and r2.returncode == 0 and pages == "2" and len(overfull) == 0 and len(blanks) == 0 and len(missing) == 0
    print(
        f"  [{'PASS' if ok else 'WARN'}] protoproof_offer_sheet exit={r2.returncode} pages={pages} size={kb:6.1f} KB "
        f"overfull>10pt={len(overfull)} (max={max(overfull) if overfull else 0.0:.1f}pt) "
        f"blanks={blanks} missing={missing}"
    )
    print(f"         PDF: {PDF}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
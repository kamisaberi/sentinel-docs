#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/snap_protoproof_2pp.py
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

    # Replace geometry with crisp compact margins
    txt = re.sub(
        r"\\usepackage\[top=[^\]]+\]\{geometry\}",
        r"\\usepackage[top=0.40in,bottom=0.38in,left=0.42in,right=0.42in,columnsep=0.20in]{geometry}",
        txt,
    )

    # Tighten float/caption/list padding once before \begin{document}
    pad_block = (
        "\\setlength{\\intextsep}{4pt}\n"
        "\\setlength{\\textfloatsep}{5pt}\n"
        "\\setlength{\\floatsep}{4pt}\n"
        "\\setlength{\\abovecaptionskip}{2pt}\n"
        "\\setlength{\\belowcaptionskip}{2pt}\n"
        "\\setlength{\\topsep}{2pt}\n"
        "\\setlength{\\itemsep}{1pt}\n"
        "\\setlength{\\parsep}{0pt}\n"
        "\\renewcommand{\\arraystretch}{1.04}\n"
    )
    if "\\setlength{\\intextsep}" not in txt:
        txt = txt.replace(r"\begin{document}", pad_block + r"\begin{document}")

    # Apply true 8.1pt/9.7pt body size AFTER \maketitle so article.cls cannot override it
    txt = re.sub(r"\\fontsize\{[0-9.]+\}\{[0-9.]+\}\\selectfont\s*\n?", "", txt)
    txt = txt.replace(
        r"\maketitle",
        r"\maketitle" + "\n" + r"\vspace{-14pt}" + "\n" + r"\fontsize{8.1}{9.7}\selectfont",
    )

    # Replace [h] floats with [!htbp] for balanced 2-column packing
    txt = txt.replace(r"\begin{table}[h]", r"\begin{table}[!htbp]")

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
    per_page_chars = []
    if PDF.exists():
        pi = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            clen = len(ch.strip())
            per_page_chars.append(clen)
            if clen < 20:
                blanks.append(idx)
        for mk in ("ProtoProof", "134,599,343", "1,500", "3,500", "5,000", "References"):
            if mk not in pt.stdout:
                missing.append(mk)

    kb = round(PDF.stat().st_size / 1024.0, 1) if PDF.exists() else 0.0
    ok = PDF.exists() and r2.returncode == 0 and pages == "2" and len(overfull) == 0 and len(blanks) == 0 and len(missing) == 0
    print(
        f"  [{'PASS' if ok else 'WARN'}] protoproof_offer_sheet exit={r2.returncode} pages={pages} size={kb:6.1f} KB "
        f"overfull>10pt={len(overfull)} (max={max(overfull) if overfull else 0.0:.1f}pt) "
        f"blanks={blanks} missing={missing} chars_per_page={per_page_chars}"
    )
    print(f"         PDF: {PDF}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
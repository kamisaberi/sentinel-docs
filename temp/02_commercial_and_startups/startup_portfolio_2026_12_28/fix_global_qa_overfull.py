#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/fix_global_qa_overfull.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

OUT_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
TEX = OUT_DIR / "global_startup_committee_qa_and_requirements.tex"
PDF = OUT_DIR / "global_startup_committee_qa_and_requirements.pdf"


def main() -> int:
    txt = TEX.read_text(encoding="utf-8")

    # Idempotent break after underscores
    if r"\_\allowbreak{}" not in txt:
        txt = txt.replace(r"\_", r"\_\allowbreak{}")

    # Trim table widths comfortably to eliminate the final 10.1pt box
    txt = txt.replace(
        r"L{3.0cm} L{2.0cm} L{4.0cm} L{3.8cm} L{3.8cm}",
        r"L{2.8cm} L{1.9cm} L{3.9cm} L{3.7cm} L{3.7cm}",
    )
    txt = txt.replace(
        r"L{1.15cm} L{5.1cm} L{10.3cm}",
        r"L{1.15cm} L{4.9cm} L{10.1cm}",
    )

    TEX.write_text(txt, encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = PDF.with_suffix(".log").read_text(errors="replace") if PDF.with_suffix(".log").exists() else ""
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    ov = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    if PDF.exists():
        pi = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        for idx, ch in enumerate(pt.stdout.split("\f")[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)

    kb = round(PDF.stat().st_size / 1024.0, 1) if PDF.exists() else 0.0
    ok = PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks
    print(
        f"=== GLOBAL STARTUP Q&A COMPENDIUM: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
        f"pages={pages} pdf={kb:.1f}KB overfull>10pt={len(ov)} "
        f"(max={max(ov) if ov else 0.0:.1f}pt) errs={len(errs)} blanks={blanks} ==="
    )
    print(f"    PDF: {PDF}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
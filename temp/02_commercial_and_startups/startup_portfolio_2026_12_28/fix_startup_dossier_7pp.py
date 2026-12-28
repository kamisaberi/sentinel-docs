#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/fix_startup_dossier_7pp.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

MASTER_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/startup_portfolio_master_table")
TEX = MASTER_DIR / "main.tex"
PDF = MASTER_DIR / "main.pdf"


def main() -> int:
    txt = TEX.read_text(encoding="utf-8")

    # 1. Fix unescaped '&', '#', and backticks inside Part I / Table 6
    txt = txt.replace(
        r"\section*{Part I. Master Portfolio & Viability Matrices}",
        r"\section*{Part I. Master Portfolio \& Viability Matrices}",
    )
    txt = txt.replace("bundle #11 in Aryorithm and #13 in ProtoProof", r"bundle \#11 in Aryorithm and \#13 in ProtoProof")
    txt = txt.replace("`.spkg`", r"\nolinkurl{.spkg}")
    txt = txt.replace("`Sentinel-50-CPS`", r"\nolinkurl{Sentinel-50-CPS}")
    # Catch any remaining stray backtick spans safely
    txt = re.sub(r"`([^`]+)`", r"\\nolinkurl{\1}", txt)

    # 2. Tighten \prof vertical padding slightly to pull the 246-char orphan onto page 7
    txt = txt.replace(r"\vspace{5pt}%" + "\n" + r"  {\hrule height 0.5pt}\vspace{2.5pt}%", r"\vspace{2.8pt}%" + "\n" + r"  {\hrule height 0.45pt}\vspace{1.6pt}%")
    txt = txt.replace(r"\par\vspace{1.2pt}%", r"\par\vspace{0.5pt}%")
    txt = txt.replace(r"  \vspace{2pt}%", r"  \vspace{1pt}%")

    TEX.write_text(txt, encoding="utf-8")

    for ext in ("main.aux", "main.out", "main.toc"):
        p = MASTER_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (MASTER_DIR / "main.log").read_text(errors="replace") if (MASTER_DIR / "main.log").exists() else ""
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    if errs:
        print("  [ERRORS]:", errs[:10])

    pages = "0"
    blanks = []
    per_page = []
    missing = []
    if PDF.exists():
        pi = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            cl = len(ch.strip())
            per_page.append(cl)
            if cl < 20:
                blanks.append(idx)
        for i in range(1, 20):
            if f"Item #{i}." not in pt.stdout:
                missing.append(f"Item #{i}.")

    kb = round(PDF.stat().st_size / 1024.0, 1) if PDF.exists() else 0.0
    ok = PDF.exists() and r2.returncode == 0 and pages == "7" and len(overfull) == 0 and len(blanks) == 0 and len(missing) == 0
    print(
        f"=== MASTER STARTUP DOSSIER v2: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
        f"pages={pages} size={kb:.1f} KB overfull>10pt={len(overfull)} "
        f"(max={max(overfull) if overfull else 0.0:.1f}pt) blanks={blanks} missing={missing} ==="
    )
    print(f"    chars_per_page={per_page}")
    print(f"    PDF: {PDF}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
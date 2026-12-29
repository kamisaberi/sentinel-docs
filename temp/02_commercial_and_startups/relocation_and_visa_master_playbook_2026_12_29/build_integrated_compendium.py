#!/usr/bin/env python3
"""
Master Integrator: Combines ALL mobility deliverables into ONE unified .md and ONE unified pure B&W .pdf.
Included:
  Part I   : Volumes 1-4 (4 documents)
  Part II  : Standalone 2-page Technical Dossiers EN & DE B2 (2 documents)
  Part III : Date-Free Reusable Application Vault Kits 01-03 (3 documents)
  Part IV  : Complete 2D Country x Topic Matrix (00_2d_matrix_index + all 69 playbooks = 70 documents)
Total: 79 integrated documents.
Cross-ref (NOT duplicated): ../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}
"""
from pathlib import Path
import re
import subprocess
import sys

BASE = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29")
TK = BASE / "reusable_application_toolkit"
MX = BASE / "country_topic_matrix"
MX_TEX = MX / "_tex_build"
BUILD = BASE / "_integrated_build"
BUILD.mkdir(parents=True, exist_ok=True)

OUT_MD = BASE / "MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.md"
OUT_PDF = BASE / "MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.pdf"

PART_ITEMS = [
    (
        "Part I -- Core Strategic Playbooks (Volumes 1--4)",
        "Part I: Core Strategic Playbooks",
        [
            ("Volume 1: Master Relocation & Visa Playbook", BASE / "relocation_and_visa_master_playbook_2026_12_29.md", BASE / "main.tex"),
            ("Volume 2: 12 Non-Startup Alternative Pathways", BASE / "alternative_relocation_pathways_vol2_2026_12_29.md", BASE / "vol2_main.tex"),
            ("Volume 3: Personalized DACH Execution Plan", BASE / "dach_execution_plan_vol3_2026_12_29.md", BASE / "vol3_main.tex"),
            ("Volume 4: Verified Targets, Urgent Scholarships & Master Index", BASE / "verified_targets_and_scholarship_kit_vol4_2026_12_29.md", BASE / "vol4_main.tex"),
        ],
    ),
    (
        "Part II -- Standalone 2-Page Defensive Technical Dossiers",
        "Part II: Technical Dossiers",
        [
            ("English Technical Dossier (2 pp.)", BASE / "outbound_dossier_en_2026_12_29.md", BASE / "dossier_en.tex"),
            ("German B2 Technical Dossier (2 pp.)", BASE / "outbound_dossier_de_2026_12_29.md", BASE / "dossier_de.tex"),
        ],
    ),
    (
        "Part III -- Date-Free Reusable Application Vault",
        "Part III: Reusable Application Vault",
        [
            ("Toolkit 01: Jobs, Cover Letters, Outreach & Chancenkarte", TK / "01_job_and_chancenkarte_kit.md", TK / "kit01.tex"),
            ("Toolkit 02: PhD, RSE, Scholarships & Referee Drafts", TK / "02_phd_rse_and_scholarship_kit.md", TK / "kit02.tex"),
            ("Toolkit 03: Co-Founder Brief, Freelance LOI & Audits", TK / "03_cofounder_freelance_and_advisory_kit.md", TK / "kit03.tex"),
        ],
    ),
]

COUNTRY_ORDER = [
    ("germany", "Germany"),
    ("austria", "Austria"),
    ("netherlands", "Netherlands"),
    ("sweden", "Sweden"),
    ("finland", "Finland"),
    ("france", "France"),
    ("estonia", "Estonia"),
    ("united_kingdom", "United Kingdom"),
    ("hungary", "Hungary"),
    ("spain", "Spain"),
    ("italy", "Italy"),
    ("portugal", "Portugal"),
    ("australia", "Australia"),
    ("japan", "Japan"),
    ("south_korea", "South Korea"),
    ("armenia", "Armenia"),
    ("turkiye", "Türkiye"),
    ("uae", "UAE"),
    ("us_canada_advisory", "US & Canada Advisory"),
]


def shift_md_headings(text: str, shift: int = 2) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            m = re.match(r"^(#{1,6})\s+(.*)$", line)
            if m:
                level = min(6, len(m.group(1)) + shift)
                out.append("#" * level + " " + m.group(2))
                continue
        out.append(line)
    return "\n".join(out)


def extract_tex_body(tex_path: Path) -> str:
    raw = tex_path.read_text(encoding="utf-8")
    m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", raw, flags=re.S)
    if not m:
        raise ValueError(f"Could not locate document body in {tex_path}")
    body = m.group(1).strip()
    # Apply harmless in-memory overfull polish for Vol 1 (never modifies source file)
    if tex_path.name == "main.tex":
        body = body.replace(
            r"\texttt{10.5281/zenodo.23598779}",
            r"\texttt{10.5281/\allowbreak zenodo.23598779}",
        )
        body = body.replace(
            r"\texttt{aarch64-linux-gnu-g++}, \texttt{qemu-aarch64}, \texttt{syft}, and \texttt{cyclonedx-py}",
            r"\texttt{aarch64-\allowbreak linux-\allowbreak gnu-\allowbreak g++}, \texttt{qemu-\allowbreak aarch64}, \texttt{syft}, and \texttt{cyclonedx-\allowbreak py}",
        )
        body = body.replace(
            r"Funded PhDs (DE/FR/NL/Nordics/AT)",
            r"Funded PhDs (DE / FR / NL / Nordics / AT)",
        )
    # Remove duplicate centered title banners only? Keep them styled nicely as section banners
    def demote_cmd(src: str, cmd: str, fmt_prefix: str, fmt_suffix: str) -> str:
        pat = re.compile(r"\\" + cmd + r"\*?\{")
        out = []
        pos = 0
        while True:
            m = pat.search(src, pos)
            if not m:
                out.append(src[pos:])
                break
            out.append(src[pos:m.start()])
            i = m.end()
            depth = 1
            while i < len(src) and depth > 0:
                ch = src[i]
                if ch == "\\":
                    i += 2
                    continue
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                i += 1
            title = src[m.end():i - 1]
            out.append(fmt_prefix + title + fmt_suffix)
            pos = i
        return "".join(out)

    body = demote_cmd(
        body,
        "section",
        "\n\\par\\medskip\\noindent{\\normalsize\\bfseries ",
        "}\\par\\vspace{1.5pt}\\hrule\\vspace{3pt}\\normalsize\n",
    )
    body = demote_cmd(
        body,
        "subsection",
        "\n\\par\\smallskip\\noindent{\\small\\bfseries ",
        "}\\par\\vspace{1.5pt}\\normalsize\n",
    )
    # Ensure short unbreakable longtable split does not complain on Vol 1/3 inside master doc
    return body


def safe_tex_label(s: str) -> str:
    rep = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_\allowbreak ",
        "ü": r'\"u',
        "ä": r'\"a',
        "ö": r'\"o',
        "Ü": r'\"U',
        "Ä": r'\"A',
        "Ö": r'\"O',
        "ß": r"\ss{}",
        "×": r"$\times$",
        "--": "--",
    }
    out = s
    for k, v in rep.items():
        out = out.replace(k, v)
    return out


# Gather Part IV playbooks deterministically
part4_groups = []
total_playbooks = 0
for c_dir, c_label in COUNTRY_ORDER:
    folder = MX / c_dir
    if not folder.is_dir():
        continue
    mds = sorted(folder.glob("*.md"))
    items = []
    for mp in mds:
        slug = mp.stem
        tp = MX_TEX / f"{c_dir}__{slug}.tex"
        if not tp.exists():
            continue
        first_line = mp.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        short_title = first_line.split("—", 1)[1].strip() if "—" in first_line else slug.replace("_", " ").title()
        items.append((short_title, mp, tp))
        total_playbooks += 1
    if items:
        part4_groups.append((c_dir, c_label, items))

# Verify expected count
included_count = 0
md_chunks = [
    "# Blackbox Sentinel / Aryorithm: Master Integrated Mobility, Visa, Job, PhD & Relocation Compendium",
    "",
    "**Author & Chief Systems Architect:** Kamran Saberifard  ",
    "**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
    "**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  ",
    "**Baseline Date:** December 29, 2026  ",
    "**Profile Anchor:** Age 35+ `[CONFIRM: 35 / 36-40 / 41+]` | German B2 `[CONFIRM cert]` | English near-C1 `[CONFIRM cert]` | M.Sc. Computer Engineering `[CONFIRM month]` | Single | Liquid savings outside Iran: **USD 30,000** (`~EUR 28,098` at `EUR/USD = 1.0677`)  ",
    "**Canonical Startup Q&A Bank (Cross-Referenced, Not Duplicated):** `../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}` (18 jurisdictions x 19 venture titles, 114 title-specific Q&As, 29 pp.)  ",
    "",
    "> **Scope & Legal Notice:** Consolidated reference uniting Volumes 1–4, standalone EN/DE 2-page technical dossiers, date-free Reusable Application Toolkits 01–03, the 2D Matrix Index, and all individual `(Country, Topic)` playbooks. Strategic planning material—not legal, tax, export-control, or sanctions advice. Always verify official portals on the date of filing.",
    "",
    "---",
    "",
    "## Integrated Table of Contents",
    "",
]

# Build Markdown TOC
for part_title, _, items in PART_ITEMS:
    md_chunks.append(f"* **{part_title}**")
    for lbl, _, _ in items:
        md_chunks.append(f"  * {lbl}")
md_chunks.append(f"* **Part IV — Complete 2D Country x Topic Matrix (Index + {total_playbooks} Playbooks)**")
md_chunks.append("  * Master 2D Matrix Index")
for _, c_label, items in part4_groups:
    md_chunks.append(f"  * {c_label} ({len(items)} playbooks)")
md_chunks += ["", "---", ""]

# Build LaTeX body
tex_parts = []

# Parts I-III
for part_title, header_lbl, items in PART_ITEMS:
    md_chunks += [f"# {part_title}", "", "---", ""]
    tex_parts.append(
        r"\clearpage" + "\n"
        r"\renewcommand{\CurrentPart}{" + safe_tex_label(header_lbl) + "}\n"
        r"\phantomsection\addcontentsline{toc}{section}{" + safe_tex_label(part_title) + "}\n"
        r"\vspace*{0.22\textheight}" + "\n"
        r"\begin{center}" + "\n"
        r"\rule{0.72\textwidth}{1.0pt}\\[10pt]" + "\n"
        r"{\Large\bfseries " + safe_tex_label(part_title) + r"}\\[10pt]" + "\n"
        r"\rule{0.72\textwidth}{0.6pt}" + "\n"
        r"\end{center}" + "\n"
        r"\clearpage" + "\n"
    )
    for lbl, mp, tp in items:
        md_chunks += [f"## {lbl}", "", shift_md_headings(mp.read_text(encoding="utf-8"), 2), "", "---", ""]
        body = extract_tex_body(tp)
        tex_parts.append(
            r"\phantomsection\addcontentsline{toc}{subsection}{" + safe_tex_label(lbl) + "}\n"
            + r"\normalsize" + "\n"
            + body + "\n"
            + r"\clearpage" + "\n"
        )
        included_count += 1

# Part IV
p4_title = f"Part IV -- Complete 2D Country x Topic Matrix (Index + {total_playbooks} Playbooks)"
md_chunks += [f"# {p4_title}", "", "---", ""]
tex_parts.append(
    r"\clearpage" + "\n"
    r"\renewcommand{\CurrentPart}{Part IV: 2D Country x Topic Matrix}" + "\n"
    r"\phantomsection\addcontentsline{toc}{section}{" + safe_tex_label(p4_title) + "}\n"
    r"\vspace*{0.22\textheight}" + "\n"
    r"\begin{center}" + "\n"
    r"\rule{0.72\textwidth}{1.0pt}\\[10pt]" + "\n"
    r"{\Large\bfseries " + safe_tex_label(p4_title) + r"}\\[6pt]" + "\n"
    r"{\normalsize 19 Country / Advisory Folders --- Every Valid Pathway Playbook}\\[10pt]" + "\n"
    r"\rule{0.72\textwidth}{0.6pt}" + "\n"
    r"\end{center}" + "\n"
    r"\clearpage" + "\n"
)

# Master 2D Index
idx_md = MX / "00_2d_matrix_index.md"
idx_tex = MX_TEX / "00_2d_matrix_index.tex"
md_chunks += ["## Master 2D Matrix Index", "", shift_md_headings(idx_md.read_text(encoding="utf-8"), 2), "", "---", ""]
tex_parts.append(
    r"\phantomsection\addcontentsline{toc}{subsection}{Master 2D Matrix Index}" + "\n"
    + extract_tex_body(idx_tex) + "\n"
    + r"\clearpage" + "\n"
)
included_count += 1

# All 69 playbooks grouped by country
for _, c_label, items in part4_groups:
    md_chunks += [f"## {c_label} ({len(items)} Playbooks)", ""]
    tex_parts.append(
        r"\phantomsection\addcontentsline{toc}{subsection}{"
        + safe_tex_label(f"{c_label} ({len(items)} Playbooks)")
        + "}\n"
    )
    for lbl, mp, tp in items:
        md_chunks += [f"### {c_label}: {lbl}", "", shift_md_headings(mp.read_text(encoding="utf-8"), 3), "", "---", ""]
        tex_parts.append(
            r"\phantomsection\addcontentsline{toc}{subsubsection}{"
            + safe_tex_label(f"{c_label}: {lbl}")
            + "}\n"
            + extract_tex_body(tp) + "\n"
            + r"\clearpage" + "\n"
        )
        included_count += 1

# Write integrated Markdown
OUT_MD.write_text("\n".join(md_chunks) + "\n", encoding="utf-8")
print(f"Wrote {OUT_MD.name} ({OUT_MD.stat().st_size:,} bytes, {included_count} integrated documents)")

# Write integrated LaTeX master wrapper
master_tex = (
    r"\documentclass[10pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}" + "\n"
    r"\usepackage[utf8]{inputenc}" + "\n"
    r"\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,margin=1.55cm,top=1.7cm,bottom=1.7cm]{geometry}" + "\n"
    r"\usepackage{microtype}" + "\n"
    r"\usepackage{booktabs}" + "\n"
    r"\usepackage{longtable}" + "\n"
    r"\usepackage{array}" + "\n"
    r"\usepackage{enumitem}" + "\n"
    r"\usepackage{parskip}" + "\n"
    r"\usepackage{titlesec}" + "\n"
    r"\usepackage{fancyhdr}" + "\n"
    r"\usepackage[hidelinks,bookmarksnumbered=false,bookmarksopen=true,bookmarksopenlevel=2]{hyperref}" + "\n"
    r"\hypersetup{pdftitle={Blackbox Sentinel / Aryorithm: Master Integrated Mobility Compendium (Dec 29, 2026)},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\setcounter{tocdepth}{3}" + "\n"
    r"\setlist[itemize]{leftmargin=1.35em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlist[enumerate]{leftmargin=1.45em,itemsep=1.8pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{4pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.14}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\newcommand{\CurrentPart}{Master Integrated Compendium}" + "\n"
    r"\pagestyle{fancy}" + "\n"
    r"\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{\CurrentPart}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Kamran Saberifard}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Blackbox Sentinel / Aryorithm --- Pure B\&W Integrated Mobility Compendium (Dec 29, 2026)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}" + "\n"
    r"\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    # Cover Page
    r"\thispagestyle{empty}" + "\n"
    r"\vspace*{0.14\textheight}" + "\n"
    r"\begin{center}" + "\n"
    r"\rule{\textwidth}{1.2pt}\\[14pt]" + "\n"
    r"{\LARGE\bfseries Blackbox Sentinel / Aryorithm}\\[8pt]" + "\n"
    r"{\Large\bfseries Master Integrated Mobility, Visa, Job, PhD\\\& Relocation Compendium}\\[12pt]" + "\n"
    r"\rule{0.6\textwidth}{0.7pt}\\[10pt]" + "\n"
    r"{\normalsize Unified Single-Volume Edition --- " + str(included_count) + r" Integrated Documents}\\[4pt]" + "\n"
    r"{\small Volumes 1--4 $\cdot$ Standalone Technical Dossiers (EN \& DE B2) $\cdot$ Reusable Application Vault (01--03)\\" + "\n"
    r"Master 2D Matrix Index $\cdot$ " + str(total_playbooks) + r" Individual Country $\times$ Topic Playbooks}\\[14pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[14pt]" + "\n"
    r"\small" + "\n"
    r"\textbf{Author \& Chief Systems Architect:} Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\texttt{kamran.saberifard@stu.mehrastan.ac.ir} \;|\; \texttt{kamran.saberifard@aryorithm.com} \;|\; \texttt{https://www.aryorithm.com}\\[8pt]" + "\n"
    r"\textbf{Baseline Date:} December 29, 2026 \;|\; \textbf{Format:} Pure Black-and-White Single-Volume Master Edition\\[14pt]" + "\n"
    r"\end{center}" + "\n"
    r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize" + "\n"
    r"\textbf{Profile Anchor:} Age 35+ [CONFIRM: 35 / 36--40 / 41+] \;|\; German B2 [CONFIRM cert] \;|\; English near-C1 [CONFIRM cert] \;|\; M.Sc.\ Computer Engineering [CONFIRM month] \;|\; Single \;|\; Accessible liquid savings outside Iran: \textbf{USD~30,000} ($\approx$EUR~28,098 at EUR/USD~1.0677).\\[3pt]" + "\n"
    r"\textbf{Canonical Startup Q\&A Cross-Reference (Not Duplicated Here):} \texttt{../\allowbreak startup\_\allowbreak portfolio\_\allowbreak 2026\_\allowbreak 12\_\allowbreak 28/\allowbreak global\_\allowbreak startup\_\allowbreak committee\_\allowbreak qa\_\allowbreak and\_\allowbreak requirements.\{md,pdf\}} (18 jurisdictions $\times$ 19 venture titles, 114 title-specific Q\&As, 29~pp.).\\[3pt]" + "\n"
    r"\textbf{Disclaimer:} Strategic planning compendium---not legal, tax, export-control, or sanctions advice. Verify official government portals prior to every filing.}}" + "\n"
    r"\clearpage" + "\n"
    # Table of Contents
    r"\renewcommand{\CurrentPart}{Table of Contents}" + "\n"
    r"\small" + "\n"
    r"\tableofcontents" + "\n"
    r"\normalsize" + "\n"
    + "\n".join(tex_parts) + "\n"
    r"\end{document}" + "\n"
)

master_tex_path = BUILD / "integrated_main.tex"
master_tex_path.write_text(master_tex, encoding="utf-8")
print(f"Wrote {master_tex_path} ({master_tex_path.stat().st_size:,} bytes)")

# Compile 3 passes so TOC, bookmarks, and page refs converge completely
for p in range(1, 4):
    print(f"Running pdflatex pass {p}/3...")
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "integrated_main.tex"],
        cwd=BUILD,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if res.returncode != 0:
        log_tail = (BUILD / "integrated_main.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-40:]
        print("\n".join(log_tail))
        raise RuntimeError(f"pdflatex failed on pass {p} — see lines above.")

OUT_PDF.write_bytes((BUILD / "integrated_main.pdf").read_bytes())

log_text = (BUILD / "integrated_main.log").read_text(encoding="utf-8", errors="ignore")
severe = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
minor = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([0-9]+\.", ln)]
print(f"\nDONE: {OUT_PDF.name} ({OUT_PDF.stat().st_size:,} bytes)")
print(f"LOG SUMMARY: severe(>10pt/err/missing)={len(severe)}, minor_overfull={len(minor)}")
for ln in (severe + minor)[:20]:
    print("  ", ln)
sys.exit(0)

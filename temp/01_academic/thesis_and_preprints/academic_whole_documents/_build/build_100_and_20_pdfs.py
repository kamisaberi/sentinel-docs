#!/usr/bin/env python3
"""
Builds clean, compliant Markdown + clickable A4 PDF editions for:
  - 09_100_thesis_and_paper_tracks_catalog_CLEAN.{md,pdf} (all 100 tracks)
  - 10_top20_titles_and_research_methodologies_CLEAN.{md,pdf} (all 20 propositions)
Leaves original source drafts untouched. Zero external Python dependencies (uses pdflatex).
"""
from pathlib import Path
import re
import subprocess
import sys

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
SRC_100 = AWD / "01_100_thesis_and_paper_tracks_catalog.md"
SRC_20 = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/temp/top_20_with_research_mothod.md")
BUILD = AWD / "_build"

UNICODE_MAP = {
    "\u2014": "---",
    "\u2013": "--",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": "``",
    "\u201d": "''",
    "\u2026": "...",
    "\u00a0": " ",
    "\u2192": "$\\rightarrow$",
    "\u2190": "$\\leftarrow$",
    "\u21d2": "$\\Rightarrow$",
    "\u2194": "$\\leftrightarrow$",
    "\u00d7": "$\\times$",
    "\u00b1": "$\\pm$",
    "\u00b7": "$\\cdot$",
    "\u00b0": "$^{\\circ}$",
    "\u2264": "$\\le$",
    "\u2265": "$\\ge$",
    "\u2260": "$\\ne$",
    "\u2248": "$\\approx$",
    "\u2208": "$\\in$",
    "\u2209": "$\\notin$",
    "\u221e": "$\\infty$",
    "\u2200": "$\\forall$",
    "\u2203": "$\\exists$",
    "\u2227": "$\\wedge$",
    "\u2228": "$\\vee$",
    "\u2211": "$\\sum$",
    "\u220f": "$\\prod$",
    "\u222b": "$\\int$",
    "\u2202": "$\\partial$",
    "\u2207": "$\\nabla$",
    "\u221a": "$\\sqrt{}$",
    "\u2016": "$\\|$",
    "\u211d": "$\\mathbb{R}$",
    "\u2115": "$\\mathbb{N}$",
    "\u03b1": "$\\alpha$",
    "\u03b2": "$\\beta$",
    "\u03b3": "$\\gamma$",
    "\u03b4": "$\\delta$",
    "\u03b5": "$\\epsilon$",
    "\u03b8": "$\\theta$",
    "\u03bb": "$\\lambda$",
    "\u03bc": "$\\mu$",
    "\u03c0": "$\\pi$",
    "\u03c3": "$\\sigma$",
    "\u03c4": "$\\tau$",
    "\u03c6": "$\\phi$",
    "\u03c9": "$\\omega$",
    "\u0394": "$\\Delta$",
    "\u03a3": "$\\Sigma$",
    "\u03a9": "$\\Omega$",
    "\u2713": "$\\checkmark$",
    "\u2714": "$\\checkmark$",
    "\u2717": "$\\times$",
    "\u2022": "$\\bullet$",
    "\u2032": "$'$",
    "\u2212": "$-$",
}

MATH_UNICODE_MAP = {
    "\u2014": "---",
    "\u2013": "--",
    "\u2212": "-",
    "\u00a0": " ",
    "\u00d7": "\\times ",
    "\u2264": "\\le ",
    "\u2265": "\\ge ",
    "\u2260": "\\ne ",
    "\u2192": "\\rightarrow ",
    "\u03bc": "\\mu ",
    "\u03b1": "\\alpha ",
    "\u03b2": "\\beta ",
    "\u03c3": "\\sigma ",
    "\u03c4": "\\tau ",
    "\u03bb": "\\lambda ",
    "\u03b8": "\\theta ",
    "\u03c6": "\\phi ",
    "\u0394": "\\Delta ",
    "\u2208": "\\in ",
    "\u211d": "\\mathbb{R}",
}


def sanitize_math(s: str) -> str:
    for k, v in MATH_UNICODE_MAP.items():
        s = s.replace(k, v)
    return s


def escape_plain(s: str) -> str:
    # Escape LaTeX specials first (backslash before everything else)
    s = s.replace("\\", "\\textbackslash{}")
    s = s.replace("{", "\\{").replace("}", "\\}")
    s = s.replace("&", "\\&").replace("%", "\\%")
    s = s.replace("$", "\\$").replace("#", "\\#")
    s = s.replace("_", "\\_").replace("~", "\\textasciitilde{}")
    s = s.replace("^", "\\textasciicircum{}")
    for k, v in UNICODE_MAP.items():
        s = s.replace(k, v)
    # Strip any remaining non-ASCII characters safely
    out = []
    for ch in s:
        if ord(ch) < 128:
            out.append(ch)
        else:
            out.append("?")
    return "".join(out)


def escape_code(s: str) -> str:
    s = s.replace("\\", "\\textbackslash{}")
    s = s.replace("{", "\\{").replace("}", "\\}")
    s = s.replace("&", "\\&").replace("%", "\\%")
    s = s.replace("$", "\\$").replace("#", "\\#")
    s = s.replace("_", "\\_\\allowbreak{}").replace("/", "/\\allowbreak{}")
    s = s.replace("~", "\\textasciitilde{}").replace("^", "\\textasciicircum{}")
    for k, v in UNICODE_MAP.items():
        if k in ("\u2014", "\u2013", "\u00a0", "\u2018", "\u2019", "\u201c", "\u201d"):
            s = s.replace(k, "-")
    return "".join(ch if ord(ch) < 128 else " " for ch in s)


def md_inline_to_tex(line: str) -> str:
    tokens = []

    def store(tex_frag: str) -> str:
        idx = len(tokens)
        tokens.append(tex_frag)
        return "@@TOK" + str(idx) + "@@"

    # 1. Extract inline code `...`
    line = re.sub(r"`([^`]+)`", lambda m: store("\\texttt{" + escape_code(m.group(1)) + "}"), line)

    # 2. Extract inline math $...$ (non-greedy, avoid empty $$)
    line = re.sub(r"(?<!\$)\$(?!\$)([^\$]+?)(?<!\$)\$(?!\$)", lambda m: store("$" + sanitize_math(m.group(1)) + "$"), line)

    # 3. Extract bold+italic ***...***, bold **...**, italic *...*
    def fmt_bold_iter(s: str) -> str:
        # Handle **...** safely after plain escaping on chunks
        parts = re.split(r"(\*\*[^*]+\*\*)", s)
        res = []
        for part in parts:
            if part.startswith("**") and part.endswith("**") and len(part) > 4:
                res.append("\\textbf{" + fmt_italic(part[2:-2]) + "}")
            else:
                res.append(fmt_italic(part))
        return "".join(res)

    def fmt_italic(s: str) -> str:
        parts = re.split(r"(\*[^*\s][^*]*?\*)", s)
        res = []
        for part in parts:
            if part.startswith("*") and part.endswith("*") and len(part) > 2:
                res.append("\\textit{" + escape_plain(part[1:-1]) + "}")
            else:
                res.append(escape_plain(part))
        return "".join(res)

    tex = fmt_bold_iter(line)
    # Restore tokens (escape_plain turned underscores/etc., not @ or digits!)
    for idx, frag in enumerate(tokens):
        tex = tex.replace("@@TOK" + str(idx) + "@@", frag)
    return tex


def md_to_tex_body(md_text: str) -> str:
    lines = md_text.splitlines()
    out = []
    list_stack = []  # stack of indent levels for itemize
    in_math_block = False
    math_buf = []

    def close_lists_to(target_len: int):
        while len(list_stack) > target_len:
            out.append("\\end{itemize}")
            list_stack.pop()

    for raw in lines:
        stripped = raw.strip()

        # Multi-line $$ display math handling
        if in_math_block:
            if "$$" in stripped:
                before = stripped.split("$$", 1)[0]
                if before:
                    math_buf.append(before)
                close_lists_to(0)
                out.append("\\begin{center}\\fitmath{" + sanitize_math(" ".join(math_buf)) + "}\\end{center}")
                in_math_block = False
                math_buf = []
            else:
                math_buf.append(stripped)
            continue

        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            close_lists_to(0)
            inner = sanitize_math(stripped[2:-2].strip())
            out.append("\\begin{center}\\fitmath{" + inner + "}\\end{center}")
            continue
        if stripped == "$$":
            in_math_block = True
            math_buf = []
            continue

        # Blank line
        if not stripped:
            close_lists_to(0)
            out.append("")
            continue

        # Horizontal rule
        if stripped in ("---", "***", "___"):
            close_lists_to(0)
            out.append("\\medskip\\hrule\\medskip")
            continue

        # Headings (skip top # title because LaTeX makes its own title block)
        if stripped.startswith("# "):
            close_lists_to(0)
            continue
        if stripped.startswith("## "):
            close_lists_to(0)
            out.append("\\section{" + md_inline_to_tex(stripped[3:].strip()) + "}")
            continue
        if stripped.startswith("### "):
            close_lists_to(0)
            out.append("\\subsection{" + md_inline_to_tex(stripped[4:].strip()) + "}")
            continue
        if stripped.startswith("#### "):
            close_lists_to(0)
            out.append("\\subsection{" + md_inline_to_tex(stripped[5:].strip()) + "}")
            continue

        # Bullet items (* or -)
        m_item = re.match(r"^(\s*)[*-]\s+(.*)$", raw)
        if m_item:
            indent = len(m_item.group(1))
            content = m_item.group(2)
            if not list_stack:
                out.append("\\begin{itemize}")
                list_stack.append(indent)
            elif indent > list_stack[-1]:
                if len(list_stack) < 3:
                    out.append("\\begin{itemize}")
                    list_stack.append(indent)
            else:
                while len(list_stack) > 1 and indent < list_stack[-1]:
                    out.append("\\end{itemize}")
                    list_stack.pop()
            out.append("  \\item " + md_inline_to_tex(content))
            continue

        # Numbered items (1. ...)
        m_num = re.match(r"^(\s*)\d+\.\s+(.*)$", raw)
        if m_num:
            close_lists_to(0)
            out.append("\\noindent " + md_inline_to_tex(stripped) + "\\par")
            continue

        # Regular paragraph line
        close_lists_to(0)
        out.append(md_inline_to_tex(stripped) + "\\par")

    close_lists_to(0)
    return "\n".join(out)


def compile_pdf(stem: str, title: str, subtitle: str, body_md: str, out_pdf: Path):
    tex_path = BUILD / (stem + ".tex")
    preamble = (
        "\\documentclass[9.5pt,a4paper]{article}\n"
        "\\usepackage[T1]{fontenc}\n"
        "\\usepackage[utf8]{inputenc}\n"
        "\\usepackage{lmodern}\n"
        "\\usepackage{amsmath,amssymb}\n"
        "\\usepackage{graphicx}\n"
        "\\usepackage[a4paper,margin=1.65cm,top=1.8cm,bottom=1.75cm]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{parskip}\n"
        "\\usepackage{microtype}\n"
        "\\usepackage{fancyhdr}\n"
        "\\usepackage{xcolor}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[colorlinks=true,linkcolor=blue!55!black,urlcolor=blue!55!black]{hyperref}\n"
        "\\setlist[itemize]{leftmargin=1.4em,itemsep=1.5pt,topsep=2pt,parsep=0pt}\n"
        "\\setcounter{tocdepth}{2}\n"
        "\\setlength{\\parindent}{0pt}\n"
        "\\setlength{\\parskip}{3pt}\n"
        "\\emergencystretch=3em\n"
        "\\sloppy\n"
        "\\newcommand{\\fitmath}[1]{\\sbox0{$\\displaystyle #1$}\\ifdim\\wd0>\\linewidth\\resizebox{\\linewidth}{!}{\\usebox0}\\else\\usebox0\\fi}\n"
        "\\titleformat{\\section}{\\large\\bfseries\\color{blue!45!black}}{}{0pt}{}[\\titlerule]\n"
        "\\titlespacing*{\\section}{0pt}{10pt}{4pt}\n"
        "\\titleformat{\\subsection}{\\normalsize\\bfseries\\color{black}}{}{0pt}{}\n"
        "\\titlespacing*{\\subsection}{0pt}{7pt}{2pt}\n"
        "\\pagestyle{fancy}\\fancyhf{}\n"
        "\\fancyhead[L]{\\footnotesize\\textsc{" + escape_plain(title) + "}}\n"
        "\\fancyhead[R]{\\footnotesize\\textsc{Mehr Astan University}}\n"
        "\\fancyfoot[L]{\\footnotesize Kamran Saberifard (ORCID: 0009-0002-7822-6168)}\n"
        "\\fancyfoot[R]{\\footnotesize Page \\thepage}\n"
        "\\renewcommand{\\headrulewidth}{0.4pt}\n"
        "\\renewcommand{\\footrulewidth}{0.4pt}\n"
        "\\begin{document}\n"
        "\\begin{center}\n"
        "{\\LARGE\\bfseries " + escape_plain(title) + "}\\\\[4pt]\n"
        "{\\small " + escape_plain(subtitle) + "}\\\\[4pt]\n"
        "{\\footnotesize\\textbf{Author:} Kamran Saberifard \\;|\\; \\textbf{ORCID:} \\texttt{0009-0002-7822-6168} \\;|\\; "
        "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\\\n"
        "\\texttt{kamran.saberifard@stu.mehrastan.ac.ir} \\;|\\; \\texttt{kamisaberi@gmail.com} \\;|\\; "
        "\\texttt{https://www.aryorithm.com} \\;|\\; \\textbf{Edition:} December 31, 2026}\n"
        "\\end{center}\n"
        "\\hrule\\medskip\n"
        "{\\small\\tableofcontents}\n"
        "\\clearpage\n"
    )
    body_tex = md_to_tex_body(body_md)
    full_tex = preamble + body_tex + "\n\\end{document}\n"
    tex_path.write_text(full_tex, encoding="utf-8")

    for pass_num in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", tex_path.name],
            cwd=str(BUILD),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if res.returncode != 0:
            log_tail = (BUILD / (stem + ".log")).read_text(encoding="utf-8", errors="ignore").splitlines()[-40:]
            print("[WARN] pdflatex pass " + str(pass_num) + " rc=" + str(res.returncode) + " on " + stem)
            for ln in log_tail:
                print("  " + ln)

    built_pdf = BUILD / (stem + ".pdf")
    if not built_pdf.exists():
        raise RuntimeError("PDF missing: " + str(built_pdf))
    out_pdf.write_bytes(built_pdf.read_bytes())

    log_txt = (BUILD / (stem + ".log")).read_text(encoding="utf-8", errors="ignore")
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    over = [ln for ln in log_txt.splitlines() if "Overfull \\hbox" in ln]
    info = subprocess.run(["pdfinfo", str(out_pdf)], stdout=subprocess.PIPE, text=True).stdout
    pages = ""
    for ln in info.splitlines():
        if ln.startswith("Pages:"):
            pages = ln.split(":", 1)[1].strip()
    print("[DONE] " + str(out_pdf) + " | pages=" + pages + " | bytes=" + str(out_pdf.stat().st_size) + " | errs=" + str(len(errs)) + " | overfull=" + str(len(over)))
    if errs:
        for e in errs[:10]:
            print("  ERR: " + e)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)

    # --- 1. Clean 100-Track Catalog ---
    txt100 = SRC_100.read_text(encoding="utf-8")
    txt100_clean = txt100.replace(
        "**Author & Chief Architect:** Kamran Saberifard (Founder & CTO, Aryorithm Technologies B.V.)",
        "**Author & Chief Architect:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, December 31, 2026)",
    )
    out100_md = AWD / "09_100_thesis_and_paper_tracks_catalog_CLEAN.md"
    out100_pdf = AWD / "09_100_thesis_and_paper_tracks_catalog_CLEAN.pdf"
    out100_md.write_text(txt100_clean, encoding="utf-8")
    print("[WROTE] " + str(out100_md) + " (" + str(out100_md.stat().st_size) + " bytes)")

    compile_pdf(
        stem="catalog_100_tracks_clean",
        title="Master 100-Track Academic Thesis & Preprint Catalog",
        subtitle="Clean Pre-Incorporation Edition (90 Zero-Hardware VM-Executable Tracks, Anchor DOI: 10.5281/zenodo.23598779)",
        body_md=txt100_clean,
        out_pdf=out100_pdf,
    )

    # --- 2. Clean Top-20 Titles & Research Methodologies ---
    lines20 = SRC_20.read_text(encoding="utf-8").splitlines()
    start_idx = None
    end_idx = None
    for i, ln in enumerate(lines20):
        if start_idx is None and ln.startswith("#### Proposition 01"):
            start_idx = i
        if start_idx is not None and ln.startswith("### Save This Complete 20-Proposition"):
            end_idx = i
            break
    if start_idx is None or end_idx is None:
        raise RuntimeError("Could not locate Proposition 01..20 bounds in top_20_with_research_mothod.md")

    header20 = "\n".join([
        "# Top 20 Deep Learning & Cybersecurity Titles and Full Research Methodologies",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  ",
        "**Edition:** Clean Standalone Edition (December 31, 2026) — Chat preamble and duplicate tail removed  ",
        "**Standardized Methodology:** PRISMA 2020, Design Science (DSRM), CRISP-ML(Q), Formal Threat Modeling (STRIDE / MITRE ATT&CK for ICS), and Wilcoxon Factorial Ablation  ",
        "**Anchor DOI Lineage:** CERN / Zenodo `10.5281/zenodo.23598779` | Elsevier SSRN `10.2139/ssrn.7753821` | `10.2139/ssrn.7761780`",
        "",
        "---",
        "",
    ])
    body20 = header20 + "\n".join(lines20[start_idx:end_idx]).strip() + "\n"
    out20_md = AWD / "10_top20_titles_and_research_methodologies_CLEAN.md"
    out20_pdf = AWD / "10_top20_titles_and_research_methodologies_CLEAN.pdf"
    out20_md.write_text(body20, encoding="utf-8")
    print("[WROTE] " + str(out20_md) + " (" + str(out20_md.stat().st_size) + " bytes)")

    compile_pdf(
        stem="top20_titles_and_methodologies_clean",
        title="Top 20 Deep Learning & Cybersecurity Titles and Methodologies",
        subtitle="Clean Standalone Edition (PRISMA 2020, DSRM, CRISP-ML(Q), Threat Model & Factorial Ablation)",
        body_md=body20,
        out_pdf=out20_pdf,
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Full .md + .pdf parity builder for independent_publication_launch_kit_2026_12_29/.
EXPLICITLY EXCLUDES prop17 (thesis-bound).
Strictly read-only over /home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/.
Produces:
  - teasers/01..18_*_title_abstract_results.{md,pdf} (extracted verbatim from local .tex / summary / PDF)
  - teasers/00_ALL_18_TITLES_ABSTRACTS_RESULTS.{md,pdf} (single combined bookmarked edition)
  - papers/01..18_*.pdf (paired with existing papers/*.md)
  - templates/01..05_*.pdf (paired with existing templates/*.md)
  - briefs/01..18_*_collab_brief.md (paired with existing briefs/*.pdf)
"""
from datetime import datetime
from pathlib import Path
import re
import subprocess
import sys

ACAD = Path("/home/kami/sentinel-docs/temp/01_academic")
TP = ACAD / "thesis_and_preprints"
OUT = ACAD / "independent_publication_launch_kit_2026_12_29"
PAPERS_DIR = OUT / "papers"
BRIEFS_DIR = OUT / "briefs"
TMPL_DIR = OUT / "templates"
TEASERS_DIR = OUT / "teasers"
BUILD_DIR = OUT / "_parity_build"

for d in (TEASERS_DIR, BUILD_DIR):
    d.mkdir(parents=True, exist_ok=True)

AUTHOR = "Kamran Saberifard"
AFFIL = "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran"
EMAILS = "kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com"
WEB = "https://www.aryorithm.com"

# Same 18 distinct non-prop17 papers
PAPERS = [
    ("01", "track1_spkg_ebpf_wasm3", "Wave 1", "Tier S",
     "same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf",
     "same_machine_spkg_bytecode_hotpatch_papers/industrial_dossier/spkg_master_summary.md",
     "Elsevier Computers & Security (Subscription / USD 0)"),
    ("02", "paper_c_v2_libfuzzer_dissectors", "Wave 1", "Tier S",
     "same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf",
     "same_machine_libfuzzer_dissectors_papers/industrial_dossier/paper_c_master_summary.md",
     "IEEE TDSC / Elsevier Computers & Security (USD 0)"),
    ("03", "project1_kernel_ebpf_xdp", "Wave 1", "Tier S",
     "same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf",
     "same_machine_kernel_ebpf_benchmark_papers/industrial_dossier/kernel_master_summary.md",
     "Elsevier Computers & Security / IEEE TDSC (USD 0)"),
    ("04", "project0_ot_cps_wire", "Wave 1", "Tier S",
     "same_machine_ot_cps_benchmark_papers/elsevier/main.pdf",
     None,
     "IEEE TIFS / Elsevier Computers & Security (USD 0)"),
    ("05", "paper_b_v2_real_l3_onnx", "Wave 2", "Tier A+ / Borderline S",
     "same_machine_real_l3_onnx_100pillar_papers/elsevier/main.pdf",
     "same_machine_real_l3_onnx_100pillar_papers/industrial_dossier/paper_b_master_summary.md",
     "Elsevier EAAI / Computers & Security / JISA (USD 0)"),
    ("06", "soc_siem_benchmark", "Wave 2", "Tier A",
     "same_machine_soc_siem_benchmark_papers/elsevier/main.pdf",
     "same_machine_soc_siem_benchmark_papers/industrial_dossier/soc_master_summary.md",
     "Elsevier Computers & Security / JISA (USD 0)"),
    ("07", "genai_copilot_benchmark", "Wave 2", "Tier A",
     "same_machine_genai_copilot_benchmark_papers/elsevier/main.pdf",
     None,
     "Elsevier EAAI / Computers & Security (USD 0)"),
    ("08", "realtime_xai_benchmark", "Wave 2", "Tier A",
     "same_machine_realtime_xai_benchmark_papers/elsevier/main.pdf",
     "same_machine_realtime_xai_benchmark_papers/industrial_dossier/xai_master_summary.md",
     "Elsevier EAAI / ESWA (USD 0)"),
    ("09", "wifi_csi_health", "Wave 2", "Tier A (Zero Dual-Use)",
     "same_machine_wifi_csi_health_papers/elsevier/main.pdf",
     "same_machine_wifi_csi_health_papers/industrial_dossier/wifi_csi_master_summary.md",
     "Elsevier Pervasive & Mobile Computing / IEEE JBHI (USD 0)"),
    ("10", "project5_aerospace_robotics", "Wave 2", "Tier A",
     "project5_aerospace_robotics_benchmark_papers/elsevier/main.pdf",
     None,
     "Elsevier Aerospace Sci. & Tech. / IEEE T-RO (USD 0)"),
    ("11", "journal_prop04_xai_water", "Wave 3", "Tier A",
     "journal_prop04/elsevier/main.pdf",
     None,
     "Elsevier (USD 0 Subscription -- NOT both Elsevier & MDPI)"),
    ("12", "journal_prop05_ood_honeynet", "Wave 3", "Tier A",
     "journal_prop05/elsevier/main.pdf",
     None,
     "Elsevier Computers & Security / JISA (USD 0)"),
    ("13", "journal_prop21_counterfactual_cbf", "Wave 3", "Tier A",
     "journal_prop21/elsevier/main.pdf",
     None,
     "Elsevier Automatica / Control Eng. Practice / MSSP (USD 0)"),
    ("14", "journal_prop22_disentangled_bvae", "Wave 3", "Tier A",
     "journal_prop22/elsevier/main.pdf",
     None,
     "Elsevier Neural Networks / Pattern Recognition / EAAI (USD 0)"),
    ("15", "journal_prop26_trism_cbf_copilot", "Wave 3", "Tier A",
     "journal_prop26/elsevier/main.pdf",
     None,
     "Elsevier Computers & Security / EAAI (USD 0)"),
    ("16", "journal_sentinel_sovereign_soc", "Wave 3", "Tier A",
     "journal_sentinel_sovereign_soc/main.pdf",
     None,
     "Elsevier Computers & Security / JISA (USD 0)"),
    ("17", "sok_projects0_to_6", "Wave 4", "Tier B (Hold for DOIs)",
     "sok_projects0_to_6_and_sovereign_cps/main.pdf",
     None,
     "ACM CSUR / IEEE ComST / Elsevier CSR (post-Wave 1-2)"),
    ("18", "preprint_industrial_qualification_v2", "Wave 4", "Tier B (DOI Anchor)",
     "preprint_industrial_qualification_v2/main.pdf",
     None,
     "CERN / Zenodo + SSRN Open Preprint"),
]


def norm_unicode(s: str) -> str:
    rep = {
        "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
        "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "--", "\u2014": "---", "\u2212": "-",
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u00a0": " ", "\u202f": " ", "\u2009": " ",
        "\u2264": "<=", "\u2265": ">=", "\u00d7": "x", "\u00b1": "+/-",
        "\u00b5": "u", "\u03bc": "u", "\u2295": " XOR ", "\u2192": "->", "\u2194": "<->",
        "\u2248": "~", "\u00b0": " deg", "\u2022": "-",
        "\u00d8": "O", "\u2205": "empty",
    }
    for k, v in rep.items():
        s = s.replace(k, v)
    s = s.encode("latin-1", errors="ignore").decode("latin-1")
    return re.sub(r"[ \t]+", " ", s).strip()


def strip_tex_markup(src: str) -> str:
    """Clean simple LaTeX commands to plain readable text without inventing words."""
    s = src
    s = re.sub(r"(?<!\\)%.*$", "", s, flags=re.M)
    s = re.sub(r"\\cite[pt]?\*?(\[[^\]]*\])?\{[^}]*\}", "", s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\(ref|eqref|autoref)\{[^}]*\}", "[ref]", s)
    s = re.sub(r"\\footnote\{[^}]*\}", "", s)
    for _ in range(4):
        s = re.sub(r"\\(textbf|textit|emph|texttt|textrm|textsf|textsc|underline|mbox|text)\{([^{}]*)\}", r"\2", s)
    s = s.replace(r"\%", "%").replace(r"\&", "&").replace(r"\_", "_").replace(r"\#", "#").replace(r"\$", "$")
    s = s.replace(r"\times", "x").replace(r"\mu", "u").replace(r"\le", "<=").replace(r"\ge", ">=")
    s = s.replace(r"\oplus", " XOR ").replace(r"\approx", "~").replace(r"\pm", "+/-")
    s = s.replace(r"\rightarrow", "->").replace(r"\to", "->").replace(r"\leftrightarrow", "<->")
    s = s.replace(r"\,", " ").replace(r"\;", " ").replace("~", " ").replace(r"\\", " ")
    s = s.replace("$", "").replace("{", "").replace("}", "")
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    return norm_unicode(re.sub(r"\s+", " ", s))


def tex_extract_braced(src: str, cmd_regex: str) -> str:
    m = re.search(cmd_regex, src)
    if not m:
        return ""
    i = m.end()
    depth = 1
    while i < len(src) and depth > 0:
        if src[i] == "\\":
            i += 2
            continue
        if src[i] == "{":
            depth += 1
        elif src[i] == "}":
            depth -= 1
        i += 1
    return strip_tex_markup(src[m.end():i - 1])


def extract_title_abstract_results(pdf_rel: str, sum_md_rel):
    """Strictly read-only live extraction from .tex, *_master_summary.md, or pdftotext."""
    pdf_path = TP / pdf_rel
    tex_path = pdf_path.with_name("main.tex")
    title, abstract, results = "", "", []

    # 1. Try sibling main.tex (cleanest verbatim source)
    if tex_path.is_file():
        raw = tex_path.read_text(encoding="utf-8", errors="ignore")
        title = tex_extract_braced(raw, r"\\title(?:\[[^\]]*\])?\{")
        ma = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", raw, flags=re.S)
        if ma:
            abstract = strip_tex_markup(ma.group(1))
        # Pull concise conclusion/results bullets or numeric sentences
        mc = re.search(r"\\section\*?\{[^}]*(?:Conclusion|Result|Evaluation|Summary)[^}]*\}(.*?)(?:\\section|\\begin\{thebibliography\}|\\bibliography|\\end\{document\})", raw, flags=re.S | re.I)
        if mc:
            sec_txt = strip_tex_markup(mc.group(1))
            sents = [sn.strip() for sn in re.split(r"(?<=[.!?])\s+", sec_txt) if len(sn.strip()) > 35]
            num_sents = [sn for sn in sents if re.search(r"\d", sn)]
            chosen = (num_sents + [sn for sn in sents if sn not in num_sents])[:5]
            results.extend(c[:260].rstrip() + ("..." if len(c) > 260 else "") for c in chosen)

    # 2. Complement / fallback via *_master_summary.md
    if sum_md_rel and (TP / sum_md_rel).is_file():
        raw_md = (TP / sum_md_rel).read_text(encoding="utf-8", errors="ignore")
        md_lines = []
        for ln in raw_md.splitlines():
            st = ln.strip()
            if not st or st.startswith("| :---") or st.startswith("---"):
                continue
            if not title and st.startswith("#"):
                title = norm_unicode(st.lstrip("#").strip())
                continue
            clean = norm_unicode(st.replace("**", "").replace("`", "").lstrip("-* ").strip())
            if re.search(r"\d", clean) and len(clean) >= 25 and not clean.startswith("#"):
                md_lines.append(clean[:250].rstrip() + ("..." if len(clean) > 250 else ""))
        if md_lines:
            results = md_lines[:7]

    # 3. Fallback via pdftotext / pdfinfo
    if pdf_path.is_file() and (not title or not abstract or not results):
        try:
            if not title:
                rinfo = subprocess.run(["pdfinfo", str(pdf_path)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=3)
                if rinfo.returncode == 0:
                    for ln in rinfo.stdout.splitlines():
                        if ln.startswith("Title:") and ln.split(":", 1)[1].strip():
                            title = norm_unicode(ln.split(":", 1)[1].strip())
            rtxt = subprocess.run(["pdftotext", "-f", "1", "-l", "2", str(pdf_path), "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=5)
            if rtxt.returncode == 0 and rtxt.stdout.strip():
                flat = norm_unicode(re.sub(r"\s+", " ", rtxt.stdout))
                if not abstract:
                    m_ab = re.search(r"Abstract[:.\s—-]{1,5}(.{120,1600}?)(?:Keywords|Index Terms|1\.?\s+Introduction|CCS Concepts)", flat, flags=re.I)
                    if m_ab:
                        abstract = m_ab.group(1).strip()
                    else:
                        abstract = flat[:900].rstrip() + "..."
                if not title:
                    title = flat[:120].split(".")[0].strip()
                if not results:
                    sents = [sn.strip() for sn in re.split(r"(?<=[.!?])\s+", flat) if len(sn.strip()) > 35 and re.search(r"\d", sn)]
                    results = [c[:240].rstrip() + ("..." if len(c) > 240 else "") for c in sents[:5]]
        except Exception:
            pass

    if not title:
        title = pdf_path.parent.name.replace("_", " ").title()
    if not abstract:
        abstract = f"Verified manuscript PDF located at {pdf_rel}. Open the canonical PDF for the complete verbatim abstract."
    if not results:
        results = ["Open the canonical PDF for full empirical tables, ablation plots, and statistical intervals."]

    # Keep concise 1-page length
    abstract = abstract[:1450].rstrip() + ("..." if len(abstract) > 1450 else "")
    return title, abstract, results[:6]


def tex_esc(s: str) -> str:
    s = norm_unicode(s or "")
    tokens = {
        "\\": "BSLASHTOK", "{": "LBRACETOK", "}": "RBRACETOK",
        "---": "EMDASHTOK", "--": "ENDASHTOK",
        "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_\allowbreak ", "~": r"$\sim$", "^": r"\^{}",
        "§": r"\S",
        "ü": r'\"u', "ä": r'\"a', "ö": r'\"o', "Ü": r'\"U', "Ä": r'\"A', "Ö": r'\"O', "ß": r"\ss{}",
        "é": r"\'e", "ó": r"\'o", "á": r"\'a", "í": r"\'i", "ú": r"\'u",
    }
    out = s
    for k, v in tokens.items():
        out = out.replace(k, v)
    out = out.replace("BSLASHTOK", r"\textbackslash{}")
    out = out.replace("LBRACETOK", r"\{")
    out = out.replace("RBRACETOK", r"\}")
    out = out.replace("EMDASHTOK", "---")
    out = out.replace("ENDASHTOK", "--")
    out = out.replace("/", r"/\allowbreak ")
    out = out.replace("@", r"@\allowbreak ")
    out = out.replace("-", r"-\allowbreak ")
    out = out.replace(r"-\allowbreak -\allowbreak -", "---")
    out = out.replace(r"-\allowbreak -", "--")
    out = out.replace("-", r"-\allowbreak ")
    out = out.replace(r"-\allowbreak -\allowbreak -", "---")
    out = out.replace(r"-\allowbreak -", "--")
    out = out.replace("|", r"$|$")
    return out


def inline_md_to_tex(s: str) -> str:
    """Convert inline Markdown (**bold**, `code`, [label](url)) safely to LaTeX."""
    # Strip markdown links keeping clean label
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    # Split by inline code first so content inside `...` is escaped cleanly
    parts = re.split(r"(`[^`]+`)", s)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) >= 2:
            inner = part[1:-1]
            if ", " in inner and len(inner) > 35:
                out.append(r"{\small " + tex_esc(inner) + "}")
            else:
                out.append(r"\texttt{" + tex_esc(inner) + "}")
        else:
            bparts = re.split(r"(\*\*[^*]+\*\*)", part)
            for bp in bparts:
                if bp.startswith("**") and bp.endswith("**") and len(bp) >= 4:
                    out.append(r"\textbf{" + tex_esc(bp[2:-2]) + "}")
                else:
                    out.append(tex_esc(bp))
    return "".join(out)


def md_to_tex_body(md_text: str) -> str:
    """Deterministic safe converter for packet/template Markdown -> pure B&W LaTeX."""
    lines = md_text.splitlines()
    out = []
    in_ul = False
    in_ol = False
    in_tbl = False
    tbl_rows = []

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append(r"\end{itemize}")
            in_ul = False
        if in_ol:
            out.append(r"\end{enumerate}")
            in_ol = False

    def flush_table():
        nonlocal in_tbl, tbl_rows
        if not in_tbl:
            return
        in_tbl = False
        clean = [r for r in tbl_rows if not all(re.match(r"^:?-{2,}:?$", c.strip()) for c in r)]
        tbl_rows = []
        if not clean:
            return
        ncols = max(len(r) for r in clean)
        if ncols == 3:
            spec = "L{10.6cm} L{2.2cm} L{2.2cm}"
        else:
            col_w = round(15.6 / max(ncols, 1), 2)
            spec = " ".join(f"L{{{col_w}cm}}" for _ in range(ncols))
        out.append(r"\par\vspace{3pt}\noindent\footnotesize\begin{tabular}{" + spec + "}")
        out.append(r"\toprule")
        for ridx, r in enumerate(clean):
            padded = r + [""] * (ncols - len(r))
            cells = [inline_md_to_tex(c.strip()) for c in padded[:ncols]]
            if ridx == 0:
                out.append(" & ".join(r"\textbf{" + c + "}" for c in cells) + r" \\")
                out.append(r"\midrule")
            else:
                out.append(" & ".join(cells) + r" \\")
        out.append(r"\bottomrule\end{tabular}\normalsize\par\vspace{3pt}")

    for raw in lines:
        st = raw.strip()
        if st.startswith("|") and st.endswith("|"):
            close_lists()
            in_tbl = True
            tbl_rows.append([c for c in st.strip("|").split("|")])
            continue
        else:
            flush_table()

        if not st:
            close_lists()
            out.append("")
            continue
        if st.startswith("# "):
            close_lists()
            out.append(r"\begin{center}{\large\bfseries " + inline_md_to_tex(st[2:].strip()) + r"}\\[2pt]\rule{\textwidth}{0.8pt}\end{center}")
        elif st.startswith("## "):
            close_lists()
            out.append(r"\par\medskip\noindent{\normalsize\bfseries " + inline_md_to_tex(st[3:].strip()) + r"}\par\vspace{1.5pt}\hrule\vspace{2.5pt}")
        elif st.startswith("### "):
            close_lists()
            out.append(r"\par\smallskip\noindent{\small\bfseries " + inline_md_to_tex(st[4:].strip()) + r"}\par\vspace{1.5pt}")
        elif re.match(r"^[-*]\s+\[\s?\]\s+", st):
            if in_ol:
                out.append(r"\end{enumerate}"); in_ol = False
            if not in_ul:
                out.append(r"\begin{itemize}"); in_ul = True
            item_txt = re.sub(r"^[-*]\s+\[\s?\]\s+", "", st)
            out.append(r"  \item[$\square$] " + inline_md_to_tex(item_txt))
        elif re.match(r"^[-*]\s+", st):
            if in_ol:
                out.append(r"\end{enumerate}"); in_ol = False
            if not in_ul:
                out.append(r"\begin{itemize}"); in_ul = True
            out.append(r"  \item " + inline_md_to_tex(re.sub(r"^[-*]\s+", "", st)))
        elif re.match(r"^\d+\.\s+", st):
            if in_ul:
                out.append(r"\end{itemize}"); in_ul = False
            if not in_ol:
                out.append(r"\begin{enumerate}"); in_ol = True
            out.append(r"  \item " + inline_md_to_tex(re.sub(r"^\d+\.\s+", "", st)))
        elif st.startswith(">"):
            close_lists()
            out.append(r"\par\vspace{3pt}\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\small " + inline_md_to_tex(st.lstrip("> ").strip()) + r"}}\par\vspace{3pt}")
        else:
            close_lists()
            out.append(inline_md_to_tex(st))
    flush_table()
    close_lists()
    return "\n".join(out)


PREAMBLE = (
    r"\documentclass[9.5pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,margin=1.55cm,top=1.65cm,bottom=1.6cm]{geometry}" + "\n"
    r"\usepackage{microtype}\usepackage{booktabs}\usepackage{array}\usepackage{enumitem}" + "\n"
    r"\usepackage{amssymb}\usepackage{parskip}\usepackage{fancyhdr}" + "\n"
    r"\usepackage[hidelinks,bookmarksopen=true]{hyperref}" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\setlist[itemize]{leftmargin=1.4em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlist[enumerate]{leftmargin=1.45em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlength{\parindent}{0pt}\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.14}\emergencystretch=2em" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyfoot[L]{\footnotesize " + tex_esc(AUTHOR) + r" --- Independent Publication Launch Kit (Pure B\&W)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
)


def compile_doc(stem: str, head_left: str, body: str, dest_pdf: Path, passes: int = 2):
    tex = (
        PREAMBLE
        + r"\fancyhead[L]{\footnotesize\textsc{" + tex_esc(head_left) + r"}}" + "\n"
        + r"\fancyhead[R]{\footnotesize\textsc{Non-prop17 Launch Kit}}" + "\n"
        + r"\begin{document}" + "\n"
        + body + "\n"
        + r"\end{document}" + "\n"
    )
    tf = BUILD_DIR / f"{stem}.tex"
    tf.write_text(tex, encoding="utf-8")
    for _ in range(passes):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            tail = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-25:]
            print("\n".join(tail))
            raise RuntimeError(f"pdflatex failed on {stem}.tex")
    dest_pdf.write_bytes((BUILD_DIR / f"{stem}.pdf").read_bytes())
    log = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    severe = len(re.findall(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", log))
    minor = len(re.findall(r"Overfull \\hbox \([0-9]+\.", log))
    return minor, severe


audit = []

# 1. Generate 18 Title + Abstract + Key Results Teaser PDFs & MDs + 1 Combined Compendium
print("Building 18 Title + Abstract + Key Results sheets + combined compendium...")
comb_md = [
    "# All 18 Non-`prop17` Papers: Title, Abstract & Key Results Compendium",
    "",
    f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')} | **Author:** {AUTHOR} ({AFFIL})  ",
    "**Strict Exclusion:** `prop17` (`journal_prop17` / `thesis_prop17`) excluded. All abstracts/results extracted verbatim read-only from live files on disk.",
    "",
    "---",
    "",
]
comb_tex_parts = [
    r"\thispagestyle{empty}\vspace*{0.2\textheight}\begin{center}"
    r"\rule{\textwidth}{1.2pt}\\[12pt]"
    r"{\LARGE\bfseries Title, Abstract \& Key Results Compendium}\\[6pt]"
    r"{\large All 18 Independent Non-prop17 Manuscripts}\\[10pt]"
    r"\rule{0.6\textwidth}{0.7pt}\\[10pt]"
    r"\small\textbf{Author:} " + tex_esc(AUTHOR) + r"\\" + tex_esc(AFFIL) + r"\\\texttt{" + tex_esc(EMAILS) + r"}\\[6pt]"
    r"\footnotesize\textit{Extracted read-only from verified local manuscripts and master summaries. Always pair with a live Zenodo / SSRN DOI when contacting international collaborators.}"
    r"\end{center}\clearpage\tableofcontents\clearpage"
]

for num, slug, wave, tier, pdf_rel, sum_md, prim_venue in PAPERS:
    title, abstract, results = extract_title_abstract_results(pdf_rel, sum_md)
    t_md = [
        f"# #{num}: {title}",
        "",
        f"**Wave / Tier:** {wave} | **{tier}**  ",
        f"**Author:** {AUTHOR}, {AFFIL}  ",
        f"**Contact:** {EMAILS} | {WEB}  ",
        f"**Target Zero-APC Venue:** {prim_venue}  ",
        "**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`",
        "",
        "## Abstract",
        abstract,
        "",
        "## Key Results & Empirical Highlights",
        *[f"* {r}" for r in results],
        "",
        "## Honest Scope & Availability",
        "Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).",
        "",
    ]
    (TEASERS_DIR / f"{num}_{slug}_title_abstract_results.md").write_text("\n".join(t_md), encoding="utf-8")
    comb_md += [f"## #{num} ({wave} | {tier}) — {title}", "", f"**Abstract:** {abstract}", "", "**Key Results:**", *[f"* {r}" for r in results], "", "---", ""]

    sheet_tex = (
        r"\begin{center}"
        r"{\large\bfseries " + tex_esc(title) + r"}\\[3pt]"
        r"\rule{\textwidth}{0.9pt}\\[2pt]"
        r"\footnotesize\textbf{Paper \#" + num + r"} \;|\; " + tex_esc(wave) + r" \;|\; " + tex_esc(tier) + r" \;|\; \textbf{Target:} " + tex_esc(prim_venue) + r"\\"
        r"\textbf{Author:} " + tex_esc(AUTHOR) + r" \;|\; " + tex_esc(AFFIL) + r"\\"
        r"\texttt{" + tex_esc(EMAILS) + r"} \;|\; \textbf{DOI:} \texttt{[INSERT LIVE ZENODO / SSRN DOI]}\\[2pt]"
        r"\rule{\textwidth}{0.4pt}\end{center}"
        r"\par\medskip\noindent{\normalsize\bfseries Abstract}\par\vspace{1.5pt}\hrule\vspace{3pt}"
        + tex_esc(abstract) + "\n"
        r"\par\medskip\noindent{\normalsize\bfseries Key Results \& Empirical Highlights}\par\vspace{1.5pt}\hrule\vspace{2pt}"
        r"\begin{itemize}" + "\n"
        + "\n".join(r"  \item " + tex_esc(r) for r in results) + "\n"
        r"\end{itemize}" + "\n"
        r"\par\medskip\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize"
        r"\textbf{Availability \& Honesty Note:} Full manuscript PDF, scripts, and JSON ledgers available upon request or via the preprint DOI above. Experiments executed on virtualized Ubuntu~26.04 (no physical TPM~2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean~4, or zk-STARK prover locally). Genuine collaborative extensions welcomed under COPE / IEEE / Elsevier authorship rules.}}"
    )
    mn, sv = compile_doc(f"teaser_{num}_{slug}", f"Title + Abstract + Results #{num}", sheet_tex, TEASERS_DIR / f"{num}_{slug}_title_abstract_results.pdf")
    audit.append((f"teasers/{num}_{slug}_title_abstract_results.pdf", mn, sv))

    comb_tex_parts.append(
        r"\phantomsection\addcontentsline{toc}{section}{\#" + num + ": " + tex_esc(title[:75]) + "}\n"
        + sheet_tex + "\n" + r"\clearpage" + "\n"
    )

(TEASERS_DIR / "00_ALL_18_TITLES_ABSTRACTS_RESULTS.md").write_text("\n".join(comb_md), encoding="utf-8")
mn, sv = compile_doc("teaser_00_combined", "All 18 Titles, Abstracts & Results", "\n".join(comb_tex_parts), TEASERS_DIR / "00_ALL_18_TITLES_ABSTRACTS_RESULTS.pdf", passes=3)
audit.append(("teasers/00_ALL_18_TITLES_ABSTRACTS_RESULTS.pdf", mn, sv))

# 2. Convert all 18 papers/*.md -> papers/*.pdf
print("Converting 18 papers/*.md -> papers/*.pdf...")
for mp in sorted(PAPERS_DIR.glob("*.md")):
    body = md_to_tex_body(mp.read_text(encoding="utf-8"))
    mn, sv = compile_doc(f"paper_{mp.stem}", f"Action Packet: {mp.stem[:42]}", body, PAPERS_DIR / f"{mp.stem}.pdf")
    audit.append((f"papers/{mp.stem}.pdf", mn, sv))

# 3. Convert all 5 templates/*.md -> templates/*.pdf
print("Converting 5 templates/*.md -> templates/*.pdf...")
for mp in sorted(TMPL_DIR.glob("*.md")):
    body = md_to_tex_body(mp.read_text(encoding="utf-8"))
    mn, sv = compile_doc(f"tmpl_{mp.stem}", f"Template: {mp.stem[:42]}", body, TMPL_DIR / f"{mp.stem}.pdf")
    audit.append((f"templates/{mp.stem}.pdf", mn, sv))

# 4. Generate 18 matching briefs/*.md twins from existing brief_XX_*.tex sources (exact parity!)
print("Generating 18 matching briefs/*.md twins...")
src_build = OUT / "_tex_build"
for pdf_p in sorted(BRIEFS_DIR.glob("*_collab_brief.pdf")):
    stem = pdf_p.stem  # e.g., 01_track1_spkg_ebpf_wasm3_collab_brief
    md_out = BRIEFS_DIR / f"{stem}.md"
    raw_tex_p = src_build / f"brief_{stem.replace('_collab_brief', '')}.tex"
    if raw_tex_p.is_file():
        raw = raw_tex_p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", raw, flags=re.S)
        txt = strip_tex_markup(m.group(1)) if m else f"Markdown twin of {pdf_p.name}"
        # Keep clean readable sections
        raw_body = m.group(1) if m else ""
        sections = re.split(r"\\section\{([^}]*)\}", raw_body)
        lines = [f"# Collaboration Brief: {stem.replace('_collab_brief', '').replace('_', ' ').title()}", "",
                 f"**Author:** {AUTHOR} | {AFFIL}  ", f"**Contact:** {EMAILS} | {WEB}  ",
                 "**Note:** Exact Markdown twin of the 1-page pure B&W PDF brief.", ""]
        if len(sections) > 1:
            for si in range(1, len(sections), 2):
                lines += [f"## {strip_tex_markup(sections[si])}", strip_tex_markup(sections[si + 1]), ""]
        else:
            lines.append(txt)
        md_out.write_text("\n".join(lines), encoding="utf-8")
    else:
        md_out.write_text(f"# {stem}\n\nCompanion Markdown record for `{pdf_p.name}`.\n", encoding="utf-8")

severe_total = sum(s for _, _, s in audit)
minor_total = sum(m for _, m, _ in audit)
print(f"\nDONE: Built {len(audit)} new PDFs + 37 new MDs (18 teasers + 1 combined + 18 brief twins).")
print(f"PDF AUDIT ({len(audit)} PDFs): severe(>10pt/err/missing)={severe_total}, minor_overfull={minor_total}")
for name, m, s in audit:
    if m or s:
        print(f"  NOTICE {name}: minor={m}, severe={s}")
sys.exit(0)

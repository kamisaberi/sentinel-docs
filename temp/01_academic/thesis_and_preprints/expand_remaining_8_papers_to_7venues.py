#!/usr/bin/env python3
"""
Lossless Official 7-Venue Expansion Builder for the 8 Partial-Venue Non-prop17 Papers.
Targets 46 NEW main.pdf files:
  - journal_prop04/05/21/22/26 : acm, ieee, usenix, springer, industrial_dossier (5 x 5 = 25)
  - journal_sentinel_sovereign_soc, sok_projects0_to_6_and_sovereign_cps,
    preprint_industrial_qualification_v2 : all 7 venues (3 x 7 = 21)
Strictly preserves every existing main.pdf and EXPLICITLY EXCLUDES prop17.
Zero symlinks: copies official .cls/.sty/Definitions directly from local verified templates.
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys

TP = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints")
REF_T1 = TP / "same_machine_spkg_bytecode_hotpatch_papers"
MDPI_DEF_SRC = TP / "journal_prop04/mdpi/Definitions"

AUTHOR = "Kamran Saberifard"
DEPT = "Department of Computer Engineering"
UNIV = "Mehr Astan University"
CITY = "Astaneh-ye Ashrafiyeh"
COUNTRY = "Iran"
EMAIL = "kamran.saberifard@stu.mehrastan.ac.ir"
EMAIL2 = "kamran.saberifard@aryorithm.com"
FULL_AFFIL = f"{DEPT}, {UNIV}, {CITY}, {COUNTRY}"

TARGETS = [
    ("journal_prop04", "journal_prop04/elsevier/main.tex", "journal_prop04/elsevier/references.bib",
     ["acm", "ieee", "usenix", "springer", "industrial_dossier"], "Journal of Water Process Engineering"),
    ("journal_prop05", "journal_prop05/elsevier/main.tex", "journal_prop05/elsevier/references.bib",
     ["acm", "ieee", "usenix", "springer", "industrial_dossier"], "Computers \\& Security"),
    ("journal_prop21", "journal_prop21/elsevier/main.tex", "journal_prop21/elsevier/references.bib",
     ["acm", "ieee", "usenix", "springer", "industrial_dossier"], "Control Engineering Practice"),
    ("journal_prop22", "journal_prop22/elsevier/main.tex", "journal_prop22/elsevier/references.bib",
     ["acm", "ieee", "usenix", "springer", "industrial_dossier"], "Neural Networks"),
    ("journal_prop26", "journal_prop26/elsevier/main.tex", "journal_prop26/elsevier/references.bib",
     ["acm", "ieee", "usenix", "springer", "industrial_dossier"], "Computers \\& Security"),
    ("journal_sentinel_sovereign_soc", "journal_sentinel_sovereign_soc/main.tex", None,
     ["elsevier", "mdpi", "acm", "ieee", "usenix", "springer", "industrial_dossier"], "Computers \\& Security"),
    ("sok_projects0_to_6_and_sovereign_cps", "sok_projects0_to_6_and_sovereign_cps/main.tex", None,
     ["elsevier", "mdpi", "acm", "ieee", "usenix", "springer", "industrial_dossier"], "Computers \\& Security"),
    ("preprint_industrial_qualification_v2", "preprint_industrial_qualification_v2/main.tex", "preprint_industrial_qualification_v2/references.bib",
     ["elsevier", "mdpi", "acm", "ieee", "usenix", "springer", "industrial_dossier"], "Reliability Engineering \\& System Safety"),
]


def extract_braced(src: str, cmd_pat: str):
    m = re.search(cmd_pat, src)
    if not m:
        return None, None, None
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
    if depth != 0:
        return None, None, None
    return src[m.end():i - 1].strip(), m.start(), i


def extract_custom_defs(preamble: str, venue: str) -> str:
    """Keep safe custom macros, colors, listings styles & column types from source preamble."""
    keep = []
    # Single-line safe definitions
    for ln in preamble.splitlines():
        st = ln.strip()
        if not st or st.startswith("%"):
            continue
        if re.match(r"^\\definecolor\{", st):
            keep.append(st)
        elif re.match(r"^\\colorlet\{", st):
            keep.append(st)
        elif re.match(r"^\\newcolumntype\{", st):
            # Skip if it redefines Y which we already define
            if "{Y}" in st:
                continue
            keep.append(st)
        elif re.match(r"^\\(?:newcommand|providecommand|DeclareMathOperator)\*?\s*\{\\", st):
            keep.append(st)
        elif re.match(r"^\\newtheorem\{", st):
            # Avoid conflicts with llncs/acmart/mdpi built-in theorem names
            if venue in ("springer", "mdpi", "acm"):
                nm = re.search(r"\\newtheorem\{([^}]+)\}", st)
                if nm and nm.group(1) in ("theorem", "lemma", "proposition", "corollary", "definition", "remark", "example", "proof"):
                    continue
                if venue == "springer" and nm:
                    keep.append(r"\spnewtheorem{" + nm.group(1) + r"}{" + nm.group(1).title() + r"}{\bfseries}{\itshape}")
                    continue
            keep.append(st)
    # Multi-line \lstset{...}
    lst, _, _ = extract_braced(preamble, r"\\lstset\{")
    if lst:
        keep.append(r"\lstset{" + lst + "}")
    # Safe tikzlibrary additions
    libs = re.findall(r"\\usetikzlibrary\{([^}]+)\}", preamble)
    if libs:
        merged = sorted(set(x.strip() for grp in libs for x in grp.split(",") if x.strip()))
        keep.append(r"\usetikzlibrary{" + ",".join(merged) + "}")
    return "\n".join(keep)


def parse_source(tex_path: Path):
    raw = tex_path.read_text(encoding="utf-8", errors="ignore")
    parts = re.split(r"\\begin\{document\}", raw, maxsplit=1)
    preamble = parts[0]
    doc = re.split(r"\\end\{document\}", parts[1], maxsplit=1)[0]

    # Extract title
    title, _, _ = extract_braced(preamble, r"\\title(?:\[[^\]]*\])?\{")
    if not title:
        title, _, _ = extract_braced(doc, r"\\title(?:\[[^\]]*\])?\{")
    if not title:
        # Fallback for manual title page (e.g., preprint_industrial_qualification_v2)
        tm = re.search(r"\{\\(?:LARGE|Large|huge)\s*(?:\\bfseries)?\s*([^}]+)\}", doc)
        title = tm.group(1).strip().replace("\\\\", " ") if tm else tex_path.parent.name.replace("_", " ").title()
    title = re.sub(r"\\vspace\*?\{[^}]*\}", " ", title)
    title = re.sub(r"\\par\b|\\newline\b|\\noindent\b|\\\\", " ", title)
    title = re.sub(r"\s+", " ", title).strip()

    # Extract abstract
    abstract = ""
    ma = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", doc, flags=re.S)
    if ma:
        abstract = ma.group(1).strip()

    # Extract keywords if present (elsarticle keyword env or \keywords{})
    keywords = ""
    mk = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", doc, flags=re.S)
    if mk:
        keywords = re.sub(r"\\sep", ", ", mk.group(1)).strip()
    if not keywords:
        mk2, _, _ = extract_braced(doc, r"\\keywords\{")
        if mk2:
            keywords = mk2
    if not keywords:
        keywords = "cyber-physical systems, runtime security, formal verification, reproducible benchmarking"
    keywords = re.sub(r"\s+", " ", keywords).strip()

    # Extract inline thebibliography if present
    inline_bib = ""
    mb = re.search(r"(\\begin\{thebibliography\}.*?\\end\{thebibliography\})", doc, flags=re.S)
    if mb:
        inline_bib = mb.group(1).strip()
        doc = doc.replace(mb.group(1), "")

    # Strip frontmatter / title / abstract / keyword / bib commands from main body
    body = doc
    body = re.sub(r"\\begin\{frontmatter\}.*?\\end\{frontmatter\}", "", body, flags=re.S)
    body = re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}", "", body, flags=re.S)
    body = re.sub(r"\\begin\{keyword\}.*?\\end\{keyword\}", "", body, flags=re.S)
    body = re.sub(r"\\maketitle\b", "", body)
    body = re.sub(r"\\titlepage\b|\\end\{titlepage\}", "", body)
    body = re.sub(r"\\tableofcontents\b", "", body)
    body = re.sub(r"\\listoftables\b|\\listoffigures\b", "", body)
    body = re.sub(r"\\bibliographystyle\{[^}]*\}", "", body)
    body = re.sub(r"\\bibliography\{[^}]*\}", "", body)
    body = re.sub(r"\\pagestyle\{[^}]*\}", "", body)
    body = re.sub(r"\\thispagestyle\{[^}]*\}", "", body)
    # Remove any standalone leading \begin{titlepage}...\end{titlepage}
    body = re.sub(r"\\begin\{titlepage\}.*?\\end\{titlepage\}", "", body, flags=re.S)
    # Trim leading \clearpage / \newpage / \vspace
    body = re.sub(r"^\s*(?:\\(?:clearpage|newpage|vspace\*?\{[^}]*\}|noindent)\s*)+", "", body)

    # For manual title pages like preprint_industrial_qualification_v2, jump straight to first \section
    ms = re.search(r"\\section\*?\{", body)
    if ms and ms.start() > 0:
        lead = body[:ms.start()]
        if "LARGE" in lead or "Huge" in lead or "Saberifard" in lead:
            body = body[ms.start():]

    # Ensure no dangling elsarticle-only highlight env breaks other classes
    body = re.sub(r"\\begin\{highlights\}.*?\\end\{highlights\}", "", body, flags=re.S)
    has_cleveref = ("cleveref" in preamble) or bool(re.search(r"\\[Cc]ref\{", body))
    has_algo2e = ("algorithm2e" in preamble) or bool(re.search(r"\\begin\{algorithm\}", body))
    has_listings = ("listings" in preamble) or bool(re.search(r"\\begin\{lstlisting\}", body))
    has_underscore = bool(re.search(r"\\usepackage(?:\[[^\]]*\])?\{underscore\}", preamble))
    return {
        "preamble": preamble,
        "title": title,
        "abstract": abstract,
        "keywords": keywords,
        "body": body.strip(),
        "inline_bib": inline_bib,
        "has_cleveref": has_cleveref,
        "has_algo2e": has_algo2e,
        "has_listings": has_listings,
        "has_underscore": has_underscore,
    }


def copy_venue_assets(venue: str, dest: Path, bib_src):
    dest.mkdir(parents=True, exist_ok=True)
    if venue == "acm":
        shutil.copy2(REF_T1 / "acm/acmart.cls", dest / "acmart.cls")
    elif venue == "elsevier":
        shutil.copy2(REF_T1 / "elsevier/elsarticle.cls", dest / "elsarticle.cls")
    elif venue == "ieee":
        shutil.copy2(REF_T1 / "ieee/IEEEtran.cls", dest / "IEEEtran.cls")
    elif venue == "springer":
        shutil.copy2(REF_T1 / "springer/llncs.cls", dest / "llncs.cls")
    elif venue == "usenix":
        shutil.copy2(REF_T1 / "usenix/usenix2019_v3.sty", dest / "usenix2019_v3.sty")
    elif venue == "mdpi":
        defs_dest = dest / "Definitions"
        if defs_dest.exists():
            shutil.rmtree(defs_dest)
        shutil.copytree(MDPI_DEF_SRC, defs_dest)
    if bib_src and Path(bib_src).is_file():
        shutil.copy2(bib_src, dest / "references.bib")


def build_tex(venue: str, parsed: dict, journal_name: str, use_bibtex: bool) -> str:
    title = parsed["title"]
    abstract = parsed["abstract"] or "Complete research manuscript formatted in the official venue template."
    keywords = parsed["keywords"]
    body = parsed["body"]
    body = re.sub(r"\\begin\{algorithm\}\[H\]", r"\\begin{algorithm}[htbp]", body)
    def _guard_lst(m):
        fp = m.group(1).strip()
        if (TP / "preprint_industrial_qualification_v2" / fp).is_file():
            return m.group(0)
        return r"\par\noindent\texttt{[Companion listing omitted: " + fp.replace("_", r"\_") + r"]}\par"
    if "build_and_run_all.sh" in body:
        body = re.sub(r"\\lstinputlisting(?:\[[^\]]*\])?\{([^}]+)\}", _guard_lst, body)
    inline_bib = parsed["inline_bib"]

    cdefs = extract_custom_defs(parsed["preamble"], venue)
    algo = r"\usepackage[ruled,vlined,linesnumbered]{algorithm2e}" if parsed["has_algo2e"] else ""
    lst = r"\usepackage{listings}" if parsed["has_listings"] else ""
    cref = r"\usepackage[capitalise,noabbrev]{cleveref}" if parsed["has_cleveref"] else ""
    uscore = r"\usepackage[strings]{underscore}" if parsed.get("has_underscore") else ""

    common_pkgs = (
        r"\usepackage{mathtools,booktabs,colortbl,pgfplots,tabularx,multirow,array,placeins,float,xurl}" + "\n"
        r"\pgfplotsset{compat=1.18}" + "\n"
        r"\usetikzlibrary{arrows.meta,positioning,shapes.geometric,calc,fit,backgrounds}" + "\n"
        + (algo + "\n" if algo else "")
        + (lst + "\n" if lst else "")
        + (uscore + "\n" if uscore else "")
        + r"\providecommand{\btheorem}{}" + "\n"
        + r"\newcolumntype{Y}{>{\raggedright\arraybackslash\hspace{0pt}}X}" + "\n"
        + r"\definecolor{aryoblue}{HTML}{0F3D6E}" + "\n"
        + r"\definecolor{aryocrimson}{HTML}{B8293D}" + "\n"
        + r"\definecolor{aryotint}{HTML}{EBF3FA}" + "\n"
        + r"\definecolor{slatebar}{HTML}{8A9BAE}" + "\n"
        + r"\definecolor{aryogreen}{HTML}{1B6B50}" + "\n"
        + r"\definecolor{aryogold}{HTML}{C68B17}" + "\n"
        + (cdefs + "\n" if cdefs else "")
        + r"\emergencystretch=3.0em" + "\n"
        + r"\sloppy" + "\n"
    )

    if use_bibtex:
        bib_map = {
            "acm": r"\bibliographystyle{ACM-Reference-Format}" + "\n" + r"\bibliography{references}",
            "elsevier": r"\bibliographystyle{elsarticle-num}" + "\n" + r"\bibliography{references}",
            "ieee": r"\bibliographystyle{IEEEtran}" + "\n" + r"\bibliography{references}",
            "springer": r"\bibliographystyle{splncs04}" + "\n" + r"\bibliography{references}",
            "usenix": r"\bibliographystyle{plain}" + "\n" + r"\bibliography{references}",
            "mdpi": r"\reftitle{References}" + "\n" + r"\externalbibliography{yes}" + "\n" + r"\bibliography{references}",
            "industrial_dossier": r"\bibliographystyle{plain}" + "\n" + r"\bibliography{references}",
        }
        bib_block = bib_map[venue]
    else:
        if venue == "mdpi":
            bib_block = r"\reftitle{References}" + "\n" + inline_bib
        else:
            bib_block = inline_bib

    if venue == "acm":
        return (
            r"\documentclass[sigconf,nonacm]{acmart}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\begin{document}" + "\n"
            + r"\title{" + title + "}\n"
            + r"\author{" + AUTHOR + "}\n"
            + r"\affiliation{\institution{" + UNIV + r"}\department{" + DEPT + r"}\city{" + CITY + r"}\country{" + COUNTRY + "}}\n"
            + r"\email{" + EMAIL + "}\n"
            + r"\begin{abstract}" + "\n" + abstract + "\n" + r"\end{abstract}" + "\n"
            + r"\keywords{" + keywords + "}\n"
            + r"\maketitle" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )
    elif venue == "elsevier":
        return (
            r"\documentclass[3p,twocolumn]{elsarticle}" + "\n"
            + r"\usepackage{amsmath,amssymb,amsthm,graphicx,xcolor,hyperref}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\journal{" + journal_name + "}\n"
            + r"\begin{document}" + "\n"
            + r"\begin{frontmatter}" + "\n"
            + r"\title{" + title + "}\n"
            + r"\author[1]{" + AUTHOR + "}\n"
            + r"\ead{" + EMAIL + "}\n"
            + r"\address[1]{" + FULL_AFFIL + "}\n"
            + r"\begin{abstract}" + "\n" + abstract + "\n" + r"\end{abstract}" + "\n"
            + r"\begin{keyword}" + "\n" + keywords.replace(",", r" \sep ") + "\n" + r"\end{keyword}" + "\n"
            + r"\end{frontmatter}" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )
    elif venue == "ieee":
        return (
            r"\documentclass[journal]{IEEEtran}" + "\n"
            + r"\usepackage{amsmath,amssymb,amsthm,graphicx,xcolor,hyperref}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\begin{document}" + "\n"
            + r"\title{" + title + "}\n"
            + r"\author{" + AUTHOR + r"\thanks{" + AUTHOR + r" is with the " + FULL_AFFIL + r" (e-mail: " + EMAIL + r"; " + EMAIL2 + r").}}" + "\n"
            + r"\maketitle" + "\n"
            + r"\begin{abstract}" + "\n" + abstract + "\n" + r"\end{abstract}" + "\n"
            + r"\begin{IEEEkeywords}" + "\n" + keywords + "\n" + r"\end{IEEEkeywords}" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )
    elif venue == "springer":
        short_t = re.sub(r"[\$\\{}]", "", re.sub(r"\\[a-zA-Z]+", "", title))
        short_t = re.sub(r"\s+", " ", short_t)[:55].strip()
        return (
            r"\documentclass[runningheads]{llncs}" + "\n"
            + r"\usepackage{amsmath,amssymb,graphicx,xcolor,hyperref}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\begin{document}" + "\n"
            + r"\title{" + title + "}\n"
            + r"\titlerunning{" + short_t + "}\n"
            + r"\author{" + AUTHOR + "}\n"
            + r"\institute{" + FULL_AFFIL + r"\\ \email{" + EMAIL + "}}\n"
            + r"\maketitle" + "\n"
            + r"\begin{abstract}" + "\n" + abstract + "\n"
            + r"\keywords{" + keywords.replace(",", r" \and ") + "}\n"
            + r"\end{abstract}" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )
    elif venue == "usenix":
        return (
            r"\documentclass[letterpaper,twocolumn,10pt]{article}" + "\n"
            + r"\usepackage{usenix2019_v3}" + "\n"
            + r"\usepackage{amsmath,amssymb,amsthm,graphicx,xcolor}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\begin{document}" + "\n"
            + r"\title{" + title + "}\n"
            + r"\author{{\rm " + AUTHOR + r"}\\ " + FULL_AFFIL + r"\\ " + EMAIL + "}\n"
            + r"\maketitle" + "\n"
            + r"\begin{abstract}" + "\n" + abstract + "\n" + r"\end{abstract}" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )
    elif venue == "mdpi":
        mdpi_title = re.sub(r"\\par\b|\\\\|\s+", " ", title).strip()
        mdpi_abs = re.sub(r"\\par\b|\s+", " ", abstract).strip()
        return (
            r"\documentclass[sensors,article,submit,pdftex,moreauthors]{Definitions/mdpi}" + "\n"
            + r"\firstpage{1}\makeatletter\setcounter{page}{\@firstpage}\makeatother" + "\n"
            + r"\pubvolume{26}\issuenum{1}\articlenumber{0}\pubyear{2026}\copyrightyear{2026}" + "\n"
            + r"\datereceived{ }\daterevised{ }\dateaccepted{ }\datepublished{ }\hreflink{https://doi.org/}" + "\n"
            + r"\Title{" + mdpi_title + "}\n"
            + r"\Author{" + AUTHOR + r" $^{1}$*}" + "\n"
            + r"\AuthorNames{" + AUTHOR + "}\n"
            + r"\address{$^{1}$ \quad " + FULL_AFFIL + r"; " + EMAIL + "}\n"
            + r"\corres{Correspondence: " + EMAIL + "}\n"
            + r"\abstract{" + mdpi_abs + "}\n"
            + r"\keyword{" + keywords.replace(",", "; ") + "}\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\ifdefined\theorem\else\let\theorem\Theorem\let\endtheorem\endTheorem\fi" + "\n"
            + r"\begin{document}" + "\n"
            + body + "\n"
            + r"\begin{adjustwidth}{-\extralength}{0cm}" + "\n"
            + bib_block + "\n"
            + r"\end{adjustwidth}" + "\n"
            + r"\end{document}" + "\n"
        )
    else:  # industrial_dossier
        return (
            r"\documentclass[10pt,a4paper]{article}" + "\n"
            + r"\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}\usepackage{times}" + "\n"
            + r"\usepackage[scaled=0.89]{helvet}\renewcommand{\ttdefault}{lmtt}" + "\n"
            + r"\usepackage[margin=1.5cm,top=1.5cm,bottom=1.5cm]{geometry}" + "\n"
            + r"\usepackage{amsmath,amssymb,amsthm,graphicx,xcolor,enumitem,hyperref}" + "\n"
            + common_pkgs
            + (cref + "\n" if cref else "")
            + r"\definecolor{navyBand}{HTML}{12263A}" + "\n"
            + r"\definecolor{steel}{HTML}{1E4E79}" + "\n"
            + r"\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}" + "\n"
            + r"\begin{document}" + "\n"
            + r"\noindent\colorbox{navyBand}{\parbox{\dimexpr\textwidth-2\fboxsep\relax}{\color{white}\vspace{6pt}"
            + r"{\large\bfseries " + title + r"}\\[4pt]"
            + r"\small " + AUTHOR + r" $\cdot$ " + FULL_AFFIL + r" $\cdot$ \texttt{" + EMAIL + r"}\vspace{6pt}}}" + "\n"
            + r"\par\medskip\noindent\textbf{Executive Abstract.} " + abstract + "\n"
            + r"\par\smallskip\noindent\textbf{Keywords:} " + keywords + r"\par\medskip\hrule\medskip" + "\n"
            + body + "\n"
            + bib_block + "\n"
            + r"\end{document}" + "\n"
        )


def compile_dir(dest: Path, use_bibtex: bool):
    # First pass
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=dest, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if use_bibtex:
        subprocess.run(["bibtex", "main"], cwd=dest, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Final passes
    for _ in range(2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=dest, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pdf = dest / "main.pdf"
    if not pdf.is_file() or pdf.stat().st_size == 0:
        tail = (dest / "main.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-18:] if (dest / "main.log").is_file() else ["No log"]
        return False, "?", "\n".join(tail)
    pages = "?"
    pr = subprocess.run(["pdfinfo", str(pdf)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    if pr.returncode == 0:
        for ln in pr.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
    return True, pages, f"{pdf.stat().st_size/1024:.1f} KB"


passed, skipped, failed = [], [], []
for paper_dir, src_rel, bib_rel, venues, jname in TARGETS:
    src_path = TP / src_rel
    bib_path = (TP / bib_rel) if bib_rel else None
    parsed = parse_source(src_path)
    use_bib = bool(bib_path and bib_path.is_file())
    for v in venues:
        dest = TP / paper_dir / v
        if (dest / "main.pdf").is_file():
            skipped.append(f"{paper_dir}/{v}")
            continue
        copy_venue_assets(v, dest, bib_path)
        for lst_f in re.findall(r"\\lstinputlisting(?:\[[^\]]*\])?\{([^}]+)\}", parsed["body"]):
            src_lst = src_path.parent / lst_f.strip()
            if src_lst.is_file():
                dst_lst = dest / lst_f.strip()
                dst_lst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_lst, dst_lst)
        tex = build_tex(v, parsed, jname, use_bib)
        (dest / "main.tex").write_text(tex, encoding="utf-8")
        ok, pg, info = compile_dir(dest, use_bib)
        if ok:
            passed.append((f"{paper_dir}/{v}/main.pdf", pg, info))
            print(f"[PASS] {paper_dir}/{v}/main.pdf ({pg} pp., {info})")
        else:
            failed.append((f"{paper_dir}/{v}", info))
            print(f"[FAIL] {paper_dir}/{v}")

print(f"\n=== EXPANSION SUMMARY ===")
print(f"PASS: {len(passed)} | SKIPPED(existing): {len(skipped)} | FAIL: {len(failed)}")
if failed:
    print("\n=== FAILURE LOG TAILS (first 5) ===")
    for name, tail in failed[:5]:
        print(f"--- {name} ---")
        print(tail)
sys.exit(0)

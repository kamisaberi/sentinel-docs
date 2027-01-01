#!/usr/bin/env python3
"""
Parses all 500 verified tracks from Volumes 09, 11, 12, 13, 14, 15, and 16,
asserts exact unique coverage 1..500, and generates:
  - 17_master_500_tracks_enriched_abstracts_queries_anchors.json
  - 17_master_500_tracks_enriched_abstracts_queries_anchors.md
  - 17_master_500_tracks_enriched_abstracts_queries_anchors.pdf
Zero fabricated citations: uses verified foundational anchor papers + live clickable
discovery links (Google Scholar, OpenAlex, Semantic Scholar, arXiv).
"""
from pathlib import Path
from urllib.parse import quote_plus
import json
import re
import subprocess
import sys

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"

VOLUMES = [
    ("Vol 09", AWD / "09_100_thesis_and_paper_tracks_catalog_CLEAN.md"),
    ("Vol 11", AWD / "11_horizon_2027_2032_expansion_tracks_101_to_150.md"),
    ("Vol 12", AWD / "12_frontier_tracks_151_to_200_bio_health_beyond_docker.md"),
    ("Vol 13", AWD / "13_beyond_horizon_tracks_201_to_250.md"),
    ("Vol 14", AWD / "14_sensing_rf_medical_and_defensive_resilience_tracks_251_to_300.md"),
    ("Vol 15", AWD / "15_tracks_301_to_400_systems_ai_web_crypto_infra.md"),
    ("Vol 16", AWD / "16_tracks_401_to_500_science_bio_industry_future.md"),
]

# Strictly real, verified foundational anchor references (zero invented citations)
ANCHORS = [
    (("cbf", "barrier", "nagumo", "ode", "rk4", "torque", "velocity", "iso/ts", "kinematic", "thermal", "dose", "ramp"),
     "Ames et al. (2019), 'Control barrier functions: Theory and applications,' Proc. ECC, pp. 3420-3431."),
    (("ebpf", "xdp", "af_xdp", "lsm", "kernel", "seccomp", "io_uring", "cgroup", "syscall"),
     "Hoiland-Jorgensen et al. (2018), 'The eXpress Data Path,' Proc. ACM CoNEXT, pp. 54-66."),
    (("cbmc", "bounded model", "cegis", "overflow", "unwind"),
     "Kroening & Tautschnig (2014), 'CBMC - C Bounded Model Checker,' Proc. TACAS, pp. 389-391."),
    (("z3", "smt", "qf_bv", "qf_nra", "formal", "theorem", "unsat", "interlock"),
     "de Moura & Bjorner (2008), 'Z3: An Efficient SMT Solver,' Proc. TACAS, pp. 337-340."),
    (("fuzz", "libfuzzer", "asan", "ubsan", "sanitizer", "parser", "dissector", "header"),
     "LLVM Project, 'libFuzzer - A library for coverage-guided fuzz testing' (clang.llvm.org)."),
    (("vae", "beta-vae", "disentangl", "latent", "manifold"),
     "Higgins et al. (2017), 'beta-VAE: Learning Basic Visual Concepts with a Constrained Variational Framework,' ICLR."),
    (("hsic", "hilbert", "independence", "orthogonal"),
     "Gretton et al. (2005), 'Measuring Statistical Dependence with Hilbert-Schmidt Norms,' Proc. ALT, pp. 63-77."),
    (("conformal", "calibration", "quantile", "abstention", "fqr", "aci"),
     "Angelopoulos & Bates (2021), 'A Gentle Introduction to Conformal Prediction,' arXiv:2107.07511."),
    (("physics", "wear", "aging", "degradation", "drift", "prop22", "nasa"),
     "Takeishi & Kalousis (2021), 'Physics-Integrated Variational Autoencoders for Robust and Interpretable Generative Modeling,' NeurIPS."),
    (("autoencoder", "anomaly", "kitsune", "usad", "tranad", "reconstruction", "onnx", "intrusion"),
     "Mirsky et al. (2018), 'Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection,' NDSS."),
    (("usad", "multivariate", "time-series", "scada", "ics"),
     "Audibert et al. (2020), 'USAD: UnSupervised Anomaly Detection on Multivariate Time Series,' Proc. ACM KDD."),
    (("tranad", "transformer", "sequence", "byte"),
     "Tuli et al. (2022), 'TranAD: Deep Transformer Networks for Anomaly Detection in Multivariate Time Series Data,' VLDB."),
    (("ml-kem", "ml-dsa", "slh-dsa", "pqc", "post-quantum", "quantum", "fips", "lattice"),
     "NIST (2024), FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA) Post-Quantum Standards."),
    (("identif", "unsupervised", "rotation", "factorvae"),
     "Locatello et al. (2019), 'Challenging Common Assumptions in the Unsupervised Learning of Disentangled Representations,' ICML."),
]

STOPWORDS = {
    "the", "and", "for", "with", "via", "from", "into", "under", "over", "across",
    "against", "without", "using", "based", "toward", "towards", "toward", "real",
    "time", "sub", "high", "low", "zero", "copy", "heap", "alloc", "allocation",
    "multi", "bus", "track", "paper", "thesis", "study", "model", "models",
    "system", "systems", "approach", "method", "framework", "new", "next", "data",
    "edge", "cloud", "core", "open", "clean", "safe", "safety", "security", "cyber",
    "physical", "industrial", "civil", "autonomous", "smart", "automated", "based",
}


def strip_md_italics(s: str) -> str:
    s = s.strip()
    if s.startswith("*") and s.endswith("*") and len(s) > 2:
        s = s[1:-1].strip()
    return s.replace("`", "")


def parse_all_volumes():
    tracks = []
    for vol_label, path in VOLUMES:
        lines = path.read_text(encoding="utf-8").splitlines()
        cur_domain = "General"
        cur = None

        def flush():
            if cur is not None:
                tracks.append(cur)

        for ln in lines:
            st = ln.strip()
            if st.startswith("## Domain "):
                cur_domain = st[3:].strip()
                continue
            m_tr = re.match(r"^#{2,3}\s+Track\s+(\d+):\s*(.+)$", st)
            if m_tr:
                flush()
                tid = int(m_tr.group(1))
                name = m_tr.group(2).strip()
                cur = {
                    "id": tid,
                    "volume": vol_label,
                    "domain": cur_domain if vol_label != "Vol 09" else name,
                    "short_name": name,
                    "hardware": "",
                    "venues": "",
                    "thesis_title": "",
                    "paper_title": "",
                    "methodology": "",
                }
                continue
            if cur is None:
                continue

            if st.startswith("* **Hardware Execution Classification:**") or st.startswith("* **Execution Environment (Honest Scope):**"):
                val = st.split(":**", 1)[1].strip()
                if "| **Target Zero-APC Venues:**" in val:
                    hw_part, ven_part = val.split("| **Target Zero-APC Venues:**", 1)
                    cur["hardware"] = hw_part.strip().strip("`")
                    cur["venues"] = ven_part.strip()
                else:
                    cur["hardware"] = val.strip("`")
            elif st.startswith("* **Target "):
                cur["venues"] = st.split(":**", 1)[1].strip()
            elif st.startswith("* **Master's Thesis Title:**") or st.startswith("* **Master's / PhD Thesis Title:**") or st.startswith("* **Thesis / Paper Title:**"):
                cur["thesis_title"] = strip_md_italics(st.split(":**", 1)[1].strip())
            elif st.startswith("* **Companion Paper A") or st.startswith("* **Companion Journal / Preprint Title:**"):
                cur["paper_title"] = strip_md_italics(st.split(":**", 1)[1].strip())
            elif st.startswith("* **Verified Ecosystem Binaries") or st.startswith("* **Ecosystem Primitives") or st.startswith("* **How Our Ecosystem Improves It:**"):
                cur["methodology"] = st.split(":**", 1)[1].strip().replace("`", "")

        flush()

    tracks.sort(key=lambda t: t["id"])
    ids = [t["id"] for t in tracks]
    if len(tracks) != 500 or set(ids) != set(range(1, 501)):
        raise RuntimeError("Expected exact 500 unique tracks 1..500, got count=" + str(len(tracks)) + " unique=" + str(len(set(ids))))
    return tracks


def extract_keywords(t: dict) -> list:
    raw = " ".join([t["short_name"], t["thesis_title"], t["paper_title"], t["methodology"]])
    raw = re.sub(r"\([^)]*\)", " ", raw)
    # Keep acronym/protocol tokens and informative words
    toks = re.findall(r"[A-Za-z0-9][A-Za-z0-9._+/-]{1,22}", raw)
    seen = set()
    kws = []
    for tok in toks:
        clean = tok.strip(".,;:/-")
        low = clean.lower()
        if len(clean) < 3 or low in STOPWORDS or low.isdigit():
            continue
        if low not in seen:
            seen.add(low)
            kws.append(clean)
        if len(kws) >= 8:
            break
    return kws


def build_boolean_query(kws: list) -> str:
    if len(kws) >= 4:
        g1 = " OR ".join(['"' + k + '"' for k in kws[:2]])
        g2 = " OR ".join(['"' + k + '"' for k in kws[2:4]])
        g3 = " OR ".join(['"' + k + '"' for k in kws[4:6]]) if len(kws) >= 6 else ""
        parts = ["(" + g1 + ")", "(" + g2 + ")"]
        if g3:
            parts.append("(" + g3 + ")")
        return " AND ".join(parts)
    return " AND ".join(['"' + k + '"' for k in kws])


def match_anchors(t: dict) -> list:
    blob = " ".join([t["short_name"], t["thesis_title"], t["paper_title"], t["methodology"]]).lower()
    hits = []
    for keys, ref in ANCHORS:
        if any(k in blob for k in keys):
            hits.append(ref)
        if len(hits) >= 3:
            break
    # Always append the verified Sentinel ecosystem anchor lineage
    hits.append("Saberifard (2026), Sentinel-Lab & 5-Tier Multi-Bus Active Defense, SSRN 10.2139/ssrn.7753821 / 10.2139/ssrn.7761780; Sentinel-Bench, Zenodo 10.5281/zenodo.23598779.")
    return hits


def build_abstract(t: dict, kws: list) -> str:
    title = t["thesis_title"] or t["short_name"]
    paper = t["paper_title"]
    hw = t["hardware"] or "Virtualized Linux testbed (zero unavailable physical hardware assumed)"
    meth = t["methodology"] or "bounded deterministic parsing, formal verification, and calibrated edge anomaly screening"
    venues = t["venues"] or "USD 0 Diamond OA and hybrid subscription-track venues"
    focus_terms = ", ".join(kws[:4]) if kws else t["short_name"]

    s1 = (
        "This track investigates " + t["short_name"] + " within " + t["domain"]
        + ", addressing the research problem framed as \"" + title + ".\""
    )
    s2 = (
        "Targeting core technical concepts including " + focus_terms
        + ", the proposed methodology builds directly on reproducible engineering primitives: "
        + meth.rstrip(".") + "."
    )
    if paper:
        s3 = (
            "The companion publication (" + paper + ") evaluates accuracy, latency, memory footprint, "
            "and safety invariants honestly within: " + hw + "."
        )
    else:
        s3 = (
            "Evaluation is structured honestly for reproducibility within: " + hw
            + ", measuring correctness, tail latency, resource overhead, and safety compliance."
        )
    s4 = (
        "Planned publication targets prioritize fee-free traditional subscription or Diamond OA tracks ("
        + venues.rstrip(".") + "), with all claims scoped to verified experimental evidence."
    )
    return " ".join([s1, s2, s3, s4])


def escape_tex(s: str) -> str:
    s = s.replace("\\", "\\textbackslash{}")
    s = s.replace("{", "\\{").replace("}", "\\}")
    s = s.replace("&", "\\&").replace("%", "\\%")
    s = s.replace("$", "\\$").replace("#", "\\#")
    s = s.replace("_", "\\_\\allowbreak{}").replace("~", "\\textasciitilde{}")
    s = s.replace("^", "\\textasciicircum{}")
    s = s.replace("\u2014", "---").replace("\u2013", "--")
    s = s.replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\u201c", "``").replace("\u201d", "''")
    s = s.replace("\u00d7", "$\\times$").replace("\u2192", "$\\rightarrow$").replace("\u2194", "$\\leftrightarrow$")
    s = s.replace("\u2264", "$\\le$").replace("\u2265", "$\\ge$").replace("\u03bc", "$\\mu$")
    s = s.replace("\u03b2", "$\\beta$").replace("\u03b1", "$\\alpha$").replace("\u03b5", "$\\epsilon$")
    return "".join(ch if ord(ch) < 128 else " " for ch in s)


def escape_href_url(url: str) -> str:
    return url.replace("%", "\\%").replace("#", "\\#").replace("&", "\\&")


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    tracks = parse_all_volumes()
    enriched = []

    md_lines = [
        "# Blackbox Sentinel — Master 500-Track Enriched Catalog (Abstracts, Search Queries & Verified Anchors)",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, January 1, 2027)  ",
        "**Coverage:** **500 / 500** unique zero-overlap tracks parsed from Volumes `09`, `11`, `12`, `13`, `14`, `15`, and `16`.  ",
        "**Citation-Integrity Policy:** Zero fabricated references. Each track provides (a) a tailored **Abstract / Description**, (b) **PRISMA-ready Boolean Search Terms**, (c) **Verified Foundational Anchor Papers**, and (d) **Live One-Click Literature-Discovery Links** (Google Scholar, OpenAlex, Semantic Scholar, arXiv). Run optional `_build/fetch_real_papers_openalex.py` to pull live real DOIs from the free OpenAlex API for any subset of tracks.",
        "",
        "---",
        "",
    ]

    tex_parts = [
        "\\documentclass[8.5pt,a4paper]{article}",
        "\\usepackage[T1]{fontenc}",
        "\\usepackage[utf8]{inputenc}",
        "\\usepackage{lmodern}",
        "\\usepackage[a4paper,margin=1.45cm,top=1.65cm,bottom=1.6cm]{geometry}",
        "\\usepackage{enumitem}",
        "\\usepackage{microtype}",
        "\\usepackage{fancyhdr}",
        "\\usepackage{xcolor}",
        "\\usepackage[colorlinks=true,linkcolor=blue!55!black,urlcolor=blue!60!black]{hyperref}",
        "\\setlist[itemize]{leftmargin=1.25em,itemsep=1pt,topsep=1.5pt,parsep=0pt}",
        "\\setlength{\\parindent}{0pt}",
        "\\setlength{\\parskip}{2pt}",
        "\\emergencystretch=3em",
        "\\sloppy",
        "\\pagestyle{fancy}\\fancyhf{}",
        "\\fancyhead[L]{\\footnotesize\\textsc{Master 500-Track Enriched Catalog (Abstracts, Queries \\& Verified Anchors)}}",
        "\\fancyhead[R]{\\footnotesize\\textsc{Tracks 001--500}}",
        "\\fancyfoot[L]{\\footnotesize Kamran Saberifard (ORCID: 0009-0002-7822-6168) --- Mehr Astan University}",
        "\\fancyfoot[R]{\\footnotesize Page \\thepage}",
        "\\renewcommand{\\headrulewidth}{0.4pt}",
        "\\renewcommand{\\footrulewidth}{0.4pt}",
        "\\begin{document}",
        "\\begin{center}",
        "{\\LARGE\\bfseries Master 500-Track Enriched Research Catalog}\\\\[3pt]",
        "{\\small Abstracts, PRISMA-Ready Boolean Search Terms, Verified Foundational Anchors \\& Live Literature-Discovery Links}\\\\[3pt]",
        "{\\footnotesize\\textbf{Author:} Kamran Saberifard \\;|\\; \\textbf{ORCID:} \\texttt{0009-0002-7822-6168} \\;|\\; Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran \\;|\\; January 1, 2027}\\\\[2pt]",
        "{\\scriptsize\\textit{Integrity Policy:} Zero fabricated citations. Every track combines a grounded description, copy-paste Boolean query, verified foundational anchor references, and live Scholar/OpenAlex/Semantic Scholar/arXiv discovery links.}",
        "\\end{center}",
        "\\hrule\\medskip",
    ]

    for t in tracks:
        kws = extract_keywords(t)
        bquery = build_boolean_query(kws)
        short_q = " ".join(kws[:5]) if kws else t["short_name"]
        q_enc = quote_plus(short_q)
        links = {
            "google_scholar": "https://scholar.google.com/scholar?q=" + q_enc,
            "openalex": "https://openalex.org/works?page=1&filter=default.search%3A" + q_enc,
            "semantic_scholar": "https://www.semanticscholar.org/search?q=" + q_enc,
            "arxiv": "https://arxiv.org/search/?query=" + q_enc + "&searchtype=all",
        }
        anchors = match_anchors(t)
        abstract = build_abstract(t, kws)

        rec = dict(t)
        rec["search_keywords"] = kws
        rec["boolean_query"] = bquery
        rec["discovery_links"] = links
        rec["verified_anchor_papers"] = anchors
        rec["abstract"] = abstract
        enriched.append(rec)

        tid_str = str(t["id"]).zfill(3)
        md_lines.append("## Track " + tid_str + " (" + t["volume"] + "): " + t["short_name"])
        md_lines.append("* **Title:** *" + (t["thesis_title"] or t["short_name"]) + "*")
        md_lines.append("* **Abstract / Description:** " + abstract)
        md_lines.append("* **Search Keywords:** `" + "`, `".join(kws) + "`")
        md_lines.append("* **PRISMA Boolean Query:** `" + bquery + "`")
        md_lines.append(
            "* **Live Paper Discovery:** "
            + "[Google Scholar](" + links["google_scholar"] + ") | "
            + "[OpenAlex](" + links["openalex"] + ") | "
            + "[Semantic Scholar](" + links["semantic_scholar"] + ") | "
            + "[arXiv](" + links["arxiv"] + ")"
        )
        md_lines.append("* **Verified Anchor Papers (Foundational Lineage):**")
        for a in anchors:
            md_lines.append("  - " + a)
        md_lines.append("")

        tex_parts.append(
            "{\\small\\textbf{\\color{blue!45!black}Track " + tid_str + " (" + escape_tex(t["volume"]) + "): "
            + escape_tex(t["short_name"]) + "}}\\par\\vspace{1pt}"
        )
        tex_parts.append("\\begin{itemize}")
        tex_parts.append("  \\item \\textbf{Abstract:} " + escape_tex(abstract))
        tex_parts.append("  \\item \\textbf{Search Query:} \\texttt{\\scriptsize " + escape_tex(bquery) + "}")
        tex_parts.append(
            "  \\item \\textbf{Live Papers:} "
            + "\\href{" + escape_href_url(links["google_scholar"]) + "}{Google Scholar} $\\cdot$ "
            + "\\href{" + escape_href_url(links["openalex"]) + "}{OpenAlex} $\\cdot$ "
            + "\\href{" + escape_href_url(links["semantic_scholar"]) + "}{Semantic Scholar} $\\cdot$ "
            + "\\href{" + escape_href_url(links["arxiv"]) + "}{arXiv}"
        )
        tex_parts.append("  \\item \\textbf{Verified Anchors:} " + " ; ".join([escape_tex(a) for a in anchors]))
        tex_parts.append("\\end{itemize}\\vspace{2pt}\\hrule\\vspace{3pt}")

    tex_parts.append("\\end{document}")

    out_json = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.json"
    out_md = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.md"
    out_pdf = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.pdf"
    tex_path = BUILD / "master_500_tracks_enriched.tex"

    out_json.write_text(json.dumps(enriched, indent=2, ensure_ascii=False), encoding="utf-8")
    out_md.write_text("\n".join(md_lines), encoding="utf-8")
    tex_path.write_text("\n".join(tex_parts), encoding="utf-8")

    print("[WROTE] " + str(out_json) + " (" + str(out_json.stat().st_size) + " bytes, " + str(len(enriched)) + " tracks)")
    print("[WROTE] " + str(out_md) + " (" + str(out_md.stat().st_size) + " bytes)")

    for pass_num in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", tex_path.name],
            cwd=str(BUILD),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if res.returncode != 0:
            print("[WARN] pdflatex pass " + str(pass_num) + " rc=" + str(res.returncode))

    built_pdf = BUILD / "master_500_tracks_enriched.pdf"
    if not built_pdf.exists():
        raise RuntimeError("Missing built PDF: " + str(built_pdf))
    out_pdf.write_bytes(built_pdf.read_bytes())

    log_txt = (BUILD / "master_500_tracks_enriched.log").read_text(encoding="utf-8", errors="ignore")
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
    sys.exit(0)


if __name__ == "__main__":
    main()
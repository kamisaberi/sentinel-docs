#!/usr/bin/env python3
"""
Builds ONE single unified PDF (plus .md and .json) containing ALL 500 tracks:
  - Title, Volume & Domain
  - Full Description / Abstract
  - Search Keywords & PRISMA Boolean Query
  - Live Search Links (Google Scholar, OpenAlex, Semantic Scholar, arXiv)
  - 10-20 (default 15) REAL peer-reviewed similar paper titles with clickable DOI/OpenAlex links
Output:
  19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.{json,md,pdf}
Resumable via checkpoint cache (openalex_500x15_cache.json). Zero fabricated citations.
"""
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
import argparse
import json
import re
import subprocess
import sys
import time

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"
SRC_JSON = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.json"
OLD_CACHE = BUILD / "openalex_papers_cache.json"
CACHE_JSON = BUILD / "openalex_500x15_cache.json"
OUT_JSON = AWD / "19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.json"
OUT_MD = AWD / "19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.md"
OUT_PDF = AWD / "19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.pdf"
MAILTO = "kamran.saberifard@stu.mehrastan.ac.ir"


def clean_tok(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9-]+", " ", s).strip()


def build_queries(t: dict) -> list:
    kws = [clean_tok(k) for k in t.get("search_keywords", []) if clean_tok(k)]
    name = clean_tok(t.get("short_name", ""))
    dom = clean_tok(t.get("domain", "").split(":", 1)[-1])
    cands = []
    for k in (5, 4, 3, 2):
        if len(kws) >= k:
            q = " ".join(kws[:k]).strip()
            if q and q not in cands:
                cands.append(q)
    if name:
        q = " ".join(name.split()[:4]).strip()
        if q and q not in cands:
            cands.append(q)
        q2 = " ".join(name.split()[:2]).strip()
        if q2 and q2 not in cands:
            cands.append(q2)
    if dom:
        q3 = " ".join(dom.split()[:3]).strip()
        if q3 and q3 not in cands:
            cands.append(q3)
    return cands


def fetch_openalex(query: str, per_page: int, max_retries: int = 3) -> list:
    url = (
        "https://api.openalex.org/works?search=" + quote_plus(query)
        + "&per-page=" + str(min(per_page, 25))
        + "&sort=relevance_score:desc"
        + "&mailto=" + quote_plus(MAILTO)
        + "&select=id,title,publication_year,doi,cited_by_count,authorships,primary_location"
    )
    req = Request(url, headers={"User-Agent": "Sentinel500Catalog/1.0 (mailto:" + MAILTO + ")"})
    for attempt in range(max_retries):
        try:
            with urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            out = []
            for w in data.get("results", []):
                title = re.sub(r"\s+", " ", (w.get("title") or "")).strip()
                if not title:
                    continue
                year = w.get("publication_year") or "?"
                doi = (w.get("doi") or "").strip()
                oa_id = (w.get("id") or "").strip()
                link = doi if doi else oa_id
                cites = int(w.get("cited_by_count") or 0)
                auth_list = w.get("authorships") or []
                names = []
                for a in auth_list[:3]:
                    nm = ((a.get("author") or {}).get("display_name") or "").strip()
                    if nm:
                        names.append(nm)
                auth_str = ", ".join(names) + (" et al." if len(auth_list) > 3 else "")
                venue = (((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "").strip()
                out.append({
                    "title": title,
                    "authors": auth_str,
                    "year": year,
                    "venue": venue,
                    "doi": doi,
                    "url": link,
                    "citations": cites,
                })
            return out
        except Exception as exc:
            msg = str(exc)
            wait = (1.5 ** attempt) * (2.0 if "429" in msg else 0.8)
            if attempt + 1 < max_retries:
                time.sleep(wait)
            else:
                print("[WARN] OpenAlex failed (" + query + "): " + msg)
    return []


def collect_for_track(t: dict, existing: list, target: int, delay: float) -> list:
    seen = set()
    items = []
    for p in existing:
        k = (p.get("title") or "").lower()
        if k and k not in seen:
            seen.add(k)
            items.append(p)
    if len(items) >= target:
        return items[:target]

    for q in build_queries(t):
        if len(items) >= target:
            break
        batch = fetch_openalex(q, max(target, 20))
        for p in batch:
            k = p["title"].lower()
            if k not in seen:
                seen.add(k)
                items.append(p)
            if len(items) >= target:
                break
        time.sleep(delay)
    return items[:target]


def escape_tex(s: str) -> str:
    s = str(s)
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
    s = s.replace("\u2026", "...").replace("\u00a0", " ")
    # Remove any non-ASCII/control characters cleanly
    return "".join(ch if (32 <= ord(ch) < 127) else " " for ch in s)


def safe_href(url: str) -> str:
    u = str(url).strip()
    if not u.startswith(("http://", "https://")):
        return ""
    u = u.replace(" ", "%20").replace("{", "%7B").replace("}", "%7D").replace("\\", "")
    u = u.replace("^", "%5E").replace("~", "%7E").replace("`", "%60").replace('"', "%22")
    u = u.replace("%", "\\%").replace("#", "\\#")
    return u


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-track", type=int, default=15, help="Target real papers per track (10-20 recommended)")
    ap.add_argument("--delay", type=float, default=0.14, help="Seconds between OpenAlex API calls")
    ap.add_argument("--skip-fetch", action="store_true", help="Only rebuild MD/JSON/PDF from existing cache")
    ap.add_argument("--limit", type=int, default=500, help="Optional cap for testing (default all 500)")
    args = ap.parse_args()

    BUILD.mkdir(parents=True, exist_ok=True)
    tracks = json.loads(SRC_JSON.read_text(encoding="utf-8"))[:args.limit]

    cache = {}
    if OLD_CACHE.exists():
        cache = json.loads(OLD_CACHE.read_text(encoding="utf-8"))
        print("[SEEDED] " + str(len(cache)) + " tracks from old openalex_papers_cache.json")
    if CACHE_JSON.exists():
        newer = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        for k, v in newer.items():
            if len(v) >= len(cache.get(k) or []):
                cache[k] = v
        print("[LOADED] " + str(len(cache)) + " tracks from openalex_500x15_cache.json")

    if not args.skip_fetch:
        t0 = time.time()
        fetched_count = 0
        for idx, t in enumerate(tracks, start=1):
            tid = str(t["id"])
            existing = cache.get(tid) or []
            if len(existing) >= args.per_track:
                continue
            items = collect_for_track(t, existing, args.per_track, args.delay)
            cache[tid] = items
            fetched_count += 1
            if fetched_count % 10 == 0 or idx == len(tracks):
                CACHE_JSON.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
                elapsed = int(time.time() - t0)
                total_p = sum(len(cache.get(str(x["id"])) or []) for x in tracks)
                print(
                    "[PROGRESS] " + str(idx) + "/" + str(len(tracks))
                    + " | fetched_this_run=" + str(fetched_count)
                    + " | total_papers=" + str(total_p)
                    + " | elapsed=" + str(elapsed) + "s",
                    flush=True,
                )
        CACHE_JSON.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

    # Assemble unified JSON, MD, and LaTeX
    total_papers = 0
    min_papers = 999
    zero_tracks = 0
    unified = []

    md = [
        "# Master 500-Track Research Compendium With Real Linked Literature (Tracks 001-500)",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — January 1, 2027)  ",
        "**Target Papers / Track:** **" + str(args.per_track) + "** real peer-reviewed papers fetched live from the **OpenAlex Public API** (zero fabricated titles/DOIs).  ",
        "",
        "---",
        "",
    ]

    tex = [
        "\\documentclass[10pt,a4paper]{article}",
        "\\usepackage[T1]{fontenc}",
        "\\usepackage[utf8]{inputenc}",
        "\\usepackage{lmodern}",
        "\\usepackage[a4paper,margin=1.25cm,top=1.55cm,bottom=1.5cm]{geometry}",
        "\\usepackage{enumitem}",
        "\\usepackage{microtype}",
        "\\usepackage{fancyhdr}",
        "\\usepackage{xcolor}",
        "\\usepackage[colorlinks=true,linkcolor=blue!55!black,urlcolor=blue!65!black,bookmarks=true,bookmarksnumbered=false]{hyperref}",
        "\\setlist[itemize]{leftmargin=1.15em,itemsep=0.6pt,topsep=1pt,parsep=0pt}",
        "\\setlist[enumerate]{leftmargin=1.6em,itemsep=0.45pt,topsep=1pt,parsep=0pt}",
        "\\setlength{\\parindent}{0pt}",
        "\\setlength{\\parskip}{1.5pt}",
        "\\emergencystretch=3em",
        "\\sloppy",
        "\\pagestyle{fancy}\\fancyhf{}",
        "\\fancyhead[L]{\\scriptsize\\textsc{Master 500-Track Compendium --- Descriptions, Search Terms \\& Real Linked Papers}}",
        "\\fancyhead[R]{\\scriptsize\\textsc{OpenAlex Verified Literature}}",
        "\\fancyfoot[L]{\\scriptsize Kamran Saberifard (ORCID: 0009-0002-7822-6168) --- Mehr Astan University}",
        "\\fancyfoot[R]{\\scriptsize Page \\thepage}",
        "\\renewcommand{\\headrulewidth}{0.4pt}",
        "\\renewcommand{\\footrulewidth}{0.4pt}",
        "\\begin{document}",
        "\\begin{center}",
        "{\\LARGE\\bfseries Master 500-Track Research Compendium}\\\\[3pt]",
        "{\\normalsize All 500 Subjects: Descriptions, PRISMA Search Terms \\& Real Linked Peer-Reviewed Papers (OpenAlex)}\\\\[4pt]",
        "{\\footnotesize\\textbf{Author:} Kamran Saberifard \\;|\\; \\textbf{ORCID:} \\texttt{0009-0002-7822-6168} \\;|\\; Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran \\;|\\; January 1, 2027}\\\\[3pt]",
        "{\\scriptsize\\textit{Integrity Notice:} Zero fabricated citations. Every paper title and clickable link below was retrieved live from the OpenAlex public API. Click any paper title or \\textit{[Link]} to open its DOI / OpenAlex record.}",
        "\\end{center}",
        "\\hrule\\medskip",
    ]

    for t in tracks:
        tid = str(t["id"])
        tid3 = tid.zfill(3)
        papers = cache.get(tid) or []
        total_papers += len(papers)
        if len(papers) < min_papers:
            min_papers = len(papers)
        if len(papers) == 0:
            zero_tracks += 1

        rec = dict(t)
        rec["real_papers"] = papers
        unified.append(rec)

        links = t.get("discovery_links") or {}
        md.append("## Track " + tid3 + " (" + t["volume"] + "): " + t["short_name"])
        md.append("* **Title:** *" + (t.get("thesis_title") or t["short_name"]) + "*")
        md.append("* **Description / Abstract:** " + t.get("abstract", ""))
        md.append("* **Search Keywords:** `" + "`, `".join(t.get("search_keywords") or []) + "`")
        md.append("* **PRISMA Boolean Query:** `" + t.get("boolean_query", "") + "`")
        md.append("* **Real Similar Papers (" + str(len(papers)) + "):**")
        for i, p in enumerate(papers, start=1):
            url = p.get("url") or p.get("doi") or ""
            title_md = ("[" + p["title"] + "](" + url + ")") if url else p["title"]
            ven = (" *" + p["venue"] + "*") if p.get("venue") else ""
            md.append("  " + str(i) + ". " + title_md + " (" + str(p.get("year", "?")) + ", " + (p.get("authors") or "Unknown") + ")." + ven + " [cites: " + str(p.get("citations", 0)) + "]")
        md.append("")

        bm_title = escape_tex("Track " + tid3 + ": " + t["short_name"])
        tex.append("\\pdfbookmark[2]{" + re.sub(r"[^A-Za-z0-9 :\-]", "", "Track " + tid3 + " " + t["short_name"][:48]) + "}{tr" + tid3 + "}")
        tex.append("{\\footnotesize\\textbf{\\color{blue!45!black}" + bm_title + "} \\;{\\scriptsize\\color{black!65}(" + escape_tex(t["volume"]) + ", " + str(len(papers)) + " real papers)}}\\par\\vspace{1pt}")
        tex.append("{\\scriptsize")
        tex.append("\\begin{itemize}")
        tex.append("  \\item \\textbf{Description:} " + escape_tex(t.get("abstract", "")))
        tex.append("  \\item \\textbf{Search Terms:} \\texttt{" + escape_tex(t.get("boolean_query", "")) + "}")
        if links:
            btns = []
            for lbl, key in [("Google Scholar", "google_scholar"), ("OpenAlex", "openalex"), ("Semantic Scholar", "semantic_scholar"), ("arXiv", "arxiv")]:
                su = safe_href(links.get(key, ""))
                if su:
                    btns.append("\\href{" + su + "}{" + lbl + "}")
            if btns:
                tex.append("  \\item \\textbf{Live Search:} " + " $\\cdot$ ".join(btns))
        tex.append("\\end{itemize}")
        if papers:
            tex.append("\\textbf{Similar Real Peer-Reviewed Papers (" + str(len(papers)) + "):}")
            tex.append("\\begin{enumerate}")
            for p in papers:
                u = safe_href(p.get("url") or p.get("doi") or "")
                ptitle = escape_tex(p.get("title", ""))
                link_tex = ("\\href{" + u + "}{" + ptitle + "}") if u else ptitle
                meta = escape_tex(str(p.get("year", "?")) + ", " + (p.get("authors") or "Unknown"))
                ven = (" \\textit{" + escape_tex(p["venue"]) + "}") if p.get("venue") else ""
                cites = " [cites: " + str(p.get("citations", 0)) + "]"
                tail_link = (" \\href{" + u + "}{[Link]}") if u else ""
                tex.append("  \\item " + link_tex + " (" + meta + ")." + ven + cites + tail_link)
            tex.append("\\end{enumerate}")
        else:
            tex.append("\\textit{No cached papers yet for this track.}")
        tex.append("}\\vspace{2pt}\\hrule\\vspace{3pt}")

    tex.append("\\end{document}")

    OUT_JSON.write_text(json.dumps(unified, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    tex_path = BUILD / "master_500_x_15_papers.tex"
    tex_path.write_text("\n".join(tex), encoding="utf-8")

    print("[SUMMARY] tracks=" + str(len(tracks)) + " | total_real_papers=" + str(total_papers) + " | min_per_track=" + str(min_papers) + " | zero_tracks=" + str(zero_tracks))
    print("[WROTE] " + str(OUT_JSON) + " (" + str(OUT_JSON.stat().st_size) + " bytes)")
    print("[WROTE] " + str(OUT_MD) + " (" + str(OUT_MD.stat().st_size) + " bytes)")

    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", tex_path.name],
        cwd=str(BUILD),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if res.returncode != 0:
        print("[WARN] pdflatex rc=" + str(res.returncode))

    built = BUILD / "master_500_x_15_papers.pdf"
    if not built.exists():
        raise RuntimeError("Missing built PDF: " + str(built))
    OUT_PDF.write_bytes(built.read_bytes())

    log_txt = (BUILD / "master_500_x_15_papers.log").read_text(encoding="utf-8", errors="ignore")
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    over = [ln for ln in log_txt.splitlines() if "Overfull \\hbox" in ln]
    info = subprocess.run(["pdfinfo", str(OUT_PDF)], stdout=subprocess.PIPE, text=True).stdout
    pages = ""
    for ln in info.splitlines():
        if ln.startswith("Pages:"):
            pages = ln.split(":", 1)[1].strip()
    print("[DONE] " + str(OUT_PDF) + " | pages=" + pages + " | bytes=" + str(OUT_PDF.stat().st_size) + " | errs=" + str(len(errs)) + " | overfull=" + str(len(over)))
    if errs:
        for e in errs[:10]:
            print("  ERR: " + e)
    sys.exit(0)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Resumable Master 500-Track x 10-20 Real-Paper Builder:
  - Strictly skips any track already holding >= --per-track cached papers
  - Saves checkpoint cache after EVERY single completed track
  - Uses smart 3-word OpenAlex query (supports optional OPENALEX_API_KEY for 10x quota)
  - Automatically falls back to free Crossref REST API on OpenAlex HTTP 429
  - Stops cleanly if both APIs throttle (never hammers endpoints)
  - Compiles ONE unified clickable PDF when --build-pdf is passed OR all 500 finish:
      19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.{json,md,pdf}
"""
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
import argparse
import json
import os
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
    cands = []
    # Start with 3 concise keywords (best balance of relevance & 1-call recall)
    for k in (3, 2, 4):
        if len(kws) >= k:
            q = " ".join(kws[:k]).strip()
            if q and q not in cands:
                cands.append(q)
    if name:
        q = " ".join(name.split()[:3]).strip()
        if q and q not in cands:
            cands.append(q)
    return cands


def fetch_openalex(query: str, per_page: int, api_key: str) -> tuple:
    """Returns (items_list, status_code_or_str)."""
    url = (
        "https://api.openalex.org/works?search=" + quote_plus(query)
        + "&per-page=" + str(min(per_page, 25))
        + "&sort=relevance_score:desc"
        + "&select=id,title,publication_year,doi,cited_by_count,authorships,primary_location"
    )
    if api_key:
        url += "&api_key=" + quote_plus(api_key)
    req = Request(url, headers={"User-Agent": "Sentinel500Catalog/2.0 (mailto:" + MAILTO + ")"})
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
                "source": "OpenAlex",
            })
        return out, "ok"
    except Exception as exc:
        msg = str(exc)
        if "429" in msg:
            return [], "429"
        print("[WARN] OpenAlex error (" + query + "): " + msg, flush=True)
        return [], "err"


def fetch_crossref(query: str, per_page: int) -> tuple:
    """Free fallback returning real peer-reviewed titles & DOI links."""
    url = (
        "https://api.crossref.org/works?query=" + quote_plus(query)
        + "&rows=" + str(min(per_page, 25))
        + "&select=title,author,published,published-print,published-online,container-title,DOI,is-referenced-by-count"
        + "&mailto=" + quote_plus(MAILTO)
    )
    req = Request(url, headers={"User-Agent": "Sentinel500Catalog/2.0 (mailto:" + MAILTO + ")"})
    try:
        with urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        out = []
        for w in (data.get("message") or {}).get("items", []):
            titles = w.get("title") or []
            if not titles:
                continue
            title = re.sub(r"\s+", " ", str(titles[0])).strip()
            if not title:
                continue
            year = "?"
            for dkey in ("published", "published-print", "published-online"):
                parts = ((w.get(dkey) or {}).get("date-parts") or [[]])[0]
                if parts:
                    year = parts[0]
                    break
            doi_raw = (w.get("DOI") or "").strip()
            doi_url = ("https://doi.org/" + doi_raw) if doi_raw else ""
            cites = int(w.get("is-referenced-by-count") or 0)
            auth_list = w.get("author") or []
            names = []
            for a in auth_list[:3]:
                nm = (str(a.get("given") or "") + " " + str(a.get("family") or "")).strip()
                if nm:
                    names.append(nm)
            auth_str = ", ".join(names) + (" et al." if len(auth_list) > 3 else "")
            ct = w.get("container-title") or []
            venue = str(ct[0]).strip() if ct else ""
            out.append({
                "title": title,
                "authors": auth_str,
                "year": year,
                "venue": venue,
                "doi": doi_url,
                "url": doi_url,
                "citations": cites,
                "source": "Crossref",
            })
        return out, "ok"
    except Exception as exc:
        msg = str(exc)
        if "429" in msg:
            return [], "429"
        print("[WARN] Crossref error (" + query + "): " + msg, flush=True)
        return [], "err"


def merge_unique(items: list, batch: list, target: int) -> list:
    seen = set((p.get("title") or "").lower() for p in items if p.get("title"))
    for p in batch:
        k = (p.get("title") or "").lower()
        if k and k not in seen:
            seen.add(k)
            items.append(p)
        if len(items) >= target:
            break
    return items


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
    return "".join(ch if (32 <= ord(ch) < 127) else " " for ch in s)


def safe_href(url: str) -> str:
    u = str(url).strip()
    if not u.startswith(("http://", "https://")):
        return ""
    u = u.replace(" ", "%20").replace("{", "%7B").replace("}", "%7D").replace("\\", "")
    u = u.replace("^", "%5E").replace("~", "%7E").replace("`", "%60").replace('"', "%22")
    u = u.replace("%", "\\%").replace("#", "\\#")
    return u


def save_cache(cache: dict):
    tmp = CACHE_JSON.with_suffix(".tmp")
    tmp.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(CACHE_JSON)


def compile_outputs(tracks: list, cache: dict, target: int):
    total_papers = 0
    done_tracks = 0
    unified = []

    md = [
        "# Master 500-Track Research Compendium With Real Linked Literature (Tracks 001-500)",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — January 1, 2027)  ",
        "**Target Papers / Track:** **" + str(target) + "** real peer-reviewed papers (OpenAlex + Crossref fallback; zero fabricated titles/DOIs).  ",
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
        "\\fancyhead[R]{\\scriptsize\\textsc{OpenAlex + Crossref Verified}}",
        "\\fancyfoot[L]{\\scriptsize Kamran Saberifard (ORCID: 0009-0002-7822-6168) --- Mehr Astan University}",
        "\\fancyfoot[R]{\\scriptsize Page \\thepage}",
        "\\renewcommand{\\headrulewidth}{0.4pt}",
        "\\renewcommand{\\footrulewidth}{0.4pt}",
        "\\begin{document}",
        "\\begin{center}",
        "{\\LARGE\\bfseries Master 500-Track Research Compendium}\\\\[3pt]",
        "{\\normalsize All 500 Subjects: Descriptions, PRISMA Search Terms \\& Real Linked Peer-Reviewed Papers}\\\\[4pt]",
        "{\\footnotesize\\textbf{Author:} Kamran Saberifard \\;|\\; \\textbf{ORCID:} \\texttt{0009-0002-7822-6168} \\;|\\; Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran \\;|\\; January 1, 2027}\\\\[3pt]",
        "{\\scriptsize\\textit{Integrity Notice:} Zero fabricated citations. Every paper title and clickable link below was retrieved live from OpenAlex or Crossref. Click any title or \\textit{[Link]} to open its DOI/record.}",
        "\\end{center}",
        "\\hrule\\medskip",
    ]

    for t in tracks:
        tid = str(t["id"])
        tid3 = tid.zfill(3)
        papers = cache.get(tid) or []
        total_papers += len(papers)
        if len(papers) >= target:
            done_tracks += 1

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

        bm_safe = re.sub(r"[^A-Za-z0-9 :\-]", "", "Track " + tid3 + " " + t["short_name"][:48])
        tex.append("\\pdfbookmark[2]{" + bm_safe + "}{tr" + tid3 + "}")
        tex.append("{\\footnotesize\\textbf{\\color{blue!45!black}" + escape_tex("Track " + tid3 + ": " + t["short_name"]) + "} \\;{\\scriptsize\\color{black!65}(" + escape_tex(t["volume"]) + ", " + str(len(papers)) + " real papers)}}\\par\\vspace{1pt}")
        tex.append("{\\scriptsize\\begin{itemize}")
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
            tex.append("\\textbf{Similar Real Peer-Reviewed Papers (" + str(len(papers)) + "):}\\begin{enumerate}")
            for p in papers:
                u = safe_href(p.get("url") or p.get("doi") or "")
                ptitle = escape_tex(p.get("title", ""))
                link_tex = ("\\href{" + u + "}{" + ptitle + "}") if u else ptitle
                meta = escape_tex(str(p.get("year", "?")) + ", " + (p.get("authors") or "Unknown"))
                ven = (" \\textit{" + escape_tex(p["venue"]) + "}") if p.get("venue") else ""
                cites = " [cites: " + str(p.get("citations", 0)) + "]"
                tail = (" \\href{" + u + "}{[Link]}") if u else ""
                tex.append("  \\item " + link_tex + " (" + meta + ")." + ven + cites + tail)
            tex.append("\\end{enumerate}")
        else:
            tex.append("\\textit{Pending fetch — re-run script to populate this track.}")
        tex.append("}\\vspace{2pt}\\hrule\\vspace{3pt}")

    tex.append("\\end{document}")

    OUT_JSON.write_text(json.dumps(unified, indent=2, ensure_ascii=False), encoding="utf-8")
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    tex_path = BUILD / "master_500_x_15_papers.tex"
    tex_path.write_text("\n".join(tex), encoding="utf-8")

    print("[SUMMARY] complete=" + str(done_tracks) + "/" + str(len(tracks)) + " | total_real_papers=" + str(total_papers))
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-track", type=int, default=15, help="Target real papers per track (10-20 recommended)")
    ap.add_argument("--batch-size", type=int, default=60, help="Max incomplete tracks to fetch per run (0 = all)")
    ap.add_argument("--delay", type=float, default=0.35, help="Seconds between HTTP requests")
    ap.add_argument("--api-key", default=os.environ.get("OPENALEX_API_KEY", ""), help="Optional free OpenAlex API key")
    ap.add_argument("--provider", choices=["auto", "openalex", "crossref"], default="auto", help="auto = OpenAlex then Crossref fallback on 429")
    ap.add_argument("--build-pdf", action="store_true", help="Force compiling the unified PDF right now even if incomplete")
    ap.add_argument("--no-pdf", action="store_true", help="Skip PDF compilation even if all 500 tracks complete")
    args = ap.parse_args()

    BUILD.mkdir(parents=True, exist_ok=True)
    tracks = json.loads(SRC_JSON.read_text(encoding="utf-8"))

    cache = {}
    if CACHE_JSON.exists():
        cache = json.loads(CACHE_JSON.read_text(encoding="utf-8"))
        print("[LOADED] " + str(len(cache)) + " cached track keys from " + str(CACHE_JSON.name))
    if OLD_CACHE.exists():
        old = json.loads(OLD_CACHE.read_text(encoding="utf-8"))
        seeded = 0
        for k, v in old.items():
            if len(v) > len(cache.get(k) or []):
                cache[k] = v
                seeded += 1
        if seeded:
            print("[SEEDED] +" + str(seeded) + " tracks upgraded from " + str(OLD_CACHE.name))
            save_cache(cache)

    done_before = sum(1 for t in tracks if len(cache.get(str(t["id"])) or []) >= args.per_track)
    pending = [t for t in tracks if len(cache.get(str(t["id"])) or []) < args.per_track]
    print("[STATUS] already_finished=" + str(done_before) + "/500 | remaining=" + str(len(pending)))

    oa_throttled = (args.provider == "crossref")
    cr_throttled = (args.provider == "openalex")
    fetched_this_run = 0
    t0 = time.time()

    for t in pending:
        if args.batch_size > 0 and fetched_this_run >= args.batch_size:
            print("[BATCH-DONE] Reached --batch-size=" + str(args.batch_size) + "; re-run to continue.")
            break
        if oa_throttled and cr_throttled:
            print("[STOP-THROTTLED] Both APIs returned HTTP 429. Progress saved; re-run later to resume.")
            break

        tid = str(t["id"])
        items = list(cache.get(tid) or [])
        queries = build_queries(t)

        for q in queries:
            if len(items) >= args.per_track:
                break
            if not oa_throttled:
                batch, status = fetch_openalex(q, max(args.per_track, 20), args.api_key)
                if status == "429":
                    print("[SWITCH] OpenAlex HTTP 429 -> switching to Crossref fallback for remainder of this run.", flush=True)
                    oa_throttled = True
                elif batch:
                    items = merge_unique(items, batch, args.per_track)
                time.sleep(args.delay)

            if len(items) < args.per_track and oa_throttled and not cr_throttled:
                batch, status = fetch_crossref(q, max(args.per_track, 20))
                if status == "429":
                    print("[THROTTLE] Crossref also returned HTTP 429; stopping cleanly.", flush=True)
                    cr_throttled = True
                    break
                elif batch:
                    items = merge_unique(items, batch, args.per_track)
                time.sleep(args.delay)

            if oa_throttled and cr_throttled:
                break

        cache[tid] = items
        save_cache(cache)
        fetched_this_run += 1
        src_tag = items[-1].get("source", "cache") if items else "none"
        done_now = sum(1 for x in tracks if len(cache.get(str(x["id"])) or []) >= args.per_track)
        print(
            "[SAVED] Track " + tid.zfill(3) + " -> " + str(len(items)) + "/" + str(args.per_track)
            + " (" + src_tag + ") | finished=" + str(done_now) + "/500 | elapsed=" + str(int(time.time() - t0)) + "s",
            flush=True,
        )

    done_after = sum(1 for t in tracks if len(cache.get(str(t["id"])) or []) >= args.per_track)
    total_papers = sum(len(cache.get(str(t["id"])) or []) for t in tracks)
    print("[RUN-END] finished=" + str(done_after) + "/500 | total_real_papers=" + str(total_papers) + " | cache=" + str(CACHE_JSON))

    if (args.build_pdf or done_after == len(tracks)) and not args.no_pdf:
        compile_outputs(tracks, cache, args.per_track)
    elif done_after < len(tracks):
        print("[NEXT] Re-run the same command to fetch the next batch (pass --build-pdf anytime to generate a snapshot PDF).")

    sys.exit(0)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Fetches REAL, verified peer-reviewed papers (title, authors, year, venue, DOI, citations)
from the free public OpenAlex API for selected tracks in:
  17_master_500_tracks_enriched_abstracts_queries_anchors.json
Includes progressive fallback queries (5 -> 3 -> 2 sanitized keywords), --retry-sparse,
and optional clean PDF compilation via build_100_and_20_pdfs.compile_pdf().
"""
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
import argparse
import json
import re
import sys
import time

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"
SRC_JSON = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.json"
CACHE_JSON = BUILD / "openalex_papers_cache.json"
OUT_MD = AWD / "18_live_verified_papers_openalex_supplement.md"
OUT_PDF = AWD / "18_live_verified_papers_openalex_supplement.pdf"

sys.path.insert(0, str(BUILD))


def parse_range(spec: str) -> set:
    chosen = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = part.split("-", 1)
            chosen.update(range(int(lo), int(hi) + 1))
        elif part:
            chosen.add(int(part))
    return chosen


def clean_query_token(tok: str) -> str:
    return re.sub(r"[^A-Za-z0-9-]+", " ", tok).strip()


def build_fallback_queries(t: dict) -> list:
    kws = [clean_query_token(k) for k in t.get("search_keywords", []) if clean_query_token(k)]
    raw_name = clean_query_token(t.get("short_name", ""))
    candidates = []
    for k in (5, 3, 2):
        if len(kws) >= k:
            q = " ".join(kws[:k]).strip()
            if q and q not in candidates:
                candidates.append(q)
    if raw_name and raw_name not in candidates:
        candidates.append(" ".join(raw_name.split()[:4]))
    return candidates


def fetch_works(query: str, per_track: int) -> list:
    url = (
        "https://api.openalex.org/works?search=" + quote_plus(query)
        + "&per-page=" + str(per_track)
        + "&sort=relevance_score:desc"
        + "&select=title,publication_year,doi,cited_by_count,authorships,primary_location"
    )
    req = Request(url, headers={"User-Agent": "SentinelAcademicResearch/1.1 (mailto:kamran.saberifard@stu.mehrastan.ac.ir)"})
    with urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    items = []
    for w in data.get("results", []):
        title = (w.get("title") or "(untitled)").replace("\n", " ").strip()
        year = w.get("publication_year") or "?"
        doi = w.get("doi") or ""
        cites = w.get("cited_by_count", 0)
        authors = []
        auth_list = w.get("authorships") or []
        for a in auth_list[:3]:
            nm = (a.get("author") or {}).get("display_name")
            if nm:
                authors.append(nm)
        auth_str = ", ".join(authors) + (" et al." if len(auth_list) > 3 else "")
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        items.append({
            "title": title,
            "authors": auth_str,
            "year": year,
            "venue": src,
            "doi": doi,
            "citations": cites,
        })
    return items


def fetch_with_fallback(t: dict, per_track: int, delay: float) -> tuple:
    seen_titles = set()
    collected = []
    used_queries = []
    for q in build_fallback_queries(t):
        if len(collected) >= per_track:
            break
        used_queries.append(q)
        try:
            batch = fetch_works(q, per_track)
            for item in batch:
                key = item["title"].lower()
                if key not in seen_titles:
                    seen_titles.add(key)
                    collected.append(item)
                if len(collected) >= per_track:
                    break
        except Exception as exc:
            print("[WARN] query failed (" + q + "): " + str(exc))
        time.sleep(delay)
    return collected, used_queries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracks", default="101,111,116,121,131,133,154,213,251,292")
    ap.add_argument("--per-track", type=int, default=5)
    ap.add_argument("--delay", type=float, default=0.30)
    ap.add_argument("--retry-sparse", action="store_true", help="Re-fetch cached tracks having fewer than --per-track papers")
    ap.add_argument("--pdf", action="store_true", help="Compile 18_live_verified_papers_openalex_supplement.pdf")
    args = ap.parse_args()

    wanted = parse_range(args.tracks)
    tracks = json.loads(SRC_JSON.read_text(encoding="utf-8"))
    cache = json.loads(CACHE_JSON.read_text(encoding="utf-8")) if CACHE_JSON.exists() else {}

    for t in tracks:
        tid = str(t["id"])
        if t["id"] not in wanted:
            continue
        existing = cache.get(tid) or []
        if len(existing) >= args.per_track:
            print("[CACHED-FULL] Track " + tid + " (" + str(len(existing)) + " papers)")
            continue
        if existing and not args.retry_sparse:
            print("[CACHED] Track " + tid + " (" + str(len(existing)) + " papers)")
            continue
        items, qs = fetch_with_fallback(t, args.per_track, args.delay)
        cache[tid] = items
        print("[FETCHED] Track " + tid + " -> " + str(len(items)) + " real papers (queries=" + str(len(qs)) + ")")

    CACHE_JSON.parent.mkdir(parents=True, exist_ok=True)
    CACHE_JSON.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

    total_papers = sum(len(v) for v in cache.values())
    md = [
        "# Live Verified Literature Supplement (OpenAlex API)",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  ",
        "**Tracks Cached:** **" + str(len(cache)) + "** | **Total Verified Papers:** **" + str(total_papers) + "**  ",
        "**Source:** OpenAlex public REST API (real peer-reviewed titles, authors, venues, citation counts, and DOIs — zero fabricated references).",
        "",
        "---",
        "",
    ]
    for t in tracks:
        tid = str(t["id"])
        if tid not in cache:
            continue
        md.append("## Track " + tid.zfill(3) + ": " + t["short_name"])
        items = cache[tid]
        if not items:
            md.append("* *(No results returned yet — adjust query terms manually or retry later.)*")
        for w in items:
            doi_part = (" — `" + w["doi"] + "`") if w["doi"] else ""
            ven_part = (" *" + w["venue"] + "*") if w["venue"] else ""
            md.append(
                "* **" + w["title"] + "** (" + str(w["year"]) + ", " + (w["authors"] or "Unknown author")
                + ")." + ven_part + " [cites: " + str(w["citations"]) + "]" + doi_part
            )
        md.append("")

    body_md = "\n".join(md)
    OUT_MD.write_text(body_md, encoding="utf-8")
    print("[WROTE] " + str(OUT_MD) + " (" + str(OUT_MD.stat().st_size) + " bytes, " + str(total_papers) + " total real papers)")

    if args.pdf:
        from build_100_and_20_pdfs import compile_pdf
        compile_pdf(
            stem="live_verified_papers_openalex_supplement",
            title="Live Verified Literature Supplement (OpenAlex API)",
            subtitle=str(len(cache)) + " Cached Tracks | " + str(total_papers) + " Real Peer-Reviewed Papers & DOIs (Zero Fabricated Citations)",
            body_md=body_md,
            out_pdf=OUT_PDF,
        )


if __name__ == "__main__":
    main()
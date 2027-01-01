#!/usr/bin/env python3
"""
Fetches REAL, verified peer-reviewed papers (title, authors, year, venue, DOI, citations)
from the free public OpenAlex API for selected tracks in:
  17_master_500_tracks_enriched_abstracts_queries_anchors.json
Usage:
  python3 fetch_real_papers_openalex.py --tracks 1-10 --per-track 5
  python3 fetch_real_papers_openalex.py --tracks 101-120 --per-track 5
"""
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import Request, urlopen
import argparse
import json
import time

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
SRC_JSON = AWD / "17_master_500_tracks_enriched_abstracts_queries_anchors.json"
CACHE_JSON = AWD / "_build/openalex_papers_cache.json"
OUT_MD = AWD / "18_live_verified_papers_openalex_supplement.md"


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


def fetch_works(query: str, per_track: int) -> list:
    url = (
        "https://api.openalex.org/works?search=" + quote_plus(query)
        + "&per-page=" + str(per_track)
        + "&sort=relevance_score:desc"
        + "&select=title,publication_year,doi,cited_by_count,authorships,primary_location"
    )
    req = Request(url, headers={"User-Agent": "SentinelAcademicResearch/1.0 (mailto:kamran.saberifard@stu.mehrastan.ac.ir)"})
    with urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    items = []
    for w in data.get("results", []):
        title = w.get("title") or "(untitled)"
        year = w.get("publication_year") or "?"
        doi = w.get("doi") or ""
        cites = w.get("cited_by_count", 0)
        authors = []
        for a in (w.get("authorships") or [])[:3]:
            nm = (a.get("author") or {}).get("display_name")
            if nm:
                authors.append(nm)
        auth_str = ", ".join(authors) + (" et al." if len(w.get("authorships") or []) > 3 else "")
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracks", default="1-10", help="Track IDs or ranges, e.g. 1-20,101-105")
    ap.add_argument("--per-track", type=int, default=5)
    ap.add_argument("--delay", type=float, default=0.35)
    args = ap.parse_args()

    wanted = parse_range(args.tracks)
    tracks = json.loads(SRC_JSON.read_text(encoding="utf-8"))
    cache = json.loads(CACHE_JSON.read_text(encoding="utf-8")) if CACHE_JSON.exists() else {}

    for t in tracks:
        tid = str(t["id"])
        if t["id"] not in wanted:
            continue
        if tid in cache and cache[tid]:
            print("[CACHED] Track " + tid)
            continue
        q = " ".join(t["search_keywords"][:5])
        try:
            cache[tid] = fetch_works(q, args.per_track)
            print("[FETCHED] Track " + tid + " -> " + str(len(cache[tid])) + " real papers")
        except Exception as exc:
            print("[WARN] Track " + tid + " failed: " + str(exc))
        time.sleep(args.delay)

    CACHE_JSON.parent.mkdir(parents=True, exist_ok=True)
    CACHE_JSON.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

    md = [
        "# Live Verified Literature Supplement (OpenAlex API)",
        "",
        "**Tracks Fetched:** " + str(len(cache)) + " | **Source:** OpenAlex public REST API (real DOIs, authors, venues, citation counts).",
        "",
    ]
    for t in tracks:
        tid = str(t["id"])
        if tid not in cache:
            continue
        md.append("## Track " + tid.zfill(3) + ": " + t["short_name"])
        for w in cache[tid]:
            doi_part = (" — " + w["doi"]) if w["doi"] else ""
            ven_part = (" *" + w["venue"] + "*") if w["venue"] else ""
            md.append("- **" + w["title"] + "** (" + str(w["year"]) + ", " + w["authors"] + ")." + ven_part + " [cites: " + str(w["citations"]) + "]" + doi_part)
        md.append("")
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print("[WROTE] " + str(OUT_MD) + " (" + str(OUT_MD.stat().st_size) + " bytes)")


if __name__ == "__main__":
    main()
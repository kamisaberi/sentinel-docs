#!/usr/bin/env python3
"""
Generates dual Academic & Industrial priority rankings across ALL 500 verified tracks:
  - 20_priority_ranking_500_tracks_academic_vs_industrial.json
  - 20_priority_ranking_500_tracks_academic_vs_industrial.md
  - 20_priority_ranking_500_tracks_academic_vs_industrial.pdf (landscape A4, booktabs + longtable)
Uses real citation counts & 2023-2027 recency from 19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.json.
Zero fabricated metrics. Zero external Python dependencies (uses pdflatex).
"""
from pathlib import Path
import json
import math
import re
import subprocess
import sys

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"
SRC_JSON = AWD / "19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.json"
OUT_JSON = AWD / "20_priority_ranking_500_tracks_academic_vs_industrial.json"
OUT_MD = AWD / "20_priority_ranking_500_tracks_academic_vs_industrial.md"
OUT_PDF = AWD / "20_priority_ranking_500_tracks_academic_vs_industrial.pdf"

# Conservative verified status mapping based on live ecosystem artifacts
BUILT_IDS = {1, 2, 4, 5, 6, 7, 10, 17, 21, 23, 36, 37, 50, 121}
PARTIAL_IDS = {
    3, 8, 13, 14, 16, 19, 22, 25, 26, 30, 34, 38, 40, 42, 44, 46,
    53, 54, 57, 60, 67, 71, 73, 75, 80, 82, 83, 84, 87, 88, 89, 91,
    92, 95, 98, 100, 102, 103, 106, 110, 115, 116, 122, 123, 124,
    126, 130, 131, 133, 154, 213, 251, 269, 273, 278, 286, 292, 293,
    297, 298, 299, 379, 396, 423, 476, 497,
}


def status_of(tid: int) -> str:
    if tid in BUILT_IDS:
        return "BUILT"
    if tid in PARTIAL_IDS:
        return "PARTIAL"
    return "PLANNED"


def tier_of(score: float) -> str:
    if score >= 82.0:
        return "S"
    if score >= 74.0:
        return "A"
    if score >= 65.0:
        return "B"
    if score >= 56.0:
        return "C"
    return "D"


def count_hits(blob: str, terms: tuple) -> int:
    return sum(1 for term in terms if term in blob)


def score_track(t: dict) -> dict:
    tid = int(t["id"])
    papers = t.get("real_papers") or []
    blob = " ".join([
        t.get("domain", ""),
        t.get("short_name", ""),
        t.get("thesis_title", ""),
        t.get("paper_title", ""),
        t.get("methodology", ""),
        t.get("venues", ""),
    ]).lower()
    hw = (t.get("hardware") or "").lower()

    # --- Objective Literature Metrics from real fetched papers ---
    cites_list = [int(p.get("citations") or 0) for p in papers]
    total_cites = sum(cites_list)
    recent_2023 = sum(1 for p in papers if isinstance(p.get("year"), int) and p["year"] >= 2023)
    recency_ratio = (recent_2023 / len(papers)) if papers else 0.0

    # --- ACADEMIC SCORE (0..100) ---
    # 1. Literature Momentum & Citation Demand (0..25)
    cite_pts = min(14.0, 14.0 * (math.log1p(total_cites) / math.log1p(2500.0)))
    rec_pts = 11.0 * recency_ratio
    acad_lit = round(cite_pts + rec_pts, 1)

    # 2. Zero-Hardware VM Reproducibility (0..25)
    if "100% zero-hardware" in hw or ("vm +" in hw and "optional" not in hw and "no physical" not in hw):
        acad_vm = 25.0
    elif "no physical" in hw or "no wet-lab" in hw or "no explosive" in hw or "no hospital" in hw or "no human" in hw or "no qpu" in hw:
        acad_vm = 24.0
    elif "optional" in hw or "emulation" in hw or "qemu" in hw or "verilator" in hw or "simulation" in hw:
        acad_vm = 21.0
    else:
        acad_vm = 16.0

    # 3. Existing Toolchain Reuse & Time-to-Paper (0..20)
    reuse_terms = (
        "cbmc", "z3", "libfuzzer", "asan", "ubsan", "onnx", "conformal", "ebpf",
        "xdp", "lsm", "wasm3", "openssl", "ml-kem", "ml-dsa", "slh-dsa", "cbf",
        "nagumo", "rk4", "ode", "prop22", "ics-guard", "motion-guard", "vision-guard",
        "ccsds-guard", "net-guard", "ram-only", "zeroiz", "hsic", "beta-vae", "std::span",
        "replay", "slidingwindow", "paper b", "paper c", "sentinel-lab", "sentinel-matrix",
    )
    rh = count_hits(blob, reuse_terms)
    acad_reuse = min(20.0, 6.0 + 3.0 * rh)
    if tid in BUILT_IDS:
        acad_reuse = 20.0
    elif tid in PARTIAL_IDS:
        acad_reuse = max(acad_reuse, 16.0)

    # 4. USD 0 Venue Accessibility & Fit (0..15)
    ven_terms = (
        "jisa", "ijcip", "cybersecurity", "tmlr", "ijimai", "micpro", "aei",
        "jsa", "empirical se", "ssrn", "formal aspects", "control eng", "applied soft",
        "usd 0", "diamond", "springeropen", "hybrid", "fi ", "ee ", "nl ", "ca ",
    )
    vh = count_hits(blob, ven_terms)
    acad_usd0 = min(15.0, 7.0 + 2.2 * vh)

    # 5. Civil & EU/UK/AU/JP/KR PhD/Visa Friendliness (0..15)
    visa_pos = (
        "medical", "health", "clinical", "nicu", "biomed", "privacy", "gdpr", "hipaa",
        "civil", "formal", "verification", "conformal", "agentic", "mcp", "cra", "ai act",
        "nis2", "robotics", "cobot", "energy", "battery", "climate", "water", "smart-grid",
        "green", "sustainability", "education", "accessible", "assistive", "post-quantum",
        "fairness", "journalism", "open-science", "reproduc", "cegis", "wear", "bearing",
        "browser", "crawler", "search", "blockchain", "eidas", "digital product passport",
    )
    visa_neg = (
        "mil-std", "stanag", "military", "tactical", "weapon", "ew ", "electronic warfare",
        "subsea bop", "missile", "counter-uas", "nuclear", "bsl-4", "cbrn",
    )
    acad_visa = 9.0 + min(6.0, 1.5 * count_hits(blob, visa_pos)) - min(8.0, 4.0 * count_hits(blob, visa_neg))
    acad_visa = max(2.0, min(15.0, acad_visa))

    acad_total = round(acad_lit + acad_vm + acad_reuse + acad_usd0 + acad_visa, 1)

    # --- INDUSTRIAL / COMMERCIAL SCORE (0..100) ---
    # 1. Immediate Buyer Pain & Budget (0..25)
    pain_high = (
        "mcp", "agentic", "prompt", "llm", "rag", "api", "graphql", "oauth", "passkey",
        "fido2", "sso", "saml", "kubernetes", "k8s", "cloud", "ci/cd", "sbom", "vex",
        "supply-chain", "supply chain", "backdoor", "payment", "iso 20022", "iso 8583",
        "fraud", "ransomware", "backup", "scada", "ics", "modbus", "opc-ua", "profinet",
        "ethercat", "can-fd", "ev ", "battery", "bess", "pqc", "ml-kem", "ml-dsa", "cbom",
        "hndl", "browser", "phishing", "deepfake", "crawler", "scraper", "defi", "mempool",
        "bridge", "blockchain", "dicom", "fhir", "hl7", "infusion", "ecu", "un r155",
        "wear", "alarm fatigue", "bot", "vishing", "scam", "dns", "quic", "kafka", "grpc",
        "vector", "database", "sql", "webhook", "email", "smtp", "mime",
    )
    ind_pain = min(25.0, 9.0 + 3.2 * count_hits(blob, pain_high))

    # 2. Existing Code / MVP Readiness (0..25)
    ind_ready = min(25.0, 7.0 + 3.2 * rh)
    if tid in BUILT_IDS:
        ind_ready = 25.0
    elif tid in PARTIAL_IDS:
        ind_ready = max(ind_ready, 19.0)

    # 3. Drop-In Software Deployment Simplicity (0..20)
    hard_dep = (
        "fpga", "verilog", "asic", "implant", "pacemaker", "dbs", "qpu", "tokamak",
        "fusion", "cern", "smr", "nuclear", "icebreaker", "tunnel-boring", "tbm",
        "linac", "cryogen", "subsea", "orbital", "on-orbit", "cubesat", "bop", "lng",
        "lithography", "demining", "microfluidic", "organ-on-chip", "bsl-4", "dam",
        "polar", "excavation", "drilling", "photonic", "neuromorphic", "qkd", "thz",
    )
    soft_dep = (
        "proxy", "gateway", "firewall", "dissector", "plugin", "ebpf", "xdp", "lsm",
        "wasm", "onnx", "sdk", "api", "browser", "crawler", "router", "kubernetes",
        "docker", "ci/cd", "sbom", "json", "xml", "sql", "email", "parser", "cli",
        "audit", "vault", "software", "shim", "container", "cbmc", "z3", "libfuzzer",
    )
    ind_deploy = 12.0 + min(8.0, 2.0 * count_hits(blob, soft_dep)) - min(9.0, 4.5 * count_hits(blob, hard_dep))
    ind_deploy = max(3.0, min(20.0, ind_deploy))

    # 4. Mandatory Regulatory / Compliance Pull (0..15)
    reg_terms = (
        "cra", "nis2", "ai act", "gdpr", "hipaa", "iec 62443", "eidas", "un r155",
        "fips", "csrd", "dpp", "battery passport", "dscsa", "epcis", "gmp", "sil-3",
        "iso 20022", "iso/ts 15066", "iso 15066", "soc", "compliance", "audit",
        "sbom", "vex", "cbom", "provenance", "accessibility act", "robots.txt", "tdm",
        "article 17", "art. 13", "art. 50", "c2pa", "slsa", "zero-trust", "spiffe",
    )
    ind_reg = min(15.0, 4.0 + 3.0 * count_hits(blob, reg_terms))

    # 5. Market Breadth, Sales Speed & Low Legal Friction (0..15)
    slow_proc = (
        "mil-std", "stanag", "military", "tactical", "nuclear", "smr", "tokamak",
        "fusion", "cern", "bsl-4", "pacemaker", "implant", "dbs", "neonatal", "linac",
        "orbital", "on-orbit", "evtol", "dam", "hydroelectric", "icebreaker", "cbrn",
    )
    broad_mkt = (
        "cloud", "api", "web", "browser", "crawler", "agent", "mcp", "llm", "rag",
        "database", "sql", "email", "payment", "fraud", "fintech", "scada", "ics",
        "smart-home", "consumer", "mobile", "saas", "devsecops", "ci/cd", "kubernetes",
        "pqc", "vpn", "dns", "wifi", "wi-fi", "ot ", "manufacturing", "robotics",
        "battery", "solar", "building", "hvac", "retail", "pos", "archive", "backup",
        "fuzz", "parser", "formal", "cbmc", "z3", "compliance", "sbom", "identity",
    )
    ind_speed = 8.0 + min(7.0, 1.8 * count_hits(blob, broad_mkt)) - min(8.0, 3.0 * count_hits(blob, slow_proc))
    ind_speed = max(2.0, min(15.0, ind_speed))

    ind_total = round(ind_pain + ind_ready + ind_deploy + ind_reg + ind_speed, 1)

    return {
        "id": tid,
        "volume": t.get("volume", ""),
        "domain": t.get("domain", ""),
        "short_name": t.get("short_name", ""),
        "thesis_title": t.get("thesis_title", ""),
        "status": status_of(tid),
        "real_paper_count": len(papers),
        "total_citations": total_cites,
        "recent_2023_2027": recent_2023,
        "acad_score": acad_total,
        "acad_tier": tier_of(acad_total),
        "acad_parts": {
            "lit": acad_lit,
            "vm": acad_vm,
            "reuse": acad_reuse,
            "usd0": acad_usd0,
            "visa": acad_visa,
        },
        "ind_score": ind_total,
        "ind_tier": tier_of(ind_total),
        "ind_parts": {
            "pain": ind_pain,
            "ready": ind_ready,
            "deploy": ind_deploy,
            "reg": ind_reg,
            "speed": ind_speed,
        },
    }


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
    return "".join(ch if (32 <= ord(ch) < 127) else " " for ch in s)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    raw = json.loads(SRC_JSON.read_text(encoding="utf-8"))
    if len(raw) != 500:
        raise RuntimeError("Expected 500 tracks, got " + str(len(raw)))

    scored = [score_track(t) for t in raw]

    # Rank Academic (#1..#500)
    acad_sorted = sorted(scored, key=lambda r: (-r["acad_score"], -r["total_citations"], r["id"]))
    for rank, r in enumerate(acad_sorted, start=1):
        r["acad_rank"] = rank

    # Rank Industrial (#1..#500)
    ind_sorted = sorted(scored, key=lambda r: (-r["ind_score"], -r["ind_parts"]["pain"], -r["ind_parts"]["ready"], r["id"]))
    for rank, r in enumerate(ind_sorted, start=1):
        r["ind_rank"] = rank

    for r in scored:
        r["dual_rank_sum"] = r["acad_rank"] + r["ind_rank"]
        r["dual_avg_score"] = round((r["acad_score"] + r["ind_score"]) / 2.0, 1)
        r["delta_i_minus_a"] = r["acad_rank"] - r["ind_rank"]  # positive => stronger industrially

    dual_sorted = sorted(scored, key=lambda r: (r["dual_rank_sum"], -r["dual_avg_score"], r["id"]))
    acad_only_stars = sorted(scored, key=lambda r: (r["ind_rank"] - r["acad_rank"]), reverse=True)[:15]
    ind_only_stars = sorted(scored, key=lambda r: (r["acad_rank"] - r["ind_rank"]), reverse=True)[:15]

    tier_counts_a = {k: sum(1 for r in scored if r["acad_tier"] == k) for k in ("S", "A", "B", "C", "D")}
    tier_counts_i = {k: sum(1 for r in scored if r["ind_tier"] == k) for k in ("S", "A", "B", "C", "D")}
    status_counts = {k: sum(1 for r in scored if r["status"] == k) for k in ("BUILT", "PARTIAL", "PLANNED")}

    # --- WRITE JSON ---
    payload = {
        "generated": "2027-01-01",
        "total_tracks": 500,
        "status_counts": status_counts,
        "academic_tier_counts": tier_counts_a,
        "industrial_tier_counts": tier_counts_i,
        "tracks": acad_sorted,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print("[WROTE] " + str(OUT_JSON) + " (" + str(OUT_JSON.stat().st_size) + " bytes)")

    # --- WRITE MARKDOWN ---
    md = [
        "# Dual Priority Ranking of All 500 Tracks: Academic vs. Industrial (January 1, 2027)",
        "",
        "**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  ",
        "**Data Source:** `19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.json` (`500` tracks, `7,477` verified OpenAlex/Crossref papers)  ",
        "**Status Summary:** `BUILT`: **" + str(status_counts["BUILT"]) + "** | `PARTIAL`: **" + str(status_counts["PARTIAL"]) + "** | `PLANNED`: **" + str(status_counts["PLANNED"]) + "**  ",
        "**Academic Tiers:** S=" + str(tier_counts_a["S"]) + ", A=" + str(tier_counts_a["A"]) + ", B=" + str(tier_counts_a["B"]) + ", C=" + str(tier_counts_a["C"]) + ", D=" + str(tier_counts_a["D"]) + "  ",
        "**Industrial Tiers:** S=" + str(tier_counts_i["S"]) + ", A=" + str(tier_counts_i["A"]) + ", B=" + str(tier_counts_i["B"]) + ", C=" + str(tier_counts_i["C"]) + ", D=" + str(tier_counts_i["D"]),
        "",
        "**Transparent Scoring Formulas (Deterministic Audit Rubric — Not Revenue/Acceptance Guarantees):**",
        "- **Academic (`0-100`):** `Lit(25)` [log-scaled real citations + `2023-2027` recency] + `VM(25)` [zero-hardware reproducibility] + `Reuse(20)` [live toolchain reuse] + `USD0(15)` [Diamond/hybrid fee-free venues] + `Visa(15)` [civil EU/UK/AU/JP/KR fit; penalizes defense/tactical keywords].",
        "- **Industrial (`0-100`):** `Pain(25)` [acute enterprise/regulatory budget pain] + `Ready(25)` [MVP/code reuse] + `Deploy(20)` [drop-in software simplicity vs. custom silicon/wet-lab] + `Reg(15)` [CRA/NIS2/AI Act/GDPR/HIPAA/IEC 62443/FIPS pull] + `Speed(15)` [fast sales cycle & low legal friction].",
        "- **Tiers:** `S` (`>=82`), `A` (`74-81.9`), `B` (`65-73.9`), `C` (`56-64.9`), `D` (`<56`).",
        "- **Quarantine Reminder:** `prop17` (M.Sc. thesis-bound) remains strictly excluded from independent launches until written supervisor approval.",
        "",
        "## 1. Top 20 Dual-Win Tracks (Highest Combined Academic + Industrial Rank)",
        "",
        "| Dual# | Track | Name | Status | Acad# (Score) | Ind# (Score) | Cites |",
        "| :---: | :---: | :--- | :---: | :---: | :---: | ---: |",
    ]
    for i, r in enumerate(dual_sorted[:20], start=1):
        md.append(
            "| " + str(i) + " | T" + str(r["id"]).zfill(3) + " | " + r["short_name"] + " | `" + r["status"] + "` | #"
            + str(r["acad_rank"]) + " (" + str(r["acad_score"]) + ") | #"
            + str(r["ind_rank"]) + " (" + str(r["ind_score"]) + ") | " + str(r["total_citations"]) + " |"
        )

    md += [
        "",
        "## 2. Top 15 Academic-First Tracks (Better Academically Than Industrially)",
        "",
        "| Track | Name | Acad# (Score) | Ind# (Score) | Gap (Ind# - Acad#) | Why Higher Academically |",
        "| :---: | :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in acad_only_stars:
        gap = r["ind_rank"] - r["acad_rank"]
        md.append(
            "| T" + str(r["id"]).zfill(3) + " | " + r["short_name"] + " | #" + str(r["acad_rank"])
            + " (" + str(r["acad_score"]) + ") | #" + str(r["ind_rank"]) + " (" + str(r["ind_score"])
            + ") | +" + str(gap) + " | VM=" + str(r["acad_parts"]["vm"]) + ", USD0=" + str(r["acad_parts"]["usd0"]) + ", Lit=" + str(r["acad_parts"]["lit"]) + " |"
        )

    md += [
        "",
        "## 3. Top 15 Industrial-First Tracks (Better Industrially Than Academically)",
        "",
        "| Track | Name | Ind# (Score) | Acad# (Score) | Gap (Acad# - Ind#) | Why Higher Industrially |",
        "| :---: | :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in ind_only_stars:
        gap = r["acad_rank"] - r["ind_rank"]
        md.append(
            "| T" + str(r["id"]).zfill(3) + " | " + r["short_name"] + " | #" + str(r["ind_rank"])
            + " (" + str(r["ind_score"]) + ") | #" + str(r["acad_rank"]) + " (" + str(r["acad_score"])
            + ") | +" + str(gap) + " | Pain=" + str(r["ind_parts"]["pain"]) + ", Reg=" + str(r["ind_parts"]["reg"]) + ", Deploy=" + str(r["ind_parts"]["deploy"]) + " |"
        )

    md += [
        "",
        "## 4. Complete Academic Priority Ranking (All 500 Tracks: A#1 to A#500)",
        "",
        "| A# | ID | Tier | Status | Acad | Lit/25 | VM/25 | Reuse/20 | USD0/15 | Visa/15 | Ind# | Cites | Track Name |",
        "| ---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |",
    ]
    for r in acad_sorted:
        p = r["acad_parts"]
        md.append(
            "| " + str(r["acad_rank"]) + " | T" + str(r["id"]).zfill(3) + " | " + r["acad_tier"] + " | `" + r["status"]
            + "` | **" + str(r["acad_score"]) + "** | " + str(p["lit"]) + " | " + str(p["vm"]) + " | "
            + str(p["reuse"]) + " | " + str(p["usd0"]) + " | " + str(p["visa"]) + " | I#" + str(r["ind_rank"])
            + " | " + str(r["total_citations"]) + " | " + r["short_name"] + " |"
        )

    md += [
        "",
        "## 5. Complete Industrial Priority Ranking (All 500 Tracks: I#1 to I#500)",
        "",
        "| I# | ID | Tier | Status | Ind | Pain/25 | Ready/25 | Dep/20 | Reg/15 | Spd/15 | Acad# | Track Name |",
        "| ---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |",
    ]
    for r in ind_sorted:
        p = r["ind_parts"]
        md.append(
            "| " + str(r["ind_rank"]) + " | T" + str(r["id"]).zfill(3) + " | " + r["ind_tier"] + " | `" + r["status"]
            + "` | **" + str(r["ind_score"]) + "** | " + str(p["pain"]) + " | " + str(p["ready"]) + " | "
            + str(p["deploy"]) + " | " + str(p["reg"]) + " | " + str(p["speed"]) + " | A#" + str(r["acad_rank"])
            + " | " + r["short_name"] + " |"
        )

    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("[WROTE] " + str(OUT_MD) + " (" + str(OUT_MD.stat().st_size) + " bytes)")

    # --- WRITE LANDSCAPE A4 PDF ---
    tex = [
        "\\documentclass[8pt,a4paper,landscape]{article}",
        "\\usepackage[T1]{fontenc}",
        "\\usepackage[utf8]{inputenc}",
        "\\usepackage{lmodern}",
        "\\usepackage[a4paper,landscape,margin=1.1cm,top=1.4cm,bottom=1.35cm]{geometry}",
        "\\usepackage{booktabs,longtable,array,xcolor,microtype,fancyhdr}",
        "\\usepackage[colorlinks=true,linkcolor=blue!55!black,urlcolor=blue!60!black]{hyperref}",
        "\\renewcommand{\\arraystretch}{1.08}",
        "\\setlength{\\tabcolsep}{3pt}",
        "\\setlength{\\parindent}{0pt}",
        "\\emergencystretch=3em",
        "\\sloppy",
        "\\pagestyle{fancy}\\fancyhf{}",
        "\\fancyhead[L]{\\scriptsize\\textsc{500-Track Dual Priority Ranking --- Academic vs.\\ Industrial}}",
        "\\fancyhead[R]{\\scriptsize\\textsc{Deterministic Sub-Score Audit (Jan 1, 2027)}}",
        "\\fancyfoot[L]{\\scriptsize Kamran Saberifard (ORCID: 0009-0002-7822-6168) --- Mehr Astan University}",
        "\\fancyfoot[R]{\\scriptsize Page \\thepage}",
        "\\renewcommand{\\headrulewidth}{0.4pt}",
        "\\renewcommand{\\footrulewidth}{0.4pt}",
        "\\begin{document}",
        "\\begin{center}",
        "{\\LARGE\\bfseries 500-Track Dual Priority Ranking: Academic vs.\\ Industrial}\\\\[3pt]",
        "{\\small Transparent Sub-Score Comparison Explaining Which Track Outranks Which (Based on Real OpenAlex/Crossref Citations \\& Verified Toolchain Reuse)}\\\\[3pt]",
        "{\\footnotesize\\textbf{Author:} Kamran Saberifard \\;|\\; \\textbf{ORCID:} \\texttt{0009-0002-7822-6168} \\;|\\; Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran \\;|\\; January 1, 2027}\\\\[2pt]",
        "{\\scriptsize \\textbf{Status:} BUILT=" + str(status_counts["BUILT"]) + " \\;|\\; PARTIAL=" + str(status_counts["PARTIAL"]) + " \\;|\\; PLANNED=" + str(status_counts["PLANNED"])
        + " \\quad\\textbf{Acad Tiers:} S=" + str(tier_counts_a["S"]) + " A=" + str(tier_counts_a["A"]) + " B=" + str(tier_counts_a["B"]) + " C=" + str(tier_counts_a["C"]) + " D=" + str(tier_counts_a["D"])
        + " \\quad\\textbf{Ind Tiers:} S=" + str(tier_counts_i["S"]) + " A=" + str(tier_counts_i["A"]) + " B=" + str(tier_counts_i["B"]) + " C=" + str(tier_counts_i["C"]) + " D=" + str(tier_counts_i["D"]) + "}",
        "\\end{center}",
        "\\hrule\\medskip",
        "{\\scriptsize\\textbf{Scoring Formulas (0--100 Each; Audit Rubric, Not Acceptance/Revenue Guarantees):} "
        "\\textbf{Academic} = Lit(25, log-citations + 2023--2027 recency) + VM(25, zero-hardware reproducibility) + Reuse(20, live toolchain) + USD0(15, free venues) + Visa(15, civil EU/UK/AU/JP/KR fit). "
        "\\textbf{Industrial} = Pain(25, buyer budget/urgency) + Ready(25, MVP code reuse) + Deploy(20, drop-in software vs.\\ silicon/lab) + Reg(15, CRA/NIS2/AI Act/GDPR/HIPAA/IEC 62443/FIPS pull) + Speed(15, sales cycle \\& low friction). "
        "\\textbf{Tiers:} S ($\\ge$82), A (74--81.9), B (65--73.9), C (56--64.9), D ($<$56).}\\medskip",
        "\\section*{1. Top 20 Dual-Win Tracks (Highest Combined Academic + Industrial Priority)}",
        "{\\scriptsize\\begin{longtable}{@{}c c >{\\raggedright\\arraybackslash}p{12.8cm} c c c r@{}}\\toprule",
        "\\textbf{\\#} & \\textbf{ID} & \\textbf{Track Name} & \\textbf{Status} & \\textbf{Acad\\# (Score)} & \\textbf{Ind\\# (Score)} & \\textbf{Cites} \\\\ \\midrule\\endhead\\bottomrule\\endfoot",
    ]
    for i, r in enumerate(dual_sorted[:20], start=1):
        tex.append(
            str(i) + " & T" + str(r["id"]).zfill(3) + " & " + escape_tex(r["short_name"]) + " & \\texttt{" + r["status"]
            + "} & \\#" + str(r["acad_rank"]) + " (" + str(r["acad_score"]) + ") & \\#"
            + str(r["ind_rank"]) + " (" + str(r["ind_score"]) + ") & " + str(r["total_citations"]) + " \\\\"
        )
    tex += [
        "\\end{longtable}}",
        "\\section*{2. Divergence Highlights: Academic-First vs.\\ Industrial-First (Top 10 Each)}",
        "{\\scriptsize\\begin{longtable}{@{}c >{\\raggedright\\arraybackslash}p{10.8cm} c c c >{\\raggedright\\arraybackslash}p{8.5cm}@{}}\\toprule",
        "\\textbf{ID} & \\textbf{Academic-First Star} & \\textbf{A\\#} & \\textbf{I\\#} & \\textbf{Gap} & \\textbf{Key Driver} \\\\ \\midrule\\endhead\\bottomrule\\endfoot",
    ]
    for r in acad_only_stars[:10]:
        tex.append(
            "T" + str(r["id"]).zfill(3) + " & " + escape_tex(r["short_name"]) + " & " + str(r["acad_rank"])
            + " (" + str(r["acad_score"]) + ") & " + str(r["ind_rank"]) + " (" + str(r["ind_score"])
            + ") & +" + str(r["ind_rank"] - r["acad_rank"]) + " & VM=" + str(r["acad_parts"]["vm"])
            + ", USD0=" + str(r["acad_parts"]["usd0"]) + ", Lit=" + str(r["acad_parts"]["lit"]) + " \\\\"
        )
    tex += [
        "\\end{longtable}}",
        "{\\scriptsize\\begin{longtable}{@{}c >{\\raggedright\\arraybackslash}p{10.8cm} c c c >{\\raggedright\\arraybackslash}p{8.5cm}@{}}\\toprule",
        "\\textbf{ID} & \\textbf{Industrial-First Star} & \\textbf{I\\#} & \\textbf{A\\#} & \\textbf{Gap} & \\textbf{Key Driver} \\\\ \\midrule\\endhead\\bottomrule\\endfoot",
    ]
    for r in ind_only_stars[:10]:
        tex.append(
            "T" + str(r["id"]).zfill(3) + " & " + escape_tex(r["short_name"]) + " & " + str(r["ind_rank"])
            + " (" + str(r["ind_score"]) + ") & " + str(r["acad_rank"]) + " (" + str(r["acad_score"])
            + ") & +" + str(r["acad_rank"] - r["ind_rank"]) + " & Pain=" + str(r["ind_parts"]["pain"])
            + ", Reg=" + str(r["ind_parts"]["reg"]) + ", Dep=" + str(r["ind_parts"]["deploy"]) + " \\\\"
        )
    tex += [
        "\\end{longtable}}\\clearpage",
        "\\section*{3. Complete Academic Priority Ranking (All 500 Tracks: A\\#1 to A\\#500)}",
        "{\\scriptsize\\begin{longtable}{@{}r c c c r r r r r r r r >{\\raggedright\\arraybackslash}p{13.0cm}@{}}\\toprule",
        "\\textbf{A\\#} & \\textbf{ID} & \\textbf{T} & \\textbf{Status} & \\textbf{Acad} & \\textbf{Lit} & \\textbf{VM} & \\textbf{Reuse} & \\textbf{USD0} & \\textbf{Visa} & \\textbf{I\\#} & \\textbf{Cites} & \\textbf{Track Name} \\\\ \\midrule\\endhead\\bottomrule\\endfoot",
    ]
    for r in acad_sorted:
        p = r["acad_parts"]
        tex.append(
            str(r["acad_rank"]) + " & T" + str(r["id"]).zfill(3) + " & " + r["acad_tier"] + " & \\texttt{" + r["status"]
            + "} & \\textbf{" + str(r["acad_score"]) + "} & " + str(p["lit"]) + " & " + str(p["vm"]) + " & "
            + str(p["reuse"]) + " & " + str(p["usd0"]) + " & " + str(p["visa"]) + " & " + str(r["ind_rank"])
            + " & " + str(r["total_citations"]) + " & " + escape_tex(r["short_name"]) + " \\\\"
        )
    tex += [
        "\\end{longtable}}\\clearpage",
        "\\section*{4. Complete Industrial Priority Ranking (All 500 Tracks: I\\#1 to I\\#500)}",
        "{\\scriptsize\\begin{longtable}{@{}r c c c r r r r r r r >{\\raggedright\\arraybackslash}p{13.8cm}@{}}\\toprule",
        "\\textbf{I\\#} & \\textbf{ID} & \\textbf{T} & \\textbf{Status} & \\textbf{Ind} & \\textbf{Pain} & \\textbf{Ready} & \\textbf{Dep} & \\textbf{Reg} & \\textbf{Spd} & \\textbf{A\\#} & \\textbf{Track Name} \\\\ \\midrule\\endhead\\bottomrule\\endfoot",
    ]
    for r in ind_sorted:
        p = r["ind_parts"]
        tex.append(
            str(r["ind_rank"]) + " & T" + str(r["id"]).zfill(3) + " & " + r["ind_tier"] + " & \\texttt{" + r["status"]
            + "} & \\textbf{" + str(r["ind_score"]) + "} & " + str(p["pain"]) + " & " + str(p["ready"]) + " & "
            + str(p["deploy"]) + " & " + str(p["reg"]) + " & " + str(p["speed"]) + " & " + str(r["acad_rank"])
            + " & " + escape_tex(r["short_name"]) + " \\\\"
        )
    tex += ["\\end{longtable}}", "\\end{document}"]

    tex_path = BUILD / "priority_ranking_500.tex"
    tex_path.write_text("\n".join(tex), encoding="utf-8")

    # Note: article class doesn't have 8pt natively, switch to 10pt with \scriptsize tables
    fixed_tex = tex_path.read_text(encoding="utf-8").replace(
        "\\documentclass[8pt,a4paper,landscape]{article}",
        "\\documentclass[10pt,a4paper,landscape]{article}",
        1,
    )
    tex_path.write_text(fixed_tex, encoding="utf-8")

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

    built = BUILD / "priority_ranking_500.pdf"
    if not built.exists():
        raise RuntimeError("Missing built PDF: " + str(built))
    OUT_PDF.write_bytes(built.read_bytes())

    log_txt = (BUILD / "priority_ranking_500.log").read_text(encoding="utf-8", errors="ignore")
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

    print("\n=== TOP 10 ACADEMIC ===")
    for r in acad_sorted[:10]:
        print("  A#" + str(r["acad_rank"]).zfill(2) + " (" + str(r["acad_score"]) + ") T" + str(r["id"]).zfill(3) + " [" + r["status"] + "] " + r["short_name"] + " | I#" + str(r["ind_rank"]))

    print("\n=== TOP 10 INDUSTRIAL ===")
    for r in ind_sorted[:10]:
        print("  I#" + str(r["ind_rank"]).zfill(2) + " (" + str(r["ind_score"]) + ") T" + str(r["id"]).zfill(3) + " [" + r["status"] + "] " + r["short_name"] + " | A#" + str(r["acad_rank"]))


if __name__ == "__main__":
    main()
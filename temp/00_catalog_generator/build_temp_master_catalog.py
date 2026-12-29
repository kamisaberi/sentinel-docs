#!/usr/bin/env python3
"""
Read-only live filesystem scanner and CLICKABLE Master Catalog generator for /home/kami/sentinel-docs/temp/.
Outputs:
  /home/kami/sentinel-docs/temp/00_MASTER_TEMP_CATALOG.md  (clickable relative links)
  /home/kami/sentinel-docs/temp/00_MASTER_TEMP_CATALOG.pdf (clickable file:/// URI links, pure B&W)
Never moves, renames, or deletes any existing file.
"""
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
import os
import re
import subprocess
import sys

TEMP_ROOT = Path("/home/kami/sentinel-docs/temp")
GEN_DIR = TEMP_ROOT / "00_catalog_generator"
BUILD_DIR = GEN_DIR / "_tex_build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

OUT_MD = TEMP_ROOT / "00_MASTER_TEMP_CATALOG.md"
OUT_PDF = TEMP_ROOT / "00_MASTER_TEMP_CATALOG.pdf"

SKIP_DIR_NAMES = {
    "_tex_build",
    "_integrated_build",
    "_integrated_v2_build",
    "00_catalog_generator",
    "__pycache__",
}

LATEX_AUX_EXTS = {
    ".aux", ".log", ".out", ".toc", ".fls", ".fdb_latexmk",
    ".synctex.gz", ".bbl", ".blg", ".lof", ".lot", ".nav", ".snm", ".vrb",
}

TOP_DESC = {
    "01_academic": "All academic publications, 10 seven-venue suites (70 PDFs), Track 1 / Paper B v2 / Paper C v2 (21 new Dec 27-28 PDFs), unified journal_propXX/ & thesis_prop17/, 6 M.Sc. thesis monographs, venue rankings, and academic_master_provenance_manifest.json.",
    "02_commercial_and_startups": "All commercial, venture, startup, business-plan, Q&A, launch-kit, and international relocation/visa/job/PhD playbooks, reusable date-free forms, 2D country x topic matrix, and priority submission drafts.",
    "03_engineering_tracks": "Source, harness, benchmark, and JSON ledger artifacts for Track 1 (.spkg eBPF/Wasm3), Track 2 (Paper B v2 real L3 ONNX + v1 unfixed archive), and Track 3 (Paper C v2 libFuzzer + 10K -O3 dissectors).",
    "04_releases_and_assurance": "Sealed releases and assurance packages: Sentinel-50-CPS v1.0.0, sentinel-cps-qual-v3 (50/50 PASS), Hugging Face staging bundle, bare-metal HIL, formal/fuzz soak, and regulatory compliance artifacts.",
    "05_project_transfers": "Verified project temp transfers from blackbox-essential, blackbox-sentinel, sentinel-hub, sentinel-stack, sentinel_soc_enterprise, and xinfer-essential.",
    "06_ops_and_reference": "Ecosystem ledgers, PDF schematics, legacy reports, and operational runbooks (designation, build system, Docker pruning, troubleshooting, usage).",
    "99_archive": "Historical backups, superseded drafts, legacy transfers, reorganization snapshots, and empty stubs kept safely for rollback/provenance.",
}

SUBDIR_DESC = {
    "01_academic/thesis_and_preprints": "Core publication hub: all multi-venue suites, Elsevier submission triads, unified journal_propXX/ and thesis_prop17/, venue rankings, and academic_master_provenance_manifest.json.",
    "01_academic/thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers": "Track 1 (Tier S): 7/7 official-template PDFs on 37/37 CO-RE eBPF + #![no_std] Rust Wasm3 .spkg payloads (2.5M libm3.a runs).",
    "01_academic/thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers": "Paper B Expanded v2 (Tier A+ / Borderline S): 7/7 PDFs on 100 real-dataset opset-17 ONNX models, Wald sign-consistency guard (31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY).",
    "01_academic/thesis_and_preprints/same_machine_libfuzzer_dissectors_papers": "Paper C Expanded v2 (Tier S): 7/7 PDFs on 134.6M live Clang 21 libFuzzer+ASan+UBSan runs & 5M -O3 .so invocations (3.3-6.1 ns/pkt).",
    "01_academic/thesis_and_preprints/thesis_prop17": "Unified Prop #17 M.Sc. thesis folder (8 entries incl. integrated_5scenarios_v2/ 111 pp. + 14-slide defense deck).",
    "01_academic/thesis_and_preprints/publication_venue_ranking_and_stratification_v2_2026_12_27": "Updated 4-page pure B&W Tier S/A/B publication venue ranking & stratification report.",
    "01_academic/thesis_and_preprints/publication_venue_ranking_and_stratification": "Original Dec 20 3-page venue ranking report (preserved untouched).",
    "01_academic/thesis_and_preprints/preprint_industrial_qualification_v2": "23-page industrial qualification v2 preprint.",
    "02_commercial_and_startups/startup_portfolio_2026_12_28": "All pure B&W startup/business/pitch/Q&A compendia: 7p master dossier, 2p ProtoProof brief, 117p pitch blueprints (494 slides), 64p BP v1, 104p BP v2, and canonical 29p 18-country x 19-title Q&A bank.",
    "02_commercial_and_startups/direction6_launch_kit": "Updated launch-kit regulatory & registration guides (.bak-2026-12-28 backed up): NL facilitator one-pager, EU roadmap, accelerators/grants, Canada SUV-pause guide.",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29": "Complete international relocation, visa, job, PhD & mobility suite (Vols. 1-4, EN/DE dossiers, v1 102p & V2 Expanded 132p integrated compendia, generators).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit": "Date-free reusable forms vault (all 3 CLEAN): 01 Jobs/Chancenkarte, 02 PhD/RSE/Scholarships/Referees, 03 Co-Founder/Freelance LOI/ProtoProof audits.",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/country_topic_matrix": "Full 2D Country x Topic matrix: 19 country/advisory folders, 69 individual playbooks + 1 index (70 MD + 70 PDF, ALL CLEAN).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29": "Ready-to-submit drafts: CYBERSURE EMJM (<500w letter + 1-min video script), Stipendium Hungaricum embassy email, Germany Chancenkarte Motivationsschreiben.",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/individual_roadmaps": "Optional topic/country single-axis roadmap folder.",
    "03_engineering_tracks/track1_bytecode_spkg": "Track 1 .spkg bytecode hot-patching benchmarks, sources, and artifacts.",
    "03_engineering_tracks/track2_paper_b_l3_onnx": "Paper B Expanded v2 L3 ONNX pipelines, JSON ledgers, and json_ledgers_v1_unfixed/ archive.",
    "03_engineering_tracks/track3_paper_c_libfuzzer": "Paper C Expanded v2 Clang libFuzzer harnesses, corpora references, and differential benchmarks.",
    "04_releases_and_assurance/sentinel_50_cps_release": "Open benchmark Sentinel-50-CPS v1.0.0 release package (50 .slab/.pcap/.csv captures, 47.31 MB, CC-BY-4.0).",
    "04_releases_and_assurance/sentinel_cps_qual_v3": "Industrial qualification suite v3 (50/50 PASS, 24/24 SHA-256 sealed artifacts).",
    "04_releases_and_assurance/hf_staging_bundle_2026_12_26": "Staged Hugging Face release bundle (Dec 26, 2026).",
    "04_releases_and_assurance/baremetal_edge_hil_p4": "Bare-metal edge / HIL Phase 4 assurance records.",
    "04_releases_and_assurance/formal_fuzz_soak_assurance": "Formal, fuzz, and soak verification assurance outputs.",
    "04_releases_and_assurance/regulatory_compliance_p3": "Regulatory compliance Phase 3 documentation.",
    "05_project_transfers/blackbox-essential": "Transferred temp artifacts from blackbox-essential.",
    "05_project_transfers/blackbox-sentinel": "Transferred temp artifacts from blackbox-sentinel.",
    "05_project_transfers/sentinel-hub": "Transferred temp artifacts from sentinel-hub.",
    "05_project_transfers/sentinel-stack": "Transferred temp artifacts from sentinel-stack.",
    "05_project_transfers/sentinel_soc_enterprise": "Transferred temp artifacts from sentinel_soc_enterprise.",
    "05_project_transfers/xinfer-essential": "Transferred temp artifacts from xinfer-essential.",
    "06_ops_and_reference/ecosystem_ledgers": "Cross-project ecosystem audit ledgers.",
    "06_ops_and_reference/schematics_pdf": "PDF architecture schematics.",
    "06_ops_and_reference/legacy_reports": "Earlier ecosystem status reports.",
}

FILE_DESC = {
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf": "PRIMARY MOBILITY BOOK (132 pp., V2 Expanded): 6 deep-dive chapters, Vols. 1-4, EN/DE dossiers, Toolkits 01-03, 19 country briefs + 69 enriched playbooks, trackers & portals.",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.md": "Editable Markdown source of the V2 Expanded Mobility Field Manual.",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.pdf": "Concise integrated mobility edition (v1, 102 pp., 79 integrated documents, 0 overfull).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.md": "Editable Markdown source of the concise v1 integrated mobility edition.",
    "02_commercial_and_startups/startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.pdf": "CANONICAL 18-country x 19-title startup visa & committee Q&A bank v3 (29 pp., 169 Q&As, untouched).",
    "02_commercial_and_startups/startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.md": "Editable Markdown source of canonical startup Q&A bank v3.",
    "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_full_business_plans_v2_2026_12_28.pdf": "All 19 full 20-section business plans v2 (104 pp., illustrative pre-revenue financials).",
    "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_full_business_plans_2026_12_28.pdf": "All 19 full business plans v1 (64 pp.).",
    "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_startup_pitch_deck_blueprints.pdf": "All 19 startup pitch-deck blueprints (117 pp., 19 x 26 = 494 slides).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/01_cybersure_motivation_letter_under_500w.md": "CYBERSURE EMJM motivation letter (384 words; safely under 500-word cap).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/02_cybersure_1min_video_script.md": "CYBERSURE 1-minute spoken video script (133 words).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/03_stipendium_hungaricum_embassy_inquiry.md": "Inquiry email to Embassy of Iran in Hungary (bud.consulate@mfa.gov.ir).",
    "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/04_germany_chancenkarte_motivationsschreiben_de.md": "German B2/C1 Chancenkarte §20a Motivationsschreiben draft.",
    "01_academic/thesis_and_preprints/academic_master_provenance_manifest.json": "Master provenance manifest verifying 36/36 live academic artifact paths (missing=0).",
}

QUICK_FIND = [
    ("Latest ALL-IN-ONE Mobility Field Manual (V2 Expanded, 132 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf"),
    ("Concise Integrated Mobility Edition (v1, 102 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.pdf"),
    ("Startup Visas & Committee Q&A Bank (18 countries x 19 titles, 29 pp.)", "02_commercial_and_startups/startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.pdf"),
    ("Ready-to-Submit Priority Drafts (CYBERSURE, SH, Chancenkarte)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/"),
    ("Date-Free CVs, Cover Letters, Cold Emails, LOIs & Referee Drafts", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/"),
    ("Standalone 2-Page Technical Dossier (English)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_en_2026_12_29.pdf"),
    ("Standalone 2-Page Technical Dossier (German B2)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_de_2026_12_29.pdf"),
    ("69 Individual Country x Topic Playbooks (19 folders)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/country_topic_matrix/"),
    ("All 19 Startup Decks (117 pp.) & Business Plans v2 (104 pp.)", "02_commercial_and_startups/startup_portfolio_2026_12_28/"),
    ("Launch-Kit Regulatory & Country Registration Guides", "02_commercial_and_startups/direction6_launch_kit/"),
    ("21 New Multi-Venue Papers (Track 1, Paper B v2, Paper C v2)", "01_academic/thesis_and_preprints/"),
    ("M.Sc. Thesis Monographs & Unified journal_propXX/ Folders", "01_academic/thesis_and_preprints/"),
    ("Engineering Tracks (Track 1/2/3 Code, Ledgers & v1 Archive)", "03_engineering_tracks/"),
    ("Sentinel-50-CPS Dataset & Qualification v3 (50/50 PASS)", "04_releases_and_assurance/"),
    ("Transferred Project Temp Directories", "05_project_transfers/"),
    ("Ops Runbooks, Schematics & Ledgers", "06_ops_and_reference/"),
    ("Old Drafts, Backups & Reorganization Snapshots", "99_archive/"),
]


def fmt_size(b: int) -> str:
    if b < 1024:
        return f"{b} B"
    if b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    if b < 1024 ** 3:
        return f"{b / (1024 ** 2):.2f} MB"
    return f"{b / (1024 ** 3):.2f} GB"


def clean_text(s: str, max_len: int = 120) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    s = s.encode("latin-1", errors="ignore").decode("latin-1")
    if len(s) > max_len:
        s = s[: max_len - 3].rstrip() + "..."
    return s


def md_link(label: str, rel_path: str) -> str:
    """Create a portable percent-encoded relative Markdown link."""
    enc = quote(rel_path, safe="/_.-~+@()")
    safe_label = label.replace("|", "\\|")
    return f"[{safe_label}]({enc})"


def tex_file_uri(rel_path: str) -> str:
    """Create a TeX-safe RFC 3986 file:/// URI for hyperref."""
    abs_str = str(TEMP_ROOT / rel_path)
    if rel_path.endswith("/") and not abs_str.endswith("/"):
        abs_str += "/"
    enc = quote(abs_str, safe="/:_.-~+@()")
    # Escape % so TeX does not treat %20 etc. as comment starts; hyperref restores literal %
    return "file://" + enc.replace("%", r"\%")


def read_md_title(p: Path) -> str:
    try:
        with p.open("r", encoding="utf-8", errors="ignore") as f:
            for _ in range(20):
                ln = f.readline()
                if not ln:
                    break
                st = ln.strip()
                if st.startswith("#"):
                    return clean_text(st.lstrip("#").strip(), 115)
                if st and not st.startswith(">") and not st.startswith("---"):
                    return clean_text(st.replace("**", ""), 115)
    except Exception:
        pass
    return "Markdown document"


def probe_pdf(p: Path):
    pages, title = "?", ""
    try:
        res = subprocess.run(
            ["pdfinfo", str(p)],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=2,
        )
        if res.returncode == 0:
            for ln in res.stdout.splitlines():
                if ln.startswith("Pages:"):
                    pages = ln.split(":", 1)[1].strip()
                elif ln.startswith("Title:"):
                    title = clean_text(ln.split(":", 1)[1].strip(), 115)
    except Exception:
        pass
    return pages, title


def tex_esc(s: str) -> str:
    s = (s or "").encode("latin-1", errors="ignore").decode("latin-1")
    tokens = {
        "\\": "BSLASHTOK",
        "{": "LBRACETOK",
        "}": "RBRACETOK",
        "---": "EMDASHTOK",
        "--": "ENDASHTOK",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_\allowbreak ",
        "~": r"$\sim$",
        "^": r"\^{}",
        "§": r"\S",
        "×": r"$\times$",
        "ü": r'\"u',
        "ä": r'\"a',
        "ö": r'\"o',
        "Ü": r'\"U',
        "Ä": r'\"A',
        "Ö": r'\"O',
        "ß": r"\ss{}",
        "é": r"\'e",
        "ó": r"\'o",
        "á": r"\'a",
        "í": r"\'i",
        "ú": r"\'u",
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
    out = out.replace("-", r"-\allowbreak ")
    out = out.replace(r"-\allowbreak -\allowbreak -", "---")
    out = out.replace(r"-\allowbreak -", "--")
    out = out.replace("@", r"@\allowbreak ")
    return out


def tex_href_cell(display: str, rel_path: str) -> str:
    if rel_path == "(root)":
        return tex_esc(display)
    uri = tex_file_uri(rel_path)
    return r"\href{" + uri + "}{" + tex_esc(display) + "}"


print(f"Scanning {TEMP_ROOT} (read-only)...")
total_files = 0
total_bytes = 0
symlink_count = 0
aux_skipped = 0
top_stats = defaultdict(lambda: {"files": 0, "bytes": 0, "symlinks": 0, "exts": Counter()})
sub_stats = defaultdict(lambda: {"files": 0, "bytes": 0, "exts": Counter()})
doc_records = []  # (rel_path, top, ext, pages, size, mtime, desc)

for dirpath, dirnames, filenames in os.walk(TEMP_ROOT, followlinks=False):
    dp = Path(dirpath)
    keep_dirs = []
    for dn in sorted(dirnames):
        full_d = dp / dn
        if full_d.is_symlink():
            symlink_count += 1
        if dn in SKIP_DIR_NAMES:
            continue
        keep_dirs.append(dn)
    dirnames[:] = keep_dirs

    rel_dir = dp.relative_to(TEMP_ROOT)
    parts = rel_dir.parts
    top = parts[0] if parts else "(root)"

    for fn in sorted(filenames):
        if fn in ("00_MASTER_TEMP_CATALOG.md", "00_MASTER_TEMP_CATALOG.pdf"):
            continue
        fp = dp / fn
        if fp.is_symlink():
            symlink_count += 1
            top_stats[top]["symlinks"] += 1
            continue
        try:
            st = fp.stat()
        except OSError:
            continue
        ext = fp.suffix.lower() or "(no ext)"
        total_files += 1
        total_bytes += st.st_size
        top_stats[top]["files"] += 1
        top_stats[top]["bytes"] += st.st_size
        top_stats[top]["exts"][ext] += 1

        if parts:
            for d in range(1, min(len(parts), 3) + 1):
                sk = "/".join(parts[:d])
                sub_stats[sk]["files"] += 1
                sub_stats[sk]["bytes"] += st.st_size
                sub_stats[sk]["exts"][ext] += 1

        if ext in LATEX_AUX_EXTS:
            aux_skipped += 1
            continue

        rel_str = str(fp.relative_to(TEMP_ROOT))
        if ext in (".pdf", ".md", ".json"):
            if ext == ".json" and rel_str not in FILE_DESC and len(parts) > 3:
                continue
            mtime = datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")
            pages = "-"
            if rel_str in FILE_DESC:
                desc = FILE_DESC[rel_str]
                if ext == ".pdf":
                    pages, _ = probe_pdf(fp)
            elif ext == ".pdf":
                pages, title = probe_pdf(fp)
                desc = title if title else f"PDF inside {'/'.join(parts[-2:]) if len(parts)>=2 else top}"
            elif ext == ".md":
                desc = read_md_title(fp)
            else:
                desc = f"JSON ledger/manifest ({'/'.join(parts[-2:]) if len(parts)>=2 else top})"
            doc_records.append((rel_str, top, ext, pages, st.st_size, mtime, desc))

doc_records.sort(key=lambda r: r[0])
now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

# --- WRITE CLICKABLE MARKDOWN ---
md = [
    "# Master Live Context Catalog: `/home/kami/sentinel-docs/temp/` (Clickable Edition)",
    "",
    f"**Generated:** {now_str} (read-only live scan; refresh anytime via `python3 00_catalog_generator/build_temp_master_catalog.py`)  ",
    f"**Total Live Files Scanned (excl. `_tex_build` / `_integrated*_build` / `00_catalog_generator`):** **{total_files:,}** files (**{fmt_size(total_bytes)}**)  ",
    f"**Symlinks Detected:** **{symlink_count}**  ",
    f"**Cataloged Key Documents (`.pdf` / `.md` / top `.json`):** **{len(doc_records):,}**  ",
    f"**LaTeX Auxiliary Files Excluded from Detailed Listing:** {aux_skipped:,}",
    "",
    "> **How to Open Links:** Click any path link in VS Code, Obsidian, Zensical, or your local Markdown viewer to open that exact file or directory immediately (portable relative links).",
    "",
    "---",
    "",
    "## 1. Quick-Find Cheat Sheet (\"Looking for X? Click to Open!\")",
    "",
    "| What You Are Looking For | Clickable Path Inside `sentinel-docs/temp/` |",
    "| :--- | :--- |",
]
for label, path_str in QUICK_FIND:
    md.append(f"| **{label}** | {md_link(path_str, path_str)} |")

md += [
    "",
    "## 2. Top-Level Directory Map (`01_`–`99_`)",
    "",
    "| Directory | Files | Size | Symlinks | Purpose / Description |",
    "| :--- | ---: | ---: | ---: | :--- |",
]
for top in sorted(top_stats.keys()):
    s = top_stats[top]
    cell = f"**{md_link(top + '/', top + '/')}**" if top != "(root)" else "`(root)`"
    md.append(f"| {cell} | {s['files']:,} | {fmt_size(s['bytes'])} | {s['symlinks']} | {TOP_DESC.get(top, 'Additional folder inside temp/.')} |")

md += [
    "",
    "## 3. Subfolder Inventory (Depth 1–3)",
    "",
    "| Folder Path | Files | Size | Top Types | Description |",
    "| :--- | ---: | ---: | :--- | :--- |",
]
for sk in sorted(sub_stats.keys()):
    s = sub_stats[sk]
    top_exts = ", ".join(f"{e}:{c}" for e, c in s["exts"].most_common(3))
    desc = SUBDIR_DESC.get(sk, TOP_DESC.get(sk, "Project / archive subfolder."))
    md.append(f"| {md_link(sk + '/', sk + '/')} | {s['files']:,} | {fmt_size(s['bytes'])} | {top_exts} | {desc} |")

md += [
    "",
    "## 4. Complete Live Document Index (All `.pdf`, `.md` & Notable `.json` — Including `99_archive/`)",
    "",
    "| Clickable File Path | Type | Pages | Size | Modified | Description |",
    "| :--- | :---: | :---: | ---: | :---: | :--- |",
]
for rel_str, top, ext, pages, sz, mtime, desc in doc_records:
    md.append(f"| {md_link(rel_str, rel_str)} | `{ext}` | {pages} | {fmt_size(sz)} | {mtime} | {desc} |")

OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size:,} bytes)")

# --- WRITE CLICKABLE PURE B&W PDF ---
active_docs = [r for r in doc_records if r[1] != "99_archive"]
archive_docs_cnt = len(doc_records) - len(active_docs)


def make_lt(cspec, hdrs, rows, link_cols=(), fsize=r"\scriptsize"):
    lines = [
        r"\begingroup\setlength{\parskip}{0pt}" + fsize,
        r"\begin{longtable}{" + cspec + "}",
        r"\toprule",
        " & ".join(r"\textbf{" + tex_esc(h) + "}" for h in hdrs) + r" \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        " & ".join(r"\textbf{" + tex_esc(h) + "}" for h in hdrs) + r" \\",
        r"\midrule",
        r"\endhead",
    ]
    for r in rows:
        cells = []
        for idx, c in enumerate(r):
            if idx in link_cols:
                disp, target = c
                cells.append(tex_href_cell(disp, target))
            else:
                cells.append(tex_esc(c))
        lines.append(" & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{longtable}", r"\endgroup"]
    return "\n".join(lines)


qf_rows = [[lbl, (ps, ps)] for lbl, ps in QUICK_FIND]
top_rows = [
    [(top + "/" if top != "(root)" else "(root)", top + "/" if top != "(root)" else "(root)"),
     f"{top_stats[top]['files']:,}", fmt_size(top_stats[top]['bytes']),
     str(top_stats[top]['symlinks']), TOP_DESC.get(top, "Additional folder.")]
    for top in sorted(top_stats.keys())
]
sub_rows = [
    [(sk + "/", sk + "/"), f"{sub_stats[sk]['files']:,}", fmt_size(sub_stats[sk]['bytes']),
     SUBDIR_DESC.get(sk, TOP_DESC.get(sk, "Subfolder."))]
    for sk in sorted(sub_stats.keys())
    if not sk.startswith("99_archive/") or sk.count("/") <= 1
]
doc_rows_pdf = [
    [(rel_str, rel_str), f"{pages}" if ext == ".pdf" else ext.lstrip("."), fmt_size(sz), mtime, desc]
    for rel_str, top, ext, pages, sz, mtime, desc in active_docs
]

tex = (
    r"\documentclass[9pt,a4paper,landscape]{article}" + "\n"
    r"\usepackage[T1]{fontenc}" + "\n"
    r"\usepackage[utf8]{inputenc}" + "\n"
    r"\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,landscape,margin=1.2cm,top=1.5cm,bottom=1.4cm]{geometry}" + "\n"
    r"\usepackage{microtype}" + "\n"
    r"\usepackage{booktabs}" + "\n"
    r"\usepackage{longtable}" + "\n"
    r"\usepackage{array}" + "\n"
    r"\usepackage{parskip}" + "\n"
    r"\usepackage{titlesec}" + "\n"
    r"\usepackage{fancyhdr}" + "\n"
    r"\usepackage[colorlinks=false,bookmarksopen=true,pdfborder={0 0 0.5},pdfborderstyle={/S/U/W 0.5},filebordercolor={0.35 0.35 0.35},urlbordercolor={0.35 0.35 0.35},linkbordercolor={0.35 0.35 0.35}]{hyperref}" + "\n"
    r"\maxdeadcycles=1000" + "\n"
    r"\hypersetup{pdftitle={Master Live Context Catalog (Clickable): sentinel-docs/temp},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\titleformat{\section}{\large\bfseries}{\thesection.}{0.5em}{}[\titlerule]" + "\n"
    r"\titlespacing*{\section}{0pt}{8pt}{3pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{3.5pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.12}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{Master Live Context Catalog (Clickable) --- /home/kami/sentinel-docs/temp/}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Scan: " + tex_esc(now_str) + r"}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Kamran Saberifard --- Blackbox Sentinel / Aryorithm (Pure B\&W Clickable Landscape Reference)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    r"\begin{center}" + "\n"
    r"{\Large\bfseries Master Live Context Catalog: \texttt{/home/kami/sentinel-docs/temp/} (Clickable Edition)}\\[3pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
    r"\footnotesize\textbf{Scanned:} " + tex_esc(now_str)
    + r" \;|\; \textbf{Total Files:} " + f"{total_files:,}"
    + r" (" + tex_esc(fmt_size(total_bytes)) + r")"
    + r" \;|\; \textbf{Symlinks:} " + str(symlink_count)
    + r" \;|\; \textbf{Active Links Below:} " + f"{len(active_docs):,}"
    + r" \;|\; \textbf{Archive Rows in MD Only:} " + f"{archive_docs_cnt:,}"
    + r"\\[2pt]\rule{\textwidth}{0.4pt}\end{center}" + "\n"
    r"\footnotesize\textit{All underlined paths below are clickable \texttt{file:///} links opening directly from \texttt{/home/kami/sentinel-docs/temp/} in compatible PDF viewers (Evince, Okular, Chrome, Firefox, Acrobat).}" + "\n"
    r"\section{Quick-Find Cheat Sheet (Click Any Path to Open)}" + "\n"
    + make_lt("L{8.8cm} L{17.8cm}", ["What You Are Looking For", "Clickable Path Inside sentinel-docs/temp/"], qf_rows, link_cols=(1,), fsize=r"\footnotesize") + "\n"
    r"\section{Top-Level Directory Map (01\_ -- 99\_)}" + "\n"
    + make_lt("L{4.8cm} R{1.5cm} R{1.9cm} R{1.4cm} L{16.5cm}", ["Directory", "Files", "Size", "Links", "Purpose / Description"], top_rows, link_cols=(0,), fsize=r"\footnotesize") + "\n"
    r"\clearpage\section{Subfolder Inventory (Depth 1--3)}" + "\n"
    + make_lt("L{10.5cm} R{1.5cm} R{1.9cm} L{12.2cm}", ["Folder Path", "Files", "Size", "Description"], sub_rows, link_cols=(0,), fsize=r"\scriptsize") + "\n"
    r"\clearpage\section{Complete Active Document Catalog (Clickable .pdf, .md \& Top .json Outside 99\_archive/)}" + "\n"
    r"\footnotesize\textit{Note: Historical files inside \texttt{99\_archive/} (" + f"{archive_docs_cnt:,}" + r" docs) are summarized above and individually linked inside \href{" + tex_file_uri("00_MASTER_TEMP_CATALOG.md") + r"}{\texttt{00\_MASTER\_TEMP\_CATALOG.md}}.}" + "\n"
    + make_lt("L{11.6cm} L{1.3cm} R{1.5cm} L{1.9cm} L{9.6cm}", ["Clickable Relative Path", "Pg/Typ", "Size", "Modified", "Live Description / Metadata"], doc_rows_pdf, link_cols=(0,), fsize=r"\scriptsize") + "\n"
    r"\end{document}" + "\n"
)

tex_path = BUILD_DIR / "catalog_main.tex"
tex_path.write_text(tex, encoding="utf-8")
print(f"Wrote {tex_path} ({tex_path.stat().st_size:,} bytes)")

for p in (1, 2):
    print(f"Running pdflatex pass {p}/2...")
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "catalog_main.tex"],
        cwd=BUILD_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if res.returncode != 0:
        tail = (BUILD_DIR / "catalog_main.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-35:]
        print("\n".join(tail))
        raise RuntimeError(f"pdflatex failed on pass {p}")

OUT_PDF.write_bytes((BUILD_DIR / "catalog_main.pdf").read_bytes())

log_text = (BUILD_DIR / "catalog_main.log").read_text(encoding="utf-8", errors="ignore")
severe = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
minor = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([0-9]+\.", ln)]
print(f"\nDONE: {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")
print(f"SUMMARY: total_files={total_files:,}, total_size={fmt_size(total_bytes)}, symlinks={symlink_count}, active_docs={len(active_docs):,}, archive_docs_md_only={archive_docs_cnt:,}")
print(f"LOG SUMMARY: severe(>10pt/err/missing)={len(severe)}, minor_overfull={len(minor)}")
for ln in (severe + minor)[:15]:
    print("  ", ln)
sys.exit(0)

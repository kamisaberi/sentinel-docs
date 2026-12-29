#!/usr/bin/env python3
"""
Focused, Clickable "Main Files Only" Master Index for /home/kami/sentinel-docs/temp/.
Outputs:
  /home/kami/sentinel-docs/temp/00_MAIN_FILES_INDEX.md
  /home/kami/sentinel-docs/temp/00_MAIN_FILES_INDEX.pdf
Strictly read-only over all existing files. Leaves 00_MASTER_TEMP_CATALOG.{md,pdf} untouched.
"""
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
import os
import re
import subprocess
import sys

TEMP_ROOT = Path("/home/kami/sentinel-docs/temp")
GEN_DIR = TEMP_ROOT / "00_catalog_generator"
BUILD_DIR = GEN_DIR / "_main_index_build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

OUT_MD = TEMP_ROOT / "00_MAIN_FILES_INDEX.md"
OUT_PDF = TEMP_ROOT / "00_MAIN_FILES_INDEX.pdf"

SKIP_DIRS = {
    "99_archive",
    "_tex_build",
    "_integrated_build",
    "_integrated_v2_build",
    "_main_index_build",
    "00_catalog_generator",
    "__pycache__",
    "figs",
    "figures",
    "plots",
    "images",
    "img",
    "json_ledgers_v1_unfixed",
    "backup",
    "backups",
}

NOISE_PART_SUBSTRS = (
    "backup", ".bak", "superseded", "v1_unfixed", "reorg_backup",
    "_build", "tmp", "old_draft", "legacy_transfer",
)

# Duplicate raw build filenames to skip inside relocation_and_visa_master_playbook_2026_12_29/
RELOC_DUP_SKIP = {
    "main.pdf", "vol2_main.pdf", "vol3_main.pdf", "vol4_main.pdf",
    "dossier_en.pdf", "dossier_de.pdf", "kit01.pdf", "kit02.pdf", "kit03.pdf",
}

# Explicit high-priority mobility & startup files (checked live on disk; never fabricated)
CURATED_MOBILITY = [
    ("MASTER Mobility Field Manual (V2 Expanded)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf"),
    ("MASTER Mobility Compendium (v1 Concise)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.pdf"),
    ("Mobility Vol. 1: Master Visa & Job Playbook", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/relocation_and_visa_master_playbook_2026_12_29.pdf"),
    ("Mobility Vol. 2: 12 Alternative Pathways", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/alternative_relocation_pathways_vol2_2026_12_29.pdf"),
    ("Mobility Vol. 3: DACH Execution Plan", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/dach_execution_plan_vol3_2026_12_29.pdf"),
    ("Mobility Vol. 4: Targets & Scholarship Kit", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/verified_targets_and_scholarship_kit_vol4_2026_12_29.pdf"),
    ("Standalone Technical Dossier (English)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_en_2026_12_29.pdf"),
    ("Standalone Technical Dossier (German B2)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_de_2026_12_29.pdf"),
    ("Reusable Kit 01: Jobs & Chancenkarte", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/01_job_and_chancenkarte_kit.pdf"),
    ("Reusable Kit 02: PhD, RSE & Scholarships", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/02_phd_rse_and_scholarship_kit.pdf"),
    ("Reusable Kit 03: Co-Founder & Freelance LOI", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/03_cofounder_freelance_and_advisory_kit.pdf"),
    ("2D Country x Topic Matrix Index (69 playbooks)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/country_topic_matrix/00_2d_matrix_index.pdf"),
    ("Draft: CYBERSURE Letter (<500w)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/01_cybersure_motivation_letter_under_500w.md"),
    ("Draft: CYBERSURE 1-Min Video Script", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/02_cybersure_1min_video_script.md"),
    ("Draft: Stipendium Hungaricum Embassy Email", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/03_stipendium_hungaricum_embassy_inquiry.md"),
    ("Draft: Germany Chancenkarte Motivation (DE)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/04_germany_chancenkarte_motivationsschreiben_de.md"),
]

CURATED_COMMERCIAL = [
    ("Global Startup Committee Q&A Bank v3 (18x19)", "02_commercial_and_startups/startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.pdf"),
    ("All 19 Full Business Plans v2 (20-sec)", "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_full_business_plans_v2_2026_12_28.pdf"),
    ("All 19 Full Business Plans v1", "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_full_business_plans_2026_12_28.pdf"),
    ("All 19 Startup Pitch-Deck Blueprints (494 slides)", "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_startup_pitch_deck_blueprints.pdf"),
    ("Master Startup Portfolio Table", "02_commercial_and_startups/startup_portfolio_2026_12_28/startup_portfolio_master_table/main.pdf"),
    ("ProtoProof Technical Audit Brief", "02_commercial_and_startups/startup_portfolio_2026_12_28/protoproof_offer_sheet/main.pdf"),
]


def fmt_size(b: int) -> str:
    if b < 1024:
        return f"{b} B"
    if b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    if b < 1024 ** 3:
        return f"{b / (1024 ** 2):.2f} MB"
    return f"{b / (1024 ** 3):.2f} GB"


def probe_pages(p: Path) -> str:
    if p.suffix.lower() != ".pdf":
        return p.suffix.lstrip(".").lower() or "-"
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
                    return ln.split(":", 1)[1].strip()
    except Exception:
        pass
    return "?"


def human_label_from_rel(rel_str: str) -> str:
    parts = Path(rel_str).parts
    # Strip top buckets for concise display
    if parts and parts[0] == "01_academic" and len(parts) >= 3 and parts[1] == "thesis_and_preprints":
        core = parts[2:-1]
    elif len(parts) >= 2:
        core = parts[1:-1]
    else:
        core = parts[:-1]
    fname = Path(rel_str).stem
    if core:
        lbl = " / ".join(core)
        if fname.lower() != "main":
            lbl += f" — {fname}"
    else:
        lbl = fname
    lbl = lbl.replace("_", " ")
    if len(lbl) > 74:
        lbl = lbl[:71].rstrip() + "..."
    return lbl


def is_noisy_path(rel_parts) -> bool:
    for p in rel_parts:
        low = p.lower()
        if p in SKIP_DIRS:
            return True
        if any(tok in low for tok in NOISE_PART_SUBSTRS):
            return True
    return False


def md_link(label: str, rel_path: str) -> str:
    enc = quote(rel_path, safe="/_.-~+@()")
    safe_label = label.replace("|", "\\|")
    return f"[{safe_label}]({enc})"


def tex_file_uri(rel_path: str) -> str:
    abs_str = str(TEMP_ROOT / rel_path)
    if rel_path.endswith("/") and not abs_str.endswith("/"):
        abs_str += "/"
    enc = quote(abs_str, safe="/:_.-~+@()")
    return "file://" + enc.replace("%", r"\%")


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
    return r"\href{" + tex_file_uri(rel_path) + "}{" + tex_esc(display) + "}"


def rec_for(label: str, rel_str: str):
    fp = TEMP_ROOT / rel_str
    st = fp.stat()
    mtime = datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")
    return (label, rel_str, probe_pages(fp), fmt_size(st.st_size), mtime)


seen = set()

# 1. Mobility & Relocation Flagships
sec_mobility = []
for lbl, rel_str in CURATED_MOBILITY:
    if (TEMP_ROOT / rel_str).is_file() and rel_str not in seen:
        sec_mobility.append(rec_for(lbl, rel_str))
        seen.add(rel_str)

# 2. Commercial, Startup & Launch-Kit Flagships
sec_commercial = []
for lbl, rel_str in CURATED_COMMERCIAL:
    if (TEMP_ROOT / rel_str).is_file() and rel_str not in seen:
        sec_commercial.append(rec_for(lbl, rel_str))
        seen.add(rel_str)

lk_dir = TEMP_ROOT / "02_commercial_and_startups/direction6_launch_kit"
if lk_dir.is_dir():
    for fp in sorted(lk_dir.glob("*.md")):
        if ".bak" in fp.name:
            continue
        rel_str = str(fp.relative_to(TEMP_ROOT))
        if rel_str not in seen:
            sec_commercial.append(rec_for(f"Launch Kit: {fp.stem.replace('_', ' ')}", rel_str))
            seen.add(rel_str)

# 3. Academic Flagships: journals, multi-venue suites, preprints, theses, decks, manifest
sec_journals = []
sec_theses = []
sec_other_acad = []

acad_root = TEMP_ROOT / "01_academic"
if acad_root.is_dir():
    for dp, dns, fns in os.walk(acad_root, followlinks=False):
        dp_p = Path(dp)
        rel_parts = dp_p.relative_to(TEMP_ROOT).parts
        dns[:] = [d for d in sorted(dns) if not is_noisy_path(rel_parts + (d,))]
        if is_noisy_path(rel_parts):
            continue
        for fn in sorted(fns):
            low = fn.lower()
            fp = dp_p / fn
            if fp.is_symlink() or ".bak" in low:
                continue
            rel_str = str(fp.relative_to(TEMP_ROOT))
            if rel_str in seen:
                continue
            keep = False
            if low == "main.pdf":
                keep = True
            elif low.endswith(".pdf") and any(k in low for k in ("deck", "slides", "presentation", "thesis", "monograph", "ranking", "dossier")):
                if not any(b in low for b in ("fig", "plot", "chart", "diagram", "tmp")):
                    keep = True
            elif low == "academic_master_provenance_manifest.json":
                keep = True
            elif low.endswith("_master_summary.md"):
                keep = True
            if not keep:
                continue
            item = rec_for(human_label_from_rel(rel_str), rel_str)
            seen.add(rel_str)
            rlow = rel_str.lower()
            if "thesis_" in rlow or "deck" in low or "slides" in low:
                sec_theses.append(item)
            elif any(k in rlow for k in ("journal_", "same_machine_", "sok_", "preprint_")):
                sec_journals.append(item)
            else:
                sec_other_acad.append(item)

sec_journals.sort(key=lambda r: r[1])
sec_theses.sort(key=lambda r: r[1])
sec_other_acad.sort(key=lambda r: r[1])

# 4. Releases, Engineering Tracks & Ops Runbooks (main PDFs / top-level MD / manifests only)
sec_eng_ops = []
for bucket in ("03_engineering_tracks", "04_releases_and_assurance", "06_ops_and_reference"):
    bdir = TEMP_ROOT / bucket
    if not bdir.is_dir():
        continue
    for fp in sorted(bdir.rglob("*")):
        if not fp.is_file() or fp.is_symlink():
            continue
        rel_parts = fp.relative_to(TEMP_ROOT).parts
        if len(rel_parts) > 3 or is_noisy_path(rel_parts):
            continue
        low = fp.name.lower()
        rel_str = str(fp.relative_to(TEMP_ROOT))
        if rel_str in seen:
            continue
        if bucket == "06_ops_and_reference":
            if low.endswith(".md") and len(rel_parts) == 2:
                sec_eng_ops.append(rec_for(f"Ops: {fp.stem.replace('_', ' ')}", rel_str))
                seen.add(rel_str)
            elif low.endswith(".pdf") and len(rel_parts) <= 3:
                sec_eng_ops.append(rec_for(human_label_from_rel(rel_str), rel_str))
                seen.add(rel_str)
        else:
            if low in ("main.pdf", "readme.md", "product_report.md") or low.endswith("_summary.md") or (low.endswith(".pdf") and len(rel_parts) <= 3 and not any(b in low for b in ("fig", "plot", "chart"))):
                sec_eng_ops.append(rec_for(human_label_from_rel(rel_str), rel_str))
                seen.add(rel_str)

SECTIONS = [
    ("1. Mobility, Relocation, Visa, Job & PhD Suite", sec_mobility),
    ("2. Commercial, Startup, Business-Plan & Launch-Kit Flagships", sec_commercial),
    ("3. Academic Journals, Multi-Venue Suites & Preprints", sec_journals),
    ("4. M.Sc. Thesis Monographs & Defense Decks", sec_theses),
    ("5. Venue Rankings, Academic Manifests & Other Main Academic Files", sec_other_acad),
    ("6. Engineering Tracks, Sealed Releases & Core Ops Runbooks", sec_eng_ops),
]

total_main = sum(len(rows) for _, rows in SECTIONS)
now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

# --- WRITE CLICKABLE MARKDOWN ---
md = [
    "# Main Files Master Index: `/home/kami/sentinel-docs/temp/` (Clickable, No Clutter)",
    "",
    f"**Generated:** {now_str} | **Main Deliverables Listed:** **{total_main}** | **Refresh:** `python3 00_catalog_generator/build_main_files_index.py`  ",
    "**Full Inventory Backup (All 5,600+ Files):** " + md_link("00_MASTER_TEMP_CATALOG.md", "00_MASTER_TEMP_CATALOG.md") + " | " + md_link("00_MASTER_TEMP_CATALOG.pdf", "00_MASTER_TEMP_CATALOG.pdf") + "  ",
    "**Excluded Noise:** `99_archive/`, `_tex_build/`, duplicate build copies (`vol2_main.pdf`, `kit01.pdf`, etc.), figure PDFs, `.bak-*`, and individual 69 country-topic files (represented by `00_2d_matrix_index.pdf`).",
    "",
]
for title, rows in SECTIONS:
    md += [f"## {title} ({len(rows)})", ""]
    if not rows:
        md += ["*(No matching files detected live.)*", ""]
        continue
    md += ["| Main Deliverable | Clickable Path | Pg/Typ | Size | Modified |", "| :--- | :--- | :---: | ---: | :---: |"]
    for lbl, rel_str, pg, sz, mtime in rows:
        md.append(f"| **{lbl}** | {md_link(rel_str, rel_str)} | {pg} | {sz} | {mtime} |")
    md.append("")

OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size:,} bytes, {total_main} main files)")


# --- WRITE CLICKABLE PURE B&W LANDSCAPE PDF ---
def make_section_tex(title: str, rows: list) -> str:
    if not rows:
        return ""
    lines = [
        r"\section{" + tex_esc(f"{title} ({len(rows)})") + "}",
        r"\begingroup\setlength{\parskip}{0pt}\scriptsize",
        r"\begin{longtable}{L{6.2cm} L{13.4cm} R{1.2cm} R{1.7cm} L{2.1cm}}",
        r"\toprule",
        r"\textbf{Main Deliverable} & \textbf{Clickable Relative Path} & \textbf{Pg/Typ} & \textbf{Size} & \textbf{Modified} \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        r"\textbf{Main Deliverable} & \textbf{Clickable Relative Path} & \textbf{Pg/Typ} & \textbf{Size} & \textbf{Modified} \\",
        r"\midrule",
        r"\endhead",
    ]
    for lbl, rel_str, pg, sz, mtime in rows:
        lines.append(
            tex_esc(lbl) + " & " + tex_href_cell(rel_str, rel_str) + " & "
            + tex_esc(pg) + " & " + tex_esc(sz) + " & " + tex_esc(mtime) + r" \\"
        )
    lines += [r"\bottomrule", r"\end{longtable}", r"\endgroup"]
    return "\n".join(lines)


body_tex = "\n".join(make_section_tex(t, r) for t, r in SECTIONS if r)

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
    r"\hypersetup{pdftitle={Main Files Master Index (Clickable): sentinel-docs/temp},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\titleformat{\section}{\large\bfseries}{}{0em}{}[\titlerule]" + "\n"
    r"\titlespacing*{\section}{0pt}{7pt}{2pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{2.5pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{3.5pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.12}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{Main Files Master Index (Clickable) --- /home/kami/sentinel-docs/temp/}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Updated: " + tex_esc(now_str) + r"}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Kamran Saberifard --- Blackbox Sentinel / Aryorithm (Pure B\&W Focused Index)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    r"\begin{center}" + "\n"
    r"{\Large\bfseries Main Files Master Index: \texttt{/home/kami/sentinel-docs/temp/} (Clickable Edition)}\\[2pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
    r"\footnotesize\textbf{Main Deliverables Listed:} " + str(total_main)
    + r" \;|\; \textbf{Updated:} " + tex_esc(now_str)
    + r" \;|\; \textbf{Full Backup Catalog:} \href{" + tex_file_uri("00_MASTER_TEMP_CATALOG.pdf") + r"}{\texttt{00\_MASTER\_TEMP\_CATALOG.pdf}}"
    + r"\\[2pt]\rule{\textwidth}{0.4pt}\end{center}" + "\n"
    r"\footnotesize\textit{Only primary deliverables are listed (no archive backups, duplicate build PDFs, figure fragments, or auxiliary files). Click any underlined path to open it directly.}" + "\n"
    + body_tex + "\n"
    + r"\end{document}" + "\n"
)

tex_path = BUILD_DIR / "main_files_index.tex"
tex_path.write_text(tex, encoding="utf-8")

for p in (1, 2):
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main_files_index.tex"],
        cwd=BUILD_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if res.returncode != 0:
        tail = (BUILD_DIR / "main_files_index.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-35:]
        print("\n".join(tail))
        raise RuntimeError(f"pdflatex failed on pass {p}")

OUT_PDF.write_bytes((BUILD_DIR / "main_files_index.pdf").read_bytes())

log_text = (BUILD_DIR / "main_files_index.log").read_text(encoding="utf-8", errors="ignore")
severe = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
minor = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([0-9]+\.", ln)]
print(f"DONE: {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")
print(f"SECTION COUNTS: " + ", ".join(f"{t.split('.')[0]}={len(r)}" for t, r in SECTIONS))
print(f"LOG SUMMARY: severe(>10pt/err/missing)={len(severe)}, minor_overfull={len(minor)}")
for ln in (severe + minor)[:15]:
    print("  ", ln)
sys.exit(0)

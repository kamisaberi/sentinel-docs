#!/usr/bin/env python3
"""
Clean Zero-Path Clickable "Main Files Only" Index for /home/kami/sentinel-docs/temp/.
Outputs:
  /home/kami/sentinel-docs/temp/00_MAIN_FILES_INDEX.md  (clean clickable titles, zero raw paths)
  /home/kami/sentinel-docs/temp/00_MAIN_FILES_INDEX.pdf (clean clickable titles via run: + Open URI via file:///)
Strictly read-only over all existing files.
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

CURATED_MOBILITY = [
    ("MASTER Mobility Field Manual (V2 Expanded, 132 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf"),
    ("MASTER Mobility Compendium (v1 Concise, 102 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/MASTER_INTEGRATED_MOBILITY_COMPENDIUM_2026_12_29.pdf"),
    ("Mobility Vol. 1: Master Visa & Job Playbook", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/relocation_and_visa_master_playbook_2026_12_29.pdf"),
    ("Mobility Vol. 2: 12 Alternative Pathways", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/alternative_relocation_pathways_vol2_2026_12_29.pdf"),
    ("Mobility Vol. 3: Personalized DACH Execution Plan", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/dach_execution_plan_vol3_2026_12_29.pdf"),
    ("Mobility Vol. 4: Targets & Scholarship Kit", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/verified_targets_and_scholarship_kit_vol4_2026_12_29.pdf"),
    ("Standalone Technical Dossier (English, 2 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_en_2026_12_29.pdf"),
    ("Standalone Technical Dossier (German B2, 2 pp.)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/outbound_dossier_de_2026_12_29.pdf"),
    ("Reusable Kit 01: Jobs, Outreach & Chancenkarte", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/01_job_and_chancenkarte_kit.pdf"),
    ("Reusable Kit 02: PhD, RSE, Scholarships & Referees", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/02_phd_rse_and_scholarship_kit.pdf"),
    ("Reusable Kit 03: Co-Founder Brief & Freelance LOI", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/reusable_application_toolkit/03_cofounder_freelance_and_advisory_kit.pdf"),
    ("2D Country x Topic Matrix Index (69 playbooks)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/country_topic_matrix/00_2d_matrix_index.pdf"),
    ("Final PDF: CYBERSURE Motivation Letter (386/500w)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/01_cybersure_motivation_letter.pdf"),
    ("Final PDF: CYBERSURE Video Link ONLY (blank slot)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/02_cybersure_video_link_ONLY.pdf"),
    ("Final PDF: Stipendium Hungaricum 1st (ELTE)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/03a_stipendium_hungaricum_choice1.pdf"),
    ("Final PDF: Stipendium Hungaricum 2nd (BME/CrySyS)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/03b_stipendium_hungaricum_choice2.pdf"),
    ("Final PDF: Germany Chancenkarte Motivation (DE)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/04_germany_chancenkarte_motivationsschreiben_de.pdf"),
    ("Priority Draft: CYBERSURE Letter (<500 words)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/01_cybersure_motivation_letter_under_500w.md"),
    ("Priority Draft: CYBERSURE 1-Min Video Script", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/02_cybersure_1min_video_script.md"),
    ("Priority Draft: Stipendium Hungaricum Embassy Email", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/03_stipendium_hungaricum_embassy_inquiry.md"),
    ("Priority Draft: Germany Chancenkarte Motivation (DE)", "02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29/04_germany_chancenkarte_motivationsschreiben_de.md"),
]

CURATED_COMMERCIAL = [
    ("Global Startup Committee Q&A Bank v3 (18x19)", "02_commercial_and_startups/startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.pdf"),
    ("All 19 Full Business Plans v2 (20-section)", "02_commercial_and_startups/startup_portfolio_2026_12_28/all_19_full_business_plans_v2_2026_12_28.pdf"),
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
    if parts and parts[0] == "01_academic" and len(parts) >= 3 and parts[1] == "thesis_and_preprints":
        core = parts[2:-1]
    elif len(parts) >= 2:
        core = parts[1:-1]
    else:
        core = parts[:-1]
    fname = Path(rel_str).stem
    nice = [c.replace("_", " ").strip() for c in core]
    lbl = " — ".join(nice)
    if fname.lower() != "main":
        f_nice = fname.replace("_", " ").strip()
        lbl = f"{lbl} — {f_nice}" if lbl else f_nice
    # Tidy common capitalization
    for raw, rep in [
        ("elsevier", "Elsevier"), ("ieee", "IEEE"), ("acm", "ACM"),
        ("usenix", "USENIX"), ("mdpi", "MDPI"), ("springer", "Springer"),
        ("prop17", "Prop #17"), ("prop04", "Prop #04"), ("prop05", "Prop #05"),
        ("prop21", "Prop #21"), ("prop22", "Prop #22"), ("prop26", "Prop #26"),
        ("spkg", ".spkg"), ("ebpf", "eBPF"), ("onnx", "ONNX"),
        ("libfuzzer", "libFuzzer"), ("sok ", "SoK "), ("soc", "SOC"),
        ("cps", "CPS"), ("pdf", "PDF"), ("l3", "L3"),
    ]:
        lbl = re.sub(r"\b" + re.escape(raw.strip()) + r"\b", rep.strip(), lbl, flags=re.I)
    if lbl:
        lbl = lbl[0].upper() + lbl[1:]
    if len(lbl) > 96:
        lbl = lbl[:93].rstrip() + "..."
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


def tex_run_target(rel_path: str) -> str:
    # Escape characters TeX cares about inside \href{run:...} while keeping relative path clean
    out = rel_path.replace("%", r"\%").replace("#", r"\#")
    return "run:" + out


def tex_file_uri(rel_path: str) -> str:
    abs_str = str(TEMP_ROOT / rel_path)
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
    return out


def rec_for(label: str, rel_str: str):
    fp = TEMP_ROOT / rel_str
    st = fp.stat()
    mtime = datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")
    return (label, rel_str, probe_pages(fp), fmt_size(st.st_size), mtime)


CURATED_LAUNCH_AND_SPECIAL = [
    ("Publication Progress Dashboard (19x7 Checkboxes)", "01_academic/independent_publication_launch_kit_2026_12_29/00_PUBLICATION_PROGRESS_DASHBOARD.md"),
    ("Independent Publication Roadmap (TikZ + 18 Papers)", "01_academic/independent_publication_launch_kit_2026_12_29/00_MASTER_PUBLICATION_ROADMAP_AND_PLAYBOOK.pdf"),
    ("All 18 Titles, Abstracts & Key Results (20 pp.)", "01_academic/independent_publication_launch_kit_2026_12_29/teasers/00_ALL_18_TITLES_ABSTRACTS_RESULTS.pdf"),
    ("All 18 Independent Cover Letters (20 pp.)", "01_academic/independent_publication_launch_kit_2026_12_29/cover_letters/00_ALL_18_INDEPENDENT_COVER_LETTERS.pdf"),
    ("Platform Upload Matrix (SSRN Primary / RG)", "01_academic/independent_publication_launch_kit_2026_12_29/platform_upload_packs/00_PLATFORM_SELECTION_MATRIX.pdf"),
    ("Prop #22 AEI Complete Cover Letter (ORCID + To: EiC)", "01_academic/thesis_and_preprints/journal_prop22/elsevier_advanced_engineering_informatics/AEI_COVER_LETTER_COMPLETE.pdf"),
    ("ICS-Guard Elsevier / SSRN Preprint (4.8 ns/pkt)", "01_academic/cartridge_preprints_drafts/ics_guard/elsevier_ssrn/ics_guard_SSRN.pdf"),
    ("Net-Guard Elsevier / SSRN Preprint (6.1 ns/pkt)", "01_academic/cartridge_preprints_drafts/net_guard/elsevier_ssrn/net_guard_SSRN.pdf"),
    ("Motion-Guard Elsevier / SSRN Preprint (3.3 ns/pkt)", "01_academic/cartridge_preprints_drafts/motion_guard/elsevier_ssrn/motion_guard_SSRN.pdf"),
    ("Vision-Guard Elsevier / SSRN Preprint (5.2 ns/pkt)", "01_academic/cartridge_preprints_drafts/vision_guard/elsevier_ssrn/vision_guard_SSRN.pdf"),
    ("CCSDS-Guard Elsevier / SSRN Preprint Copy", "01_academic/cartridge_preprints_drafts/ccsds_guard/elsevier_ssrn/ccsds_guard_SSRN.pdf"),
    ("Prop #17 10-Sec Supervisor Sign-Off Email (QUAR.)", "01_academic/independent_publication_launch_kit_2026_12_29/cover_letters/_prop17_supervisor_only/00_10_SECOND_SUPERVISOR_SIGN_OFF_EMAIL.pdf"),
]

seen = set()

# 1. Mobility & Relocation Suite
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
    for fp in sorted(lk_dir.rglob("*.md")):
        if ".bak" in fp.name or is_noisy_path(fp.relative_to(TEMP_ROOT).parts):
            continue
        rel_str = str(fp.relative_to(TEMP_ROOT))
        if rel_str not in seen:
            sec_commercial.append(rec_for(f"Launch Kit — {fp.stem.replace('_', ' ').title()}", rel_str))
            seen.add(rel_str)

# 3-5. Academic Flagships (FIXED: classify on segments BELOW thesis_and_preprints!)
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
            elif low.endswith(".pdf") and any(k in low for k in ("deck", "slides", "presentation", "thesis", "monograph", "ranking", "dossier", "top20", "horizon", "frontier", "sensing", "tracks_", "openalex")):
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
            # Inspect ONLY segments BELOW 01_academic/thesis_and_preprints/
            below = [p.lower() for p in Path(rel_str).parts[2:]] if len(Path(rel_str).parts) > 2 else [p.lower() for p in Path(rel_str).parts]
            top_sub = below[0] if below else ""
            if top_sub.startswith("thesis_") or "deck" in low or "slides" in low or "presentation" in low:
                sec_theses.append(item)
            elif any(top_sub.startswith(pref) for pref in ("journal_", "same_machine_", "sok_", "preprint_")) or any(k in top_sub for k in ("_papers", "_paper")):
                sec_journals.append(item)
            else:
                sec_other_acad.append(item)

sec_journals.sort(key=lambda r: r[1])
sec_theses.sort(key=lambda r: r[1])
sec_other_acad.sort(key=lambda r: r[1])
for lbl, rel_str in CURATED_LAUNCH_AND_SPECIAL:
    if (TEMP_ROOT / rel_str).is_file() and rel_str not in seen:
        sec_other_acad.insert(0, rec_for(lbl, rel_str))
        seen.add(rel_str)

# 6. Engineering Tracks, Sealed Releases & Core Ops Runbooks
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
                sec_eng_ops.append(rec_for(f"Ops Runbook — {fp.stem.replace('_', ' ').title()}", rel_str))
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

# --- WRITE ZERO-PATH CLICKABLE MARKDOWN ---
md = [
    "# Main Files Index (Click Any Title to Open)",
    "",
    f"**Updated:** {now_str} | **Main Files:** **{total_main}** | **Full Archive Backup:** " + md_link("Full 5,600+ File Catalog", "00_MASTER_TEMP_CATALOG.md"),
    "",
]
for title, rows in SECTIONS:
    if not rows:
        continue
    md += [f"## {title} ({len(rows)})", ""]
    md += ["| Document (Click to Open) | Pg / Type | Size | Modified |", "| :--- | :---: | ---: | :---: |"]
    for lbl, rel_str, pg, sz, mtime in rows:
        md.append(f"| **{md_link(lbl, rel_str)}** | {pg} | {sz} | {mtime} |")
    md.append("")

OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size:,} bytes, {total_main} main files)")


# --- WRITE ZERO-PATH CLICKABLE PURE B&W PDF ---
def make_section_tex(title: str, rows: list) -> str:
    if not rows:
        return ""
    lines = [
        r"\section{" + tex_esc(f"{title} ({len(rows)})") + "}",
        r"\begingroup\setlength{\parskip}{0pt}\footnotesize",
        r"\begin{longtable}{L{16.8cm} R{2.0cm} R{2.4cm} L{2.8cm}}",
        r"\toprule",
        r"\textbf{Document (Click Name to Open)} & \textbf{Pg / Typ} & \textbf{Size} & \textbf{Modified} \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        r"\textbf{Document (Click Name to Open)} & \textbf{Pg / Typ} & \textbf{Size} & \textbf{Modified} \\",
        r"\midrule",
        r"\endhead",
    ]
    for lbl, rel_str, pg, sz, mtime in rows:
        title_link = r"\href{" + tex_run_target(rel_str) + "}{" + tex_esc(lbl) + "}"
        lines.append(
            title_link + " & "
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
    r"\hypersetup{pdftitle={Main Files Index (Click Any Title to Open)},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\titleformat{\section}{\large\bfseries}{}{0em}{}[\titlerule]" + "\n"
    r"\titlespacing*{\section}{0pt}{8pt}{3pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{2.5pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{4pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.16}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{Main Files Index --- Click Any Title to Open}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Updated: " + tex_esc(now_str) + r"}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Kamran Saberifard --- Blackbox Sentinel / Aryorithm (Pure B\&W Clean Index)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    r"\begin{center}" + "\n"
    r"{\Large\bfseries Main Files Index --- Click Any Title to Open}\\[2pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
    r"\footnotesize\textbf{Main Deliverables:} " + str(total_main)
    + r" \;|\; \textbf{Updated:} " + tex_esc(now_str)
    + r" \;|\; \href{run:00_MASTER_TEMP_CATALOG.pdf}{Full Archive Backup Catalog}"
    + r"\\[2pt]\rule{\textwidth}{0.4pt}\end{center}" + "\n"
    r"\footnotesize\textit{Click any underlined document name below to open the file directly (relative \texttt{Launch} link; zero path clutter).}" + "\n"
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
print("SECTION COUNTS: " + ", ".join(f"{t.split('.')[0]}={len(r)}" for t, r in SECTIONS))
print(f"LOG SUMMARY: severe(>10pt/err/missing)={len(severe)}, minor_overfull={len(minor)}")
for ln in (severe + minor)[:15]:
    print("  ", ln)
sys.exit(0)

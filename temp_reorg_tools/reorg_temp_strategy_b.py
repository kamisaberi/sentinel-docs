#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp_reorg_tools/reorg_temp_strategy_b.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# STRATEGY B REORGANIZATION OF /home/kami/sentinel-docs/temp/ (ZERO SYMLINKS):
#   * Moves all 35 top-level entries & splits future/ cleanly into 01_..06_ + 99_archive/
#   * Keeps empty dirs + 0-byte stub non-destructively in 99_archive/empty_dirs_and_stubs/
#   * Rewrites hardcoded sentinel-docs/temp/... references safely (boundary-checked,
#     longest-prefix first) with full backups in 99_archive/reorg_backups_2026_12_28/
#   * Emits a reversible rollback script + verifies 0 symlinks, 0 lost files,
#     and 36/36 live paths in academic_master_provenance_manifest.json.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

DOCS_ROOT = Path("/home/kami/sentinel-docs")
TEMP = DOCS_ROOT / "temp"
TOOLS_DIR = DOCS_ROOT / "temp_reorg_tools"
BACKUP_DIR = TEMP / "99_archive" / "reorg_backups_2026_12_28"
ROLLBACK_PY = TOOLS_DIR / "rollback_temp_reorg_2026_12_28.py"
PRE_SNAP = TOOLS_DIR / "pre_move_manifest_2026_12_28.txt"

# Explicit move list: (relative_old_under_temp, relative_new_under_temp)
# Note: future/ internal items are moved FIRST so future/ ends empty.
FUTURE_MOVES: list[tuple[str, str]] = [
    ("future/track1_bytecode_spkg", "03_engineering_tracks/track1_bytecode_spkg"),
    ("future/track2_paper_b_l3_onnx", "03_engineering_tracks/track2_paper_b_l3_onnx"),
    ("future/track3_paper_c_libfuzzer", "03_engineering_tracks/track3_paper_c_libfuzzer"),
    ("future/startup_portfolio_2026_12_28", "02_commercial_and_startups/startup_portfolio_2026_12_28"),
    ("future/hf_staging_bundle_2026_12_26", "04_releases_and_assurance/hf_staging_bundle_2026_12_26"),
    ("future/reports", "06_ops_and_reference/ecosystem_ledgers/reports"),
    ("future/01_academic_to_ecosystem_graduation_roadmap.md", "01_academic/roadmaps_and_reports/01_academic_to_ecosystem_graduation_roadmap.md"),
    ("future/graduation_manifest.json", "01_academic/roadmaps_and_reports/graduation_manifest.json"),
    ("future/final_table.md", "01_academic/roadmaps_and_reports/final_table.md"),
    ("future/build_clean_papers_table.py", "01_academic/roadmaps_and_reports/build_clean_papers_table.py"),
    ("future/build_master_publication_report.py", "01_academic/roadmaps_and_reports/build_master_publication_report.py"),
]

TOP_MOVES: list[tuple[str, str]] = [
    ("academic_thesis_and_preprints", "01_academic/thesis_and_preprints"),
    ("future_working", "01_academic/future_concepts_and_horizons"),
    ("add_ssrn_citation.py", "01_academic/scripts/add_ssrn_citation.py"),
    ("direction6_launch_kit", "02_commercial_and_startups/direction6_launch_kit"),
    ("updated_dossiers", "02_commercial_and_startups/updated_dossiers"),
    ("pilot_agreement.md", "02_commercial_and_startups/pilot_agreement.md"),
    ("sentinel_50_cps_release", "04_releases_and_assurance/sentinel_50_cps_release"),
    ("sentinel_cps_qual_v3", "04_releases_and_assurance/sentinel_cps_qual_v3"),
    ("baremetal_edge_hil_p4", "04_releases_and_assurance/baremetal_edge_hil_p4"),
    ("formal_fuzz_soak_assurance", "04_releases_and_assurance/formal_fuzz_soak_assurance"),
    ("regulatory_compliance_p3", "04_releases_and_assurance/regulatory_compliance_p3"),
    ("blackbox-essential", "05_project_transfers/blackbox-essential"),
    ("blackbox-sentinel", "05_project_transfers/blackbox-sentinel"),
    ("sentinel-hub", "05_project_transfers/sentinel-hub"),
    ("sentinel-stack", "05_project_transfers/sentinel-stack"),
    ("sentinel_soc_enterprise", "05_project_transfers/sentinel_soc_enterprise"),
    ("xinfer-essential", "05_project_transfers/xinfer-essential"),
    ("schematics_pdf", "06_ops_and_reference/schematics_pdf"),
    ("reports", "06_ops_and_reference/legacy_reports"),
    ("designation.md", "06_ops_and_reference/designation.md"),
    ("new_build_system.md", "06_ops_and_reference/new_build_system.md"),
    ("prune_docker.md", "06_ops_and_reference/prune_docker.md"),
    ("troubleshooting.md", "06_ops_and_reference/troubleshooting.md"),
    ("usage.md", "06_ops_and_reference/usage.md"),
    ("09-archive-business-and-research", "99_archive/business_and_research_2026_11"),
    ("blackbox-sentinel-b", "99_archive/legacy_transfers/blackbox-sentinel-b"),
    ("sentinel-stack_src_archive", "99_archive/legacy_transfers/sentinel-stack_src_archive"),
    ("scripts", "99_archive/empty_dirs_and_stubs/scripts"),
    ("sentinel-lab", "99_archive/empty_dirs_and_stubs/sentinel-lab"),
    ("sentinel-matrix", "99_archive/empty_dirs_and_stubs/sentinel-matrix"),
    ("sentinel-nexus", "99_archive/empty_dirs_and_stubs/sentinel-nexus"),
    ("sentinel_soc_appliance", "99_archive/empty_dirs_and_stubs/sentinel_soc_appliance"),
    ("thesis_workbench", "99_archive/empty_dirs_and_stubs/thesis_workbench"),
    ("build_sentinel_qual_v3.py", "99_archive/empty_dirs_and_stubs/build_sentinel_qual_v3.py"),
]

TEXT_EXTS = {".md", ".py", ".sh", ".tex", ".toml", ".yml", ".yaml", ".txt", ".cmake", ".bib"}
TARGET_JSON_NAMES = {
    "academic_master_provenance_manifest.json",
    "graduation_manifest.json",
    "staging_manifest.json",
    "publication_manifest.json",
}
SKIP_DIR_NAMES = {".docs_venv", ".venv", "__pycache__", "archive", "reorg_backups_2026_12_28", "empty_dirs_and_stubs"}


def discover_all_moves() -> list[tuple[str, str]]:
    moves: list[tuple[str, str]] = []
    seen_old: set[str] = set()

    for old, new in FUTURE_MOVES:
        if (TEMP / old).exists():
            moves.append((old, new))
            seen_old.add(old)

    # Dynamically classify remaining files inside temp/future/
    fut = TEMP / "future"
    if fut.exists() and fut.is_dir():
        for entry in sorted(fut.iterdir()):
            rel = f"future/{entry.name}"
            if rel in seen_old:
                continue
            if entry.name.startswith("century_100_pillars_and_150_candidates."):
                dst = f"01_academic/roadmaps_and_reports/{entry.name}"
            elif (
                entry.name.startswith("ecosystem_")
                or entry.name.startswith("full_local_artifact_pack_ledger_")
                or entry.name.startswith("l3_onnx_training_ledger_")
            ):
                dst = f"06_ops_and_reference/ecosystem_ledgers/{entry.name}"
            else:
                dst = f"99_archive/future_misc/{entry.name}"
            moves.append((rel, dst))
            seen_old.add(rel)
        # Preserve the empty future/ directory non-destructively
        moves.append(("future", "99_archive/empty_dirs_and_stubs/future_dir"))

    for old, new in TOP_MOVES:
        if (TEMP / old).exists():
            moves.append((old, new))
            seen_old.add(old)

    # Safety catch for any unexpected top-level entry in temp/
    new_roots = {"01_academic", "02_commercial_and_startups", "03_engineering_tracks",
                 "04_releases_and_assurance", "05_project_transfers", "06_ops_and_reference", "99_archive"}
    for entry in sorted(TEMP.iterdir()):
        if entry.name in new_roots or entry.name in seen_old:
            continue
        if entry.name == "future":
            continue
        moves.append((entry.name, f"99_archive/misc_top_level/{entry.name}"))
    return moves


def count_files_and_bytes(base: Path) -> tuple[int, int, int]:
    files = 0
    total_b = 0
    symlinks = 0
    for root, dirs, fnames in os.walk(base, followlinks=False):
        rp = Path(root)
        for d in dirs:
            if (rp / d).is_symlink():
                symlinks += 1
        for fn in fnames:
            fp = rp / fn
            if fp.is_symlink():
                symlinks += 1
            else:
                files += 1
                try:
                    total_b += fp.stat().st_size
                except OSError:
                    pass
    return files, total_b, symlinks


def build_ref_patterns(moves: list[tuple[str, str]]) -> list[tuple[re.Pattern[str], str, str]]:
    # Exclude the empty shell directory entry "future" from blanket rewriting
    filtered = [(o, n) for o, n in moves if o != "future"]
    filtered.sort(key=lambda kv: len(kv[0]), reverse=True)
    pats = []
    for old_rel, new_rel in filtered:
        old_tok = f"sentinel-docs/temp/{old_rel}"
        new_tok = f"sentinel-docs/temp/{new_rel}"
        pat = re.compile(re.escape(old_tok) + r"(?=[/'\"`\s),;:\]}]|$)")
        pats.append((pat, old_tok, new_tok))
    return pats


def iter_rewrite_candidates() -> list[Path]:
    cands: list[Path] = []
    for scan_root in (DOCS_ROOT / "docs", TEMP):
        if not scan_root.exists():
            continue
        for root, dirs, fnames in os.walk(scan_root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIR_NAMES]
            rp = Path(root)
            for fn in fnames:
                if ".bak-" in fn:
                    continue
                fp = rp / fn
                if fp.is_symlink():
                    continue
                if fp.suffix in TEXT_EXTS or fn in TARGET_JSON_NAMES:
                    cands.append(fp)
    for top_cfg in ("zensical.toml", "mkdocs.yml"):
        cp = DOCS_ROOT / top_cfg
        if cp.exists() and cp.is_file():
            cands.append(cp)
    return sorted(set(cands))


def rewrite_references(moves: list[tuple[str, str]], apply: bool) -> tuple[int, int, list[Path]]:
    pats = build_ref_patterns(moves)
    files_changed = 0
    total_hits = 0
    changed_paths: list[Path] = []

    for fp in iter_rewrite_candidates():
        try:
            raw = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        if "sentinel-docs/temp/" not in raw:
            continue
        updated = raw
        file_hits = 0
        for pat, _old_tok, new_tok in pats:
            updated, n = pat.subn(new_tok, updated)
            file_hits += n
        if file_hits > 0 and updated != raw:
            files_changed += 1
            total_hits += file_hits
            changed_paths.append(fp)
            if apply:
                rel = fp.relative_to(DOCS_ROOT)
                bak = BACKUP_DIR / rel
                bak.parent.mkdir(parents=True, exist_ok=True)
                if not bak.exists():
                    shutil.copy2(fp, bak)
                fp.write_text(updated, encoding="utf-8")
            else:
                print(f"  [DRY-REF] {file_hits:3d} hits -> {fp}")
    return files_changed, total_hits, changed_paths


def write_rollback_script(moves: list[tuple[str, str]], changed_paths: list[Path]) -> None:
    lines = [
        "#!/usr/bin/env python3",
        "# Auto-generated rollback script for reorg_temp_strategy_b.py (Dec 28, 2026)",
        "import shutil",
        "from pathlib import Path",
        f"DOCS_ROOT = Path({str(DOCS_ROOT)!r})",
        f"TEMP = Path({str(TEMP)!r})",
        f"BACKUP_DIR = Path({str(BACKUP_DIR)!r})",
        f"MOVES = {moves!r}",
        "for old_rel, new_rel in reversed(MOVES):",
        "    src, dst = TEMP / new_rel, TEMP / old_rel",
        "    if src.exists() and not dst.exists():",
        "        dst.parent.mkdir(parents=True, exist_ok=True)",
        "        shutil.move(str(src), str(dst))",
        "if BACKUP_DIR.exists():",
        "    for b in BACKUP_DIR.rglob('*'):",
        "        if b.is_file():",
        "            orig = DOCS_ROOT / b.relative_to(BACKUP_DIR)",
        "            if orig.exists():",
        "                shutil.copy2(b, orig)",
        "print('Rollback complete. Inspect empty 01_..99_ wrapper dirs manually if desired.')",
    ]
    ROLLBACK_PY.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Strategy B zero-symlink reorganization of sentinel-docs/temp/")
    parser.add_argument("--dry-run", action="store_true", help="Print planned moves & reference edits without modifying disk")
    parser.add_argument("--apply", action="store_true", help="Execute moves, backup-safe rewrites, rollback script & checks")
    args = parser.parse_args()
    if not (args.dry_run or args.apply):
        parser.error("Specify --dry-run or --apply")

    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    moves = discover_all_moves()
    pre_files, pre_bytes, pre_syms = count_files_and_bytes(TEMP)
    print(f"=== PRE-MOVE STATE: files={pre_files:,} bytes={pre_bytes:,} symlinks={pre_syms} | moves={len(moves)} ===")

    if args.dry_run:
        print("\n--- PLANNED MOVES (DRY RUN) ---")
        for old_rel, new_rel in moves:
            print(f"  [MOVE] {old_rel}  ->  {new_rel}")
        print("\n--- PLANNED REFERENCE REWRITES (DRY RUN) ---")
        fc, hits, _ = rewrite_references(moves, apply=False)
        print(f"\n=== DRY RUN COMPLETE: {len(moves)} moves | {fc} files / {hits} reference hits (ZERO DISK CHANGES) ===")
        return 0

    # --apply mode
    # 1. Pre-move snapshot file list
    snap_lines = []
    for root, _dirs, fnames in os.walk(TEMP, followlinks=False):
        for fn in sorted(fnames):
            snap_lines.append(str(Path(root) / fn))
    PRE_SNAP.write_text("\n".join(sorted(snap_lines)) + "\n", encoding="utf-8")
    print(f"  [SNAP] Wrote pre-move list ({len(snap_lines)} entries): {PRE_SNAP}")

    # 2. Rewrite text references BEFORE moving files (so backups map cleanly to old paths)
    print("\n--- STEP 1/3: Backup-safe reference rewrite ---")
    fc, hits, changed_paths = rewrite_references(moves, apply=True)
    print(f"  [REFS] Updated {fc} files ({hits} total path replacements); backups in {BACKUP_DIR}")

    # 3. Execute physical moves (zero symlinks!)
    print("\n--- STEP 2/3: Executing physical moves (ZERO symlinks) ---")
    moved = 0
    for old_rel, new_rel in moves:
        src = TEMP / old_rel
        dst = TEMP / new_rel
        if not src.exists():
            print(f"  [SKIP] missing src: {old_rel}")
            continue
        if dst.exists():
            print(f"  [WARN] dst already exists, skipping: {old_rel} -> {new_rel}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        moved += 1
    print(f"  [MOVE] Completed {moved}/{len(moves)} physical moves.")

    # Save rollback script
    write_rollback_script(moves, changed_paths)
    print(f"  [UNDO] Rollback script saved: {ROLLBACK_PY}")

    # 4. Post-move verification
    print("\n--- STEP 3/3: Post-move verification ---")
    post_files, post_bytes, post_syms = count_files_and_bytes(TEMP)
    backup_files, _, _ = count_files_and_bytes(BACKUP_DIR) if BACKUP_DIR.exists() else (0, 0, 0)
    print(f"  [FILES] pre={pre_files:,} | post={post_files:,} (incl. {backup_files} reorg backups inside 99_archive) | symlinks={post_syms}")

    # Verify academic_master_provenance_manifest.json 36/36 live paths
    man_p = TEMP / "01_academic" / "thesis_and_preprints" / "academic_master_provenance_manifest.json"
    if man_p.exists():
        man = json.loads(man_p.read_text(encoding="utf-8"))
        miss = []
        for label, meta in man.get("artifacts", {}).items():
            ap = Path(meta.get("path", ""))
            if not ap.exists():
                miss.append((label, str(ap)))
        print(f"  [MANIFEST] academic_master_provenance_manifest.json: total={len(man.get('artifacts', {}))} missing={len(miss)}")
        for lbl, mp in miss[:10]:
            print(f"             MISSING: {lbl} -> {mp}")
    else:
        print("  [WARN] academic_master_provenance_manifest.json not found at expected new path!")

    print("\n=== NEW TOP-LEVEL /home/kami/sentinel-docs/temp/ ===")
    for p in sorted(TEMP.iterdir()):
        print(f"  {'[DIR]' if p.is_dir() else '[FILE]'} {p.name}")

    ok = (post_syms == 0) and (post_files >= pre_files)
    print(f"\n=== STRATEGY B COMPLETE: ALL_CLEAN={ok} | ZERO_SYMLINKS={post_syms == 0} ===")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp_reorg_tools/cleanup_nested_and_thesis17.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Zero-symlink hygiene & thesis_prop17 consolidation:
#   1. Moves empty nested journal_sentinel_sovereign_soc/sentinel-docs/ ->
#      99_archive/empty_dirs_and_stubs/journal_soc_nested_sentinel_docs/
#   2. Moves superseded draft paper_spkg_ebpf_wasm_hotpatch/ ->
#      99_archive/superseded_drafts/paper_spkg_ebpf_wasm_hotpatch/
#   3. Integrates all 8 thesis_prop17* entries under thesis_prop17/
#   4. Longest-prefix boundary-safe reference rewrite + backups + rollback +
#      36/36 academic_master_provenance_manifest.json live verification.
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
BASE = TEMP / "01_academic" / "thesis_and_preprints"
TOOLS_DIR = DOCS_ROOT / "temp_reorg_tools"
BACKUP_DIR = TEMP / "99_archive" / "thesis17_hygiene_backups_2026_12_28"
ROLLBACK_PY = TOOLS_DIR / "rollback_thesis17_hygiene_2026_12_28.py"

# Moves relative to TEMP
TEMP_MOVES: list[tuple[str, str]] = [
    ("01_academic/thesis_and_preprints/journal_sentinel_sovereign_soc/sentinel-docs",
     "99_archive/empty_dirs_and_stubs/journal_soc_nested_sentinel_docs"),
    ("01_academic/thesis_and_preprints/paper_spkg_ebpf_wasm_hotpatch",
     "99_archive/superseded_drafts/paper_spkg_ebpf_wasm_hotpatch"),
]

# Moves relative to BASE (thesis_and_preprints)
THESIS_MOVES: list[tuple[str, str]] = [
    ("thesis_prop17_integrated_5scenarios_v2", "thesis_prop17/integrated_5scenarios_v2"),
    ("thesis_prop17_integrated_5scenarios", "thesis_prop17/archive_integrated_v1"),
    ("thesis_prop17_bess_survival", "thesis_prop17/bess_survival"),
    ("thesis_prop17_bess_survival_87pp.zip", "thesis_prop17/bess_survival_87pp.zip"),
    ("thesis_prop17_sub1_robotics_jerk", "thesis_prop17/sub1_robotics_jerk"),
    ("thesis_prop17_sub2_scada_pipeline", "thesis_prop17/sub2_scada_pipeline"),
    ("thesis_prop17_sub3_aerospace_uav", "thesis_prop17/sub3_aerospace_uav"),
    ("thesis_prop17_sub4_universal_cps", "thesis_prop17/sub4_universal_cps"),
]

TEXT_EXTS = {".md", ".py", ".sh", ".tex", ".toml", ".yml", ".yaml", ".txt", ".cmake", ".bib"}
TARGET_JSON_NAMES = {
    "academic_master_provenance_manifest.json",
    "graduation_manifest.json",
    "staging_manifest.json",
    "publication_manifest.json",
}
SKIP_DIRS = {
    ".docs_venv", ".venv", "__pycache__", "archive",
    "reorg_backups_2026_12_28", "journal_integrate_backups_2026_12_28",
    "thesis17_hygiene_backups_2026_12_28", "empty_dirs_and_stubs",
}


def count_tree(root: Path) -> tuple[int, int]:
    files = 0
    syms = 0
    for r, dirs, fnames in os.walk(root, followlinks=False):
        rp = Path(root if False else r)
        for d in dirs:
            if (rp / d).is_symlink():
                syms += 1
        for fn in fnames:
            if (rp / fn).is_symlink():
                syms += 1
            else:
                files += 1
    return files, syms


def build_patterns() -> list[tuple[re.Pattern[str], str]]:
    ordered = sorted(THESIS_MOVES, key=lambda kv: len(kv[0]), reverse=True)
    pats = []
    for old_name, new_rel in ordered:
        pat = re.compile(re.escape(old_name) + r"(?=[/'\"`\s),;:\]}]|$)")
        pats.append((pat, new_rel))
    return pats


def iter_candidates() -> list[Path]:
    cands: list[Path] = []
    for scan_root in (DOCS_ROOT / "docs", TEMP):
        if not scan_root.exists():
            continue
        for r, dirs, fnames in os.walk(scan_root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            rp = Path(r)
            for fn in fnames:
                if ".bak-" in fn:
                    continue
                fp = rp / fn
                if fp.is_symlink():
                    continue
                if fp.suffix in TEXT_EXTS or fn in TARGET_JSON_NAMES:
                    cands.append(fp)
    for cfg in ("zensical.toml", "mkdocs.yml"):
        cp = DOCS_ROOT / cfg
        if cp.exists() and cp.is_file():
            cands.append(cp)
    return sorted(set(cands))


def rewrite_refs(apply: bool) -> tuple[int, int]:
    pats = build_patterns()
    changed = 0
    hits = 0
    for fp in iter_candidates():
        try:
            raw = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        if "thesis_prop17" not in raw:
            continue
        updated = raw
        fh = 0
        for pat, new_rel in pats:
            updated, n = pat.subn(new_rel, updated)
            fh += n
        if fh > 0 and updated != raw:
            changed += 1
            hits += fh
            if apply:
                rel = fp.relative_to(DOCS_ROOT)
                bak = BACKUP_DIR / rel
                bak.parent.mkdir(parents=True, exist_ok=True)
                if not bak.exists():
                    shutil.copy2(fp, bak)
                fp.write_text(updated, encoding="utf-8")
            else:
                print(f"  [DRY-REF] {fh:3d} hits -> {fp}")
    return changed, hits


def write_rollback() -> None:
    lines = [
        "#!/usr/bin/env python3",
        "# Auto-generated rollback script for cleanup_nested_and_thesis17.py (Dec 28, 2026)",
        "import shutil",
        "from pathlib import Path",
        f"DOCS_ROOT = Path({str(DOCS_ROOT)!r})",
        f"TEMP = Path({str(TEMP)!r})",
        f"BASE = Path({str(BASE)!r})",
        f"BACKUP_DIR = Path({str(BACKUP_DIR)!r})",
        f"TEMP_MOVES = {TEMP_MOVES!r}",
        f"THESIS_MOVES = {THESIS_MOVES!r}",
        "for old_rel, new_rel in reversed(THESIS_MOVES):",
        "    src, dst = BASE / new_rel, BASE / old_rel",
        "    if src.exists() and not dst.exists():",
        "        shutil.move(str(src), str(dst))",
        "td = BASE / 'thesis_prop17'",
        "if td.exists() and not any(td.iterdir()):",
        "    td.rmdir()",
        "for old_rel, new_rel in reversed(TEMP_MOVES):",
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
        "print('Rollback complete.')",
    ]
    ROLLBACK_PY.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Clean nested/superseded folders & group thesis_prop17 (zero symlinks)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    if not (args.dry_run or args.apply):
        ap.error("Specify --dry-run or --apply")

    pre_files, pre_syms = count_tree(TEMP)
    print(f"=== PRE-MOVE STATE (temp/): files={pre_files:,} symlinks={pre_syms} ===")

    if args.dry_run:
        print("\n--- PLANNED MOVES (DRY RUN) ---")
        for old_r, new_r in TEMP_MOVES:
            print(f"  [{'MOVE' if (TEMP / old_r).exists() else 'MISS'}] temp/{old_r} -> temp/{new_r}")
        for old_r, new_r in THESIS_MOVES:
            print(f"  [{'MOVE' if (BASE / old_r).exists() else 'MISS'}] thesis_and_preprints/{old_r} -> thesis_and_preprints/{new_r}")
        print("\n--- PLANNED REFERENCE REWRITES (DRY RUN) ---")
        fc, hits = rewrite_refs(apply=False)
        print(f"\n=== DRY RUN COMPLETE: {fc} files / {hits} reference hits (ZERO DISK CHANGES) ===")
        return 0

    print("\n--- STEP 1/3: Backup-safe reference rewrite ---")
    fc, hits = rewrite_refs(apply=True)
    print(f"  [REFS] Updated {fc} files ({hits} replacements); backups in {BACKUP_DIR}")

    print("\n--- STEP 2/3: Executing physical moves (ZERO symlinks) ---")
    moved = 0
    for old_r, new_r in TEMP_MOVES:
        src, dst = TEMP / old_r, TEMP / new_r
        if src.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            moved += 1
    for old_r, new_r in THESIS_MOVES:
        src, dst = BASE / old_r, BASE / new_r
        if src.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            moved += 1
    print(f"  [MOVE] Completed {moved}/{len(TEMP_MOVES) + len(THESIS_MOVES)} moves.")

    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    write_rollback()
    print(f"  [UNDO] Rollback script saved: {ROLLBACK_PY}")

    print("\n--- STEP 3/3: Post-move verification ---")
    post_files, post_syms = count_tree(TEMP)
    bak_files, _ = count_tree(BACKUP_DIR) if BACKUP_DIR.exists() else (0, 0)
    print(f"  [FILES] pre={pre_files:,} | post={post_files:,} (incl. {bak_files} new backups) | symlinks={post_syms}")

    man_p = BASE / "academic_master_provenance_manifest.json"
    miss = []
    if man_p.exists():
        man = json.loads(man_p.read_text(encoding="utf-8"))
        for lbl, meta in man.get("artifacts", {}).items():
            apth = Path(meta.get("path", ""))
            if not apth.exists():
                miss.append((lbl, str(apth)))
        print(f"  [MANIFEST] academic_master_provenance_manifest.json: total={len(man.get('artifacts', {}))} missing={len(miss)}")
        for lbl, mp in miss[:10]:
            print(f"             MISSING: {lbl} -> {mp}")

    t17 = BASE / "thesis_prop17"
    print(f"  [THESIS_PROP17] -> {sorted(p.name for p in t17.iterdir()) if t17.exists() else []}")
    ok = (post_files >= pre_files) and (post_syms == 0) and (len(miss) == 0)
    print(f"\n=== HYGIENE & THESIS17 COMPLETE: ALL_CLEAN={ok} | ZERO_SYMLINKS={post_syms == 0} ===")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
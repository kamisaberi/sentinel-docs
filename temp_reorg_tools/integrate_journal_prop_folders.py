#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp_reorg_tools/integrate_journal_prop_folders.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Integrates all 12 split journal_prop* folders into 6 unified journal_propXX/
# folders (ZERO symlinks, ZERO deletions, longest-prefix boundary-safe path
# rewrites, full backups in 99_archive/, rollback script, 36/36 manifest check).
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
BACKUP_DIR = TEMP / "99_archive" / "journal_integrate_backups_2026_12_28"
ROLLBACK_PY = TOOLS_DIR / "rollback_journal_integrate_2026_12_28.py"

# (old_name_under_BASE, new_rel_under_BASE)
MOVES: list[tuple[str, str]] = [
    ("journal_prop04_elsevier", "journal_prop04/elsevier"),
    ("journal_prop04_mdpi", "journal_prop04/mdpi"),
    ("journal_prop05_elsevier", "journal_prop05/elsevier"),
    ("journal_prop05_mdpi", "journal_prop05/mdpi"),
    ("journal_prop17_elsevier_v2", "journal_prop17/elsevier_v2"),
    ("journal_prop17_elsevier", "journal_prop17/archive_v1_elsevier"),
    ("journal_prop21_elsevier", "journal_prop21/elsevier"),
    ("journal_prop21_mdpi", "journal_prop21/mdpi"),
    ("journal_prop22_elsevier", "journal_prop22/elsevier"),
    ("journal_prop22_mdpi", "journal_prop22/mdpi"),
    ("journal_prop26_elsevier", "journal_prop26/elsevier"),
    ("journal_prop26_mdpi", "journal_prop26/mdpi"),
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
    "empty_dirs_and_stubs",
}


def count_tree(root: Path) -> tuple[int, int]:
    files = 0
    syms = 0
    for r, dirs, fnames in os.walk(root, followlinks=False):
        rp = Path(r)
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
    # Longest-prefix first so journal_prop17_elsevier_v2 matches BEFORE journal_prop17_elsevier
    ordered = sorted(MOVES, key=lambda kv: len(kv[0]), reverse=True)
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
        if "journal_prop" not in raw:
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
        "# Auto-generated rollback script for integrate_journal_prop_folders.py (Dec 28, 2026)",
        "import shutil",
        "from pathlib import Path",
        f"DOCS_ROOT = Path({str(DOCS_ROOT)!r})",
        f"BASE = Path({str(BASE)!r})",
        f"BACKUP_DIR = Path({str(BACKUP_DIR)!r})",
        f"MOVES = {MOVES!r}",
        "for old_name, new_rel in reversed(MOVES):",
        "    src, dst = BASE / new_rel, BASE / old_name",
        "    if src.exists() and not dst.exists():",
        "        shutil.move(str(src), str(dst))",
        "for p in sorted({m[1].split('/')[0] for m in MOVES}):",
        "    pd = BASE / p",
        "    if pd.exists() and not any(pd.iterdir()):",
        "        pd.rmdir()",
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
    ap = argparse.ArgumentParser(description="Integrate split journal_prop* folders (zero symlinks)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    if not (args.dry_run or args.apply):
        ap.error("Specify --dry-run or --apply")

    pre_files, pre_syms = count_tree(BASE)
    print(f"=== PRE-MOVE STATE (thesis_and_preprints): files={pre_files:,} symlinks={pre_syms} ===")

    if args.dry_run:
        print("\n--- PLANNED MOVES (DRY RUN) ---")
        for old_name, new_rel in MOVES:
            exists = (BASE / old_name).exists()
            print(f"  [{'MOVE' if exists else 'MISS'}] {old_name:28s} -> {new_rel}")
        print("\n--- PLANNED REFERENCE REWRITES (DRY RUN) ---")
        fc, hits = rewrite_refs(apply=False)
        print(f"\n=== DRY RUN COMPLETE: {fc} files / {hits} reference hits (ZERO DISK CHANGES) ===")
        return 0

    print("\n--- STEP 1/3: Backup-safe reference rewrite ---")
    fc, hits = rewrite_refs(apply=True)
    print(f"  [REFS] Updated {fc} files ({hits} replacements); backups in {BACKUP_DIR}")

    print("\n--- STEP 2/3: Executing physical moves (ZERO symlinks) ---")
    moved = 0
    for old_name, new_rel in MOVES:
        src = BASE / old_name
        dst = BASE / new_rel
        if not src.exists():
            print(f"  [SKIP] missing src: {old_name}")
            continue
        if dst.exists():
            print(f"  [WARN] dst exists, skipping: {old_name} -> {new_rel}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        moved += 1
    print(f"  [MOVE] Completed {moved}/{len(MOVES)} moves.")

    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    write_rollback()
    print(f"  [UNDO] Rollback script saved: {ROLLBACK_PY}")

    print("\n--- STEP 3/3: Post-move verification ---")
    post_files, post_syms = count_tree(BASE)
    print(f"  [FILES] pre={pre_files:,} | post={post_files:,} | symlinks={post_syms}")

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

    print("\n=== UNIFIED journal_prop* LAYOUT ===")
    for fam in ("journal_prop04", "journal_prop05", "journal_prop17", "journal_prop21", "journal_prop22", "journal_prop26"):
        fd = BASE / fam
        subs = sorted(p.name for p in fd.iterdir()) if fd.exists() else []
        print(f"  {fam}/ -> {subs}")

    ok = (post_files == pre_files) and (post_syms == 0) and (len(miss) == 0)
    print(f"\n=== INTEGRATION COMPLETE: ALL_CLEAN={ok} | ZERO_SYMLINKS={post_syms == 0} ===")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
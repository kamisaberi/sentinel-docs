#!/usr/bin/env python3
# Auto-generated rollback script for integrate_journal_prop_folders.py (Dec 28, 2026)
import shutil
from pathlib import Path
DOCS_ROOT = Path('/home/kami/sentinel-docs')
BASE = Path('/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints')
BACKUP_DIR = Path('/home/kami/sentinel-docs/temp/99_archive/journal_integrate_backups_2026_12_28')
MOVES = [('journal_prop04_elsevier', 'journal_prop04/elsevier'), ('journal_prop04_mdpi', 'journal_prop04/mdpi'), ('journal_prop05_elsevier', 'journal_prop05/elsevier'), ('journal_prop05_mdpi', 'journal_prop05/mdpi'), ('journal_prop17_elsevier_v2', 'journal_prop17/elsevier_v2'), ('journal_prop17_elsevier', 'journal_prop17/archive_v1_elsevier'), ('journal_prop21_elsevier', 'journal_prop21/elsevier'), ('journal_prop21_mdpi', 'journal_prop21/mdpi'), ('journal_prop22_elsevier', 'journal_prop22/elsevier'), ('journal_prop22_mdpi', 'journal_prop22/mdpi'), ('journal_prop26_elsevier', 'journal_prop26/elsevier'), ('journal_prop26_mdpi', 'journal_prop26/mdpi')]
for old_name, new_rel in reversed(MOVES):
    src, dst = BASE / new_rel, BASE / old_name
    if src.exists() and not dst.exists():
        shutil.move(str(src), str(dst))
for p in sorted({m[1].split('/')[0] for m in MOVES}):
    pd = BASE / p
    if pd.exists() and not any(pd.iterdir()):
        pd.rmdir()
if BACKUP_DIR.exists():
    for b in BACKUP_DIR.rglob('*'):
        if b.is_file():
            orig = DOCS_ROOT / b.relative_to(BACKUP_DIR)
            if orig.exists():
                shutil.copy2(b, orig)
print('Rollback complete.')

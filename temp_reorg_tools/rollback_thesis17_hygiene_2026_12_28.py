#!/usr/bin/env python3
# Auto-generated rollback script for cleanup_nested_and_thesis17.py (Dec 28, 2026)
import shutil
from pathlib import Path
DOCS_ROOT = Path('/home/kami/sentinel-docs')
TEMP = Path('/home/kami/sentinel-docs/temp')
BASE = Path('/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints')
BACKUP_DIR = Path('/home/kami/sentinel-docs/temp/99_archive/thesis17_hygiene_backups_2026_12_28')
TEMP_MOVES = [('01_academic/thesis_and_preprints/journal_sentinel_sovereign_soc/sentinel-docs', '99_archive/empty_dirs_and_stubs/journal_soc_nested_sentinel_docs'), ('01_academic/thesis_and_preprints/paper_spkg_ebpf_wasm_hotpatch', '99_archive/superseded_drafts/paper_spkg_ebpf_wasm_hotpatch')]
THESIS_MOVES = [('thesis_prop17_integrated_5scenarios_v2', 'thesis_prop17/integrated_5scenarios_v2'), ('thesis_prop17_integrated_5scenarios', 'thesis_prop17/archive_integrated_v1'), ('thesis_prop17_bess_survival', 'thesis_prop17/bess_survival'), ('thesis_prop17_bess_survival_87pp.zip', 'thesis_prop17/bess_survival_87pp.zip'), ('thesis_prop17_sub1_robotics_jerk', 'thesis_prop17/sub1_robotics_jerk'), ('thesis_prop17_sub2_scada_pipeline', 'thesis_prop17/sub2_scada_pipeline'), ('thesis_prop17_sub3_aerospace_uav', 'thesis_prop17/sub3_aerospace_uav'), ('thesis_prop17_sub4_universal_cps', 'thesis_prop17/sub4_universal_cps')]
for old_rel, new_rel in reversed(THESIS_MOVES):
    src, dst = BASE / new_rel, BASE / old_rel
    if src.exists() and not dst.exists():
        shutil.move(str(src), str(dst))
td = BASE / 'thesis_prop17'
if td.exists() and not any(td.iterdir()):
    td.rmdir()
for old_rel, new_rel in reversed(TEMP_MOVES):
    src, dst = TEMP / new_rel, TEMP / old_rel
    if src.exists() and not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
if BACKUP_DIR.exists():
    for b in BACKUP_DIR.rglob('*'):
        if b.is_file():
            orig = DOCS_ROOT / b.relative_to(BACKUP_DIR)
            if orig.exists():
                shutil.copy2(b, orig)
print('Rollback complete.')

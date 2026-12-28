
/home/kami/.aryo_tts_venv/bin/python3 -c "
import os
from pathlib import Path
from huggingface_hub import HfApi

doi = os.environ['NEW_ZENODO_DOI']
readme = Path('/home/kami/sentinel-docs/temp/04_releases_and_assurance/sentinel_50_cps_release/README.md')
txt = readme.read_text(encoding='utf-8')
badge = f'[![DOI](https://zenodo.org/badge/DOI/{doi}.svg)](https://doi.org/{doi})\n\n'
if doi not in txt:
    txt = txt.replace('# Sentinel-50-CPS:', badge + '# Sentinel-50-CPS:', 1)
    txt = txt.replace('doi          = {10.5281/zenodo.23598779}', f'doi          = {{{doi}}}', 1)
    readme.write_text(txt, encoding='utf-8')

api = HfApi(token=os.environ['HF_TOKEN'])
api.upload_file(
    path_or_fileobj=str(readme),
    path_in_repo='README.md',
    repo_id=os.environ['HF_REPO_ID'],
    repo_type='dataset',
    commit_message=f'Cross-link permanent Zenodo DOI {doi}',
)
print(f'[PASS] HuggingFace README.md now cross-links https://doi.org/{doi}')
"
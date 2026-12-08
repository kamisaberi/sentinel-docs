export HF_TOKEN="hf_YOUR_WRITE_TOKEN"
export HF_REPO_ID="YOUR_HF_USERNAME_OR_ORG/Sentinel-50-CPS"

/home/kami/.aryo_tts_venv/bin/python3 -c "
import os
from huggingface_hub import HfApi

api = HfApi(token=os.environ['HF_TOKEN'])
repo_id = os.environ['HF_REPO_ID']

api.create_repo(repo_id=repo_id, repo_type='dataset', private=False, exist_ok=True)
api.upload_folder(
    folder_path='/home/kami/sentinel-docs/temp/sentinel_50_cps_release',
    repo_id=repo_id,
    repo_type='dataset',
    ignore_patterns=['__pycache__/*', '*.pyc', 'package_sentinel_50_cps.py', 'sc.md'],
    commit_message='Release Sentinel-50-CPS v1.0.0 (50 verified CPS/OT corpora, CC-BY-4.0)',
)
print(f'[PASS] Uploaded cleanly to https://huggingface.co/datasets/{repo_id}')
"
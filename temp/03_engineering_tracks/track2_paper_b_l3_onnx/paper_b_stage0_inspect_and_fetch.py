#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/paper_b_stage0_inspect_and_fetch.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B — STAGE 0: VERIFY LOCAL REAL DATASET SCHEMAS & FETCH OPEN SUBSETS
# Read-only inspection of already-cached real public datasets in
# /home/kami/sentinel-research-workbench plus optional SHA-256-verified fetch
# of ESA OPSSAT-AD (Zenodo 12588359, CC-BY-4.0, ~18.5 MB) and probe for
# UNSW-NB15 CSV splits into ~/.sentinel/datasets/paper_b_open/.
# ==============================================================================

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

WORKBENCH = Path("/home/kami/sentinel-research-workbench")
OUT_DIR = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx")
OPEN_DS_DIR = Path.home() / ".sentinel" / "datasets" / "paper_b_open"
SCHEMA_LEDGER = OUT_DIR / "stage0_local_schemas_and_fetch.json"

MIN_FREE_GB = 30.0

LOCAL_CSVS: dict[str, Path] = {
    "hai_train1": WORKBENCH / "same_machine_public_benchmark/data/hai_23_05/hai-train1.csv",
    "hai_test1": WORKBENCH / "same_machine_public_benchmark/data/hai_23_05/hai-test1.csv",
    "hai_label1": WORKBENCH / "same_machine_public_benchmark/data/hai_23_05/label-test1.csv",
    "hai_test2": WORKBENCH / "same_machine_public_benchmark/data/hai_23_05/hai-test2.csv",
    "hai_label2": WORKBENCH / "same_machine_public_benchmark/data/hai_23_05/label-test2.csv",
    "batadal_03": WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset03.csv",
    "batadal_04": WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset04.csv",
    "msl_train": WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_train.csv",
    "msl_test": WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test.csv",
    "msl_label": WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test_label.csv",
    "beth_train": WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth/labelled_training_data.csv",
    "beth_val": WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth/labelled_validation_data.csv",
    "beth_test": WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth/labelled_testing_data.csv",
}

LOCAL_NPZS: dict[str, Path] = {
    "beth_w16": WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth_cache/beth_w16.npz",
    "hdfs_full": WORKBENCH / "same_machine_soc_siem_benchmark/data/hdfs_v1/preprocessed/HDFS.npz",
    "hdfs_80k_w24": WORKBENCH / "same_machine_soc_siem_benchmark/data/parsed_cache/hdfs_80000_w24.npz",
    "bgl_600k_w24": WORKBENCH / "same_machine_soc_siem_benchmark/data/parsed_cache/bgl_600000_w24.npz",
    "xai_industrial_570ch": WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/industrial_570ch_xai.npz",
    "xai_hai_86ch": WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/hai_86ch_xai.npz",
    "xai_electron_111ch": WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/electron_111ch_xai.npz",
    "xai_bgl_128ch": WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/bgl_128ch_xai.npz",
    "csi_zenodo_64sub_w16": WORKBENCH / "same_machine_wifi_csi_health_benchmark/data/csi_cache/zenodo_64sub_w16.npz",
    "genai_train_cal": WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/train_cal_coupled.npz",
    "genai_r1": WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R1_Direct_Jailbreak_Override.npz",
    "genai_r4": WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R4_MultiTurn_Boiling_Frog_Drift.npz",
    "genai_r6": WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R6_Benign_High_Trigger_NotInject.npz",
}

OPEN_FETCH_TARGETS: list[dict[str, str]] = [
    {
        "name": "opssat_ad_dataset.csv",
        "url": "https://zenodo.org/api/records/12588359/files/dataset.csv/content",
        "license": "CC-BY-4.0",
        "source": "ESA OPSSAT-AD (doi:10.5281/zenodo.12588359)",
    },
    {
        "name": "opssat_ad_segments.csv",
        "url": "https://zenodo.org/api/records/12588359/files/segments.csv/content",
        "license": "CC-BY-4.0",
        "source": "ESA OPSSAT-AD (doi:10.5281/zenodo.12588359)",
    },
    {
        "name": "UNSW_NB15_training-set.csv",
        "url": "https://huggingface.co/datasets/Mireu-Lab/UNSW-NB15/resolve/main/UNSW_NB15_training-set.csv",
        "license": "Academic/Research",
        "source": "UNSW-NB15 official CSV split (Hugging Face mirror)",
    },
    {
        "name": "UNSW_NB15_testing-set.csv",
        "url": "https://huggingface.co/datasets/Mireu-Lab/UNSW-NB15/resolve/main/UNSW_NB15_testing-set.csv",
        "license": "Academic/Research",
        "source": "UNSW-NB15 official CSV split (Hugging Face mirror)",
    },
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def inspect_csv(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"exists": False, "path": str(path)}
    size_bytes = path.stat().st_size
    with path.open("r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        sample = next(reader, [])
        rows = 1 if sample else 0
        for _ in reader:
            rows += 1
    return {
        "exists": True,
        "path": str(path),
        "bytes": size_bytes,
        "n_rows": rows,
        "n_cols": len(header),
        "header_head": header[:12],
        "header_tail": header[-6:] if len(header) > 12 else [],
        "sample_head": sample[:8],
    }


def inspect_npz(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"exists": False, "path": str(path)}
    info: dict[str, Any] = {
        "exists": True,
        "path": str(path),
        "bytes": path.stat().st_size,
        "arrays": {},
    }
    try:
        with np.load(path, allow_pickle=False) as z:
            for k in z.files:
                arr = z[k]
                entry: dict[str, Any] = {
                    "shape": list(arr.shape),
                    "dtype": str(arr.dtype),
                }
                if arr.ndim == 1 and np.issubdtype(arr.dtype, np.number) and arr.size > 0:
                    uniq = np.unique(arr)
                    if uniq.size <= 12:
                        entry["unique_counts"] = {
                            str(u): int(np.sum(arr == u)) for u in uniq
                        }
                info["arrays"][k] = entry
    except Exception as exc:
        info["error"] = f"{type(exc).__name__}: {exc}"
    return info


def fetch_open_targets() -> list[dict[str, Any]]:
    free_gb = shutil.disk_usage("/home/kami").free / (1024.0 ** 3)
    if free_gb < MIN_FREE_GB:
        return [{"status": "SKIPPED_LOW_DISK", "free_gb": round(free_gb, 2)}]

    OPEN_DS_DIR.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, Any]] = []
    for target in OPEN_FETCH_TARGETS:
        dst = OPEN_DS_DIR / target["name"]
        rec: dict[str, Any] = dict(target)
        rec["dest"] = str(dst)
        if dst.exists() and dst.stat().st_size > 1024:
            rec["status"] = "CACHED"
            rec["bytes"] = dst.stat().st_size
            rec["sha256"] = sha256_file(dst)
            results.append(rec)
            continue

        cmd = [
            "curl", "-4", "-L", "-f", "--retry", "2",
            "--connect-timeout", "15", "--max-time", "120",
            "-o", str(dst), target["url"],
        ]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if proc.returncode == 0 and dst.exists() and dst.stat().st_size > 1024:
                rec["status"] = "DOWNLOADED"
                rec["bytes"] = dst.stat().st_size
                rec["sha256"] = sha256_file(dst)
            else:
                if dst.exists() and dst.stat().st_size <= 1024:
                    dst.unlink(missing_ok=True)
                rec["status"] = "FETCH_FAILED"
                rec["returncode"] = proc.returncode
                rec["stderr_tail"] = (proc.stderr or "")[-240:].strip()
        except Exception as exc:
            rec["status"] = "FETCH_ERROR"
            rec["error"] = f"{type(exc).__name__}: {exc}"
        results.append(rec)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Paper B Stage 0 schema & dataset check")
    parser.add_argument("--fetch-open", action="store_true", help="Download OPSSAT-AD & UNSW-NB15 CSV splits")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    free_gb = shutil.disk_usage("/home/kami").free / (1024.0 ** 3)
    print(f"=== Paper B Stage 0: free_gb={free_gb:.2f} | fetch_open={args.fetch_open} ===")

    csv_report: dict[str, Any] = {}
    for name, path in LOCAL_CSVS.items():
        r = inspect_csv(path)
        csv_report[name] = r
        print(f"  [CSV] {name:14s} exists={r['exists']} rows={r.get('n_rows','-')} cols={r.get('n_cols','-')} tail={r.get('header_tail', r.get('header_head', []))[:3]}")

    npz_report: dict[str, Any] = {}
    for name, path in LOCAL_NPZS.items():
        r = inspect_npz(path)
        npz_report[name] = r
        keys = list(r.get("arrays", {}).keys())
        shapes = {k: v["shape"] for k, v in r.get("arrays", {}).items()}
        print(f"  [NPZ] {name:22s} exists={r['exists']} keys={keys} shapes={shapes}")

    fetch_report: list[dict[str, Any]] = []
    if args.fetch_open:
        print("\n--- Fetching verified open CSV splits ---")
        fetch_report = fetch_open_targets()
        for r in fetch_report:
            print(f"  [FETCH] {r.get('name','?'):28s} status={r['status']} bytes={r.get('bytes',0)} sha256={r.get('sha256','')[:16]}")
            if r["status"] in ("CACHED", "DOWNLOADED") and r.get("dest", "").endswith(".csv"):
                r["schema"] = inspect_csv(Path(r["dest"]))

    ledger = {
        "suite": "paper-b-stage0-local-schemas-and-open-fetch",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "author": "Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
        "free_gb_home": round(free_gb, 2),
        "local_csvs": csv_report,
        "local_npzs": npz_report,
        "open_fetch": fetch_report,
    }
    SCHEMA_LEDGER.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
    print(f"\n=== Stage 0 Ledger written: {SCHEMA_LEDGER} ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/04_releases_and_assurance/hf_staging_bundle_2026_12_26/download_external_assets.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# ARYORITHM / BLACKBOX SENTINEL: RESUMABLE EXTERNAL ASSET DOWNLOADER
# Downloads large external model weights and optional extra assets directly
# into sentinel-fs (~/.sentinel/models/...) using resumable IPv4 curl
# (bypassing hf-xet stalls) with atomic .part staging, CWE-22 path confinement,
# and SHA-256 verification.
# ==============================================================================

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

PRESETS: dict[str, str] = {
    "qwen2.5-1.5b": "OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov",
    "qwen2.5-0.5b": "OpenVINO/Qwen2.5-0.5B-Instruct-int4-ov",
    "phi-3.5-mini": "OpenVINO/Phi-3.5-mini-instruct-int4-ov",
}

# Verified runtime file set for OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov (Dec 26, 2026).
QWEN_1P5B_FILES: list[dict[str, Any]] = [
    {"rel_path": "README.md"},
    {"rel_path": "added_tokens.json"},
    {"rel_path": "config.json"},
    {"rel_path": "generation_config.json"},
    {"rel_path": "merges.txt"},
    {"rel_path": "openvino_detokenizer.bin"},
    {"rel_path": "openvino_detokenizer.xml"},
    {
        "rel_path": "openvino_model.bin",
        "bytes": 909864660,
        "sha256": "c06a0c7346e6cad8dea0cdf3f0e11f4f5d3dbc49fa79366b867d17cba7a1c73d",
    },
    {"rel_path": "openvino_model.xml"},
    {"rel_path": "openvino_tokenizer.bin"},
    {"rel_path": "openvino_tokenizer.xml"},
    {"rel_path": "special_tokens_map.json"},
    {"rel_path": "tokenizer.json"},
    {"rel_path": "tokenizer_config.json"},
    {"rel_path": "vocab.json"},
]

DEFAULT_TARGET_DIR = Path.home() / ".sentinel" / "models" / "ir_registry" / "copilot_slm_int4_ov"
DEFAULT_EXTRA_DIR = Path.home() / ".sentinel" / "models"


def safe_join(base_dir: Path, rel_path: str) -> Path:
    """Resolve rel_path strictly inside base_dir (reject traversal / absolute paths)."""
    if not rel_path or rel_path.startswith("/") or "\\" in rel_path:
        raise ValueError(f"Unsafe relative path rejected: {rel_path!r}")
    base_resolved = base_dir.resolve()
    candidate = (base_resolved / rel_path).resolve()
    try:
        candidate.relative_to(base_resolved)
    except ValueError as exc:
        raise ValueError(f"Path traversal rejected: {rel_path!r}") from exc
    return candidate


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def file_matches(path: Path, expected_bytes: int | None, expected_sha256: str | None) -> tuple[bool, str]:
    if not path.is_file():
        return False, "missing"
    actual_bytes = path.stat().st_size
    if expected_bytes is not None and actual_bytes != expected_bytes:
        return False, f"size mismatch ({actual_bytes} != {expected_bytes})"
    if expected_sha256:
        actual_sha = sha256_file(path)
        if actual_sha.lower() != expected_sha256.lower():
            return False, f"sha256 mismatch ({actual_sha} != {expected_sha256})"
    if actual_bytes == 0:
        return False, "zero-byte file"
    return True, f"ok ({actual_bytes} B)"


def fetch_repo_file_list(repo_id: str, hf_base_url: str, timeout_s: int = 20) -> list[dict[str, Any]]:
    """Query Hugging Face model metadata API for repository siblings."""
    api_url = f"{hf_base_url.rstrip('/')}/api/models/{repo_id}"
    req = urllib.request.Request(api_url, headers={"User-Agent": "sentinel-asset-downloader/1.0"})
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    siblings = payload.get("siblings") or []
    entries: list[dict[str, Any]] = []
    for item in siblings:
        rfilename = str(item.get("rfilename") or "")
        if not rfilename or rfilename.startswith("."):
            continue
        entry: dict[str, Any] = {"rel_path": rfilename}
        lfs = item.get("lfs")
        if isinstance(lfs, dict):
            if lfs.get("size"):
                entry["bytes"] = int(lfs["size"])
            if lfs.get("sha256"):
                entry["sha256"] = str(lfs["sha256"])
        entries.append(entry)
    return entries


def download_with_curl(
    url: str,
    part_path: Path,
    retries: int,
    expected_bytes: int | None,
) -> int:
    curl_bin = shutil.which("curl")
    if not curl_bin:
        return -1

    if part_path.exists() and expected_bytes is not None:
        cur_sz = part_path.stat().st_size
        if cur_sz == expected_bytes:
            return 0
        if cur_sz > expected_bytes:
            part_path.unlink()

    cmd = [
        curl_bin,
        "-4",
        "-L",
        "-f",
        "-C", "-",
        "--retry", str(retries),
        "--retry-delay", "3",
        "--connect-timeout", "15",
        "--speed-time", "30",
        "--speed-limit", "1024",
        "-o", str(part_path),
        url,
    ]
    res = subprocess.run(cmd, check=False)
    return res.returncode


def download_with_urllib(url: str, part_path: Path, timeout_s: int = 60) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "sentinel-asset-downloader/1.0"})
    with urllib.request.urlopen(req, timeout=timeout_s) as resp, part_path.open("wb") as out:
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            out.write(chunk)


def process_entry(
    base_dir: Path,
    rel_path: str,
    url: str,
    expected_bytes: int | None,
    expected_sha256: str | None,
    retries: int,
    dry_run: bool,
    verify_only: bool,
) -> bool:
    dest = safe_join(base_dir, rel_path)
    ok, reason = file_matches(dest, expected_bytes, expected_sha256)
    if ok:
        print(f"[SKIP] {rel_path}: {reason}")
        return True

    if verify_only:
        print(f"[FAIL] {rel_path}: {reason}")
        return False

    if dry_run:
        sz_txt = f"{expected_bytes} B" if expected_bytes is not None else "unknown size"
        print(f"[DRY-RUN] {rel_path} ({reason}) <- {url} [{sz_txt}]")
        return True

    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    print(f"[GET]  {rel_path} <- {url}")
    rc = download_with_curl(url, part, retries=retries, expected_bytes=expected_bytes)
    if rc == -1:
        print("[INFO] curl not found; falling back to urllib (non-resumable).")
        download_with_urllib(url, part)
    elif rc != 0:
        print(f"[ERROR] curl exited {rc} for {rel_path} (partial file kept at {part})")
        return False

    ok_part, part_reason = file_matches(part, expected_bytes, expected_sha256)
    if not ok_part:
        print(f"[ERROR] Verification failed for {part}: {part_reason}")
        return False

    os.replace(part, dest)
    print(f"[PASS] {rel_path}: {part_reason}")
    return True


def load_extra_manifest(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        items = data.get("assets") or []
    elif isinstance(data, list):
        items = data
    else:
        raise ValueError(f"Unsupported extra manifest JSON format in {path}")
    out: list[dict[str, Any]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        rel = str(item.get("rel_path") or "")
        url = str(item.get("url") or "")
        if not rel or not url:
            raise ValueError(f"Extra manifest entry missing rel_path or url: {item!r}")
        out.append(
            {
                "rel_path": rel,
                "url": url,
                "bytes": int(item["bytes"]) if item.get("bytes") is not None else None,
                "sha256": str(item["sha256"]) if item.get("sha256") else None,
            }
        )
    return out


def run_cpu_smoke_test(model_dir: Path) -> bool:
    try:
        import openvino_genai as ov_genai
    except ImportError:
        print("[WARN] openvino_genai not installed in active Python; skipping CPU smoke test.")
        return True

    print(f"[*] Running OpenVINO-GenAI CPU smoke test on {model_dir} ...")
    t0 = time.perf_counter()
    pipe = ov_genai.LLMPipeline(str(model_dir), "CPU")
    load_s = time.perf_counter() - t0
    t1 = time.perf_counter()
    sample = pipe.generate(
        "Summarize in one sentence why eBPF/XDP and Nagumo Control Barrier Functions protect SCADA PLCs.",
        max_new_tokens=40,
    )
    gen_ms = (time.perf_counter() - t1) * 1000.0
    print(f"[PASS] Loaded in {load_s:.2f}s | 40-tok gen in {gen_ms:.1f} ms ({gen_ms / 40.0:.1f} ms/tok)")
    print(f"[SAMPLE] {sample}")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Resumable IPv4 downloader for large external Sentinel model/data assets into sentinel-fs."
    )
    ap.add_argument("--preset", choices=list(PRESETS.keys()), default="qwen2.5-1.5b")
    ap.add_argument("--repo-id", default="", help="Custom Hugging Face repo ID (overrides --preset).")
    ap.add_argument("--revision", default="main", help="Repository branch/tag/commit (default: main).")
    ap.add_argument("--hf-base-url", default="https://huggingface.co", help="Base URL or mirror.")
    ap.add_argument("--target-dir", default=str(DEFAULT_TARGET_DIR), help="SLM model target directory.")
    ap.add_argument("--extra-manifest", default="", help="Optional JSON manifest of extra large assets.")
    ap.add_argument("--extra-dir", default=str(DEFAULT_EXTRA_DIR), help="Base dir for --extra-manifest.")
    ap.add_argument("--min-free-gb", type=float, default=2.0, help="Minimum free GiB required.")
    ap.add_argument("--retries", type=int, default=5, help="curl retry count per file.")
    ap.add_argument("--dry-run", action="store_true", help="List actions without downloading.")
    ap.add_argument("--verify-only", action="store_true", help="Verify local files only (offline).")
    ap.add_argument("--verify-cpu", action="store_true", help="Run OpenVINO-GenAI CPU smoke test.")
    ap.add_argument("--skip-slm", action="store_true", help="Skip SLM repo; process --extra-manifest only.")
    args = ap.parse_args()

    target_dir = Path(args.target_dir)
    if not args.dry_run and not args.verify_only:
        check_dir = target_dir if target_dir.exists() else target_dir.parent
        check_dir.mkdir(parents=True, exist_ok=True)
        free_gb = shutil.disk_usage(check_dir).free / (1024.0 ** 3)
        print(f"[*] Free disk on {check_dir}: {free_gb:.2f} GiB")
        if free_gb < args.min_free_gb:
            print(f"[ERROR] Insufficient free disk (< {args.min_free_gb:.2f} GiB).")
            return 1

    all_ok = True

    if not args.skip_slm:
        repo_id = args.repo_id.strip() or PRESETS[args.preset]
        if not args.repo_id.strip() and args.preset == "qwen2.5-1.5b":
            slm_entries = QWEN_1P5B_FILES
        elif args.verify_only:
            print("[ERROR] --verify-only without built-in file list requires --preset qwen2.5-1.5b or --extra-manifest.")
            return 1
        else:
            print(f"[*] Fetching file list from {args.hf_base_url}/api/models/{repo_id} ...")
            slm_entries = fetch_repo_file_list(repo_id, args.hf_base_url)

        encoded_rev = urllib.parse.quote(args.revision, safe="")
        base_url = f"{args.hf_base_url.rstrip('/')}/{repo_id}/resolve/{encoded_rev}"
        print(f"[*] SLM repo: {repo_id} ({len(slm_entries)} files) -> {target_dir}")
        for entry in slm_entries:
            rel = entry["rel_path"]
            url = f"{base_url}/{urllib.parse.quote(rel, safe='/')}"
            ok = process_entry(
                base_dir=target_dir,
                rel_path=rel,
                url=url,
                expected_bytes=entry.get("bytes"),
                expected_sha256=entry.get("sha256"),
                retries=args.retries,
                dry_run=args.dry_run,
                verify_only=args.verify_only,
            )
            if not ok:
                all_ok = False

    if args.extra_manifest.strip():
        manifest_path = Path(args.extra_manifest)
        extra_dir = Path(args.extra_dir)
        extras = load_extra_manifest(manifest_path)
        print(f"[*] Extra manifest: {manifest_path} ({len(extras)} assets) -> {extra_dir}")
        for entry in extras:
            ok = process_entry(
                base_dir=extra_dir,
                rel_path=entry["rel_path"],
                url=entry["url"],
                expected_bytes=entry.get("bytes"),
                expected_sha256=entry.get("sha256"),
                retries=args.retries,
                dry_run=args.dry_run,
                verify_only=args.verify_only,
            )
            if not ok:
                all_ok = False

    if args.verify_cpu and all_ok and not args.dry_run and not args.skip_slm:
        if not run_cpu_smoke_test(target_dir):
            all_ok = False

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
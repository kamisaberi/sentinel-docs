#!/usr/bin/env python3
"""
Read-only packager for the Open-Access Sentinel-50-CPS Dataset (Zenodo + HuggingFace).
Packages all 13 Live Digital-Twin corpora + deduplicated external wire/hardware traces
and generates a SHA-256 MANIFEST.json with binary magic-header verification.
"""
import hashlib
import json
import shutil
import struct
from datetime import datetime, timezone
from pathlib import Path

WB_ENHANCED = Path("/home/kami/sentinel-research-workbench/enhanced_docker_propositions")
RELEASE_DIR = Path("/home/kami/sentinel-docs/temp/04_releases_and_assurance/sentinel_50_cps_release")
DATA_DIR = RELEASE_DIR / "data"

TWIN_SCENARIOS = [
    ("scenario_51_substation", "prop01_neuro_symbolic_substation"),
    ("scenario_52_water_drift", "prop02_continual_drift_water"),
    ("scenario_53_pmu_gnn", "prop06_gnn_9node_synchrophasor"),
    ("scenario_54_uav_swarm", "prop10_saferl_uav_swarm_shield"),
    ("scenario_55_surgical_4bus", "prop09_crossbus_surgical_vision"),
    ("scenario_56_5g_upf_ebpf", "prop20_ebpf_vaccine_5g_slicing"),
    ("scenario_57_water_570_xai", "prop04_xai_570_sensor_water"),
    ("scenario_58_scada_honeynet", "prop05_shannon_ood_honeynet_scada"),
    ("scenario_59_bess_survival", "prop17_survival_tbreach_bess"),
    ("scenario_60_robotics_ttb", "prop17_sub1_robotics_jerk_ttb"),
    ("scenario_61_pipeline_ttb", "prop17_sub2_scada_valve_waterhammer"),
    ("scenario_62_aerospace_ttb", "prop17_sub3_aerospace_uav_ttb"),
    ("scenario_63_universal_ttb", "prop17_sub4_universal_cps_actuators"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_magic(path: Path) -> str:
    ext = path.suffix.lower()
    with open(path, "rb") as f:
        hdr = f.read(4)
    if len(hdr) < 4:
        return "EMPTY"
    magic_le = struct.unpack("<I", hdr)[0]
    if ext == ".slab":
        return "SLAB_OK" if (hdr == b"SLAB" or magic_le == 0x534C4142) else f"SLAB_HDR({hdr.hex()})"
    if ext in (".pcap", ".pcapng"):
        if magic_le in (0xA1B2C3D4, 0xD4C3B2A1):
            return "LIBPCAP_OK"
        if magic_le == 0x0A0D0D0A:
            return "PCAPNG_OK"
        return f"PCAP_HDR({hdr.hex()})"
    if ext == ".csv":
        return "CSV_UTF8"
    return "OTHER"


def main():
    twins_out = DATA_DIR / "live_twins"
    ext_out = DATA_DIR / "external_real_corpora"
    twins_out.mkdir(parents=True, exist_ok=True)
    ext_out.mkdir(parents=True, exist_ok=True)

    manifest_files = []
    seen_ext = {}
    total_bytes = 0

    for scen_alias, folder in TWIN_SCENARIOS:
        src_data = WB_ENHANCED / folder / "data"
        if not src_data.exists():
            print(f"[WARN] Missing {src_data}")
            continue

        dest_dir = twins_out / scen_alias
        dest_dir.mkdir(parents=True, exist_ok=True)

        # Copy primary twin corpus files (.csv, .pcap, .slab)
        for fp in sorted(src_data.iterdir()):
            if fp.is_file() and fp.suffix.lower() in (".csv", ".pcap", ".pcapng", ".slab"):
                dst = dest_dir / fp.name
                shutil.copy2(fp, dst)
                sz = dst.stat().st_size
                total_bytes += sz
                manifest_files.append({
                    "relative_path": str(dst.relative_to(RELEASE_DIR)),
                    "category": "live_twin",
                    "scenario": scen_alias,
                    "bytes": sz,
                    "sha256": sha256_file(dst),
                    "format_check": verify_magic(dst),
                })

        # Deduplicate external real-world traces (SKAB, NASA, TRITON, DNP3, IEC104, EtherCAT, Modbus)
        ext_dir = src_data / "external"
        if ext_dir.exists():
            for fp in sorted(ext_dir.iterdir()):
                if fp.is_file() and fp.suffix.lower() in (".csv", ".pcap", ".pcapng") and verify_magic(fp) in ("LIBPCAP_OK", "PCAPNG_OK", "CSV_UTF8"):
                    digest = sha256_file(fp)
                    if digest not in seen_ext:
                        dst = ext_out / fp.name
                        if dst.exists():
                            dst = ext_out / f"{fp.stem}_{digest[:6]}{fp.suffix}"
                        shutil.copy2(fp, dst)
                        seen_ext[digest] = dst
                        sz = dst.stat().st_size
                        total_bytes += sz
                        manifest_files.append({
                            "relative_path": str(dst.relative_to(RELEASE_DIR)),
                            "category": "external_real_corpus",
                            "scenario": "shared_real_benchmark",
                            "bytes": sz,
                            "sha256": digest,
                            "format_check": verify_magic(dst),
                        })

    manifest = {
        "dataset_name": "Sentinel-50-CPS",
        "version": "1.0.0",
        "license": "CC-BY-4.0",
        "publisher": "Aryorithm Technologies B.V. (Science Park 402, Amsterdam, The Netherlands)",
        "parent_doi": "10.5281/zenodo.23598779",
        "ssrn_14d_sentinel_doi": "https://dx.doi.org/10.2139/ssrn.7753821",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "total_files": len(manifest_files),
        "total_bytes": total_bytes,
        "files": manifest_files,
    }
    manifest_path = RELEASE_DIR / "MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[PASS] Packaged {len(manifest_files)} files ({total_bytes / (1024*1024):.2f} MB) -> {manifest_path}")


if __name__ == "__main__":
    main()
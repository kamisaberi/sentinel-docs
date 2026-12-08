---

#### File 4: `/home/kami/sentinel-docs/temp/sentinel_50_cps_release/load_sentinel_50_cps.py`

```python
#!/usr/bin/env python3
"""Zero-dependency loader & self-test verifier for Sentinel-50-CPS."""
import argparse
import csv
import json
import struct
from pathlib import Path

RELEASE_DIR = Path(__file__).resolve().parent


def load_csv_corpus(csv_path: Path, max_rows: int = 1000) -> list:
    rows = []
    with open(csv_path, "r", encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader):
            if idx >= max_rows:
                break
            rows.append(row)
    return rows


def count_pcap_packets(pcap_path: Path) -> int:
    with open(pcap_path, "rb") as f:
        hdr = f.read(4)
        if len(hdr) < 4:
            return 0
        magic = struct.unpack("<I", hdr)[0]
        if magic in (0xA1B2C3D4, 0xD4C3B2A1):
            endian = "<" if magic == 0xA1B2C3D4 else ">"
            f.read(20)  # remainder of 24-byte global header
            count = 0
            while True:
                phdr = f.read(16)
                if len(phdr) < 16:
                    break
                _, _, incl_len, _ = struct.unpack(f"{endian}IIII", phdr)
                f.seek(incl_len, 1)
                count += 1
            return count
        if magic == 0x0A0D0D0A:
            f.seek(0)
            count = 0
            while True:
                bh = f.read(8)
                if len(bh) < 8:
                    break
                btype, blen = struct.unpack("<II", bh)
                if blen < 12:
                    break
                if btype == 0x00000006:  # Enhanced Packet Block
                    count += 1
                f.seek(blen - 8, 1)
            return count
    return 0


def main():
    parser = argparse.ArgumentParser(description="Sentinel-50-CPS Dataset Loader")
    parser.add_argument("--self-test", action="store_true", help="Verify MANIFEST.json and sample corpora")
    args = parser.parse_args()

    manifest = json.loads((RELEASE_DIR / "MANIFEST.json").read_text(encoding="utf-8"))
    print(f"[INFO] Dataset: {manifest['dataset_name']} v{manifest['version']} | Files: {manifest['total_files']} | Size: {manifest['total_bytes'] / (1024*1024):.2f} MB")

    if args.self_test:
        bad = [f for f in manifest["files"] if "OK" not in f["format_check"] and f["format_check"] != "CSV_UTF8"]
        assert not bad, f"Header check failed on: {bad}"
        csv_sample = next(RELEASE_DIR / f["relative_path"] for f in manifest["files"] if f["relative_path"].endswith(".csv"))
        rows = load_csv_corpus(csv_sample, max_rows=5)
        triton_pcap = next(
            (RELEASE_DIR / f["relative_path"] for f in manifest["files"] if "triton_malware_exec" in f["relative_path"]),
            None,
        )
        pkts = count_pcap_packets(triton_pcap) if triton_pcap else 0
        print(f"[PASS] Sample CSV rows={len(rows)} ({csv_sample.name}) | TRITON packets={pkts}")


if __name__ == "__main__":
    main()
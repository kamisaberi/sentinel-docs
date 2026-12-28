#!/usr/bin/env python3
# File: build_wasm_batch.py
# Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
# Compiles all 25 Rust #![no_std] Wasm3 dissectors (Roadmap §1B), packs & signs
# .spkg bundles, verifies signatures/preflight/1B tamper rejection, and writes
# track1_wasm_all25_ledger.json.

from __future__ import annotations

import hashlib
import json
import subprocess
import time
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track1_bytecode_spkg")
WASM_DIR = BASE / "wasm"
BUILD = BASE / "build"
DIST = BASE / "dist"
PRIV_KEY = Path("/home/kami/.sentinel/keys/developer_private.pem")
PUB_KEY = Path("/home/kami/.sentinel/keys/developer_public.pem")
ARTIFACT_BIN = Path("/usr/local/bin/sentinel-artifact")

MODBUS_VEC = bytes([0x00, 0x01, 0x00, 0x00, 0x00, 0x06, 0x01, 0x05, 0x00, 0x01, 0xFF, 0x00])
IEC104_VEC = bytes([0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x2D, 0x01, 0x06, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x01])
DNP3_VEC = bytes([0x05, 0x64, 0x0A, 0xC4, 0x01, 0x00, 0x02, 0x00, 0x00, 0x00, 0xC0, 0xC0, 0x05])
DEADBEEF_VEC = bytes([0xDE, 0xAD, 0xBE, 0xEF, 0x00, 0x00, 0x00, 0x00])

WASM_SPECS = [
    ("iec104_guard", "IEC_60870_5_104", 2404, IEC104_VEC),
    ("dnp3_crc_guard", "DNP3", 20000, DNP3_VEC),
    ("modbus_mbap_guard", "MODBUS_TCP", 502, MODBUS_VEC),
    ("opcua_binary_guard", "OPC_UA_BINARY", 4840, DEADBEEF_VEC),
    ("bacnet_bvll_guard", "BACNET_IP", 47808, DEADBEEF_VEC),
    ("profinet_dcp_guard", "PROFINET_DCP", 0, DEADBEEF_VEC),
    ("ethercat_lrw_guard", "ETHERCAT_L2", 0, DEADBEEF_VEC),
    ("goose_ber_guard", "IEC_61850_GOOSE", 0, DEADBEEF_VEC),
    ("knxnet_ip_guard", "KNXNET_IP", 3671, DEADBEEF_VEC),
    ("mqtt_sparkplugb_guard", "MQTT_SPARKPLUGB", 1883, DEADBEEF_VEC),
    ("ccsds_tm_tc_guard", "CCSDS_133_SPP", 50050, DEADBEEF_VEC),
    ("stanag_4586_guard", "NATO_STANAG_4586", 4586, DEADBEEF_VEC),
    ("mavlink_v2_sig_guard", "MAVLINK_V2", 14550, DEADBEEF_VEC),
    ("canfd_j1939_guard", "CAN_FD_J1939", 0, DEADBEEF_VEC),
    ("gtpu_ext_hdr_guard", "3GPP_GTPU", 2152, DEADBEEF_VEC),
    ("bgp_bmp_guard", "BGP_BMP", 179, DEADBEEF_VEC),
    ("ptp_v2_sync_guard", "IEEE_1588V2_PTP", 319, DEADBEEF_VEC),
    ("fix_itch_guard", "NASDAQ_ITCH_50", 9200, DEADBEEF_VEC),
    ("coap_dtls_guard", "COAP", 5683, DEADBEEF_VEC),
    ("lorawan_phy_guard", "LORAWAN_PHY", 1700, DEADBEEF_VEC),
    ("zigbee_zcl_guard", "ZIGBEE_ZCL", 0, DEADBEEF_VEC),
    ("gige_gvsp_guard", "GIGE_VISION_GVCP", 3956, DEADBEEF_VEC),
    ("rtsp_sdp_guard", "RTSP_SDP", 554, DEADBEEF_VEC),
    ("dicom_dimse_guard", "DICOM_DIMSE", 104, DEADBEEF_VEC),
    ("hl7_mllp_guard", "HL7_MLLP", 2575, DEADBEEF_VEC),
]


def sha256_of(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(cmd: list[str]) -> tuple[int, str, float]:
    t0 = time.perf_counter()
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    ms = (time.perf_counter() - t0) * 1000.0
    return res.returncode, (res.stdout + "\n" + res.stderr).strip(), ms


def main() -> int:
    BUILD.mkdir(parents=True, exist_ok=True)
    DIST.mkdir(parents=True, exist_ok=True)
    results = []
    passed = 0
    failed = 0

    for name, proto, port, vec in WASM_SPECS:
        src = WASM_DIR / f"{name}.rs"
        out_wasm = BUILD / f"{name}.wasm"
        rec = {
            "id": f"org.aryorithm.wasm.{name}",
            "name": name,
            "kind": "hot_rule",
            "tier": 1,
            "target_protocol": proto,
        }
        rc, out, comp_ms = run_cmd([
            "rustc", "--edition", "2021", "--target", "wasm32-unknown-unknown",
            "--crate-type", "cdylib", "-C", "opt-level=s", "-C", "panic=abort",
            "-o", str(out_wasm), str(src),
        ])
        rec["compile_rc"] = rc
        rec["compile_ms"] = round(comp_ms, 2)
        if rc != 0:
            rec["error"] = out
            results.append(rec)
            failed += 1
            print(f"[FAIL] compile {name}:\n{out}")
            continue

        rec["wasm_bytes"] = out_wasm.stat().st_size
        rec["has_dissect_export"] = b"sentinel_dissect" in out_wasm.read_bytes()
        rec["payload_sha256"] = sha256_of(out_wasm)

        manifest = {
            "id": rec["id"],
            "name": name,
            "version": "1.0.0",
            "kind": "hot_rule",
            "tier": 1,
            "author": "Kamran Saberifard",
            "affiliation": "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
            "target_protocol": proto,
            "default_port": port,
            "sla_budget_ns": 50000,
            "sha256": rec["payload_sha256"],
            "abi_verdict_drop": 3,
            "created_utc": "2026-12-26T00:00:00Z",
        }
        mpath = BUILD / f"{name}.manifest.json"
        mpath.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        tpath = BUILD / f"{name}.testvec.bin"
        tpath.write_bytes(vec)

        spkg_path = DIST / f"{name}.spkg"
        rc_pack, out_pack, pack_ms = run_cmd([
            str(ARTIFACT_BIN), "pack-raw",
            str(PRIV_KEY), "1", str(mpath), str(out_wasm), str(src), str(tpath), str(spkg_path),
        ])
        rec["pack_rc"] = rc_pack
        rec["pack_ms"] = round(pack_ms, 2)
        if rc_pack != 0:
            rec["error"] = out_pack
            results.append(rec)
            failed += 1
            print(f"[FAIL] pack {name}:\n{out_pack}")
            continue

        rec["spkg_bytes"] = spkg_path.stat().st_size
        rec["spkg_sha256"] = sha256_of(spkg_path)

        rc_ver, _, ver_ms = run_cmd([str(ARTIFACT_BIN), "verify", str(PUB_KEY), str(spkg_path)])
        rc_tst, _, _ = run_cmd([str(ARTIFACT_BIN), "test", str(spkg_path)])
        rec["verify_ms"] = round(ver_ms, 2)

        tampered = BUILD / f"{name}.tampered.spkg"
        raw = bytearray(spkg_path.read_bytes())
        raw[len(raw) // 2] ^= 0xFF
        tampered.write_bytes(raw)
        rc_tmp, _, _ = run_cmd([str(ARTIFACT_BIN), "verify", str(PUB_KEY), str(tampered)])
        tampered.unlink()
        rec["tamper_rejected"] = (rc_tmp != 0)

        ok = rec["has_dissect_export"] and (rc_ver == 0) and (rc_tst == 0) and rec["tamper_rejected"]
        rec["status"] = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
            print(
                f"[PASS] {name:24s} | wasm={rec['wasm_bytes']:3d} B | spkg={rec['spkg_bytes']:4d} B | "
                f"comp={rec['compile_ms']:6.2f} ms | ver={rec['verify_ms']:4.2f} ms"
            )
        else:
            failed += 1
            print(f"[FAIL] {name}: ver={rc_ver} tst={rc_tst} tamper={rec['tamper_rejected']}")
        results.append(rec)

    ledger = {
        "batch": "track1_wasm_all_25",
        "date_utc": "2026-12-27",
        "passed": passed,
        "failed": failed,
        "artifacts": results,
    }
    lp = BASE / "track1_wasm_all25_ledger.json"
    lp.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    print(f"\n[SUMMARY] WASM PASS={passed}/25 FAIL={failed} | ledger={lp}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
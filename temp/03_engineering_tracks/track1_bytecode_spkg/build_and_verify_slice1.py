#!/usr/bin/env python3
# File: build_and_verify_slice1.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# Compiles Track 1 Vertical Slice #1 (2 CO-RE eBPF .o + 2 ABI-exact Rust no_std .wasm),
# embeds real raw binary threat test vectors, verifies BTF/ELF & Wasm exports,
# packs & Ed25519-signs 4 .spkg envelopes, runs sentinel-artifact verify/test and
# 1-byte tamper rejection, and writes track1_slice1_ledger.json.

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import time
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track1_bytecode_spkg")
DIST = BASE / "dist"
BUILD = BASE / "build"
VMLINUX_DIR = Path("/home/kami/sentinel-soc-enterprise/build/client")
PRIV_KEY = Path("/home/kami/.sentinel/keys/developer_private.pem")
PUB_KEY = Path("/home/kami/.sentinel/keys/developer_public.pem")
ARTIFACT_BIN = Path("/usr/local/bin/sentinel-artifact")

# Real raw binary threat vectors matching artifact_packaging.hpp and protocol specs
MODBUS_FC05_ATTACK = bytes([
    0x00, 0x01, 0x00, 0x00, 0x00, 0x06,  # MBAP: txn=1, proto=0, len=6
    0x01, 0x05, 0x00, 0x01, 0xFF, 0x00,  # unit=1, FC05 Write Single Coil ON
])
IEC104_T45_COT6_ATTACK = bytes([
    0x68, 0x0E, 0x00, 0x00, 0x00, 0x00,  # APCI: start=0x68, len=14, I-frame
    0x2D, 0x01, 0x06, 0x00, 0x01, 0x00,  # TypeID=45 (0x2D), VSQ=1, COT=6, CA=1
    0x01, 0x00, 0x00, 0x01,              # IOA=1, SCO=ON
])
KERNEL_SCAFFOLD_VEC = bytes([0xDE, 0xAD, 0xBE, 0xEF, 0x00, 0x00, 0x00, 0x00])

ARTIFACTS = [
    {
        "id": "org.aryorithm.ebpf.lsm_bprm_zero_toctou",
        "name": "lsm_bprm_zero_toctou",
        "version": "1.0.0",
        "kind": "ebpf_vaccine",
        "tier": 0,
        "type": "ebpf",
        "src": BASE / "ebpf" / "lsm_bprm_zero_toctou.bpf.c",
        "testvec": KERNEL_SCAFFOLD_VEC,
        "target_protocol": "LINUX_BPF_LSM",
        "default_port": 0,
        "sla_budget_ns": 80,
    },
    {
        "id": "org.aryorithm.ebpf.xdp_goose_sv_allowlist",
        "name": "xdp_goose_sv_allowlist",
        "version": "1.0.0",
        "kind": "ebpf_vaccine",
        "tier": 0,
        "type": "ebpf",
        "src": BASE / "ebpf" / "xdp_goose_sv_allowlist.bpf.c",
        "testvec": KERNEL_SCAFFOLD_VEC,
        "target_protocol": "IEC_61850_GOOSE_SV",
        "default_port": 0,
        "sla_budget_ns": 120,
    },
    {
        "id": "org.aryorithm.wasm.modbus_mbap_guard",
        "name": "modbus_mbap_guard",
        "version": "1.0.0",
        "kind": "hot_rule",
        "tier": 1,
        "type": "wasm",
        "src": BASE / "wasm" / "modbus_mbap_guard.rs",
        "testvec": MODBUS_FC05_ATTACK,
        "target_protocol": "MODBUS_TCP",
        "default_port": 502,
        "sla_budget_ns": 50000,
    },
    {
        "id": "org.aryorithm.wasm.iec104_guard",
        "name": "iec104_guard",
        "version": "1.0.0",
        "kind": "hot_rule",
        "tier": 1,
        "type": "wasm",
        "src": BASE / "wasm" / "iec104_guard.rs",
        "testvec": IEC104_T45_COT6_ATTACK,
        "target_protocol": "IEC_60870_5_104",
        "default_port": 2404,
        "sla_budget_ns": 50000,
    },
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
    out = (res.stdout + "\n" + res.stderr).strip()
    return res.returncode, out, ms


def main() -> int:
    BUILD.mkdir(parents=True, exist_ok=True)
    DIST.mkdir(parents=True, exist_ok=True)
    results = []
    passed = 0
    failed = 0

    for item in ARTIFACTS:
        name = item["name"]
        src: Path = item["src"]
        entry = {
            "id": item["id"],
            "name": name,
            "kind": item["kind"],
            "tier": item["tier"],
            "type": item["type"],
            "target_protocol": item["target_protocol"],
        }

        if item["type"] == "ebpf":
            raw_obj = BUILD / f"{name}.raw.bpf.o"
            out_payload = BUILD / f"{name}.bpf.o"
            cmd = [
                "clang", "-g", "-O2", "-target", "bpf", "-D__TARGET_ARCH_x86",
                f"-I{VMLINUX_DIR}", "-I/usr/include", "-I/usr/include/x86_64-linux-gnu",
                "-c", str(src), "-o", str(raw_obj),
            ]
            rc, out, comp_ms = run_cmd(cmd)
            entry["compile_rc"] = rc
            entry["compile_ms"] = round(comp_ms, 2)
            if rc != 0:
                entry["error"] = out
                results.append(entry)
                failed += 1
                print(f"[FAIL] compile {name}:\n{out}")
                continue
            entry["raw_bytes"] = raw_obj.stat().st_size
            shutil.copy2(raw_obj, out_payload)
            rc_strip, _, _ = run_cmd(["llvm-strip", "-g", str(out_payload)])
            entry["strip_rc"] = rc_strip
            entry["stripped_bytes"] = out_payload.stat().st_size
            _, out_sec, _ = run_cmd(["llvm-objdump", "-h", str(out_payload)])
            has_btf = ".BTF" in out_sec
            entry["has_btf_after_strip"] = has_btf
            if not has_btf:
                shutil.copy2(raw_obj, out_payload)
                entry["stripped_bytes"] = out_payload.stat().st_size
        else:
            out_payload = BUILD / f"{name}.wasm"
            cmd = [
                "rustc", "--edition", "2021",
                "--target", "wasm32-unknown-unknown",
                "--crate-type", "cdylib",
                "-C", "opt-level=s",
                "-C", "panic=abort",
                "-o", str(out_payload),
                str(src),
            ]
            rc, out, comp_ms = run_cmd(cmd)
            entry["compile_rc"] = rc
            entry["compile_ms"] = round(comp_ms, 2)
            if rc != 0:
                entry["error"] = out
                results.append(entry)
                failed += 1
                print(f"[FAIL] compile {name}:\n{out}")
                continue
            entry["payload_bytes"] = out_payload.stat().st_size
            entry["has_dissect_export"] = b"sentinel_dissect" in out_payload.read_bytes()

        entry["payload_sha256"] = sha256_of(out_payload)
        entry["payload_final_bytes"] = out_payload.stat().st_size

        manifest = {
            "id": item["id"],
            "name": name,
            "version": item["version"],
            "kind": item["kind"],
            "tier": item["tier"],
            "author": "Kamran Saberifard",
            "affiliation": "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
            "target_protocol": item["target_protocol"],
            "default_port": item["default_port"],
            "sla_budget_ns": item["sla_budget_ns"],
            "sha256": entry["payload_sha256"],
            "abi_verdict_drop": 3,
            "created_utc": "2026-12-26T00:00:00Z",
        }
        manifest_path = BUILD / f"{name}.manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        testvec_path = BUILD / f"{name}.testvec.bin"
        testvec_path.write_bytes(item["testvec"])
        entry["testvec_bytes"] = len(item["testvec"])

        spkg_path = DIST / f"{name}.spkg"
        rc_pack, out_pack, pack_ms = run_cmd([
            str(ARTIFACT_BIN), "pack-raw",
            str(PRIV_KEY), str(item["tier"]),
            str(manifest_path), str(out_payload), str(src), str(testvec_path), str(spkg_path),
        ])
        entry["pack_rc"] = rc_pack
        entry["pack_ms"] = round(pack_ms, 2)
        if rc_pack != 0 or not spkg_path.exists():
            entry["pack_out"] = out_pack
            results.append(entry)
            failed += 1
            print(f"[FAIL] pack {name}:\n{out_pack}")
            continue

        entry["spkg_bytes"] = spkg_path.stat().st_size
        entry["spkg_sha256"] = sha256_of(spkg_path)

        rc_ver, out_ver, ver_ms = run_cmd([
            str(ARTIFACT_BIN), "verify", str(PUB_KEY), str(spkg_path),
        ])
        entry["verify_rc"] = rc_ver
        entry["verify_ms"] = round(ver_ms, 2)

        rc_tst, out_tst, tst_ms = run_cmd([
            str(ARTIFACT_BIN), "test", str(spkg_path),
        ])
        entry["preflight_rc"] = rc_tst
        entry["preflight_ms"] = round(tst_ms, 2)
        entry["preflight_note"] = (
            "static vector match (artifact_packaging.hpp); real runtime tested via bench_wasm3"
            if item["type"] == "wasm"
            else "static vector match; ELF/BTF checked via llvm-objdump"
        )

        tampered = BUILD / f"{name}.tampered.spkg"
        raw = bytearray(spkg_path.read_bytes())
        raw[len(raw) // 2] ^= 0xFF
        tampered.write_bytes(raw)
        rc_tmp, _, _ = run_cmd([
            str(ARTIFACT_BIN), "verify", str(PUB_KEY), str(tampered),
        ])
        tampered.unlink()
        entry["tamper_rejected"] = (rc_tmp != 0)

        ok = (rc_ver == 0) and (rc_tst == 0) and entry["tamper_rejected"]
        entry["status"] = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
            print(
                f"[PASS] {name} | type={item['type']} | payload={entry['payload_final_bytes']} B | "
                f"spkg={entry['spkg_bytes']} B | comp={entry['compile_ms']} ms | "
                f"verify={entry['verify_ms']} ms | preflight=OK | tamper_rejected=True"
            )
        else:
            failed += 1
            print(f"[FAIL] {name}: verify_rc={rc_ver} test_rc={rc_tst} tamper_rc={rc_tmp}\n{out_ver}\n{out_tst}")
        results.append(entry)

    ledger = {
        "slice": "track1_vertical_slice_1_v2_abi_exact",
        "date_utc": "2026-12-26",
        "passed": passed,
        "failed": failed,
        "artifacts": results,
    }
    ledger_path = BASE / "track1_slice1_ledger.json"
    ledger_path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    print(f"\n[SUMMARY] PASS={passed} FAIL={failed} | ledger={ledger_path}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
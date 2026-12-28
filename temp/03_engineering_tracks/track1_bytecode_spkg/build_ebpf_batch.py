#!/usr/bin/env python3
# File: build_ebpf_batch.py
# Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
# Compiles all 12 CO-RE eBPF .bpf.c vaccines (Roadmap §1A), preserves .BTF/.BTF.ext,
# packs & Ed25519-signs .spkg bundles, verifies signatures/preflight/1B tamper rejection,
# and records track1_ebpf_all12_ledger.json.

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import time
from pathlib import Path

BASE = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track1_bytecode_spkg")
EBPF_DIR = BASE / "ebpf"
BUILD = BASE / "build"
DIST = BASE / "dist"
VMLINUX_DIR = Path("/home/kami/sentinel-soc-enterprise/build/client")
PRIV_KEY = Path("/home/kami/.sentinel/keys/developer_private.pem")
PUB_KEY = Path("/home/kami/.sentinel/keys/developer_public.pem")
ARTIFACT_BIN = Path("/usr/local/bin/sentinel-artifact")

KERNEL_TESTVEC = bytes([0xDE, 0xAD, 0xBE, 0xEF, 0x00, 0x00, 0x00, 0x00])

EBPF_SPECS = [
    ("lsm_bprm_zero_toctou", "LINUX_BPF_LSM", 0, 80),
    ("lsm_file_open_canary", "LINUX_BPF_LSM", 0, 90),
    ("cgroup_sock_addr_imds_block", "CGROUP_CONNECT_SSRF", 0, 60),
    ("cgroup_egress_tor_socks_drop", "CGROUP_SKB_TOR_SOCKS", 9050, 90),
    ("tc_ingress_ddos_policer", "LINUX_TC_SYN_POLICER", 0, 110),
    ("xdp_cpumap_rss_pinner", "LINUX_XDP_CPUMAP_P01", 0, 70),
    ("xdp_goose_sv_allowlist", "IEC_61850_GOOSE_SV", 0, 120),
    ("xdp_ethercat_wkc_guard", "ETHERCAT_L2_0x88A4", 0, 110),
    ("xdp_gtpu_teid_slice_guard", "3GPP_GTPU_TEID", 2152, 130),
    ("xdp_ptp_grandmaster_pin", "IEEE_1588V2_PTP", 319, 100),
    ("xdp_quic_amplification_guard", "QUIC_HTTP3_INITIAL", 443, 120),
    ("tracepoint_live_sbom_exec", "LINUX_TRACEPOINT_SBOM", 0, 150),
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

    for name, proto, port, sla_ns in EBPF_SPECS:
        src = EBPF_DIR / f"{name}.bpf.c"
        raw_obj = BUILD / f"{name}.raw.bpf.o"
        out_obj = BUILD / f"{name}.bpf.o"
        rec = {
            "id": f"org.aryorithm.ebpf.{name}",
            "name": name,
            "kind": "ebpf_vaccine",
            "tier": 0,
            "target_protocol": proto,
        }

        rc, out, comp_ms = run_cmd([
            "clang", "-g", "-O2", "-target", "bpf", "-D__TARGET_ARCH_x86",
            f"-I{VMLINUX_DIR}", "-I/usr/include", "-I/usr/include/x86_64-linux-gnu",
            "-c", str(src), "-o", str(raw_obj),
        ])
        rec["compile_rc"] = rc
        rec["compile_ms"] = round(comp_ms, 2)
        if rc != 0:
            rec["error"] = out
            results.append(rec)
            failed += 1
            print(f"[FAIL] compile {name}:\n{out}")
            continue

        rec["raw_bytes"] = raw_obj.stat().st_size
        shutil.copy2(raw_obj, out_obj)
        run_cmd(["llvm-strip", "-g", str(out_obj)])
        _, sec_out, _ = run_cmd(["llvm-objdump", "-h", str(out_obj)])
        has_btf = (".BTF" in sec_out) and (".BTF.ext" in sec_out)
        if not has_btf:
            shutil.copy2(raw_obj, out_obj)
            _, sec_out, _ = run_cmd(["llvm-objdump", "-h", str(out_obj)])
            has_btf = ".BTF" in sec_out
        rec["has_btf"] = has_btf
        rec["stripped_bytes"] = out_obj.stat().st_size
        rec["payload_sha256"] = sha256_of(out_obj)

        manifest = {
            "id": rec["id"],
            "name": name,
            "version": "1.0.0",
            "kind": "ebpf_vaccine",
            "tier": 0,
            "author": "Kamran Saberifard",
            "affiliation": "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
            "target_protocol": proto,
            "default_port": port,
            "sla_budget_ns": sla_ns,
            "sha256": rec["payload_sha256"],
            "has_btf": has_btf,
            "created_utc": "2026-12-26T00:00:00Z",
        }
        mpath = BUILD / f"{name}.manifest.json"
        mpath.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        tpath = BUILD / f"{name}.testvec.bin"
        tpath.write_bytes(KERNEL_TESTVEC)

        spkg_path = DIST / f"{name}.spkg"
        rc_pack, out_pack, pack_ms = run_cmd([
            str(ARTIFACT_BIN), "pack-raw",
            str(PRIV_KEY), "0", str(mpath), str(out_obj), str(src), str(tpath), str(spkg_path),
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

        ok = has_btf and (rc_ver == 0) and (rc_tst == 0) and rec["tamper_rejected"]
        rec["status"] = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
            print(
                f"[PASS] {name:30s} | obj={rec['stripped_bytes']:5d} B | spkg={rec['spkg_bytes']:5d} B | "
                f"BTF={has_btf} | comp={rec['compile_ms']:6.2f} ms | ver={rec['verify_ms']:4.2f} ms"
            )
        else:
            failed += 1
            print(f"[FAIL] {name}: btf={has_btf} ver={rc_ver} tst={rc_tst} tamper={rec['tamper_rejected']}")
        results.append(rec)

    ledger = {
        "batch": "track1_ebpf_all_12",
        "date_utc": "2026-12-26",
        "passed": passed,
        "failed": failed,
        "artifacts": results,
    }
    lp = BASE / "track1_ebpf_all12_ledger.json"
    lp.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    print(f"\n[SUMMARY] eBPF PASS={passed}/12 FAIL={failed} | ledger={lp}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
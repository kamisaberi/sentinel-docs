#!/usr/bin/env python3
# File: stage3_and_4_kernel_and_world.py
# Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
# Runs Stage 3 (live Linux 7.0 bpftool kernel eBPF verifier across all 12 CO-RE .bpf.o)
# and Stage 4 (same-machine Suricata 8.0.3, Zeek 9.0.2, and nftables benchmarks).

from __future__ import annotations

import json
import re
import shutil
import struct
import subprocess
import time
from pathlib import Path

TRACK1 = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track1_bytecode_spkg")
DOSSIER = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers/industrial_dossier")
PRIOR_KERNEL = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_kernel_ebpf_benchmark_papers/industrial_dossier/kernel_master_scores.json")

EBPF_NAMES = [
    "lsm_bprm_zero_toctou",
    "lsm_file_open_canary",
    "cgroup_sock_addr_imds_block",
    "cgroup_egress_tor_socks_drop",
    "tc_ingress_ddos_policer",
    "xdp_cpumap_rss_pinner",
    "xdp_goose_sv_allowlist",
    "xdp_ethercat_wkc_guard",
    "xdp_gtpu_teid_slice_guard",
    "xdp_ptp_grandmaster_pin",
    "xdp_quic_amplification_guard",
    "tracepoint_live_sbom_exec",
]


def ipv4_csum(hdr: bytes) -> int:
    s = 0
    for i in range(0, len(hdr), 2):
        w = (hdr[i] << 8) + hdr[i + 1]
        s += w
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF


def eth_ipv4_udp(src_ip: bytes, dst_ip: bytes, sport: int, dport: int, payload: bytes) -> bytes:
    eth = bytes.fromhex("00112233445566778899aabb0800")
    udp_len = 8 + len(payload)
    ip_tot = 20 + udp_len
    ip_no_csum = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_tot, 1, 0, 64, 17, 0, src_ip, dst_ip)
    cs = ipv4_csum(ip_no_csum)
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_tot, 1, 0, 64, 17, cs, src_ip, dst_ip)
    udp = struct.pack("!HHHH", sport, dport, udp_len, 0)
    return eth + ip + udp + payload


def eth_ipv4_tcp(src_ip: bytes, dst_ip: bytes, sport: int, dport: int, seq: int, payload: bytes) -> bytes:
    eth = bytes.fromhex("00112233445566778899aabb0800")
    tcp_len = 20 + len(payload)
    ip_tot = 20 + tcp_len
    ip_no_csum = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_tot, 1, 0, 64, 6, 0, src_ip, dst_ip)
    cs = ipv4_csum(ip_no_csum)
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_tot, 1, 0, 64, 6, cs, src_ip, dst_ip)
    tcp = struct.pack("!HHIIHHHH", sport, dport, seq, 1, (5 << 12) | 0x18, 65535, 0, 0)
    return eth + ip + tcp + payload


def write_mixed_10k_pcap(pcap_path: Path) -> dict:
    s_ip = bytes([10, 240, 105, 141])
    d_ip = bytes([10, 240, 105, 101])
    modbus_benign = bytes([0x00, 0x01, 0x00, 0x00, 0x00, 0x06, 0x01, 0x03, 0x00, 0x00, 0x00, 0x02])
    modbus_attack = bytes([0x00, 0x02, 0x00, 0x00, 0x00, 0x06, 0x01, 0x05, 0x00, 0x01, 0xFF, 0x00])
    iec_benign = bytes([0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x01, 0x01, 0x03, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x01])
    iec_attack = bytes([0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x2D, 0x01, 0x06, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x01])
    gtpu_payload = bytes([0x30, 0xFF, 0x00, 0x08, 0x00, 0x00, 0x10, 0x01, 0x00, 0x00, 0x00, 0x00])

    pkts = []
    for i in range(5000):
        p = modbus_attack if (i % 10 == 0) else modbus_benign
        pkts.append(eth_ipv4_tcp(s_ip, d_ip, 40000 + (i % 100), 502, i + 1, p))
    for i in range(3000):
        p = iec_attack if (i % 10 == 0) else iec_benign
        pkts.append(eth_ipv4_tcp(s_ip, d_ip, 41000 + (i % 100), 2404, i + 1, p))
    for i in range(2000):
        pkts.append(eth_ipv4_udp(s_ip, d_ip, 2152, 2152, gtpu_payload))

    with pcap_path.open("wb") as fh:
        fh.write(struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
        for idx, pkt in enumerate(pkts):
            fh.write(struct.pack("<IIII", 1798359200 + (idx // 1000), (idx % 1000) * 1000, len(pkt), len(pkt)))
            fh.write(pkt)

    return {
        "path": str(pcap_path),
        "bytes": pcap_path.stat().st_size,
        "total_packets": len(pkts),
        "modbus_packets": 5000,
        "iec104_packets": 3000,
        "gtpu_packets": 2000,
    }


def run_stage3_bpftool() -> dict:
    rows = []
    passed = 0
    for name in EBPF_NAMES:
        obj = TRACK1 / "build" / f"{name}.bpf.o"
        pin_dir = f"/sys/fs/bpf/sentinel_verif_{name}"
        subprocess.run(["sudo", "rm", "-rf", pin_dir], capture_output=True, check=False)

        t0 = time.perf_counter()
        res = subprocess.run(
            ["sudo", "bpftool", "prog", "loadall", str(obj), pin_dir],
            capture_output=True, text=True, check=False,
        )
        load_ms = (time.perf_counter() - t0) * 1000.0

        xlated = 0
        jited = 0
        progs_found = []
        if res.returncode == 0:
            ls_pin = subprocess.run(["sudo", "ls", "-1", pin_dir], capture_output=True, text=True, check=False)
            for pf in ls_pin.stdout.splitlines():
                pf = pf.strip()
                if not pf:
                    continue
                sh = subprocess.run(["sudo", "bpftool", "-j", "prog", "show", "pinned", f"{pin_dir}/{pf}"],
                                    capture_output=True, text=True, check=False)
                if sh.returncode == 0 and sh.stdout.strip():
                    try:
                        meta = json.loads(sh.stdout)
                        xlated += int(meta.get("bytes_xlated", 0))
                        jited += int(meta.get("bytes_jited", 0))
                        progs_found.append({
                            "pin": pf,
                            "type": meta.get("type"),
                            "xlated_bytes": meta.get("bytes_xlated", 0),
                            "jited_bytes": meta.get("bytes_jited", 0),
                        })
                    except Exception:
                        pass
            passed += 1
            print(f"[BPF-VERIFIER PASS] {name:30s} | load={load_ms:6.2f} ms | xlated={xlated:4d} B | jited={jited:4d} B")
        else:
            err = (res.stdout + " " + res.stderr).strip().splitlines()[:3]
            print(f"[BPF-VERIFIER FAIL] {name:30s} | rc={res.returncode} | {' | '.join(err)}")

        subprocess.run(["sudo", "rm", "-rf", pin_dir], capture_output=True, check=False)
        rows.append({
            "name": name,
            "verifier_passed": res.returncode == 0,
            "load_ms": round(load_ms, 2),
            "xlated_bytes": xlated,
            "jited_bytes": jited,
            "programs": progs_found,
            "stderr_tail": (res.stderr or "").strip()[-400:] if res.returncode != 0 else "",
        })

    return {"passed": passed, "total": len(EBPF_NAMES), "objects": rows}


def run_timed_with_rss(cmd: list[str]) -> dict:
    time_bin = "/usr/bin/time" if Path("/usr/bin/time").exists() else None
    run_cmd = [time_bin, "-v"] + cmd if time_bin else cmd
    t0 = time.perf_counter()
    res = subprocess.run(run_cmd, capture_output=True, text=True, check=False)
    ms = (time.perf_counter() - t0) * 1000.0
    rss_kb = 0
    if time_bin:
        m = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", res.stderr or "")
        if m:
            rss_kb = int(m.group(1))
    return {"rc": res.returncode, "wall_ms": round(ms, 2), "max_rss_kb": rss_kb, "stdout": res.stdout, "stderr": res.stderr}


def run_stage4_world(pcap_info: dict) -> dict:
    pcap = pcap_info["path"]
    npkts = pcap_info["total_packets"]

    # 1) Suricata 8.0.3 offline PCAP
    suri_dir = Path("/tmp/suri_bench_out")
    shutil.rmtree(suri_dir, ignore_errors=True)
    suri_dir.mkdir(parents=True, exist_ok=True)
    suri = run_timed_with_rss(["suricata", "-r", pcap, "-l", str(suri_dir)])
    suri_us_pkt = round((suri["wall_ms"] * 1000.0) / npkts, 3) if suri["rc"] == 0 else None
    print(f"[SURICATA 8.0.3] rc={suri['rc']} | wall={suri['wall_ms']} ms | us/pkt={suri_us_pkt} | max_rss_kb={suri['max_rss_kb']}")

    # 2) Zeek 9.0.2 (Docker zeek/zeek:latest)
    zeek_out = Path("/tmp/zeek_bench_out")
    shutil.rmtree(zeek_out, ignore_errors=True)
    zeek_out.mkdir(parents=True, exist_ok=True)
    zeek_cmd = [
        "docker", "run", "--rm",
        "-v", f"{pcap}:/work/in.pcap:ro",
        "-v", f"{zeek_out}:/work/out",
        "-w", "/work/out",
        "zeek/zeek:latest",
        "sh", "-c",
        "t0=$(date +%s%N); zeek -Cr /work/in.pcap; rc=$?; t1=$(date +%s%N); echo ZEEK_INNER_MS=$(( (t1 - t0) / 1000000 )); exit $rc",
    ]
    zeek = run_timed_with_rss(zeek_cmd)
    inner_ms = None
    m_z = re.search(r"ZEEK_INNER_MS=(\d+)", zeek["stdout"])
    if m_z:
        inner_ms = int(m_z.group(1))
    zeek_us_pkt = round((inner_ms * 1000.0) / npkts, 3) if inner_ms is not None else None
    print(f"[ZEEK 9.0.2]     rc={zeek['rc']} | docker_wall={zeek['wall_ms']} ms | inner={inner_ms} ms | us/pkt={zeek_us_pkt}")

    # 3) nftables atomic 100-IP ruleset apply & flush latency
    nft_file = Path("/tmp/sentinel_nft_bench.nft")
    lines = ["add table inet sentinel_bench", "add chain inet sentinel_bench input { type filter hook input priority 0 ; }"]
    for i in range(100):
        lines.append(f"add rule inet sentinel_bench input ip saddr 198.51.100.{i} drop")
    nft_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    t0 = time.perf_counter()
    nft_res = subprocess.run(["sudo", "nft", "-f", str(nft_file)], capture_output=True, text=True, check=False)
    nft_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    subprocess.run(["sudo", "nft", "delete", "table", "inet", "sentinel_bench"], capture_output=True, check=False)
    print(f"[NFTABLES 100R]  rc={nft_res.returncode} | atomic_load={nft_ms} ms")

    prior_ref = {}
    if PRIOR_KERNEL.exists():
        pk = json.loads(PRIOR_KERNEL.read_text(encoding="utf-8"))
        prior_ref = {
            "source_ledger": str(PRIOR_KERNEL),
            "stage1_xdp_vs_suricata": pk.get("stage1_xdp", {}),
            "stage2_wx_race": pk.get("stage2_wx", {}),
        }

    return {
        "pcap": pcap_info,
        "suricata_8_0_3": {
            "rc": suri["rc"],
            "wall_ms": suri["wall_ms"],
            "us_per_packet_incl_init": suri_us_pkt,
            "max_rss_kb": suri["max_rss_kb"],
        },
        "zeek_9_0_2": {
            "rc": zeek["rc"],
            "docker_wall_ms": zeek["wall_ms"],
            "inner_process_ms": inner_ms,
            "us_per_packet_incl_init": zeek_us_pkt,
        },
        "nftables_100_rules": {
            "rc": nft_res.returncode,
            "atomic_apply_ms": nft_ms,
        },
        "prior_same_machine_kernel_baselines": prior_ref,
    }


def main() -> int:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    subprocess.run(["sudo", "-v"], check=False)

    print("=== STAGE 3: LIVE LINUX 7.0 KERNEL BPF VERIFIER (bpftool prog loadall) ===")
    s3 = run_stage3_bpftool()
    (DOSSIER / "stage3_kernel_ebpf_verifier.json").write_text(json.dumps(s3, indent=2) + "\n", encoding="utf-8")

    print("\n=== STAGE 4: SAME-MACHINE EXTERNAL WORLD BENCHMARKS (10K PCAP + NFTABLES) ===")
    pcap_info = write_mixed_10k_pcap(Path("/tmp/spkg_world_10k.pcap"))
    s4 = run_stage4_world(pcap_info)
    (DOSSIER / "stage4_external_world_benchmarks.json").write_text(json.dumps(s4, indent=2) + "\n", encoding="utf-8")

    print(f"\n[SUMMARY] Verifier PASS={s3['passed']}/{s3['total']} | JSONs written to {DOSSIER}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
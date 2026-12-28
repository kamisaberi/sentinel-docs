#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/run_paper_c_extended.py
# Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER C EXTENDED BENCHMARKS:
#   Stage 5: 10,000-packet mixed valid+malformed PCAP head-to-head comparing:
#            - All 5 production -O3 .so plugins (via dlopen, 100 loops = 1M calls)
#            - TShark 4.6.4 (stdin, peak RSS via /usr/bin/time -v)
#            - Suricata 8.0.3 RELEASE (peak RSS, EVE events, alerts)
#            - Zeek 9.0.2 (Docker zeek/zeek:latest if available)
#   Stage 6: Protocol-dictionary-guided vs undirected libFuzzer (20s/guard)
# ==============================================================================

from __future__ import annotations

import hashlib
import json
import re
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

ROOT = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer")
BUILD_FUZZ = ROOT / "build"
BUILD_O3 = ROOT / "bench_10k" / "build"
JSON_OUT = ROOT / "json_ledgers"
PAPER_DOS = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_libfuzzer_dissectors_papers/industrial_dossier")
CORPUS_ROOT = Path.home() / ".sentinel" / "fuzz_corpora" / "paper_c"
BASE_PCAP = CORPUS_ROOT / "differential_suite.pcap"
PCAP_10K = Path("/tmp/paper_c_diff_10k.pcap")

GUARDS = ["ics", "ccsds", "net", "motion", "vision"]
DICT_SECONDS = 20

DICTS: dict[str, list[str]] = {
    "ics": ['"CART"', '"HVDC"', '"SYNC"', '"\\x03\\x00"', '"\\x68"', '"\\x11\\xe0"', '"\\x02\\xf0\\x80\\x32"', '"\\x00\\x00"', '"\\xff\\xff"'],
    "ccsds": ['"CART"', '"HVDC"', '"SYNC"', '"DLI1"', '"\\x44\\x4c\\x49\\x31"', '"\\x18\\x01\\xc0\\x00"', '"\\x08\\x00"', '"\\x7f\\xc0\\x00\\x00"'],
    "net": ['"CART"', '"\\x88\\xb8"', '"\\x88\\xba"', '"\\x81\\x00"', '"\\x30\\xff"', '"\\x34\\xff"', '"\\x16\\x03\\x03"', '"\\x00\\x02\\x40"', '"\\x84\\xff\\xff\\xff\\xff"'],
    "motion": ['"CART"', '"SURG"', '"MOT1"', '"\\x88\\xa4"', '"\\x81\\x00"', '"\\x10\\x10"', '"\\x17\\xff"', '"\\xff\\xff\\xff\\xff"'],
    "vision": ['"CART"', '"VIS1"', '"DMS1"', '"RTSP/1.0"', '"DESCRIBE"', '"SETUP"', '"PLAY"', '"../"', '"%00"', '"\\x42\\x01"', '"Content-Length:"'],
}


def build_10k_pcap(src: Path, dst: Path, target_n: int = 10000) -> dict[str, Any]:
    raw = src.read_bytes()
    frames = []
    pos = 24
    while pos + 16 <= len(raw):
        _, _, incl_len, _ = struct.unpack("<IIII", raw[pos : pos + 16])
        pos += 16
        frames.append(raw[pos : pos + incl_len])
        pos += incl_len

    ghdr = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    chunks = [ghdr]
    ts = 1700000000
    for i in range(target_n):
        fr = frames[i % len(frames)]
        chunks.append(struct.pack("<IIII", ts + i // 1000, (i % 1000) * 1000, len(fr), len(fr)))
        chunks.append(fr)
    data = b"".join(chunks)
    dst.write_bytes(data)
    return {"path": str(dst), "packets": target_n, "unique_templates": len(frames), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def parse_rss_kb(stderr: str) -> int:
    m = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    return int(m.group(1)) if m else 0


def parse_libfuzzer_log(text: str) -> dict[str, Any]:
    cov_trace = []
    for m in re.finditer(r"#(\d+)\s+(?:INITED|NEW|REDUCE|PULSE)\s+cov:\s+(\d+)\s+ft:\s+(\d+).*?exec/s:\s+(\d+)\s+rss:\s+(\d+)Mb", text):
        cov_trace.append({"iters": int(m.group(1)), "cov": int(m.group(2)), "ft": int(m.group(3)), "exec_s": int(m.group(4)), "rss_mb": int(m.group(5))})
    done_m = re.search(r"Done\s+(\d+)\s+runs in\s+(\d+)\s+second", text)
    runs = int(done_m.group(1)) if done_m else (cov_trace[-1]["iters"] if cov_trace else 0)
    secs = int(done_m.group(2)) if done_m else DICT_SECONDS
    asan_hit = bool(re.search(r"ERROR:\s+(AddressSanitizer|LeakSanitizer)|runtime error:|SUMMARY:\s+(AddressSanitizer|UndefinedBehaviorSanitizer)", text))
    return {
        "total_runs": runs,
        "seconds": secs,
        "avg_exec_per_s": round(runs / max(secs, 1), 1),
        "initial_cov": cov_trace[0]["cov"] if cov_trace else 0,
        "final_cov": cov_trace[-1]["cov"] if cov_trace else 0,
        "final_ft": cov_trace[-1]["ft"] if cov_trace else 0,
        "peak_rss_mb": max((c["rss_mb"] for c in cov_trace), default=0),
        "sanitizer_finding": asan_hit,
    }


def main() -> int:
    JSON_OUT.mkdir(parents=True, exist_ok=True)
    print("=== STAGE 5: Generating 10,000-packet Mixed Valid+Malformed PCAP ===", flush=True)
    pcap_meta = build_10k_pcap(BASE_PCAP, PCAP_10K, 10000)
    print(f"  [PCAP] {pcap_meta['packets']} pkts, {pcap_meta['bytes']} B, sha={pcap_meta['sha256'][:16]}", flush=True)

    # 1. Production -O3 .so plugins (100 loops x 10,000 = 1,000,000 invocations each!)
    bench_bin = BUILD_O3 / "bench_prod_so_10k"
    prod_results = []
    for g in GUARDS:
        so = f"/usr/local/lib/blackbox/{g}_guard_dissector_plugin.so"
        p = subprocess.run([str(bench_bin), str(PCAP_10K), so, "100", "1"], capture_output=True, text=True, check=False)
        rec = json.loads(p.stdout.strip()) if p.returncode == 0 and p.stdout.strip().startswith("{") else {"error": p.stderr[-200:]}
        rec["guard"] = g
        prod_results.append(rec)
        print(f"  [PROD-O3] {g:7s} mean={rec.get('mean_ns',0):.1f}ns p50={rec.get('p50_ns',0):.0f}ns p99={rec.get('p99_ns',0):.0f}ns mpps={rec.get('mpps',0):.2f} rss={rec.get('peak_rss_kb',0)}KB drop={rec.get('drop')}", flush=True)

    # 2. TShark 4.6.4 (10K PCAP via stdin + /usr/bin/time -v for peak RSS)
    pcap_bytes = PCAP_10K.read_bytes()
    has_time = Path("/usr/bin/time").exists()
    t0 = time.perf_counter()
    tcmd = (["/usr/bin/time", "-v"] if has_time else []) + ["tshark", "-r", "-", "-q", "-z", "io,stat,0"]
    tp = subprocess.run(tcmd, input=pcap_bytes, capture_output=True, check=False)
    t_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    t_err = tp.stderr.decode(errors="replace")
    t_rss = parse_rss_kb(t_err)

    tm = subprocess.run(["tshark", "-r", "-", "-Y", "_ws.malformed"], input=pcap_bytes, capture_output=True, check=False)
    t_mal = len([l for l in tm.stdout.decode(errors="replace").splitlines() if l.strip()])
    tshark_rec = {
        "returncode": tp.returncode,
        "wall_ms": t_ms,
        "us_per_pkt": round((t_ms * 1000.0) / 10000.0, 2),
        "pkt_per_s": round(10000.0 / (t_ms / 1000.0), 1),
        "peak_rss_kb": t_rss,
        "malformed_frames": t_mal,
    }
    print(f"  [TSHARK]  10K: wall={t_ms}ms ({tshark_rec['us_per_pkt']}us/pkt, {tshark_rec['pkt_per_s']} pkt/s) rss={t_rss}KB mal={t_mal}", flush=True)

    # 3. Suricata 8.0.3 (10K PCAP + /usr/bin/time -v for peak RSS)
    with tempfile.TemporaryDirectory() as td:
        t1 = time.perf_counter()
        scmd = (["/usr/bin/time", "-v"] if has_time else []) + ["suricata", "-r", str(PCAP_10K), "-l", td, "-k", "none"]
        sp = subprocess.run(scmd, capture_output=True, text=True, errors="replace", check=False)
        s_ms = round((time.perf_counter() - t1) * 1000.0, 2)
        s_rss = parse_rss_kb(sp.stderr or "")
        eve = Path(td) / "eve.json"
        ev_cnt, al_cnt, an_cnt = 0, 0, 0
        if eve.exists():
            for ln in eve.read_text(errors="replace").splitlines():
                if not ln.strip(): continue
                ev_cnt += 1
                if '"event_type":"alert"' in ln: al_cnt += 1
                if '"event_type":"anomaly"' in ln: an_cnt += 1
    suri_rec = {
        "returncode": sp.returncode,
        "wall_ms": s_ms,
        "us_per_pkt": round((s_ms * 1000.0) / 10000.0, 2),
        "pkt_per_s": round(10000.0 / (s_ms / 1000.0), 1),
        "peak_rss_kb": s_rss,
        "eve_events": ev_cnt,
        "alerts": al_cnt,
        "anomalies": an_cnt,
    }
    print(f"  [SURICATA] 10K: wall={s_ms}ms ({suri_rec['us_per_pkt']}us/pkt, {suri_rec['pkt_per_s']} pkt/s) rss={s_rss}KB events={ev_cnt} alerts={al_cnt}", flush=True)

    # 4. Zeek 9.0.2 (Docker, graceful fallback)
    zeek_rec: dict[str, Any] = {"status": "SKIPPED"}
    try:
        with tempfile.TemporaryDirectory() as zd:
            z0 = time.perf_counter()
            zp = subprocess.run(
                ["docker", "run", "--rm", "-v", f"{PCAP_10K}:/work/in.pcap:ro", "-v", f"{zd}:/logs", "-w", "/logs", "zeek/zeek:latest", "zeek", "-r", "/work/in.pcap", "-C"],
                capture_output=True, text=True, errors="replace", timeout=90, check=False,
            )
            z_ms = round((time.perf_counter() - z0) * 1000.0, 2)
            logs = sorted(p.name for p in Path(zd).glob("*.log"))
            zeek_rec = {
                "status": "OK" if zp.returncode == 0 else "RC_ERR",
                "returncode": zp.returncode,
                "wall_ms": z_ms,
                "us_per_pkt": round((z_ms * 1000.0) / 10000.0, 2),
                "pkt_per_s": round(10000.0 / (z_ms / 1000.0), 1),
                "logs_emitted": logs,
                "stderr_tail": (zp.stderr or "")[-180:].strip(),
            }
            print(f"  [ZEEK]    10K: status={zeek_rec['status']} wall={z_ms}ms ({zeek_rec['us_per_pkt']}us/pkt) logs={logs}", flush=True)
    except Exception as exc:
        zeek_rec = {"status": "UNAVAILABLE", "error": str(exc)}
        print(f"  [ZEEK]    skipped ({exc})", flush=True)

    stage5 = {
        "suite": "paper-c-stage5-10k-world-app-head-to-head",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pcap_10k": pcap_meta,
        "sentinel_prod_o3_so_plugins": prod_results,
        "tshark_4_6_4": tshark_rec,
        "suricata_8_0_3": suri_rec,
        "zeek_9_0_2": zeek_rec,
    }
    (JSON_OUT / "stage5_10k_world_app_head_to_head.json").write_text(json.dumps(stage5, indent=2), encoding="utf-8")

    # ---- STAGE 6: Dictionary-Guided vs Undirected libFuzzer Ablation ----
    print(f"\n=== STAGE 6: Protocol-Dictionary-Guided libFuzzer ({DICT_SECONDS}s/guard) ===", flush=True)
    s1 = {c["guard"]: c for c in json.loads((JSON_OUT / "stage1_libfuzzer_campaigns.json").read_text())["campaigns"]}
    dict_dir = ROOT / "dicts"
    dict_dir.mkdir(parents=True, exist_ok=True)
    crash_dir = ROOT / "artifacts_dict"
    crash_dir.mkdir(parents=True, exist_ok=True)

    ablation = []
    for g in GUARDS:
        dp = dict_dir / f"{g}.dict"
        dp.write_text("\n".join(DICTS[g]) + "\n", encoding="utf-8")
        fb = BUILD_FUZZ / f"fuzz_{g}_guard"
        wc = ROOT / "live_corpus_dict" / g
        wc.mkdir(parents=True, exist_ok=True)
        for sf in (CORPUS_ROOT / g).glob("*.bin"):
            dst = wc / sf.name
            if not dst.exists():
                dst.write_bytes(sf.read_bytes())
        cmd = [
            str(fb), str(wc), f"-dict={dp}",
            f"-max_total_time={DICT_SECONDS}", "-max_len=4096",
            "-timeout=5", "-rss_limit_mb=2048", "-detect_leaks=0",
            f"-artifact_prefix={crash_dir}/{g}_",
        ]
        t0 = time.perf_counter()
        proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace", check=False)
        wall = round(time.perf_counter() - t0, 2)
        pr = parse_libfuzzer_log((proc.stdout or "") + "\n" + (proc.stderr or ""))
        base_cov = s1[g]["final_cov"]
        base_ft = s1[g]["final_ft"]
        rec = {
            "guard": g,
            "nodict_12s_cov": base_cov,
            "nodict_12s_ft": base_ft,
            "nodict_12s_runs": s1[g]["total_runs"],
            "dict_20s_cov": pr["final_cov"],
            "dict_20s_ft": pr["final_ft"],
            "dict_20s_runs": pr["total_runs"],
            "dict_20s_exec_s": pr["avg_exec_per_s"],
            "dict_20s_rss_mb": pr["peak_rss_mb"],
            "cov_delta": pr["final_cov"] - base_cov,
            "ft_delta": pr["final_ft"] - base_ft,
            "sanitizer_finding": pr["sanitizer_finding"],
            "wall_s": wall,
        }
        ablation.append(rec)
        print(f"  [DICT] {g:7s} runs={pr['total_runs']:,} exec/s={pr['avg_exec_per_s']:,.1f} cov: {base_cov}->{pr['final_cov']} (d={rec['cov_delta']:+d}) ft: {base_ft}->{pr['final_ft']} (d={rec['ft_delta']:+d}) finding={pr['sanitizer_finding']}", flush=True)

    stage6 = {
        "suite": "paper-c-stage6-dict-vs-nodict-libfuzzer-ablation",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "dict_seconds_per_guard": DICT_SECONDS,
        "ablation": ablation,
    }
    (JSON_OUT / "stage6_dict_vs_nodict_ablation.json").write_text(json.dumps(stage6, indent=2), encoding="utf-8")

    # Copy both new JSONs cleanly into Paper C's industrial_dossier
    PAPER_DOS.mkdir(parents=True, exist_ok=True)
    for fn in ("stage5_10k_world_app_head_to_head.json", "stage6_dict_vs_nodict_ablation.json"):
        (PAPER_DOS / fn).write_text((JSON_OUT / fn).read_text(encoding="utf-8"), encoding="utf-8")

    print(f"\n=== PAPER C EXTENDED BENCHMARKS SEALED IN {JSON_OUT} ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
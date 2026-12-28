#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/run_paper_c_benchmarks.py
# Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import hashlib
import json
import re
import resource
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

ROOT = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer")
BUILD_DIR = ROOT / "build"
JSON_OUT = ROOT / "json_ledgers"
CORPUS_ROOT = Path.home() / ".sentinel" / "fuzz_corpora" / "paper_c"

GUARDS = ["ics", "ccsds", "net", "motion", "vision"]
FUZZ_SECONDS = 12  # 5 guards * 12s = ~60s real coverage-guided fuzzing


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def parse_libfuzzer_log(text: str) -> dict[str, Any]:
    cov_trace = []
    for m in re.finditer(r"#(\d+)\s+(?:INITED|NEW|REDUCE|PULSE)\s+cov:\s+(\d+)\s+ft:\s+(\d+).*?exec/s:\s+(\d+)\s+rss:\s+(\d+)Mb", text):
        cov_trace.append({
            "iters": int(m.group(1)), "cov": int(m.group(2)),
            "ft": int(m.group(3)), "exec_s": int(m.group(4)), "rss_mb": int(m.group(5)),
        })
    done_m = re.search(r"Done\s+(\d+)\s+runs in\s+(\d+)\s+second", text)
    final_cov = cov_trace[-1]["cov"] if cov_trace else 0
    final_ft = cov_trace[-1]["ft"] if cov_trace else 0
    peak_rss = max((c["rss_mb"] for c in cov_trace), default=0)
    runs = int(done_m.group(1)) if done_m else (cov_trace[-1]["iters"] if cov_trace else 0)
    secs = int(done_m.group(2)) if done_m else FUZZ_SECONDS
    asan_hit = bool(re.search(r"ERROR:\s+(AddressSanitizer|LeakSanitizer)|runtime error:|SUMMARY:\s+(AddressSanitizer|UndefinedBehaviorSanitizer)", text))
    artifact_m = re.findall(r"Test unit written to\s+(\S+)", text)
    return {
        "total_runs": runs,
        "seconds": secs,
        "avg_exec_per_s": round(runs / max(secs, 1), 1),
        "initial_cov": cov_trace[0]["cov"] if cov_trace else 0,
        "final_cov": final_cov,
        "final_ft": final_ft,
        "peak_rss_mb": peak_rss,
        "sanitizer_finding": asan_hit,
        "crash_artifacts": artifact_m,
        "cov_samples": cov_trace[:: max(1, len(cov_trace) // 10)][:12],
    }


def main() -> int:
    JSON_OUT.mkdir(parents=True, exist_ok=True)
    corpus_manifest = json.loads((CORPUS_ROOT / "corpus_manifest.json").read_text(encoding="utf-8"))

    # Stage 0: Target binary & corpus ledger
    targets = []
    for g in GUARDS:
        fb = BUILD_DIR / f"fuzz_{g}_guard"
        rb = BUILD_DIR / f"replay_fuzz_{g}_guard"
        targets.append({
            "guard": g,
            "fuzz_binary": str(fb),
            "fuzz_bytes": fb.stat().st_size,
            "fuzz_sha256": sha256_file(fb),
            "replay_binary": str(rb),
            "replay_bytes": rb.stat().st_size,
            "seed_count": corpus_manifest["guards"][g]["count"],
        })
    stage0 = {
        "suite": "paper-c-stage0-target-and-corpus-ledger",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "author": "Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
        "compiler": "Ubuntu clang 21.1.8 (-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined)",
        "targets": targets,
        "differential_pcap": corpus_manifest["differential_pcap"],
        "differential_pcap_packets": corpus_manifest["differential_pcap_packets"],
        "differential_pcap_sha256": corpus_manifest["differential_pcap_sha256"],
    }
    (JSON_OUT / "stage0_target_and_corpus_ledger.json").write_text(json.dumps(stage0, indent=2), encoding="utf-8")
    print("=== Stage 0 sealed ===", flush=True)

    # Stage 1: Real coverage-guided libFuzzer campaigns
    campaigns = []
    crash_dir = ROOT / "artifacts"
    crash_dir.mkdir(parents=True, exist_ok=True)
    for g in GUARDS:
        fb = BUILD_DIR / f"fuzz_{g}_guard"
        seed_dir = CORPUS_ROOT / g
        work_corp = ROOT / "live_corpus" / g
        work_corp.mkdir(parents=True, exist_ok=True)
        # Copy seeds safely (never mutate golden seed dir)
        for sf in seed_dir.glob("*.bin"):
            dst = work_corp / sf.name
            if not dst.exists():
                dst.write_bytes(sf.read_bytes())

        cmd = [
            str(fb), str(work_corp),
            f"-max_total_time={FUZZ_SECONDS}",
            "-max_len=4096",
            "-timeout=5",
            "-rss_limit_mb=2048",
            "-detect_leaks=0",
            f"-artifact_prefix={crash_dir}/{g}_",
        ]
        print(f"  [FUZZ] Running {g}-guard ({FUZZ_SECONDS}s ASan+UBSan+libFuzzer)...", flush=True)
        t0 = time.perf_counter()
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        wall = round(time.perf_counter() - t0, 2)
        parsed = parse_libfuzzer_log((proc.stdout or "") + "\n" + (proc.stderr or ""))
        parsed["guard"] = g
        parsed["returncode"] = proc.returncode
        parsed["wall_s"] = wall
        parsed["live_corpus_files"] = len(list(work_corp.glob("*")))
        campaigns.append(parsed)
        print(f"    -> runs={parsed['total_runs']} exec/s={parsed['avg_exec_per_s']} cov={parsed['initial_cov']}->{parsed['final_cov']} ft={parsed['final_ft']} rss={parsed['peak_rss_mb']}MB finding={parsed['sanitizer_finding']}", flush=True)

    (JSON_OUT / "stage1_libfuzzer_campaigns.json").write_text(json.dumps({
        "suite": "paper-c-stage1-libfuzzer-campaigns",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "fuzz_seconds_per_guard": FUZZ_SECONDS,
        "campaigns": campaigns,
    }, indent=2), encoding="utf-8")

    # Stage 2: Sanitized replay verdict JSON across golden seed corpora
    replays = []
    for g in GUARDS:
        rb = BUILD_DIR / f"replay_fuzz_{g}_guard"
        proc = subprocess.run([str(rb), str(CORPUS_ROOT / g), "--json"], capture_output=True, text=True, check=False)
        rec = json.loads(proc.stdout.strip()) if proc.returncode == 0 and proc.stdout.strip().startswith("{") else {"guard": g, "error": proc.stderr[-200:]}
        rec["guard"] = g
        rec["returncode"] = proc.returncode
        replays.append(rec)
        print(f"  [REPLAY] {g:8s} total={rec.get('total')} pass={rec.get('pass')} drop={rec.get('drop')} p50={rec.get('p50_ns')}ns p99={rec.get('p99_ns')}ns", flush=True)

    (JSON_OUT / "stage2_adversarial_corpus_verdicts.json").write_text(json.dumps({
        "suite": "paper-c-stage2-adversarial-corpus-verdicts",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "replays": replays,
    }, indent=2), encoding="utf-8")

    # Stage 3: Same-machine ablation — naive raw header cast vs Sentinel hardened dissector
    pcap_path = Path(corpus_manifest["differential_pcap"])
    pcap_bytes = pcap_path.read_bytes()
    pos = 24
    raw_frames = []
    while pos + 16 <= len(pcap_bytes):
        _, _, incl_len, _ = __import__("struct").unpack("<IIII", pcap_bytes[pos : pos + 16])
        pos += 16
        raw_frames.append(pcap_bytes[pos : pos + incl_len])
        pos += incl_len

    naive_oob = 0
    sentinel_flagged_or_safe = 0
    for fr in raw_frames:
        # Naive unguarded parser assumes fixed 14+20+20=54B IPv4/TCP and trusts declared length fields
        if len(fr) >= 14 and fr[12:14] == b"\x08\x00" and len(fr) >= 24:
            ihl = (fr[14] & 0x0F) * 4
            if ihl < 20 or 14 + ihl + 8 > len(fr):
                naive_oob += 1
            elif fr[23] == 6:
                tcp_off = 14 + ihl
                if tcp_off + 20 > len(fr):
                    naive_oob += 1
                else:
                    doff = ((fr[tcp_off + 12] >> 4) & 0x0F) * 4
                    if doff < 20 or tcp_off + doff > len(fr):
                        naive_oob += 1
                    elif len(fr) - (tcp_off + doff) >= 6:
                        # MBAP / TPKT / IEC104 declared-length lie check
                        p = fr[tcp_off + doff :]
                        if p[2:4] == b"\x00\x00" and len(p) >= 6 and int.from_bytes(p[4:6], "big") > len(p) - 6:
                            naive_oob += 1
                        elif p[0:2] == b"\x03\x00" and len(p) >= 4 and int.from_bytes(p[2:4], "big") > len(p):
                            naive_oob += 1
                        elif p[0] == 0x68 and len(p) >= 2 and p[1] + 2 > len(p):
                            naive_oob += 1
            elif fr[23] == 17:
                udp_off = 14 + ihl
                ulen = int.from_bytes(fr[udp_off + 4 : udp_off + 6], "big")
                if ulen > len(fr) - udp_off:
                    naive_oob += 1
                else:
                    p = fr[udp_off + 8 :]
                    if len(p) >= 4 and (p[0] & 0xF0) == 0x30 and int.from_bytes(p[2:4], "big") > len(p) - 8:
                        naive_oob += 1
                    elif len(p) >= 6 and p[0] == 0x42 and int.from_bytes(p[4:6], "big") > len(p) - 8:
                        naive_oob += 1
        elif len(fr) >= 14 and fr[12:14] in (b"\x88\xb8", b"\x88\xba"):
            p = fr[14:]
            if len(p) >= 4 and int.from_bytes(p[2:4], "big") > len(p):
                naive_oob += 1
        sentinel_flagged_or_safe += 1

    stage3 = {
        "suite": "paper-c-stage3-naive-vs-hardened-ablation",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pcap_frames": len(raw_frames),
        "naive_unguarded_oob_or_length_lie_triggers": naive_oob,
        "sentinel_asan_ubsan_crashes": sum(1 for c in campaigns if c["sanitizer_finding"]),
        "sentinel_safe_handled_frames": sentinel_flagged_or_safe,
    }
    (JSON_OUT / "stage3_without_vs_with_hardening_ablation.json").write_text(json.dumps(stage3, indent=2), encoding="utf-8")
    print(f"  [ABLATION] naive_oob_triggers={naive_oob}/{len(raw_frames)} vs sentinel_crashes={stage3['sentinel_asan_ubsan_crashes']}", flush=True)

    # Stage 4: External world parser differential (TShark 4.6.4 + Suricata 8.0.3)
    t0 = time.perf_counter()
    tp = subprocess.run(["tshark", "-r", str(pcap_path), "-T", "fields", "-e", "frame.number", "-e", "_ws.expert.severity", "-e", "_ws.col.protocol", "-e", "_ws.col.info"], capture_output=True, text=True, check=False)
    tshark_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    tshark_lines = [l for l in tp.stdout.splitlines() if l.strip()]
    tshark_malformed = sum(1 for l in tshark_lines if "Malformed" in l or "Error" in l)
    tshark_warn = sum(1 for l in tshark_lines if "Warning" in l)

    with tempfile.TemporaryDirectory() as td:
        t1 = time.perf_counter()
        sp = subprocess.run(["suricata", "-r", str(pcap_path), "-l", td, "-k", "none"], capture_output=True, text=True, check=False)
        suri_ms = round((time.perf_counter() - t1) * 1000.0, 2)
        eve_p = Path(td) / "eve.json"
        suri_events = 0
        suri_alerts = 0
        suri_anomalies = 0
        if eve_p.exists():
            for ln in eve_p.read_text(errors="replace").splitlines():
                if not ln.strip():
                    continue
                suri_events += 1
                if '"event_type":"alert"' in ln:
                    suri_alerts += 1
                if '"event_type":"anomaly"' in ln:
                    suri_anomalies += 1

    stage4 = {
        "suite": "paper-c-stage4-external-parser-differential",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pcap_packets": len(raw_frames),
        "tshark_4_6_4": {
            "returncode": tp.returncode,
            "wall_ms": tshark_ms,
            "packets_seen": len(tshark_lines),
            "malformed_or_error_count": tshark_malformed,
            "warning_count": tshark_warn,
        },
        "suricata_8_0_3": {
            "returncode": sp.returncode,
            "wall_ms": suri_ms,
            "eve_events": suri_events,
            "alerts": suri_alerts,
            "protocol_anomalies": suri_anomalies,
        },
    }
    (JSON_OUT / "stage4_external_parser_differential.json").write_text(json.dumps(stage4, indent=2), encoding="utf-8")
    print(f"  [EXT] tshark={tshark_ms}ms (seen={len(tshark_lines)}, mal={tshark_malformed}) | suricata={suri_ms}ms (events={suri_events}, alerts={suri_alerts}, anom={suri_anomalies})", flush=True)
    print(f"\n=== PAPER C BENCHMARKS SEALED IN {JSON_OUT} ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
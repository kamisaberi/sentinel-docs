#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/generate_seed_corpora.py
# Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran

from __future__ import annotations

import hashlib
import json
import struct
import time
from pathlib import Path

CORPUS_ROOT = Path.home() / ".sentinel" / "fuzz_corpora" / "paper_c"
PCAP_OUT = CORPUS_ROOT / "differential_suite.pcap"
MANIFEST_OUT = CORPUS_ROOT / "corpus_manifest.json"


def eth_ipv4_tcp(src_port: int, dst_port: int, payload: bytes, ihl_words: int = 5, tcp_doff: int = 5) -> bytes:
    eth = b"\x00\x11\x22\x33\x44\x55\x66\x77\x88\x99\xaa\xbb\x08\x00"
    ip_opts = b"\x00" * max(0, (ihl_words - 5) * 4)
    tcp_opts = b"\x00" * max(0, (tcp_doff - 5) * 4)
    tot_len = ihl_words * 4 + tcp_doff * 4 + len(payload)
    ip = struct.pack("!BBHHHBBH4s4s", (4 << 4) | (ihl_words & 0x0F), 0, tot_len, 1, 0, 64, 6, 0, b"\x0a\x00\x00\x01", b"\x0a\x00\x00\x02") + ip_opts
    tcp = struct.pack("!HHLLBBHHH", src_port, dst_port, 1, 1, (tcp_doff & 0x0F) << 4, 0x18, 4096, 0, 0) + tcp_opts
    return eth + ip + tcp + payload


def eth_ipv4_udp(src_port: int, dst_port: int, payload: bytes, ihl_words: int = 5) -> bytes:
    eth = b"\x00\x11\x22\x33\x44\x55\x66\x77\x88\x99\xaa\xbb\x08\x00"
    ip_opts = b"\x00" * max(0, (ihl_words - 5) * 4)
    udp_len = 8 + len(payload)
    tot_len = ihl_words * 4 + udp_len
    ip = struct.pack("!BBHHHBBH4s4s", (4 << 4) | (ihl_words & 0x0F), 0, tot_len, 2, 0, 64, 17, 0, b"\x0a\x00\x00\x03", b"\x0a\x00\x00\x04") + ip_opts
    udp = struct.pack("!HHHH", src_port, dst_port, udp_len, 0)
    return eth + ip + udp + payload


def eth_l2(ethertype: int, payload: bytes, vlan: bool = False) -> bytes:
    hdr = b"\x01\x0c\xcd\x01\x00\x01\x00\x01\x02\x03\x04\x05"
    if vlan:
        hdr += struct.pack("!HH", 0x8100, 0x0001)
    hdr += struct.pack("!H", ethertype)
    return hdr + payload


def write_pcap(path: Path, frames: list[bytes]) -> None:
    ghdr = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    chunks = [ghdr]
    ts = 1700000000
    for i, fr in enumerate(frames):
        chunks.append(struct.pack("<IIII", ts + i // 100, (i % 100) * 1000, len(fr), len(fr)))
        chunks.append(fr)
    path.write_bytes(b"".join(chunks))


def cart_frame(pillar_id: int, vals: list[float], truncate_to: int | None = None) -> bytes:
    hdr = struct.pack("<IHH", 0x43415254, pillar_id, len(vals))
    body = b"".join(struct.pack("<d", v) for v in vals)
    full = hdr + body
    return full[:truncate_to] if truncate_to is not None else full


def main() -> None:
    pcap_frames: list[bytes] = []
    stats: dict[str, dict] = {}

    def save_seeds(guard: str, items: list[tuple[str, int, bytes, bool]]) -> None:
        d = CORPUS_ROOT / guard
        d.mkdir(parents=True, exist_ok=True)
        for name, sel, payload, add_pcap in items:
            raw = bytes([sel]) + payload
            (d / f"{name}.bin").write_bytes(raw)
            if add_pcap:
                pcap_frames.append(payload)
        stats[guard] = {"count": len(items), "bytes": sum(len(x[2]) + 1 for x in items)}

    # 1. ICS-GUARD
    modbus_read = struct.pack("!HHHBBHH", 1, 0, 6, 1, 0x03, 0, 2)
    modbus_write_fc06 = struct.pack("!HHHBBHH", 2, 0, 6, 1, 0x06, 0, 50000)
    modbus_mbap_lie = struct.pack("!HHHBBHH", 3, 0, 0xFFFF, 1, 0x10, 0, 120)
    s7_tpkt_valid = b"\x03\x00\x00\x16\x11\xe0\x00\x00\x00\x01\x00\xc0\x01\x0a\xc1\x02\x01\x00\xc2\x02\x01\x02"
    s7_write_mal = b"\x03\x00\x00\x19\x02\xf0\x80\x32\x01\x00\x00\x00\x01\x00\x0e\x00\x05\x05\x01\x12\x0a\x10\x02\x00\x01"
    s7_trunc = b"\x03\x00\x00\x04\x02\xf0"
    iec104_startdt = b"\x68\x04\x07\x00\x00\x00"
    iec104_cmd = b"\x68\x0e\x00\x00\x00\x00\x2d\x01\x06\x00\x01\x00\x01\x00\x00\x01"
    iec104_bad_len = b"\x68\xff\x01\x02\x03"
    hvdc_ok = struct.pack("<I", 0x48564443) + struct.pack("<5d", 1.0, 0.0, 0.0, 500.0, 10.0)
    hvdc_trunc = struct.pack("<I", 0x48564443) + b"\x00\x01"
    sync_bad = struct.pack("<I", 0x53594E43) + struct.pack("<3d", 45.0, 5.0, 200.0)
    save_seeds("ics", [
        ("modbus_read_raw", 0, modbus_read, False),
        ("modbus_read_tcp", 1, eth_ipv4_tcp(41000, 502, modbus_read), True),
        ("modbus_write_fc06_tcp", 1, eth_ipv4_tcp(41001, 502, modbus_write_fc06), True),
        ("modbus_mbap_lie_tcp", 1, eth_ipv4_tcp(41002, 502, modbus_mbap_lie), True),
        ("modbus_bad_ihl_tcp", 1, eth_ipv4_tcp(41003, 502, modbus_read, ihl_words=2), True),
        ("modbus_bad_doff_tcp", 1, eth_ipv4_tcp(41004, 502, modbus_read, tcp_doff=2), True),
        ("s7_cotp_valid_tcp", 1, eth_ipv4_tcp(41010, 102, s7_tpkt_valid), True),
        ("s7_write_mal_tcp", 1, eth_ipv4_tcp(41011, 102, s7_write_mal), True),
        ("s7_trunc_raw", 0, s7_trunc, False),
        ("iec104_startdt_tcp", 1, eth_ipv4_tcp(41020, 2404, iec104_startdt), True),
        ("iec104_cmd_tcp", 1, eth_ipv4_tcp(41021, 2404, iec104_cmd), True),
        ("iec104_bad_len_tcp", 1, eth_ipv4_tcp(41022, 2404, iec104_bad_len), True),
        ("cart_valid_p31", 0, cart_frame(31, [1.0, 0.1, 0.1, 500.0, 1.0]), False),
        ("cart_malformed_trunc", 0, cart_frame(31, [1.0, 2.0, 3.0], truncate_to=11), False),
        ("cart_malformed_count", 0, struct.pack("<IHH", 0x43415254, 31, 65000) + b"\x00" * 16, False),
        ("hvdc_valid", 0, hvdc_ok, False),
        ("hvdc_trunc", 0, hvdc_trunc, False),
        ("sync_breach", 0, sync_bad, False),
        ("empty_frame", 0, b"", False),
        ("tiny_3b", 0, b"\x01\x02\x03", False),
    ])

    # 2. CCSDS-GUARD
    stanag_hdr = struct.pack("!IIHHHHI", 0x444C4931, 1, 10, 20, 1, 1, 12)
    wp_safe = struct.pack("!fff", 100.0, 50.0, 120.0)
    wp_nan = struct.pack("!fff", float("nan"), float("inf"), -9999.0)
    ccsds_tc = struct.pack("!HHH", 0x1801, 0xC000, 10) + b"\xaa" * 11
    ccsds_trunc = struct.pack("!HH", 0x1801, 0xC000)
    save_seeds("ccsds", [
        ("stanag_safe_udp", 1, eth_ipv4_udp(50000, 50050, stanag_hdr + wp_safe), True),
        ("stanag_nan_udp", 1, eth_ipv4_udp(50001, 50050, stanag_hdr + wp_nan), True),
        ("ccsds_tc_udp", 1, eth_ipv4_udp(50002, 50050, ccsds_tc), True),
        ("ccsds_tc_trunc_udp", 1, eth_ipv4_udp(50003, 50050, ccsds_trunc), True),
        ("ccsds_tc_raw", 0, ccsds_tc, False),
        ("ccsds_bad_ihl_udp", 1, eth_ipv4_udp(50004, 50050, ccsds_tc, ihl_words=1), True),
        ("cart_aero_malformed", 0, cart_frame(24, [1.0], truncate_to=6), False),
        ("cart_aero_nan", 0, cart_frame(24, [float("nan"), float("inf"), 1.0]), False),
        ("coop_hvdc_passthrough", 0, hvdc_ok, False),
        ("empty_frame", 0, b"", False),
    ])

    # 3. NET-GUARD
    goose_asn1 = struct.pack("!HHHH", 0x0001, 0x0018, 0, 0) + b"\x61\x10\x80\x04test\x81\x01\x01\x82\x01\x02\x83\x01\x00"
    goose_ber_lie = struct.pack("!HHHH", 0x0001, 0xFFFF, 0, 0) + b"\x61\x84\xff\xff\xff\xff\x80\x02ab"
    gtpu_std = struct.pack("!BBHI", 0x30, 0xFF, 8, 0x12345678) + b"\x45\x00\x00\x08\x00\x00\x00\x00"
    gtpu_ext_lie = struct.pack("!BBHIBBB", 0x34, 0xFF, 0xFFFF, 0xDEADBEEF, 0, 0, 0x85) + b"\xff" * 10
    pqc_tls_ch = b"\x16\x03\x03\x00\x40\x01\x00\x00\x3c\x03\x03" + b"\x42" * 58
    itch_order = b"A" + b"\x00" * 39
    oran_e2 = b"\x00\x02\x40\x20" + b"\x01" * 28
    save_seeds("net", [
        ("goose_l2_valid", 0, eth_l2(0x88B8, goose_asn1), True),
        ("goose_l2_vlan", 0, eth_l2(0x88B8, goose_asn1, vlan=True), True),
        ("goose_ber_lie", 0, eth_l2(0x88B8, goose_ber_lie), True),
        ("sv_l2_raw", 1, eth_l2(0x88BA, goose_ber_lie), True),
        ("gtpu_valid_udp", 2, eth_ipv4_udp(2152, 2152, gtpu_std), True),
        ("gtpu_ext_lie_udp", 2, eth_ipv4_udp(2152, 2152, gtpu_ext_lie), True),
        ("gtpu_trunc_udp", 2, eth_ipv4_udp(2152, 2152, b"\x30\xff\x00"), True),
        ("pqc_tls_tcp", 3, eth_ipv4_tcp(45000, 443, pqc_tls_ch), True),
        ("pqc_tls_trunc", 3, eth_ipv4_tcp(45001, 443, b"\x16\x03\x01\xff\xff\x01"), True),
        ("itch_order_tcp", 3, eth_ipv4_tcp(45002, 9001, itch_order), True),
        ("oran_raw_sctp", 4, oran_e2, False),
        ("cart_net_malformed", 0, cart_frame(12, [1.0, 2.0], truncate_to=7), False),
        ("empty_frame", 2, b"", False),
    ])

    # 4. MOTION-GUARD
    ecat_valid = struct.pack("<H", 0x1010) + b"\x01\x01\x00\x00\x00\x00\x04\x00\x00\x00\x01\x02\x03\x04\x00\x00"
    ecat_lie = struct.pack("<H", 0x17FF) + b"\xff" * 8
    canfd_valid = struct.pack("<IBBBB", 0x123, 8, 0x05, 0, 0) + b"\x01\x02\x03\x04\x05\x06\x07\x08"
    canfd_over = struct.pack("<IBBBB", 0xFFFFFFFF, 255, 0xFF, 0, 0) + b"\xaa" * 16
    surg_ok = b"SURG" + struct.pack("<ddd", 0.1, 0.2, 1.0) + b"\x00" * 16
    mot1_ok = b"MOT1" + struct.pack("<ddd", 1.0, 2.0, 3.0) + b"\x00" * 16
    save_seeds("motion", [
        ("canfd_valid", 0, canfd_valid, False),
        ("canfd_overlen", 0, canfd_over, False),
        ("surg_shm", 1, surg_ok, False),
        ("mot1_shm", 1, mot1_ok, False),
        ("ethercat_l2", 2, eth_l2(0x88A4, ecat_valid), True),
        ("ethercat_vlan", 2, eth_l2(0x88A4, ecat_valid, vlan=True), True),
        ("ethercat_lie", 2, eth_l2(0x88A4, ecat_lie), True),
        ("cart_motion_malformed", 3, cart_frame(25, [99.0], truncate_to=9), False),
        ("empty_frame", 0, b"", False),
    ])

    # 5. VISION-GUARD
    rtsp_ok = b"PLAY rtsp://cam.local:8554/stream1 RTSP/1.0\r\nCSeq: 1\r\n\r\n"
    rtsp_traversal = b"DESCRIBE rtsp://cam/../../../../etc/passwd RTSP/1.0\r\nCSeq: 2\r\n\r\n"
    rtsp_polyglot = b"SETUP rtsp://cam/live%00.sdp RTSP/1.0\r\nContent-Length: 99999999\r\n\r\n"
    gvcp_ok = struct.pack("!HHHH", 0x4201, 0x0002, 0x0004, 0x0001) + b"\x00\x00\x00\x04"
    gvcp_lie = struct.pack("!HHHH", 0x4201, 0x0082, 0xFFFF, 0x0001) + b"\xff" * 4
    vis1 = b"VIS1" + b"\x00" * 28
    dms1 = b"DMS1" + struct.pack("<fff", 0.5, -0.2, 0.9) + b"\x00" * 16
    v4l2 = b"\x00\x01\x02\x03" * 32
    save_seeds("vision", [
        ("v4l2_raw", 0, v4l2, False),
        ("shm_vis1", 1, vis1, False),
        ("shm_dms1", 1, dms1, False),
        ("gige_gvcp_udp", 2, eth_ipv4_udp(40000, 3956, gvcp_ok), True),
        ("gige_gvcp_lie_udp", 2, eth_ipv4_udp(40001, 3956, gvcp_lie), True),
        ("rtsp_ok_tcp", 3, eth_ipv4_tcp(46000, 8554, rtsp_ok), True),
        ("rtsp_traversal_tcp", 3, eth_ipv4_tcp(46001, 8554, rtsp_traversal), True),
        ("rtsp_polyglot_tcp", 3, eth_ipv4_tcp(46002, 8554, rtsp_polyglot), True),
        ("cart_vision_malformed", 4, cart_frame(48, [1.0], truncate_to=5), False),
        ("empty_frame", 3, b"", False),
    ])

    write_pcap(PCAP_OUT, pcap_frames)
    manifest = {
        "suite": "paper-c-seed-corpora-manifest",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "corpus_root": str(CORPUS_ROOT),
        "guards": stats,
        "differential_pcap": str(PCAP_OUT),
        "differential_pcap_packets": len(pcap_frames),
        "differential_pcap_bytes": PCAP_OUT.stat().st_size,
        "differential_pcap_sha256": hashlib.sha256(PCAP_OUT.read_bytes()).hexdigest(),
    }
    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"=== Seed corpora generated: {CORPUS_ROOT} | pcap={len(pcap_frames)} pkts ({PCAP_OUT.stat().st_size} B) ===")


if __name__ == "__main__":
    main()
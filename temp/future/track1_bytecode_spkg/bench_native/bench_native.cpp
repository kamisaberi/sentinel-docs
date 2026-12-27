// File: bench_native.cpp
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Compares Tier A native C++20 dissectors (100K frames, zero heap), real dlopen
// plugin reload times, and unsigned raw .wasm 1-byte tamper acceptance vs .spkg.

#include <wasm3.h>
#include <m3_env.h>
#include <dlfcn.h>

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

static int32_t native_iec104(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 6 || buf[0] != 0x68) return 2;
    const size_t apdu = buf[1];
    if (apdu < 4 || apdu > 253) return 3;
    if (len < 2 + apdu) return 2;
    if ((buf[2] & 0x01) == 0) {
        if (apdu < 10 || len < 12) return 2;
        const uint8_t tid = buf[6];
        const uint8_t cot = buf[8] & 0x3F;
        if ((tid == 45 || tid == 46 || tid == 47 || tid == 58 || tid == 59 || tid == 60) &&
            (cot == 6 || cot == 8)) return 3;
    }
    return 0;
}

static int32_t native_modbus(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 8) return 2;
    const uint16_t proto = (uint16_t(buf[2]) << 8) | buf[3];
    if (proto != 0) return 2;
    const uint16_t mlen = (uint16_t(buf[4]) << 8) | buf[5];
    if (mlen < 2 || mlen > 254) return 3;
    if (len < 6U + mlen) return 2;
    const uint8_t fc = buf[7];
    if (fc == 1 || fc == 2 || fc == 3 || fc == 4 || fc == 0x2B) return 0;
    if (fc == 5 || fc == 6 || fc == 8 || fc == 0x0F || fc == 0x10 || fc == 0x16 || fc == 0x17) return 3;
    return 2;
}

static int32_t native_dnp3(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 10 || buf[0] != 0x05 || buf[1] != 0x64) return 2;
    if (buf[2] < 5) return 3;
    if (len >= 13) {
        const uint8_t fc = buf[12];
        if (fc == 5 || fc == 6 || fc == 0x0D || fc == 0x0E) return 3;
    }
    return 0;
}

static int32_t native_canfd(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 16) return 2;
    const uint32_t cid = uint32_t(buf[0]) | (uint32_t(buf[1]) << 8) |
                         (uint32_t(buf[2]) << 16) | (uint32_t(buf[3]) << 24);
    const size_t dlc = buf[4];
    if (dlc > 64 || 8 + dlc > len) return 3;
    const uint32_t pgn = (cid >> 8) & 0x3FFFFU;
    if ((cid & 0x80000000U) && (pgn == 0x0EF00U || pgn == 0x0FE00U)) return 3;
    return 0;
}

static int32_t native_gtpu(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 8 || (buf[0] & 0xF0) != 0x30) return 2;
    const uint32_t teid = (uint32_t(buf[4]) << 24) | (uint32_t(buf[5]) << 16) |
                          (uint32_t(buf[6]) << 8) | uint32_t(buf[7]);
    if (teid == 0 || teid == 0xFFFFFFFFU) return 3;
    return 0;
}

static int32_t native_hl7(const uint8_t *buf, uint32_t len) {
    if (!buf || len == 0) return 0;
    if (len < 8 || buf[0] != 0x0B) return 2;
    if (buf[len - 2] != 0x1C || buf[len - 1] != 0x0D) return 3;
    if (std::memcmp(buf + 1, "MSH|", 4) != 0) return 3;
    const std::string_view sv(reinterpret_cast<const char *>(buf), len);
    if (sv.find("RXO|OVERRIDE") != std::string_view::npos ||
        sv.find("OBX|TAMPER") != std::string_view::npos) return 3;
    return 0;
}

template <typename Fn>
static void run_native(const char *name, Fn fn, const std::vector<uint8_t> &frame,
                       size_t iters, std::vector<std::string> &json_rows) {
    volatile int32_t sink = 0;
    for (size_t i = 0; i < 1000; ++i) sink = fn(frame.data(), static_cast<uint32_t>(frame.size()));
    std::vector<double> ns;
    ns.reserve(iters);
    for (size_t i = 0; i < iters; ++i) {
        const auto t0 = std::chrono::steady_clock::now();
        sink = fn(frame.data(), static_cast<uint32_t>(frame.size()));
        const auto t1 = std::chrono::steady_clock::now();
        ns.push_back(std::chrono::duration<double, std::nano>(t1 - t0).count());
    }
    (void)sink;
    std::sort(ns.begin(), ns.end());
    const double mean = std::accumulate(ns.begin(), ns.end(), 0.0) / static_cast<double>(ns.size());
    const double p99 = ns[std::min(ns.size() - 1, static_cast<size_t>(0.99 * ns.size()))];
    std::cout << std::fixed << std::setprecision(1)
              << "[NATIVE] " << std::left << std::setw(22) << name
              << " | mean=" << mean << " ns | p99=" << p99 << " ns | max=" << ns.back() << " ns\n";
    json_rows.push_back(
        "    {\"name\": \"" + std::string(name) + "\", \"mean_ns\": " + std::to_string(mean) +
        ", \"p99_ns\": " + std::to_string(p99) + ", \"max_ns\": " + std::to_string(ns.back()) + "}"
    );
}

static bool test_unsigned_wasm_tamper_accepted(const std::string &wasm_path) {
    // Flip a constant byte inside the code section of an unsigned .wasm:
    // without .spkg signature, wasm3 parses and loads the tampered binary cleanly!
    std::ifstream ifs(wasm_path, std::ios::binary | std::ios::ate);
    if (!ifs) return false;
    const auto sz = static_cast<size_t>(ifs.tellg());
    ifs.seekg(0);
    std::vector<uint8_t> bytes(sz);
    ifs.read(reinterpret_cast<char *>(bytes.data()), static_cast<std::streamsize>(sz));
    if (sz < 20) return false;
    // Flip a byte near the tail inside the code body (not the 8-byte magic/version header)
    bytes[sz - 6] ^= 0x01;

    IM3Environment env = m3_NewEnvironment();
    IM3Runtime rt = m3_NewRuntime(env, 65536, nullptr);
    IM3Module mod = nullptr;
    M3Result r1 = m3_ParseModule(env, &mod, bytes.data(), static_cast<uint32_t>(bytes.size()));
    M3Result r2 = r1 ? r1 : m3_LoadModule(rt, mod);
    const bool accepted_without_sig = (r1 == nullptr && r2 == nullptr);
    if (r1 == nullptr && r2 != nullptr && mod) m3_FreeModule(mod);
    if (rt) m3_FreeRuntime(rt);
    if (env) m3_FreeEnvironment(env);
    std::cout << "[PROBE] Unsigned 1-byte tampered .wasm accepted by wasm3 without .spkg: "
              << (accepted_without_sig ? "TRUE (VULNERABLE)" : "FALSE") << "\n";
    return accepted_without_sig;
}

int main(int argc, char **argv) {
    if (argc < 3) return 2;
    const std::string build_dir = argv[1];
    const std::string out_json = argv[2];
    const size_t iters = (argc >= 4) ? static_cast<size_t>(std::stoull(argv[3])) : 100000;

    std::vector<std::string> native_rows;
    run_native("iec104_guard", native_iec104,
               {0x68,0x0E,0,0,0,0, 1,1,3,0, 1,0,1,0,0,1}, iters, native_rows);
    run_native("modbus_mbap_guard", native_modbus,
               {0,1,0,0,0,6, 1,3,0,0,0,2}, iters, native_rows);
    run_native("dnp3_crc_guard", native_dnp3,
               {0x05,0x64,5,0xC4,1,0,2,0,0,0, 0xC0,0xC0,1}, iters, native_rows);
    run_native("canfd_j1939_guard", native_canfd,
               {1,0,0,0, 8,4,0,0, 1,2,3,4,5,6,7,8}, iters, native_rows);
    run_native("gtpu_ext_hdr_guard", native_gtpu,
               {0x30,0xFF, 0,8, 0,0,0x10,1, 0,0,0,0}, iters, native_rows);
    const char *hl7 = "\x0BMSH|^~\\&|HIS||LAB||2026||ORM^O01|1|P|2.5\x1C\x0D";
    run_native("hl7_mllp_guard", native_hl7,
               std::vector<uint8_t>(reinterpret_cast<const uint8_t *>(hl7),
                                    reinterpret_cast<const uint8_t *>(hl7) + std::strlen(hl7)),
               iters, native_rows);

    // Measure real dlopen load time of installed Flagship .so plugins
    std::vector<std::string> dl_rows;
    const char *plugins[] = {
        "/usr/local/lib/blackbox/ics_guard_dissector_plugin.so",
        "/usr/local/lib/blackbox/net_guard_dissector_plugin.so",
        "/usr/local/lib/blackbox/ccsds_guard_dissector_plugin.so",
        "/usr/local/lib/blackbox/motion_guard_dissector_plugin.so",
        "/usr/local/lib/blackbox/vision_guard_dissector_plugin.so",
    };
    for (const char *p : plugins) {
        const auto t0 = std::chrono::steady_clock::now();
        void *h = dlopen(p, RTLD_NOW);
        const auto t1 = std::chrono::steady_clock::now();
        const double us = std::chrono::duration<double, std::micro>(t1 - t0).count();
        const bool ok = (h != nullptr);
        if (h) dlclose(h);
        std::cout << "[DLOPEN] " << p << " | ok=" << ok << " | load=" << us << " us\n";
        dl_rows.push_back("    {\"path\": \"" + std::string(p) + "\", \"loaded\": " +
                          std::string(ok ? "true" : "false") + ", \"load_us\": " + std::to_string(us) + "}");
    }

    const bool unsigned_tamper_vuln = test_unsigned_wasm_tamper_accepted(build_dir + "/modbus_mbap_guard.wasm");

    std::ofstream ofs(out_json);
    ofs << "{\n  \"native_benchmarks\": [\n";
    for (size_t i = 0; i < native_rows.size(); ++i)
        ofs << native_rows[i] << (i + 1 < native_rows.size() ? "," : "") << "\n";
    ofs << "  ],\n  \"dlopen_plugins\": [\n";
    for (size_t i = 0; i < dl_rows.size(); ++i)
        ofs << dl_rows[i] << (i + 1 < dl_rows.size() ? "," : "") << "\n";
    ofs << "  ],\n  \"unsigned_1byte_tamper_accepted\": " << (unsigned_tamper_vuln ? "true" : "false") << "\n}\n";
    return 0;
}
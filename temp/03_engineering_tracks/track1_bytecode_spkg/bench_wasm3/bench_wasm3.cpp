// File: bench_wasm3.cpp
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real embedded wasm3 (libm3.a) functional test + 100K-frame latency benchmark
// across all 25 Rust #![no_std] dissectors (abi.hpp verdicts: 0/2/3, PKT_OFFSET=0x1000).

#include <wasm3.h>
#include <m3_env.h>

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

static constexpr uint32_t PKT_OFFSET = 0x1000;
static constexpr int32_t V_PASS = 0;
static constexpr int32_t V_ALERT = 2;
static constexpr int32_t V_DROP = 3;

struct WasmHandle {
    IM3Environment env{nullptr};
    IM3Runtime runtime{nullptr};
    IM3Module module{nullptr};
    IM3Function dissect_fn{nullptr};
    std::vector<uint8_t> bytes;
    double load_us{0.0};

    ~WasmHandle() {
        if (runtime) m3_FreeRuntime(runtime);
        if (env) m3_FreeEnvironment(env);
    }
};

static bool load_wasm(const std::string &path, WasmHandle &h) {
    std::ifstream ifs(path, std::ios::binary | std::ios::ate);
    if (!ifs) {
        std::cerr << "[FAIL] Cannot open " << path << "\n";
        return false;
    }
    const std::streamoff pos = ifs.tellg();
    if (pos <= 0 || pos > 16 * 1024 * 1024) {
        std::cerr << "[FAIL] Invalid file size for " << path << "\n";
        return false;
    }
    const auto sz = static_cast<size_t>(pos);
    ifs.seekg(0);
    h.bytes.resize(sz);
    ifs.read(reinterpret_cast<char *>(h.bytes.data()), static_cast<std::streamsize>(sz));

    const auto t0 = std::chrono::steady_clock::now();
    h.env = m3_NewEnvironment();
    h.runtime = m3_NewRuntime(h.env, 65536, nullptr);
    if (!h.env || !h.runtime) return false;
    if (M3Result r = m3_ParseModule(h.env, &h.module, h.bytes.data(), static_cast<uint32_t>(h.bytes.size()))) {
        std::cerr << "[FAIL] m3_ParseModule(" << path << "): " << r << "\n";
        return false;
    }
    if (M3Result r = m3_LoadModule(h.runtime, h.module)) {
        std::cerr << "[FAIL] m3_LoadModule(" << path << "): " << r << "\n";
        m3_FreeModule(h.module);
        h.module = nullptr;
        return false;
    }
    if (M3Result r = m3_FindFunction(&h.dissect_fn, h.runtime, "sentinel_dissect"); r || !h.dissect_fn) {
        std::cerr << "[FAIL] missing sentinel_dissect in " << path << "\n";
        return false;
    }
    const auto t1 = std::chrono::steady_clock::now();
    h.load_us = std::chrono::duration<double, std::micro>(t1 - t0).count();
    return true;
}

static bool call_dissect(WasmHandle &h, const std::vector<uint8_t> &frame, int32_t &out_verdict) {
    size_t mem_size = 0;
    uint8_t *mem_base = m3_GetMemory(h.module, &mem_size, 0);
    if (!mem_base || mem_size < PKT_OFFSET + frame.size()) return false;
    if (!frame.empty()) std::memcpy(mem_base + PKT_OFFSET, frame.data(), frame.size());
    if (M3Result r = m3_CallV(h.dissect_fn, PKT_OFFSET, static_cast<uint32_t>(frame.size()))) {
        std::cerr << "[FAIL] wasm3 trap: " << r << "\n";
        return false;
    }
    out_verdict = 0;
    m3_GetResultsV(h.dissect_fn, &out_verdict);
    return true;
}

struct VectorCase {
    const char *label;
    std::vector<uint8_t> frame;
    int32_t expected;
};

struct ModuleSpec {
    std::string name;
    std::vector<VectorCase> cases;
};

template <size_t N>
static std::vector<uint8_t> bytes_lit(const char (&s)[N]) {
    return std::vector<uint8_t>(reinterpret_cast<const uint8_t *>(s),
                                reinterpret_cast<const uint8_t *>(s) + (N - 1));
}

static std::vector<uint8_t> str_of(const char *s) {
    const auto *p = reinterpret_cast<const uint8_t *>(s);
    return std::vector<uint8_t>(p, p + std::strlen(s));
}

static std::vector<uint8_t> hl7_frame(const char *body) {
    std::vector<uint8_t> v{0x0B};
    const auto *p = reinterpret_cast<const uint8_t *>(body);
    v.insert(v.end(), p, p + std::strlen(body));
    v.push_back(0x1C);
    v.push_back(0x0D);
    return v;
}

struct BenchRow {
    std::string name;
    size_t wasm_bytes;
    double load_us;
    size_t vectors_passed;
    size_t iters;
    double mean_ns;
    double p50_ns;
    double p95_ns;
    double p99_ns;
    double max_ns;
};

int main(int argc, char **argv) {
    if (argc < 3) {
        std::cerr << "Usage: bench_wasm3 <build_dir> <out_json> [iterations]\n";
        return 2;
    }
    const std::string build_dir = argv[1];
    const std::string out_json = argv[2];
    const size_t iters = (argc >= 4) ? static_cast<size_t>(std::stoull(argv[3])) : 100000;

    std::vector<ModuleSpec> specs = {
        {"iec104_guard", {
            {"empty", {}, V_PASS}, {"short", {0x68, 0x04}, V_ALERT},
            {"benign_i1", {0x68,0x0E,0x00,0x00,0x00,0x00, 0x01,0x01,0x03,0x00, 0x01,0x00,0x01,0x00,0x00,0x01}, V_PASS},
            {"attack_t45_cot6", {0x68,0x0E,0x00,0x00,0x00,0x00, 0x2D,0x01,0x06,0x00, 0x01,0x00,0x01,0x00,0x00,0x01}, V_DROP}
        }},
        {"dnp3_crc_guard", {
            {"short", {0x05,0x64}, V_ALERT},
            {"benign_read", {0x05,0x64,0x05,0xC4,0x01,0x00,0x02,0x00,0x00,0x00, 0xC0,0xC0,0x01}, V_PASS},
            {"attack_dir_op", {0x05,0x64,0x05,0xC4,0x01,0x00,0x02,0x00,0x00,0x00, 0xC0,0xC0,0x05}, V_DROP}
        }},
        {"modbus_mbap_guard", {
            {"short", {0x00,0x01,0x00,0x00}, V_ALERT},
            {"benign_fc03", {0x00,0x01,0x00,0x00,0x00,0x06, 0x01,0x03,0x00,0x00,0x00,0x02}, V_PASS},
            {"attack_fc05", {0x00,0x01,0x00,0x00,0x00,0x06, 0x01,0x05,0x00,0x01,0xFF,0x00}, V_DROP}
        }},
        {"opcua_binary_guard", {
            {"short", {'H','E','L'}, V_ALERT},
            {"benign_hel", {'H','E','L','F', 0x20,0x00,0x00,0x00}, V_PASS},
            {"attack_clo", {'C','L','O','F', 0x10,0x00,0x00,0x00}, V_DROP}
        }},
        {"bacnet_bvll_guard", {
            {"short", {0x81,0x0A}, V_ALERT},
            {"benign_read", {0x81,0x0A,0x00,0x0A, 0x01,0x00, 0x00,0x01,0x01,0x0C}, V_PASS},
            {"attack_reinit", {0x81,0x0A,0x00,0x0A, 0x01,0x00, 0x00,0x01,0x01,0x14}, V_DROP}
        }},
        {"profinet_dcp_guard", {
            {"short", {0x00,0x01}, V_ALERT},
            {"benign_ident", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0x92, 0xFE,0xFE, 0x05,0x00, 0,0,0,0,0,0,0,0}, V_PASS},
            {"attack_dcpset", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0x92, 0xFE,0xFD, 0x04,0x00, 0,0,0,0,0,0,0,0}, V_DROP}
        }},
        {"ethercat_lrw_guard", {
            {"short", {0,0,0,0}, V_ALERT},
            {"benign_lrw", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0xA4, 0x0C,0x10, 12,0,0,0,0,0,0,0,0,0,0,0}, V_PASS},
            {"attack_bwr", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0xA4, 0x0C,0x10, 8,0,0,0,0,0,0,0,0,0,0,0}, V_DROP}
        }},
        {"goose_ber_guard", {
            {"short", {0,0,0,0}, V_ALERT},
            {"benign_goose", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0xB8, 0x00,0x01, 0x00,0x0A, 0x00,0,0,0, 0x61,0x02}, V_PASS},
            {"attack_simbit", {0,0,0,0,0,0, 0,0,0,0,0,0, 0x88,0xB8, 0x00,0x01, 0x00,0x0A, 0x80,0,0,0, 0x61,0x02}, V_DROP}
        }},
        {"knxnet_ip_guard", {
            {"short", {0x06,0x10}, V_ALERT},
            {"benign_search", {0x06,0x10, 0x02,0x01, 0x00,0x08, 0x00,0x00}, V_PASS},
            {"attack_reset", {0x06,0x10, 0x02,0x07, 0x00,0x08, 0x00,0x00}, V_DROP}
        }},
        {"mqtt_sparkplugb_guard", {
            {"short", {0x30,0x02}, V_ALERT},
            {"benign_ndata", bytes_lit("\x30\x16\x00\x14spBv1.0/g/NDATA/n1"), V_PASS},
            {"attack_ncmd", bytes_lit("\x30\x15\x00\x13spBv1.0/g/NCMD/n1"), V_DROP}
        }},
        {"ccsds_tm_tc_guard", {
            {"short", {0x08,0x01}, V_ALERT},
            {"benign_tm", {0x00,0x10, 0xC0,0x00, 0x00,0x03, 1,2,3,4}, V_PASS},
            {"attack_tc_crit", {0x11,0x01, 0xC0,0x00, 0x00,0x03, 1,2,3,4}, V_DROP}
        }},
        {"stanag_4586_guard", {
            {"short", {0x53,0x34}, V_ALERT},
            {"benign_stat", {0x53,0x34, 0x00,0x0C, 0x01,0x00, 0x00,0x05, 0,0,0,0}, V_PASS},
            {"attack_steer", {0x53,0x34, 0x00,0x0C, 0x2A,0x00, 0x00,0x05, 0,0,0,0}, V_DROP}
        }},
        {"mavlink_v2_sig_guard", {
            {"short", {0xFD,0x01}, V_ALERT},
            {"benign_hb", {0xFD,0x02, 0x00,0x00, 0x01,0x01,0x01, 0x00,0x00,0x00, 0,0, 0,0}, V_PASS},
            {"attack_unsign76", {0xFD,0x02, 0x00,0x00, 0x01,0x01,0x01, 76,0x00,0x00, 0,0, 0,0}, V_DROP}
        }},
        {"canfd_j1939_guard", {
            {"short", {0x01,0x02}, V_ALERT},
            {"benign_can", {0x01,0x00,0x00,0x00, 0x08,0x04,0,0, 1,2,3,4,5,6,7,8}, V_PASS},
            {"attack_ef00", {0x00,0x00,0xEF,0x80, 0x08,0x04,0,0, 1,2,3,4,5,6,7,8}, V_DROP}
        }},
        {"gtpu_ext_hdr_guard", {
            {"short", {0x30,0xFF}, V_ALERT},
            {"benign_gtpu", {0x30,0xFF, 0x00,0x08, 0x00,0x00,0x10,0x01, 0,0,0,0}, V_PASS},
            {"attack_teid_ff", {0x30,0xFF, 0x00,0x08, 0xFF,0xFF,0xFF,0xFF, 0,0,0,0}, V_DROP}
        }},
        {"bgp_bmp_guard", {
            {"short", {0xFF,0xFF}, V_ALERT},
            {"benign_keepalive", {0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF, 0x00,0x13, 0x04}, V_PASS},
            {"attack_notify", {0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF,0xFF, 0x00,0x15, 0x03, 0x01,0x01}, V_DROP}
        }},
        {"ptp_v2_sync_guard", {
            {"short", {0x00,0x02}, V_ALERT},
            {"benign_sync", std::vector<uint8_t>(44, 0x00), V_PASS},
            {"attack_ann_p0", std::vector<uint8_t>(64, 0x00), V_DROP}
        }},
        {"fix_itch_guard", {
            {"short", {'A',0}, V_ALERT},
            {"benign_add", {'A',0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0, 0,0,0,100, 0,0,0,0,0,0,0,0, 0,0,0x27,0x10}, V_PASS},
            {"attack_fatfinger", {'A',0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0, 0x01,0x00,0x00,0x00, 0,0,0,0,0,0,0,0, 0,0,0x27,0x10}, V_DROP}
        }},
        {"coap_dtls_guard", {
            {"short", {0x40,0x01}, V_ALERT},
            {"benign_get", {0x40,0x01, 0x00,0x01}, V_PASS},
            {"attack_post", {0x40,0x02, 0x00,0x01}, V_DROP}
        }},
        {"lorawan_phy_guard", {
            {"short", {0x40,0x01}, V_ALERT},
            {"benign_unconf", {0x40, 1,2,3,4, 0x00, 0,0, 1,2,3,4}, V_PASS},
            {"attack_down_conf", {0xA0, 1,2,3,4, 0x00, 0,0, 1,2,3,4}, V_DROP}
        }},
        {"zigbee_zcl_guard", {
            {"short", {0x00,0x01}, V_ALERT},
            {"benign_read", {0x00, 0x01, 0x00}, V_PASS},
            {"attack_unlock", {0x01, 0x01, 0x01}, V_DROP}
        }},
        {"gige_gvsp_guard", {
            {"short", {0x42,0x01}, V_ALERT},
            {"benign_disc", {0x42,0x01, 0x00,0x02, 0x00,0x00, 0x00,0x01}, V_PASS},
            {"attack_writereg", {0x42,0x01, 0x00,0x82, 0x00,0x00, 0x00,0x02}, V_DROP}
        }},
        {"rtsp_sdp_guard", {
            {"short", {'O','P'}, V_ALERT},
            {"benign_opt", str_of("OPTIONS * RTSP/1.0\r\nCSeq: 1\r\n"), V_PASS},
            {"attack_teardown", str_of("TEARDOWN rtsp://cam/stream RTSP/1.0\r\n"), V_DROP}
        }},
        {"dicom_dimse_guard", {
            {"short", {0x01,0x00}, V_ALERT},
            {"benign_assoc", {0x01,0x00, 0x00,0x00, 0x00,0x02, 0x00,0x01}, V_PASS},
            {"attack_abort", {0x07,0x00, 0x00,0x00, 0x00,0x02, 0x00,0x00}, V_DROP}
        }},
        {"hl7_mllp_guard", {
            {"short", {0x0B,'M'}, V_ALERT},
            {"benign_orm", hl7_frame("MSH|^~\\&|HIS||LAB||2026||ORM^O01|1|P|2.5"), V_PASS},
            {"attack_override", hl7_frame("MSH|^~\\&|HIS||LAB||2026||RXO|OVERRIDE"), V_DROP}
        }},
    };

    for (auto &s : specs) {
        if (s.name == "ptp_v2_sync_guard") {
            s.cases[1].frame[0] = 0x00; s.cases[1].frame[1] = 0x02;
            s.cases[2].frame[0] = 0x0B; s.cases[2].frame[1] = 0x02; s.cases[2].frame[47] = 0x00;
        }
    }

    std::vector<BenchRow> rows;
    for (const auto &s : specs) {
        WasmHandle h;
        const std::string path = build_dir + "/" + s.name + ".wasm";
        if (!load_wasm(path, h)) return 1;

        size_t ok_cnt = 0;
        for (const auto &c : s.cases) {
            int32_t got = -1;
            if (!call_dissect(h, c.frame, got) || got != c.expected) {
                std::cerr << "[FAIL] " << s.name << "::" << c.label
                          << " got=" << got << " expected=" << c.expected << "\n";
                return 1;
            }
            ok_cnt++;
        }

        const auto &bench_frame = s.cases[1].frame;
        int32_t sink = 0;
        for (size_t i = 0; i < 1000; ++i) {
            if (!call_dissect(h, bench_frame, sink)) return 1;
        }
        std::vector<double> samples_ns;
        samples_ns.reserve(iters);
        for (size_t i = 0; i < iters; ++i) {
            const auto t0 = std::chrono::steady_clock::now();
            if (!call_dissect(h, bench_frame, sink)) return 1;
            const auto t1 = std::chrono::steady_clock::now();
            samples_ns.push_back(std::chrono::duration<double, std::nano>(t1 - t0).count());
        }
        std::sort(samples_ns.begin(), samples_ns.end());
        const double mean = std::accumulate(samples_ns.begin(), samples_ns.end(), 0.0) / static_cast<double>(samples_ns.size());
        const auto pct = [&](double q) -> double {
            const size_t idx = std::min(samples_ns.size() - 1, static_cast<size_t>(q * static_cast<double>(samples_ns.size())));
            return samples_ns[idx];
        };
        BenchRow r{s.name, h.bytes.size(), h.load_us, ok_cnt, iters, mean, pct(0.50), pct(0.95), pct(0.99), samples_ns.back()};
        std::cout << std::fixed << std::setprecision(1)
                  << "[PASS] " << std::left << std::setw(23) << r.name
                  << " | wasm=" << std::setw(3) << r.wasm_bytes << " B"
                  << " | load=" << std::setw(5) << r.load_us << " us"
                  << " | vec=" << r.vectors_passed << "/" << s.cases.size()
                  << " | mean=" << std::setw(5) << r.mean_ns << " ns"
                  << " | p99=" << std::setw(5) << r.p99_ns << " ns"
                  << " | max=" << r.max_ns << " ns\n";
        rows.push_back(r);
    }

    std::ofstream ofs(out_json);
    ofs << std::fixed << std::setprecision(2) << "{\n  \"suite\": \"wasm3_all_25\",\n  \"modules\": [\n";
    for (size_t i = 0; i < rows.size(); ++i) {
        const auto &r = rows[i];
        ofs << "    {\"name\": \"" << r.name << "\", \"wasm_bytes\": " << r.wasm_bytes
            << ", \"load_us\": " << r.load_us << ", \"vectors_passed\": " << r.vectors_passed
            << ", \"iters\": " << r.iters << ", \"mean_ns\": " << r.mean_ns
            << ", \"p50_ns\": " << r.p50_ns << ", \"p95_ns\": " << r.p95_ns
            << ", \"p99_ns\": " << r.p99_ns << ", \"max_ns\": " << r.max_ns << "}"
            << (i + 1 < rows.size() ? "," : "") << "\n";
    }
    ofs << "  ]\n}\n";
    std::cout << "\n[SUMMARY] WASM3 BENCHMARK PASS=" << rows.size() << "/25 | json=" << out_json << "\n";
    return 0;
}
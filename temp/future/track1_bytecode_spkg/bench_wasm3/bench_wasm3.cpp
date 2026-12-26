// File: bench_wasm3.cpp
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real embedded wasm3 (libm3.a) functional & latency benchmark matching
// blackbox-sentinel/src/sdk/WasmSandbox.cpp (PKT_OFFSET = 0x1000, abi.hpp verdicts).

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
static constexpr int32_t VERDICT_PASS = 0;
static constexpr int32_t VERDICT_ALERT = 2;
static constexpr int32_t VERDICT_KERNEL_DROP = 3;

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
    const auto sz = static_cast<size_t>(ifs.tellg());
    ifs.seekg(0);
    h.bytes.resize(sz);
    ifs.read(reinterpret_cast<char *>(h.bytes.data()), static_cast<std::streamsize>(sz));

    const auto t0 = std::chrono::steady_clock::now();
    h.env = m3_NewEnvironment();
    h.runtime = m3_NewRuntime(h.env, 65536, nullptr);
    if (!h.env || !h.runtime) {
        return false;
    }
    M3Result res = m3_ParseModule(h.env, &h.module, h.bytes.data(), static_cast<uint32_t>(h.bytes.size()));
    if (res) {
        std::cerr << "[FAIL] m3_ParseModule: " << res << "\n";
        return false;
    }
    res = m3_LoadModule(h.runtime, h.module);
    if (res) {
        std::cerr << "[FAIL] m3_LoadModule: " << res << "\n";
        m3_FreeModule(h.module);
        h.module = nullptr;
        return false;
    }
    res = m3_FindFunction(&h.dissect_fn, h.runtime, "sentinel_dissect");
    if (res || !h.dissect_fn) {
        std::cerr << "[FAIL] missing export sentinel_dissect: " << (res ? res : "null") << "\n";
        return false;
    }
    const auto t1 = std::chrono::steady_clock::now();
    h.load_us = std::chrono::duration<double, std::micro>(t1 - t0).count();
    return true;
}

static bool call_dissect(WasmHandle &h, const std::vector<uint8_t> &frame, int32_t &out_verdict) {
    size_t mem_size = 0;
    uint8_t *mem_base = m3_GetMemory(h.module, &mem_size, 0);
    if (!mem_base || mem_size < PKT_OFFSET + frame.size()) {
        std::cerr << "[FAIL] linear memory too small (" << mem_size << " B)\n";
        return false;
    }
    if (!frame.empty()) {
        std::memcpy(mem_base + PKT_OFFSET, frame.data(), frame.size());
    }
    M3Result res = m3_CallV(h.dissect_fn, PKT_OFFSET, static_cast<uint32_t>(frame.size()));
    if (res) {
        std::cerr << "[FAIL] wasm3 trap: " << res << "\n";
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

static bool run_suite(const std::string &name,
                      const std::string &wasm_path,
                      const std::vector<VectorCase> &cases,
                      const std::vector<uint8_t> &bench_frame,
                      size_t iterations) {
    WasmHandle h;
    if (!load_wasm(wasm_path, h)) {
        return false;
    }
    int ok = 0;
    for (const auto &c : cases) {
        int32_t got = -1;
        if (!call_dissect(h, c.frame, got)) {
            return false;
        }
        if (got != c.expected) {
            std::cerr << "[FAIL] " << name << " :: " << c.label
                      << " got=" << got << " expected=" << c.expected << "\n";
            return false;
        }
        ok++;
    }

    // Warmup
    int32_t sink = 0;
    for (size_t i = 0; i < 1000; ++i) {
        if (!call_dissect(h, bench_frame, sink)) return false;
    }

    std::vector<double> samples_ns;
    samples_ns.reserve(iterations);
    for (size_t i = 0; i < iterations; ++i) {
        const auto t0 = std::chrono::steady_clock::now();
        if (!call_dissect(h, bench_frame, sink)) return false;
        const auto t1 = std::chrono::steady_clock::now();
        samples_ns.push_back(std::chrono::duration<double, std::nano>(t1 - t0).count());
    }
    std::sort(samples_ns.begin(), samples_ns.end());
    const double sum = std::accumulate(samples_ns.begin(), samples_ns.end(), 0.0);
    const double mean = sum / static_cast<double>(samples_ns.size());
    const auto pct = [&](double q) -> double {
        const size_t idx = std::min(samples_ns.size() - 1,
                                    static_cast<size_t>(q * static_cast<double>(samples_ns.size())));
        return samples_ns[idx];
    };

    std::cout << std::fixed << std::setprecision(1)
              << "[PASS] " << name
              << " | wasm=" << h.bytes.size() << " B"
              << " | load=" << h.load_us << " us"
              << " | vectors=" << ok << "/" << cases.size()
              << " | iters=" << iterations
              << " | mean=" << mean << " ns"
              << " | p50=" << pct(0.50) << " ns"
              << " | p95=" << pct(0.95) << " ns"
              << " | p99=" << pct(0.99) << " ns"
              << " | max=" << samples_ns.back() << " ns\n";
    return true;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        std::cerr << "Usage: bench_wasm3 <modbus.wasm> <iec104.wasm> [iterations]\n";
        return 2;
    }
    const std::string modbus_wasm = argv[1];
    const std::string iec104_wasm = argv[2];
    const size_t iters = (argc >= 4) ? static_cast<size_t>(std::stoull(argv[3])) : 100000;

    const std::vector<uint8_t> modbus_read_fc03 = {
        0x00, 0x01, 0x00, 0x00, 0x00, 0x06, 0x01, 0x03, 0x00, 0x00, 0x00, 0x02
    };
    const std::vector<VectorCase> modbus_cases = {
        {"empty", {}, VERDICT_PASS},
        {"truncated", {0x00, 0x01, 0x00, 0x00}, VERDICT_ALERT},
        {"bad_proto_id", {0x00, 0x01, 0x00, 0x01, 0x00, 0x06, 0x01, 0x03, 0x00, 0x00, 0x00, 0x01}, VERDICT_ALERT},
        {"benign_fc03", modbus_read_fc03, VERDICT_PASS},
        {"attack_fc05", {0x00, 0x01, 0x00, 0x00, 0x00, 0x06, 0x01, 0x05, 0x00, 0x01, 0xFF, 0x00}, VERDICT_KERNEL_DROP},
        {"attack_fc06", {0x00, 0x02, 0x00, 0x00, 0x00, 0x06, 0x01, 0x06, 0x00, 0x10, 0x12, 0x34}, VERDICT_KERNEL_DROP},
        {"attack_fc08_diag", {0x00, 0x03, 0x00, 0x00, 0x00, 0x06, 0x01, 0x08, 0x00, 0x00, 0x00, 0x00}, VERDICT_KERNEL_DROP},
        {"smuggled_len_255", {0x00, 0x04, 0x00, 0x00, 0x00, 0xFF, 0x01, 0x03}, VERDICT_KERNEL_DROP},
    };

    const std::vector<uint8_t> iec104_benign_t1 = {
        0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x01, 0x01, 0x03, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x01
    };
    const std::vector<VectorCase> iec104_cases = {
        {"empty", {}, VERDICT_PASS},
        {"truncated", {0x68, 0x04, 0x00}, VERDICT_ALERT},
        {"bad_start", {0xAA, 0x04, 0x07, 0x00, 0x00, 0x00}, VERDICT_ALERT},
        {"uframe_startdt", {0x68, 0x04, 0x07, 0x00, 0x00, 0x00}, VERDICT_PASS},
        {"benign_i_type1", iec104_benign_t1, VERDICT_PASS},
        {"attack_t45_cot6", {0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x2D, 0x01, 0x06, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x01}, VERDICT_KERNEL_DROP},
        {"attack_t46_cot8", {0x68, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x2E, 0x01, 0x08, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00, 0x02}, VERDICT_KERNEL_DROP},
        {"bad_apdu_len_254", {0x68, 0xFE, 0x00, 0x00, 0x00, 0x00}, VERDICT_KERNEL_DROP},
    };

    const bool ok1 = run_suite("modbus_mbap_guard", modbus_wasm, modbus_cases, modbus_read_fc03, iters);
    const bool ok2 = run_suite("iec104_guard", iec104_wasm, iec104_cases, iec104_benign_t1, iters);
    return (ok1 && ok2) ? 0 : 1;
}
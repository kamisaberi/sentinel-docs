// File: /home/kami/sentinel-docs/temp/future/track3_paper_c_libfuzzer/replay_main.cpp
// Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran

#include "sentinel/sdk/abi.hpp"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>

extern "C" const SentinelPluginDescriptor *sentinel_plugin_get_descriptor(void);

static void apply_selector(uint8_t selector, SentinelRawPacket &pkt) noexcept {
    pkt.timestamp_ns = 1700000000000000000ULL + static_cast<uint64_t>(selector) * 100000ULL;
    pkt.transport_proto = 0;
    pkt.network_proto = 0;
    pkt.reserved = 0;
#if defined(FUZZ_TARGET_ICS)
    pkt.transport_proto = (selector & 1U) ? 6U : 0U;
#elif defined(FUZZ_TARGET_CCSDS)
    pkt.transport_proto = (selector & 1U) ? 17U : 0U;
#elif defined(FUZZ_TARGET_NET)
    const uint8_t m = selector % 5U;
    if (m == 0U)      { pkt.network_proto = 0x88B8U; }
    else if (m == 1U) { pkt.network_proto = 0x88BAU; }
    else if (m == 2U) { pkt.transport_proto = 17U; }
    else if (m == 3U) { pkt.transport_proto = 6U; }
    else              { pkt.transport_proto = 132U; }
#elif defined(FUZZ_TARGET_MOTION)
    const uint8_t m = selector % 4U;
    if (m == 0U)      { pkt.reserved = 1U; }
    else if (m == 1U) { pkt.reserved = 2U; }
    else if (m == 2U) { pkt.network_proto = 0x88A4U; }
#elif defined(FUZZ_TARGET_VISION)
    const uint8_t m = selector % 5U;
    if (m == 0U)      { pkt.reserved = 4U; }
    else if (m == 1U) { pkt.reserved = 2U; }
    else if (m == 2U) { pkt.transport_proto = 17U; }
    else if (m == 3U) { pkt.transport_proto = 6U; }
#endif
}

int main(int argc, char **argv) {
    if (argc < 2) {
        std::cerr << "Usage: replay_fuzz_* <corpus_dir> [--json]\n";
        return 2;
    }
    const std::filesystem::path dir(argv[1]);
    const bool json_mode = (argc >= 3 && std::string(argv[2]) == "--json");

    const auto *desc = sentinel_plugin_get_descriptor();
    if (!desc || !desc->init_fn || !desc->dissect_fn) {
        std::cerr << "Failed to load plugin descriptor\n";
        return 1;
    }
    desc->init_fn(nullptr);

    std::vector<std::filesystem::path> files;
    if (std::filesystem::exists(dir)) {
        for (const auto &entry : std::filesystem::directory_iterator(dir)) {
            if (entry.is_regular_file()) {
                files.push_back(entry.path());
            }
        }
    }
    std::sort(files.begin(), files.end());

    uint64_t total = 0, pass_cnt = 0, drop_cnt = 0, other_cnt = 0;
    std::map<uint32_t, uint64_t> rule_counts;
    std::vector<double> lat_ns;
    lat_ns.reserve(files.size());

    for (const auto &fp : files) {
        std::ifstream ifs(fp, std::ios::binary);
        std::vector<uint8_t> buf((std::istreambuf_iterator<char>(ifs)), std::istreambuf_iterator<char>());
        SentinelRawPacket pkt{};
        if (!buf.empty()) {
            apply_selector(buf[0], pkt);
            pkt.data = buf.data() + 1;
            pkt.length = buf.size() - 1;
        }
        const auto t0 = std::chrono::steady_clock::now();
        const auto res = desc->dissect_fn(&pkt);
        const auto t1 = std::chrono::steady_clock::now();
        lat_ns.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count()));

        ++total;
        if (res.verdict == SENTINEL_VERDICT_PASS) {
            ++pass_cnt;
        } else if (res.verdict == SENTINEL_VERDICT_KERNEL_DROP) {
            ++drop_cnt;
            ++rule_counts[res.rule_id];
        } else {
            ++other_cnt;
        }
    }

    if (desc->shutdown_fn) {
        desc->shutdown_fn();
    }

    std::sort(lat_ns.begin(), lat_ns.end());
    auto pct = [&](double q) -> double {
        if (lat_ns.empty()) return 0.0;
        const size_t idx = std::min<size_t>(static_cast<size_t>(q * (lat_ns.size() - 1)), lat_ns.size() - 1);
        return lat_ns[idx];
    };

    if (json_mode) {
        std::cout << "{\"plugin\":\"" << desc->plugin_id << "\",\"total\":" << total
                  << ",\"pass\":" << pass_cnt << ",\"drop\":" << drop_cnt
                  << ",\"other\":" << other_cnt
                  << ",\"p50_ns\":" << pct(0.50) << ",\"p95_ns\":" << pct(0.95)
                  << ",\"p99_ns\":" << pct(0.99) << ",\"rules\":{";
        bool first = true;
        for (const auto &[k, v] : rule_counts) {
            if (!first) std::cout << ",";
            first = false;
            std::cout << "\"" << k << "\":" << v;
        }
        std::cout << "}}\n";
    } else {
        std::cout << "[REPLAY] " << desc->plugin_id << " total=" << total
                  << " pass=" << pass_cnt << " drop=" << drop_cnt
                  << " p50_ns=" << pct(0.50) << " p99_ns=" << pct(0.99) << "\n";
    }
    return 0;
}
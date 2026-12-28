// File: /home/kami/sentinel-docs/temp/future/track3_paper_c_libfuzzer/bench_10k/bench_prod_so_10k.cpp
// Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran

#include "sentinel/sdk/abi.hpp"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <dlfcn.h>
#include <fstream>
#include <iostream>
#include <sys/resource.h>
#include <vector>

using GetDescFn = const SentinelPluginDescriptor *(*)(void);

static std::vector<std::vector<uint8_t>> load_pcap(const char *path) {
    std::ifstream ifs(path, std::ios::binary);
    std::vector<uint8_t> raw((std::istreambuf_iterator<char>(ifs)), std::istreambuf_iterator<char>());
    std::vector<std::vector<uint8_t>> frames;
    if (raw.size() < 24) return frames;
    size_t pos = 24;
    while (pos + 16 <= raw.size()) {
        uint32_t incl_len = 0;
        std::memcpy(&incl_len, raw.data() + pos + 8, 4);
        pos += 16;
        if (pos + incl_len > raw.size()) break;
        frames.emplace_back(raw.data() + pos, raw.data() + pos + incl_len);
        pos += incl_len;
    }
    return frames;
}

static void infer_meta(const std::vector<uint8_t> &fr, SentinelRawPacket &pkt) noexcept {
    pkt.ingress_ifindex = 0;
    pkt.transport_proto = 0;
    pkt.network_proto = 0;
    pkt.reserved = 0;
    if (fr.size() >= 14) {
        const uint16_t et = (static_cast<uint16_t>(fr[12]) << 8) | fr[13];
        if (et == 0x88B8 || et == 0x88BA || et == 0x88A4) {
            pkt.network_proto = et;
            return;
        }
        if (et == 0x0800 && fr.size() >= 24) {
            pkt.network_proto = 0x0800;
            pkt.transport_proto = fr[23];
            return;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        std::cerr << "Usage: bench_prod_so_10k <pcap> <plugin.so> [loops=10] [json=0]\n";
        return 2;
    }
    const char *pcap_path = argv[1];
    const char *so_path = argv[2];
    const int loops = (argc >= 4) ? std::max(1, std::atoi(argv[3])) : 10;
    const bool json_mode = (argc >= 5 && std::atoi(argv[4]) != 0);

    const auto frames = load_pcap(pcap_path);
    if (frames.empty()) {
        std::cerr << "Empty or unreadable PCAP: " << pcap_path << "\n";
        return 1;
    }

    // RTLD_NODELETE prevents unsafe teardown of transitive OpenVINO/TBB globals
    void *handle = dlopen(so_path, RTLD_NOW | RTLD_LOCAL | RTLD_NODELETE);
    if (!handle) {
        std::cerr << "dlopen failed: " << dlerror() << "\n";
        return 1;
    }
    auto get_desc = reinterpret_cast<GetDescFn>(dlsym(handle, "sentinel_plugin_get_descriptor"));
    if (!get_desc) {
        std::cerr << "Missing sentinel_plugin_get_descriptor\n";
        return 1;
    }
    const auto *desc = get_desc();
    if (!desc || desc->magic != SENTINEL_SDK_MAGIC || !desc->init_fn || !desc->dissect_fn) {
        std::cerr << "Invalid descriptor magic or callbacks\n";
        return 1;
    }
    if (desc->init_fn(nullptr) != 0) {
        std::cerr << "init_fn returned non-zero\n";
        return 1;
    }

    std::vector<SentinelRawPacket> pkts(frames.size());
    for (size_t i = 0; i < frames.size(); ++i) {
        pkts[i].data = frames[i].data();
        pkts[i].length = frames[i].size();
        pkts[i].timestamp_ns = 1700000000000000000ULL + i * 100000ULL;
        infer_meta(frames[i], pkts[i]);
    }

    volatile uint64_t sink = 0;
    for (size_t i = 0; i < std::min<size_t>(500, pkts.size()); ++i) {
        sink += desc->dissect_fn(&pkts[i]).verdict;
    }

    uint64_t pass_cnt = 0, drop_cnt = 0;
    std::vector<double> lat_ns;
    lat_ns.reserve(std::min<size_t>(pkts.size(), 10000));

    const auto t_wall0 = std::chrono::steady_clock::now();
    for (int l = 0; l < loops; ++l) {
        for (size_t i = 0; i < pkts.size(); ++i) {
            if (l == 0 && i < 10000) {
                const auto a = std::chrono::steady_clock::now();
                const auto r = desc->dissect_fn(&pkts[i]);
                const auto b = std::chrono::steady_clock::now();
                lat_ns.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(b - a).count()));
                if (r.verdict == SENTINEL_VERDICT_PASS) ++pass_cnt;
                else if (r.verdict == SENTINEL_VERDICT_KERNEL_DROP) ++drop_cnt;
                sink += r.rule_id;
            } else {
                const auto r = desc->dissect_fn(&pkts[i]);
                if (r.verdict == SENTINEL_VERDICT_PASS) ++pass_cnt;
                else if (r.verdict == SENTINEL_VERDICT_KERNEL_DROP) ++drop_cnt;
                sink += r.rule_id;
            }
        }
    }
    const auto t_wall1 = std::chrono::steady_clock::now();
    const double wall_ms = std::chrono::duration<double, std::milli>(t_wall1 - t_wall0).count();
    const uint64_t total_inv = static_cast<uint64_t>(loops) * pkts.size();
    const double mpps = (static_cast<double>(total_inv) / (wall_ms / 1000.0)) / 1e6;
    const double mean_ns = (wall_ms * 1e6) / static_cast<double>(total_inv);

    std::sort(lat_ns.begin(), lat_ns.end());
    auto pct = [&](double q) -> double {
        if (lat_ns.empty()) return 0.0;
        const size_t idx = std::min<size_t>(static_cast<size_t>(q * (lat_ns.size() - 1)), lat_ns.size() - 1);
        return lat_ns[idx];
    };

    struct rusage ru {};
    getrusage(RUSAGE_SELF, &ru);

    if (json_mode) {
        std::cout << "{\"plugin\":\"" << desc->plugin_id
                  << "\",\"frames\":" << pkts.size()
                  << ",\"loops\":" << loops
                  << ",\"invocations\":" << total_inv
                  << ",\"pass\":" << pass_cnt
                  << ",\"drop\":" << drop_cnt
                  << ",\"wall_ms\":" << wall_ms
                  << ",\"mean_ns\":" << mean_ns
                  << ",\"p50_ns\":" << pct(0.50)
                  << ",\"p95_ns\":" << pct(0.95)
                  << ",\"p99_ns\":" << pct(0.99)
                  << ",\"mpps\":" << mpps
                  << ",\"peak_rss_kb\":" << ru.ru_maxrss
                  << "}" << std::endl;
    } else {
        std::cout << "[PROD-SO] " << desc->plugin_id
                  << " inv=" << total_inv << " mean_ns=" << mean_ns
                  << " p50=" << pct(0.50) << " p99=" << pct(0.99)
                  << " mpps=" << mpps << " rss_kb=" << ru.ru_maxrss << std::endl;
    }

    if (desc->shutdown_fn) desc->shutdown_fn();
    return 0;
}
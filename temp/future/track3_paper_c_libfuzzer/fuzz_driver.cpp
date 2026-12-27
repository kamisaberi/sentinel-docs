// File: /home/kami/sentinel-docs/temp/future/track3_paper_c_libfuzzer/fuzz_driver.cpp
// Author: Kamran Saberifard, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran

#include "sentinel/sdk/abi.hpp"
#include <cstdint>
#include <cstddef>
#include <cstring>

extern "C" const SentinelPluginDescriptor *sentinel_plugin_get_descriptor(void);

namespace {
const SentinelPluginDescriptor *ensure_init() {
    static const SentinelPluginDescriptor *desc = []() -> const SentinelPluginDescriptor * {
        const auto *d = sentinel_plugin_get_descriptor();
        if (d && d->init_fn) {
            d->init_fn(nullptr);
        }
        return d;
    }();
    return desc;
}

void build_packet_meta(uint8_t selector, SentinelRawPacket &pkt) noexcept {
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
    else              { pkt.reserved = 0U; pkt.network_proto = 0U; }
#elif defined(FUZZ_TARGET_VISION)
    const uint8_t m = selector % 5U;
    if (m == 0U)      { pkt.reserved = 4U; }
    else if (m == 1U) { pkt.reserved = 2U; }
    else if (m == 2U) { pkt.transport_proto = 17U; }
    else if (m == 3U) { pkt.transport_proto = 6U; }
    else              { pkt.reserved = 0U; pkt.transport_proto = 0U; }
#endif
}
} // namespace

extern "C" int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    const auto *desc = ensure_init();
    if (!desc || !desc->dissect_fn) {
        return 0;
    }

    SentinelRawPacket pkt{};
    if (size == 0) {
        pkt.data = nullptr;
        pkt.length = 0;
        (void)desc->dissect_fn(&pkt);
        return 0;
    }

    // First byte deterministically steers protocol/bus selector; remainder is wire frame
    build_packet_meta(data[0], pkt);
    pkt.data = data + 1;
    pkt.length = size - 1;
    (void)desc->dissect_fn(&pkt);
    return 0;
}
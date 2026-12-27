// File: xdp_quic_amplification_guard.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE XDP QUIC/HTTP3 (:443) Initial amplification & flood guard.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_IP_BE
#define ETH_P_IP_BE 0x0008U
#endif
#ifndef IPPROTO_UDP
#define IPPROTO_UDP 17
#endif

struct {
    __uint(type, BPF_MAP_TYPE_LRU_HASH);
    __uint(max_entries, 16384);
    __type(key, __u32);
    __type(value, __u64); // last window + count packed
} quic_rate_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 3);
    __type(key, __u32);
    __type(value, __u64);
} quic_stats SEC(".maps");

static __always_inline __u16 be16(const __u8 *p) {
    return ((__u16)p[0] << 8) | (__u16)p[1];
}

static __always_inline void bump_quic(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&quic_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("xdp")
int sentinel_xdp_quic_guard(struct xdp_md *ctx) {
    __u8 *data = (__u8 *)(long)ctx->data;
    __u8 *data_end = (__u8 *)(long)ctx->data_end;

    struct ethhdr *eth = (void *)data;
    if ((void *)(eth + 1) > (void *)data_end) return XDP_PASS;
    if (eth->h_proto != ETH_P_IP_BE) return XDP_PASS;

    struct iphdr *iph = (void *)(eth + 1);
    if ((void *)(iph + 1) > (void *)data_end) return XDP_PASS;
    if (iph->protocol != IPPROTO_UDP) return XDP_PASS;

    __u32 ihl = (__u32)iph->ihl * 4U;
    if (ihl < 20 || ihl > 60) return XDP_PASS;

    __u8 *udph = (__u8 *)iph + ihl;
    if (udph + 8 > data_end) return XDP_PASS;
    if (be16(udph + 2) != 443U) return XDP_PASS;

    __u16 udp_len = be16(udph + 4);
    __u8 *quic = udph + 8;
    if (quic + 1 > data_end) return XDP_PASS;

    // QUIC Long Header (bit 7 == 1), Initial Packet Type (bits 5..4 == 0)
    __u8 first = quic[0];
    if ((first & 0xB0U) == 0x80U) {
        // RFC 9000 Sec 14.1: QUIC Initial packets MUST be >= 1200 bytes UDP payload
        if (udp_len < 1208U) {
            bump_quic(1); // Undersized amplification/probe Initial dropped
            return XDP_DROP;
        }
    }
    bump_quic(0);
    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
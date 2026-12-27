// File: xdp_gtpu_teid_slice_guard.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE XDP 3GPP GTP-U (:2152) TEID-to-slice allowlist enforcement.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_IP_BE
#define ETH_P_IP_BE 0x0008U
#endif
#ifndef IPPROTO_UDP
#define IPPROTO_UDP 17
#endif

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 4096);
    __type(key, __u32); // host-order TEID
    __type(value, __u8);
} allowed_teids SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 4);
    __type(key, __u32);
    __type(value, __u64);
} gtpu_stats SEC(".maps");

static __always_inline __u16 be16(const __u8 *p) {
    return ((__u16)p[0] << 8) | (__u16)p[1];
}

static __always_inline __u32 be32(const __u8 *p) {
    return ((__u32)p[0] << 24) | ((__u32)p[1] << 16) | ((__u32)p[2] << 8) | (__u32)p[3];
}

static __always_inline void bump_gtpu(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&gtpu_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("xdp")
int sentinel_xdp_gtpu_guard(struct xdp_md *ctx) {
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
    if (be16(udph + 2) != 2152U) {
        bump_gtpu(0);
        return XDP_PASS;
    }

    __u8 *gtp = udph + 8;
    if (gtp + 8 > data_end) {
        bump_gtpu(3);
        return XDP_DROP;
    }
    // Check GTP version == 1 (bits 7..5) and PT == 1 (bit 4)
    if ((gtp[0] & 0xF0U) != 0x30U) {
        bump_gtpu(3);
        return XDP_DROP;
    }
    __u32 teid = be32(gtp + 4);
    if (!bpf_map_lookup_elem(&allowed_teids, &teid)) {
        bump_gtpu(2); // Unauthorized TEID slice-hop dropped
        return XDP_DROP;
    }
    bump_gtpu(1);
    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
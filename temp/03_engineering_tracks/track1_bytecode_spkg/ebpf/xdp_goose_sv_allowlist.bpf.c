// File: xdp_goose_sv_allowlist.bpf.c
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real CO-RE XDP Layer-2 IEC 61850 GOOSE (0x88B8) / SV (0x88BA) APPID allowlist.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_8021Q
#define ETH_P_8021Q 0x8100
#endif
#ifndef ETH_P_GOOSE
#define ETH_P_GOOSE 0x88B8
#endif
#ifndef ETH_P_SV
#define ETH_P_SV 0x88BA
#endif

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 2048);
    __type(key, __u16);
    __type(value, __u8);
} allowed_appid_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 4);
    __type(key, __u32);
    __type(value, __u64);
} xdp_stats_map SEC(".maps");

static __always_inline __u16 be16_read(const __u8 *p) {
    return ((__u16)p[0] << 8) | (__u16)p[1];
}

static __always_inline void bump_xdp(__u32 idx) {
    __u64 *cnt = bpf_map_lookup_elem(&xdp_stats_map, &idx);
    if (cnt) {
        __sync_fetch_and_add(cnt, 1);
    }
}

SEC("xdp")
int sentinel_xdp_goose_sv(struct xdp_md *ctx) {
    __u8 *data = (__u8 *)(long)ctx->data;
    __u8 *data_end = (__u8 *)(long)ctx->data_end;

    if (data + 14 > data_end) {
        return XDP_PASS;
    }

    __u16 ethertype = be16_read(data + 12);
    __u32 offset = 14;

    if (ethertype == ETH_P_8021Q) {
        if (data + 18 > data_end) {
            bump_xdp(3);
            return XDP_DROP;
        }
        ethertype = be16_read(data + 16);
        offset = 18;
    }

    if (ethertype != ETH_P_GOOSE && ethertype != ETH_P_SV) {
        bump_xdp(0); // Non-IEC-61850 L2 pass
        return XDP_PASS;
    }

    if (data + offset + 8 > data_end) {
        bump_xdp(3); // Truncated GOOSE/SV header
        return XDP_DROP;
    }

    __u16 appid = be16_read(data + offset);
    __u16 pdu_len = be16_read(data + offset + 2);
    if (pdu_len < 8 || data + offset + pdu_len > data_end) {
        bump_xdp(3); // Malformed length field
        return XDP_DROP;
    }

    if (!bpf_map_lookup_elem(&allowed_appid_map, &appid)) {
        bump_xdp(2); // Unauthorized APPID dropped inline
        return XDP_DROP;
    }

    bump_xdp(1); // Authorized GOOSE/SV frame passed
    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
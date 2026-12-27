// File: xdp_ptp_grandmaster_pin.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE XDP IEEE 1588v2 PTP (0x88F7) rogue grandmaster pinning filter.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_PTP
#define ETH_P_PTP 0x88F7U
#endif

struct mac_key {
    __u8 addr[6];
};

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 256);
    __type(key, struct mac_key);
    __type(value, __u8);
} pinned_gm_macs SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 3);
    __type(key, __u32);
    __type(value, __u64);
} ptp_stats SEC(".maps");

static __always_inline void bump_ptp(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&ptp_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("xdp")
int sentinel_xdp_ptp_pin(struct xdp_md *ctx) {
    __u8 *data = (__u8 *)(long)ctx->data;
    __u8 *data_end = (__u8 *)(long)ctx->data_end;

    if (data + 14 > data_end) return XDP_PASS;
    __u16 etype = ((__u16)data[12] << 8) | (__u16)data[13];
    if (etype != ETH_P_PTP) {
        return XDP_PASS;
    }
    if (data + 14 + 34 > data_end) {
        bump_ptp(2); // Truncated PTPv2 header
        return XDP_DROP;
    }
    __u8 msg_type = data[14] & 0x0FU;
    __u8 ver_ptp = data[15] & 0x0FU;
    if (ver_ptp != 2) {
        bump_ptp(2);
        return XDP_DROP;
    }
    // Pin Announce (0x0B) & Sync (0x00) to authorized Grandmaster MACs
    if (msg_type == 0x0BU || msg_type == 0x00U) {
        struct mac_key smac = {};
        __builtin_memcpy(smac.addr, data + 6, 6);
        if (!bpf_map_lookup_elem(&pinned_gm_macs, &smac)) {
            bump_ptp(1); // Rogue grandmaster Announce/Sync dropped
            return XDP_DROP;
        }
    }
    bump_ptp(0);
    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
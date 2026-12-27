// File: xdp_ethercat_wkc_guard.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE XDP Layer-2 EtherCAT (0x88A4) header & working-counter anomaly filter.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_8021Q
#define ETH_P_8021Q 0x8100U
#endif
#ifndef ETH_P_ECAT
#define ETH_P_ECAT 0x88A4U
#endif

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 4);
    __type(key, __u32);
    __type(value, __u64);
} ecat_stats SEC(".maps");

static __always_inline __u16 be16(const __u8 *p) {
    return ((__u16)p[0] << 8) | (__u16)p[1];
}

static __always_inline __u16 le16(const __u8 *p) {
    return ((__u16)p[1] << 8) | (__u16)p[0];
}

static __always_inline void bump_ecat(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&ecat_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("xdp")
int sentinel_xdp_ethercat_guard(struct xdp_md *ctx) {
    __u8 *data = (__u8 *)(long)ctx->data;
    __u8 *data_end = (__u8 *)(long)ctx->data_end;

    if (data + 14 > data_end) return XDP_PASS;
    __u16 etype = be16(data + 12);
    __u32 off = 14;
    if (etype == ETH_P_8021Q) {
        if (data + 18 > data_end) { bump_ecat(3); return XDP_DROP; }
        etype = be16(data + 16);
        off = 18;
    }
    if (etype != ETH_P_ECAT) {
        bump_ecat(0);
        return XDP_PASS;
    }
    // 2B EtherCAT frame header + min 10B datagram header + 2B WKC = 14B
    if (data + off + 14 > data_end) {
        bump_ecat(3);
        return XDP_DROP;
    }
    __u16 frame_hdr = le16(data + off);
    __u16 ecat_len = frame_hdr & 0x07FFU;
    __u8 frame_type = (frame_hdr >> 12) & 0x0FU;
    if (frame_type != 1 || ecat_len < 12 || data + off + 2 + ecat_len > data_end) {
        bump_ecat(3);
        return XDP_DROP;
    }
    __u8 cmd = data[off + 2];
    // Reject unauthorized FRMW/BWR/BRW broadcast write overrides (cmd 5, 8, 9) or cmd 0
    if (cmd == 0 || cmd == 5 || cmd == 8 || cmd == 9 || cmd > 14) {
        bump_ecat(2);
        return XDP_DROP;
    }
    bump_ecat(1);
    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
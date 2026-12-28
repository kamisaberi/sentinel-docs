// File: cgroup_sock_addr_imds_block.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE cgroup/connect4 & connect6 SSRF guard blocking IMDS endpoints
// (169.254.169.254 and fd00:ec2::254). Return 0 = deny, 1 = allow.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#define IMDS_V4_NETORDER 0xFEA9FEA9U // 169.254.169.254 in little-endian u32

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 2);
    __type(key, __u32);
    __type(value, __u64);
} imds_stats SEC(".maps");

static __always_inline void bump(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&imds_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("cgroup/connect4")
int sentinel_imds_connect4(struct bpf_sock_addr *ctx) {
    if (ctx->user_ip4 == IMDS_V4_NETORDER) {
        bump(0); // Blocked IPv4 IMDS SSRF
        return 0;
    }
    bump(1);
    return 1;
}

SEC("cgroup/connect6")
int sentinel_imds_connect6(struct bpf_sock_addr *ctx) {
    // fd00:0ec2:0000:0000:0000:0000:0000:0254 (network bytes -> little-endian u32s)
    if (ctx->user_ip6[0] == 0xC20E00FDU && ctx->user_ip6[1] == 0U &&
        ctx->user_ip6[2] == 0U && ctx->user_ip6[3] == 0x54020000U) {
        bump(0); // Blocked IPv6 IMDS SSRF
        return 0;
    }
    bump(1);
    return 1;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
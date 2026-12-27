// File: xdp_cpumap_rss_pinner.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE XDP multi-core deterministic CPU steering via BPF_MAP_TYPE_CPUMAP.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef ETH_P_IP_BE
#define ETH_P_IP_BE 0x0008U
#endif

struct {
    __uint(type, BPF_MAP_TYPE_CPUMAP);
    __uint(max_entries, 128);
    __type(key, __u32);
    __type(value, struct bpf_cpumap_val);
} cpu_map SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 1);
    __type(key, __u32);
    __type(value, __u32);
} active_cpus SEC(".maps");

SEC("xdp")
int sentinel_xdp_cpumap_steer(struct xdp_md *ctx) {
    void *data = (void *)(long)ctx->data;
    void *data_end = (void *)(long)ctx->data_end;

    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return XDP_PASS;
    if (eth->h_proto != ETH_P_IP_BE) return XDP_PASS;

    struct iphdr *iph = (void *)(eth + 1);
    if ((void *)(iph + 1) > data_end) return XDP_PASS;

    __u32 k = 0;
    __u32 *ncpus = bpf_map_lookup_elem(&active_cpus, &k);
    __u32 mod = (ncpus && *ncpus > 0 && *ncpus <= 128) ? *ncpus : 1U;
    __u32 hash = (iph->saddr ^ iph->daddr ^ ((__u32)iph->protocol << 16));
    __u32 target_cpu = hash % mod;
    return bpf_redirect_map(&cpu_map, target_cpu, XDP_PASS);
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
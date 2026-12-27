// File: cgroup_egress_tor_socks_drop.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE cgroup_skb/egress filter blocking SOCKS5/Tor ports (1080, 9050, 9051).

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef IPPROTO_TCP
#define IPPROTO_TCP 6
#endif

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 2);
    __type(key, __u32);
    __type(value, __u64);
} egress_tor_stats SEC(".maps");

static __always_inline __u16 be16_to_cpu(__u16 v) {
    return (__u16)((v >> 8) | (v << 8));
}

SEC("cgroup_skb/egress")
int sentinel_egress_tor_drop(struct __sk_buff *skb) {
    if (skb->protocol != 0x0008U) { // ETH_P_IP in network byte order (0x0800 -> 0x0008)
        return 1;
    }
    struct iphdr iph = {};
    if (bpf_skb_load_bytes(skb, 0, &iph, sizeof(iph)) < 0) {
        return 1;
    }
    if (iph.protocol != IPPROTO_TCP) {
        return 1;
    }
    __u32 ihl = (__u32)iph.ihl * 4U;
    if (ihl < 20 || ihl > 60) {
        return 1;
    }
    struct tcphdr tcph = {};
    if (bpf_skb_load_bytes(skb, ihl, &tcph, sizeof(tcph)) < 0) {
        return 1;
    }
    __u16 dport = be16_to_cpu(tcph.dest);
    if (dport == 1080 || dport == 9050 || dport == 9051) {
        __u32 k = 0;
        __u64 *c = bpf_map_lookup_elem(&egress_tor_stats, &k);
        if (c) __sync_fetch_and_add(c, 1);
        return 0; // Drop unauthorized proxy/Tor egress
    }
    __u32 k = 1;
    __u64 *c = bpf_map_lookup_elem(&egress_tor_stats, &k);
    if (c) __sync_fetch_and_add(c, 1);
    return 1;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
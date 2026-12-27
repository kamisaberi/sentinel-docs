// File: tc_ingress_ddos_policer.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE tc ingress token-bucket SYN flood policer (TC_ACT_OK=0, TC_ACT_SHOT=2).

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef TC_ACT_OK
#define TC_ACT_OK 0
#endif
#ifndef TC_ACT_SHOT
#define TC_ACT_SHOT 2
#endif
#ifndef ETH_P_IP_BE
#define ETH_P_IP_BE 0x0008U
#endif
#ifndef IPPROTO_TCP
#define IPPROTO_TCP 6
#endif

struct rate_state {
    __u64 window_ns;
    __u32 syn_count;
    __u32 dropped;
};

struct {
    __uint(type, BPF_MAP_TYPE_LRU_HASH);
    __uint(max_entries, 16384);
    __type(key, __u32);
    __type(value, struct rate_state);
} syn_rate_map SEC(".maps");

SEC("tc")
int sentinel_tc_syn_policer(struct __sk_buff *skb) {
    void *data = (void *)(long)skb->data;
    void *data_end = (void *)(long)skb->data_end;

    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return TC_ACT_OK;
    if (eth->h_proto != ETH_P_IP_BE) return TC_ACT_OK;

    struct iphdr *iph = (void *)(eth + 1);
    if ((void *)(iph + 1) > data_end) return TC_ACT_OK;
    if (iph->protocol != IPPROTO_TCP) return TC_ACT_OK;

    __u32 ihl = (__u32)iph->ihl * 4U;
    if (ihl < sizeof(*iph)) return TC_ACT_OK;

    struct tcphdr *tcph = (void *)((__u8 *)iph + ihl);
    if ((void *)(tcph + 1) > data_end) return TC_ACT_OK;
    if (!(tcph->syn && !tcph->ack)) return TC_ACT_OK;

    __u32 src_ip = iph->saddr;
    __u64 now = bpf_ktime_get_ns();
    struct rate_state *st = bpf_map_lookup_elem(&syn_rate_map, &src_ip);
    if (!st) {
        struct rate_state init = { .window_ns = now, .syn_count = 1, .dropped = 0 };
        bpf_map_update_elem(&syn_rate_map, &src_ip, &init, BPF_ANY);
        return TC_ACT_OK;
    }
    if (now - st->window_ns > 1000000000ULL) {
        st->window_ns = now;
        st->syn_count = 1;
        return TC_ACT_OK;
    }
    st->syn_count += 1;
    if (st->syn_count > 1000U) {
        st->dropped += 1;
        return TC_ACT_SHOT;
    }
    return TC_ACT_OK;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
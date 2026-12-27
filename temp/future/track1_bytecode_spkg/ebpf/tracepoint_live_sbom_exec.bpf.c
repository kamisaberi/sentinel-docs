// File: tracepoint_live_sbom_exec.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE tracepoint monitor for execve and W^X mprotect Live-SBOM drift.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>

#ifndef PROT_WRITE
#define PROT_WRITE 0x2UL
#endif
#ifndef PROT_EXEC
#define PROT_EXEC 0x4UL
#endif

struct sbom_drift_event {
    __u64 ts_ns;
    __u32 tgid;
    __u32 uid;
    __u64 prot;
    char comm[16];
};

struct {
    __uint(type, BPF_MAP_TYPE_RINGBUF);
    __uint(max_entries, 256 * 1024);
} sbom_events SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 3);
    __type(key, __u32);
    __type(value, __u64);
} sbom_stats SEC(".maps");

static __always_inline void bump_sbom(__u32 idx) {
    __u64 *c = bpf_map_lookup_elem(&sbom_stats, &idx);
    if (c) __sync_fetch_and_add(c, 1);
}

SEC("tracepoint/syscalls/sys_enter_execve")
int sentinel_tp_execve(struct trace_event_raw_sys_enter *ctx) {
    (void)ctx;
    bump_sbom(0);
    return 0;
}

SEC("tracepoint/syscalls/sys_enter_mprotect")
int sentinel_tp_mprotect(struct trace_event_raw_sys_enter *ctx) {
    unsigned long prot = (unsigned long)ctx->args[2];
    if ((prot & (PROT_WRITE | PROT_EXEC)) == (PROT_WRITE | PROT_EXEC)) {
        bump_sbom(1);
        struct sbom_drift_event *ev = bpf_ringbuf_reserve(&sbom_events, sizeof(*ev), 0);
        if (ev) {
            ev->ts_ns = bpf_ktime_get_ns();
            ev->tgid = (__u32)(bpf_get_current_pid_tgid() >> 32);
            ev->uid = (__u32)bpf_get_current_uid_gid();
            ev->prot = (__u64)prot;
            bpf_get_current_comm(ev->comm, sizeof(ev->comm));
            bpf_ringbuf_submit(ev, 0);
        }
    } else {
        bump_sbom(2);
    }
    return 0;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
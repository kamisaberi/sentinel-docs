// File: lsm_bprm_zero_toctou.bpf.c
// Author: Kamran Saberifard
// Affiliation: Department of Computer Engineering, Mehr Astan University,
//              Astaneh-ye Ashrafiyeh, Iran
// Real CO-RE BPF-LSM pre-execution W^X and /tmp exec containment vaccine.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>
#include <bpf/bpf_core_read.h>

#ifndef PROT_WRITE
#define PROT_WRITE 0x2UL
#endif
#ifndef PROT_EXEC
#define PROT_EXEC 0x4UL
#endif
#ifndef EACCES
#define EACCES 13
#endif

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 4096);
    __type(key, __u32);
    __type(value, __u8);
} scoped_tgids SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 4);
    __type(key, __u32);
    __type(value, __u64);
} lsm_stats SEC(".maps");

static __always_inline void bump_stat(__u32 idx) {
    __u64 *cnt = bpf_map_lookup_elem(&lsm_stats, &idx);
    if (cnt) {
        __sync_fetch_and_add(cnt, 1);
    }
}

SEC("lsm/file_mprotect")
int BPF_PROG(sentinel_lsm_mprotect, struct vm_area_struct *vma,
             unsigned long reqprot, unsigned long prot) {
    (void)vma;
    __u32 tgid = (__u32)(bpf_get_current_pid_tgid() >> 32);
    if (!bpf_map_lookup_elem(&scoped_tgids, &tgid)) {
        return 0;
    }
    unsigned long eff = reqprot | prot;
    if ((eff & (PROT_WRITE | PROT_EXEC)) == (PROT_WRITE | PROT_EXEC)) {
        bump_stat(0); // W^X denied pre-execution (0.0 us TOCTOU)
        return -EACCES;
    }
    bump_stat(1); // Allowed scoped mprotect
    return 0;
}

SEC("lsm/bprm_check_security")
int BPF_PROG(sentinel_lsm_bprm, struct linux_binprm *bprm) {
    __u32 tgid = (__u32)(bpf_get_current_pid_tgid() >> 32);
    if (!bpf_map_lookup_elem(&scoped_tgids, &tgid)) {
        return 0;
    }
    char path[16] = {};
    const char *fname = BPF_CORE_READ(bprm, filename);
    if (fname && bpf_core_read_str(path, sizeof(path), fname) > 5) {
        if (path[0] == '/' && path[1] == 't' && path[2] == 'm' &&
            path[3] == 'p' && path[4] == '/') {
            bump_stat(2); // Scoped /tmp execution blocked pre-exec
            return -EACCES;
        }
    }
    bump_stat(3); // Allowed exec
    return 0;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
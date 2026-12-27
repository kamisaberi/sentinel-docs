// File: lsm_file_open_canary.bpf.c
// Author: Kamran Saberifard | Dept. of Computer Engineering, Mehr Astan University
// Real CO-RE BPF-LSM canary file and sensitive credential access blocker.

#include "vmlinux.h"
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>
#include <bpf/bpf_core_read.h>

#ifndef EACCES
#define EACCES 13
#endif

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 4096);
    __type(key, __u32);
    __type(value, __u8);
} canary_scoped_tgids SEC(".maps");

struct {
    __uint(type, BPF_MAP_TYPE_PERCPU_ARRAY);
    __uint(max_entries, 2);
    __type(key, __u32);
    __type(value, __u64);
} canary_stats SEC(".maps");

SEC("lsm/file_open")
int BPF_PROG(sentinel_lsm_file_open, struct file *file) {
    __u32 tgid = (__u32)(bpf_get_current_pid_tgid() >> 32);
    if (!bpf_map_lookup_elem(&canary_scoped_tgids, &tgid)) {
        return 0;
    }
    char name[32] = {};
    const unsigned char *dname = BPF_CORE_READ(file, f_path.dentry, d_name.name);
    if (dname && bpf_core_read_str(name, sizeof(name), dname) > 6) {
        if ((name[0] == 'c' && name[1] == 'a' && name[2] == 'n' &&
             name[3] == 'a' && name[4] == 'r' && name[5] == 'y' && name[6] == '_') ||
            (name[0] == 's' && name[1] == 'h' && name[2] == 'a' &&
             name[3] == 'd' && name[4] == 'o' && name[5] == 'w' && name[6] == '\0')) {
            __u32 k = 0;
            __u64 *cnt = bpf_map_lookup_elem(&canary_stats, &k);
            if (cnt) __sync_fetch_and_add(cnt, 1);
            return -EACCES;
        }
    }
    __u32 k = 1;
    __u64 *cnt = bpf_map_lookup_elem(&canary_stats, &k);
    if (cnt) __sync_fetch_and_add(cnt, 1);
    return 0;
}

char LICENSE[] SEC("license") = "Dual BSD/GPL";
# Protocol Validation Checks & Fuzzing Resilience

When streaming binary packets over raw network sockets, the parser must handle truncated frames, malformed headers, and network noise without throwing uncaught exceptions or crashing the research daemon.

---

## 1. Automated Validation Checklist

```mermaid
flowchart TD
    S1["Incoming Buffer: packet_buffer (Size: S bytes)"]
    S2["Check 1: Minimum Size"]
    S3["S ≥ 24 Bytes (sizeof(SlabHeader))?"]
    S4["Check 2: Magic Synchronization Token"]
    S5["header-＞ magic == 0x534C4142?"]
    S6["Check 3: Dimension Boundary Sanity"]
    S7["header-＞ dimensions ≤ 1024?"]
    S8["Check 4: Payload Completeness"]
    S9["S ≥ 24 + (dimensions * 4)?"]
    S10["[ PROCEED TO ZERO-COPY INFERENCE EVALUATION ]"]
    S11["YES • YES • YES • YES"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
    S9 --> S10
    S10 --> S11
```

---

## 2. In-Kernel eBPF Filter Rejection

Before frames reach the user-space research harness, the in-kernel eBPF program (`xdp_filter.o`) performs an initial bounds check:

```c
// bpf/xdp_filter.c
if ((void *)(slab_hdr + 1) > data_end) {
    return XDP_PASS; // Frame too small to contain a SLAB header
}
```

This prevents user-space memory corruption even under malicious packet flooding.


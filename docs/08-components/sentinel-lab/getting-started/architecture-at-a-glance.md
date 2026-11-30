# Architecture at a Glance

The diagram below illustrates the flow of benchmark data through the `sentinel-lab` research harness: from binary dataset serialization through raw socket injection, in-kernel eBPF mitigation, and empirical metrics extraction.

---

```mermaid
flowchart TD
    S1["[ BENCHMARK DATASET CORPUS ]"]
    S2["(CIC-IDS-2017 / UNSW-NB15)"]
    S3["tools/csv_to_slab.py"]
    S4["SLAB BINARY WIRE FRAMES (Magic: 0x534C4142 • Ground Truth • 32-dim Tensor) • Raw Socket Injection (AF_PACKET / eth0)"]
    S5["Linux Driver Ingress Hook (eBPF / XDP Data Plane) • Inspects incoming SLAB Ethernet frame • Matches IP in blocked_ip_map: If attack detec..."]
    S6["sentinel_lab Research Harness (C++20 Engine) • Heterogeneous Silicon Acceleration (libxinfer.so) • • Intel Core Ultra NPU / Xeon AVX-512 ..."]
    S7["IEEE Preprint Manuscript Tables (paper/tables/results.tex) & CERN/Zenodo DOI Archive"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
```


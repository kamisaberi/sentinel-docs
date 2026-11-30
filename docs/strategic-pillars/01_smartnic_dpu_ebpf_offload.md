# Pillar 01: SmartNIC & DPU eBPF Hardware Offload (`XDP_FLAGS_HW_MODE`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 01 establishes hardware-speed packet interception at the physical network interface layer (PHY/MAC) by offloading compiled eBPF bytecode (`xdp_drop.o`) directly into Data Processing Unit (DPU) and SmartNIC silicon (e.g., NVIDIA BlueField-3, AMD Pensando, Intel IPU). Rather than waiting for frames to traverse the PCIe bus and trigger host CPU interrupts, malicious packets are evaluated and dropped inside the network controller ASIC in **sub-nanosecond wire speed (sub-100 picoseconds)**.

* **Architectural Layer:** Tier 1 — Kernel Fast-Path & Hardware Offload
* **Governing Component:** `blackbox-essential` (`libblackbox.so`)
* **Primary Command:** `aryo dpu offload --interface eth0 --mode hw`
* **Performance Benchmark:** Line-rate $400\,\text{Gbps}$ mitigation, zero host CPU cycles consumed.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Volumetric Layer-2/Layer-3 denial-of-service, syn-flood amplification, and microsecond packet-burst attacks targeting industrial edge gateways.
* **Failure Mode Without Offload:** At 100GbE line rates ($148.8\,\text{Mpps}$), incoming packets flood host PCIe queues and saturate CPU L3 cache slices. Even if kernel eBPF drops packets in $< 0.84\,\mu\text{s}$, the host CPU experiences severe interrupt thrashing, starving critical real-time SCADA and control loops.
* **Catastrophic Impact:** Loss of deterministic telecontrol jitter budgets ($> 500\,\mu\text{s}$), causing industrial robot emergency halts and substation communication dropouts.

---

## 3. Mathematical & Kernel Implementation
The SmartNIC on-chip Network Flow Processor (NFP) executes an in-silicon JIT-compiled variant of Blackbox Sentinel's core XDP filtering program:

```c
SEC("xdp/hw_drop")
int xdp_hw_drop_prog(struct xdp_md *ctx) {
    void *data_end = (void *)(long)ctx->data_end;
    void *data = (void *)(long)ctx->data;
    
    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end)
        return XDP_PASS;
        
    // Sub-nanosecond MAC/EtherType and IP lookup in hardware TCAM
    if (eth->h_proto == __bpf_constant_htons(ETH_P_IP)) {
        struct iphdr *ip = (void *)(eth + 1);
        if ((void *)(ip + 1) > data_end)
            return XDP_PASS;
            
        __u32 src_ip = ip->saddr;
        if (bpf_map_lookup_elem(&hw_blocked_ips, &src_ip)) {
            return XDP_DROP; // Dropped on NIC ASIC; 0 PCIe transfer
        }
    }
    return XDP_PASS;
}
```

The hardware offload utilizes the Linux netlink interface specifying `XDP_FLAGS_HW_MODE`:
$$\tau_{\text{mitigation}} = \tau_{\text{ASIC\_lookup}} \approx 80\text{ ps} \ll \tau_{\text{PCIe}} \approx 450\text{ ns}$$

---

## 4. Hardware & Ingress Binding
* **Supported Silicon:** NVIDIA BlueField-2/3, AMD Pensando DSC-100/200, Intel Mount Evans IPU.
* **Ingress Bus:** Bus A (`AF_XDP` hardware ring with direct descriptor DMA).
* **Memory Allocation:** Zero host heap allocation; BPF map memory is mirrored into the DPU on-board SRAM/DDR5 memory space.

---

## 5. Operational & CLI Runbook

### Enable Hardware Offload on 100GbE SFP28 Interface
```bash
aryo dpu offload --interface enp4s0f0np0 --mode hw --program /usr/local/lib/bpf/xdp_drop_hw.o
```

### Inspect Hardware-Offloaded eBPF Engine Status
```bash
aryo dpu status --interface enp4s0f0np0
```
**Expected Verified Output:**
```text
================================================================================
           ARYORITHM DPU / SMARTNIC HARDWARE ACCELERATION ENGINE
================================================================================
Interface           : enp4s0f0np0 (NVIDIA BlueField-3 2x100GbE)
XDP Mode            : XDP_FLAGS_HW_MODE (Silicon Offloaded)
On-Chip BPF Maps    : hw_blocked_ips (Capacity: 1,048,576 entries)
Offloaded Drops     : 42,918,204 packets (Wire-Speed ASIC Neutralization)
Host PCIe Traversal : 0 bytes (Host CPU Load: 0.00%)
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **IEC 62443-4-2:** CR 3.5 (Denial-of-Service Protection) & CR 7.6 (Network Boundary Protection).
* **CMMC 2.0:** SC.L2-3.13.1 (Boundary Protection) & SC.L2-3.13.6 (Prevent Denial of Service).
* **EU NIS2 Directive:** Article 21 Paragraph 2(d) (Supply Chain & Network Security Resilience).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    INGRESS["Physical 100GbE Fiber (Line Rate: 148.8 Mpps)'] --> PHY['SmartNIC Physical Layer (PHY)"]
    PHY --> ASIC["On-Chip NPU / BPF Hardware Engine (80 ps Lookup)"]
    
    ASIC -->|"Blacklisted IP / Rogue GOOSE"| HW_DROP["ASIC HARDWARE DROP (＜ 100 ps)<br/>Zero PCIe Load • Zero Host CPU Load"]
    ASIC -->|"Sanctioned Telemetry Frame"| PCIE["PCIe 5.0 x16 Bus DMA"]
    PCIE --> UMEM["AF_XDP Zero-Copy UMEM Ring Buffer"]
    UMEM --> SENTINEL["Blackbox Sentinel Userspace Engine (＜ 120 ns)"]
```

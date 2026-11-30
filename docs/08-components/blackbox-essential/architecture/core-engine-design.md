# Decoupled Tier 2 Architecture & Execution Pipeline

`blackbox-essential` (`libblackbox.so`) serves as the foundational active mitigation core within the Aryorithm ecosystem. It sits between hardware networking silicon (Tier 1/NIC) and higher-level cyber-physical XDR daemons (Tier 3 `blackbox-sentinel`), ensuring that threat mitigation decisions execute with sub-microsecond determinism.

---

## 1. Subsystem Architecture

The library is decoupled into four isolated architectural layers:

```mermaid
flowchart TD
    L4["Layer 4: C++20 Control Plane & Orchestrator<br/>(blackbox::XdpManager • HardwareIdentity • ModelConfig • Ephemeral TTL Scanner)"]
    L3["Layer 3: Lock-Free Concurrency Core<br/>(SPMC EventRingBuffer • Cache-Aligned Atomic Head/Tail • Non-Blocking Enqueue)"]
    L2["Layer 2: Silicon Root of Trust<br/>(Physical TPM 2.0 PCR Quotes • VMware vTPM • Motherboard DMI SHA-256)"]
    L1["Layer 1: In-Kernel Fast-Path Filter (xdp_filter.o)<br/>(Driver-Space XDP Hook • blocked_ip_map • Sub-0.84 µs Drop Gate)"]

    L4 --> L3
    L4 --> L2
    L3 --> L1
    L2 --> L1
```

---

## 2. Engine Lifecycle State Machine

The lifecycle of `libblackbox.so` transitions through five formal states to guarantee that network driver rings are never left in an unhandled condition:

```mermaid
flowchart TD
    U["UNINITIALIZED<br/>(0 Kernel Hooks • 0 Pinned Maps)"] -->|"configure(XdpConfig)"| C["CONFIGURED<br/>(Interface & MTU Bounds Verified)"]
    C -->|"attach() -> BTF & xdp_filter.o Loaded"| A["ARMED<br/>(Default Action: XDP_PASS)"]
    A -->|"block_ip() / Hostile Traffic Hit"| D["ACTIVE_DROP<br/>(Sub-0.84 µs Driver XDP_DROP)"]
    D -->|"Passive Filtering / TTL Expiry"| A
    D -->|"detach() / SIGTERM / RAII"| T["TERMINATED<br/>(XDP Unhooked & Rings Drained)"]
```

### State Transitions & Safety Invariants

| State | Permitted Transitions | Invariants Enforced |
| :--- | :--- | :--- |
| `UNINITIALIZED` | `CONFIGURED` | Zero kernel hooks; zero pinned BPF maps. |
| `CONFIGURED` | `ARMED`, `TERMINATED` | Interface existence verified; MTU bounds validated. |
| `ARMED` | `ACTIVE_DROP`, `TERMINATED` | eBPF program loaded; telemetry map pinned; default action `XDP_PASS`. |
| `ACTIVE_DROP` | `ARMED`, `TERMINATED` | Packets matching `blocked_ip_map` drop in $< 0.84\,\mu\text{s}$ at driver hook. |
| `TERMINATED` | `UNINITIALIZED` | XDP program unhooked from netdev; map file descriptors closed; ring drained. |

---

## 3. Fast-Path Packet Processing Sequence

When an incoming Ethernet frame arrives at the physical physical coding sublayer (PCS):

1. **DMA Reception:** The NIC deposits the raw Ethernet frame directly into host RAM via Direct Memory Access (DMA).
2. **Driver XDP Trigger:** Before allocating socket buffers (`sk_buff`), the network driver invokes `xdp_threat_filter()`.
3. **Parse Headers:** The eBPF program bounds-checks the frame and extracts protocol headers (IPv4/IPv6, TCP/UDP).
4. **Hash Table Lookup:** The source IPv4 address is looked up in `blocked_ip_map`.
5. **Mitigation Decision:**
   * **Hit:** Returns `XDP_DROP` immediately ($< 0.84\,\mu\text{s}$). Driver recycles the RX descriptor back to the hardware ring.
   * **Miss:** Returns `XDP_PASS`. Packet proceeds to the Linux kernel TCP/IP networking stack.


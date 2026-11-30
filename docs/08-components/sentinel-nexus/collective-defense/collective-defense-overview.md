# Collective Defense: The Sub-50ms Immunity Paradigm

In distributed cyber-physical environments, adversaries automate multi-site attacks using rapid port sweeps, automated worm exploitation, and coordinated botnets. If threat mitigation remains localized to individual appliances, an attacker can compromise hundreds of facilities sequentially.

`sentinel-nexus` implements the **Sub-50ms Collective Defense Bus**, operating under the architectural invariant: **"Attacked Once, Immune Everywhere."**

---

## 1. The Collective Immunity Cycle

```mermaid
flowchart TD
    S1["[ SITE 1: Electrical Substation Alpha ]"]
    S2["Adversary executes zero-day Modbus register injection."]
    S3["In-kernel eBPF filter enforces drop in ＜ 0.84 µs."]
    S4["Emits ThreatIoC to Sentinel-Nexus over gRPC."]
    S5["gRPC Transit (~14 ms)"]
    S6["SENTINEL-NEXUS COLLECTIVE DEFENSE BUS • Deduplicates IoC against active rule cache • Applies Originator Loop Suppression (Skips Substatio..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
```

---

## 2. Architectural Invariants

1. **Deterministic Latency Budget:** From edge detection to fleet-wide in-kernel programming, the complete cycle executes in **under $50\,\text{milliseconds}$**.
2. **Asynchronous Parallel Fanout:** Broadcasting to 5,000 nodes uses non-blocking gRPC streaming calls without serial head-of-line blocking.
3. **Driver-Level Edge Enforcement:** Ingested fleet rules bypass user-space routing queues, writing directly into the Linux kernel `blocked_ip_map` in under $200\,\text{ns}$ per edge node.


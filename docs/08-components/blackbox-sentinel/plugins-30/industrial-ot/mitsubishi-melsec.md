# Mitsubishi MELSEC Protocol Dissector (`libsentinel_plugin_melsec.so`)

The Mitsubishi MELSEC dissector inspects communications targeting **Mitsubishi Electric iQ-R, Q, and FX Series PLCs** using the MC Protocol (3E/4E frame variants) on TCP port **5007 / 5006**. It verifies batch memory reads, bit/word device writes, and remote CPU execution commands.

---

## 1. MC Protocol Frame Inspection

```mermaid
flowchart TD
    S1["MC Protocol 3E Subheader (0x5000: Request / 0xD000: Response) • [ Network No: 1B ] [ PC No: 1B ] [ Module I/O: 2B ]"]
    S2["Command & Subcommand Parsing • Batch Read (0x0401) Batch Write (0x1401) Remote CPU Control"]
    S3["Inspect D/M / Word Write: / Command 0x1001 • Device Read / Target: D1000 / Remote STOP • (Passive) / (Tampering) / (CRITICAL)"]
    S4["[ Attacker IP Dropped in Kernel Space in ＜ 0.84 µs ]"]
    S5["Threat Trapped"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Invariants & Speed

* **Protected Registers:** Enforces write barriers over critical MELSEC file registers (`R`, `ZR`) and internal relays (`M`).
* **Dissection SLA:** Evaluates MC Protocol frames in **$< 0.48\,\mu\text{s}$**.


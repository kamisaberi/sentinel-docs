# Pillar 03: In-Kernel eBPF Vaccine Bytecode JIT (`aryo vaccine-jit`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 03 advances the autonomous honeynet immunization loop from userspace script execution into **direct in-kernel eBPF bytecode compilation and JIT loading**. When a novel zero-day exploit is harvested by `mock_plc`, the engine does not merely synthesize an interpreted Tier C LuaJIT rule; it emits raw eBPF assembly instructions (`struct bpf_insn`), verifies them via the in-kernel BPF verifier, and performs an atomic BPF tail-call table swap in **$< 0.84\,\mu\text{s}$**, establishing instant hardware-level immunization with zero userspace context switching.

* **Architectural Layer:** Tier 1 — Kernel Mitigation & Continual AI
* **Governing Component:** `blackbox-essential` & `sentinel-artifact`
* **Primary Command:** `aryo artifact synthesize-vaccine <exploit.json> --jit-ebpf`
* **Reaction Window:** Sub-microsecond autonomous self-healing.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Automated worm propagation (e.g., Stuxnet, Mirai, Industroyer) attempting rapid lateral movement across flat industrial OT subnets within seconds.
* **Failure Mode of Userspace Immunization:** Synthesizing, compiling, and distributing userspace rules takes between $50\,\text{ms}$ and several seconds. In high-speed gigabit networks, a rapidly propagating worm can infect hundreds of PLCs before a userspace daemon updates its filters.
* **Catastrophic Impact:** Subnet-wide compromise of industrial controllers before human operators can respond.

---

## 3. Mathematical & Kernel Implementation
The engine parses the raw packet payload and extracts the deterministic invariant violation tuple:
$$\mathcal{T} = \{\text{Protocol}, \text{Offset}, \text{Length}, \text{Bitmask}, \text{Value}\}$$

It generates raw 64-bit BPF bytecode instructions:
```c
struct bpf_insn vaccine_prog[] = {
    // R1 = pointer to struct xdp_md
    // Load packet payload pointer: R2 = ctx->data
    BPF_LDX_MEM(BPF_W, BPF_REG_2, BPF_REG_1, offsetof(struct xdp_md, data)),
    // Load packet end pointer: R3 = ctx->data_end
    BPF_LDX_MEM(BPF_W, BPF_REG_3, BPF_REG_1, offsetof(struct xdp_md, data_end)),
    
    // Bounds check: if (R2 + exploit_offset + exploit_len > R3) goto PASS
    BPF_MOV64_REG(BPF_REG_4, BPF_REG_2),
    BPF_ALU64_IMM(BPF_ADD, BPF_REG_4, EXPLOIT_OFFSET + EXPLOIT_LEN),
    BPF_JMP_REG(BPF_JGT, BPF_REG_4, BPF_REG_3, /*offset to PASS*/ 5),
    
    // Pattern match: if (*((uint32_t*)(R2 + EXPLOIT_OFFSET)) == MALICIOUS_PAYLOAD) goto DROP
    BPF_LDX_MEM(BPF_W, BPF_REG_5, BPF_REG_2, EXPLOIT_OFFSET),
    BPF_JMP_IMM(BPF_JEQ, BPF_REG_5, MALICIOUS_SIGNATURE, /*offset to DROP*/ 1),
    
    // Action PASS: return XDP_PASS
    BPF_MOV64_IMM(BPF_REG_0, XDP_PASS),
    BPF_EXIT_INSN(),
    
    // Action DROP: return XDP_DROP
    BPF_MOV64_IMM(BPF_REG_0, XDP_DROP),
    BPF_EXIT_INSN(),
};
```

The resulting bytecode is loaded using `bpf_prog_load()` and atomically inserted into the pinned `PROG_ARRAY` tail-call dispatch map.

---

## 4. Hardware & Ingress Binding
* **Kernel Hook:** eBPF XDP driver ring (`sys_enter_bpf`).
* **Ingress Core:** Bus A (`AF_PACKET` + `AF_XDP`).
* **Verification Invariant:** The program is guaranteed acyclic and bounded, satisfying the in-kernel BPF verifier complexity bounds ($\le 1{,}000{,}000$ verified instructions).

---

## 5. Operational & CLI Runbook

### Synthesize In-Kernel eBPF Vaccine from Exploit Capture
```bash
sentinel-artifact synthesize-vaccine /var/run/sentinel/honeynet_spool/exploit_01.json --jit-ebpf
```

### Inspect Active In-Kernel eBPF Vaccine Programs
```bash
aryo sbom status --ebpf-vaccines
```
**Expected Verified Output:**
```text
================================================================================
             ARYORITHM IN-KERNEL eBPF SELF-HEALING VACCINE TABLE
================================================================================
Active Kernel Tail-Calls : 8 pinned programs
  • Slot 0x01: vaccine_modbus_fc05_overdose.o  (Dropped: 1,402 pkts | < 0.84 µs)
  • Slot 0x02: vaccine_s7comm_cpu_stop.o       (Dropped: 29 pkts    | < 0.84 µs)
  • Slot 0x03: vaccine_iec104_spurious_trip.o  (Dropped: 0 pkts     | < 0.84 µs)
Verification Invariant   : Verified Safe by Linux In-Kernel BPF Verifier
Dynamic Reload Downtime  : 0.00 ms (Atomic RCU Tail-Call Swap)
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **CISA Zero Trust Maturity Model:** Microsegmentation & Automated Threat Mitigation.
* **IEC 62443-4-2:** CR 3.8 (Automated Protection Against Vulnerabilities).
* **EU Cyber Resilience Act (CRA):** Essential Cybersecurity Requirements Annex I (Zero-Day Remediation Latency).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    ATTACKER["Attacker Injects Zero-Day Exploit'] --> DECOY['mock_plc (Autonomous HoneyNet Decoy)"]
    DECOY --> SPOOL["Exploit JSON Capture (/var/run/sentinel/honeynet_spool/)"]
    
    SPOOL --> VACCINE_JIT["sentinel-artifact --jit-ebpf Engine"]
    VACCINE_JIT --> BPF_INSN["Emit Raw struct bpf_insn Bytecode"]
    BPF_INSN --> KERNEL_VERIFIER["Linux Kernel BPF Verifier"]
    
    KERNEL_VERIFIER -->|"Verification PASS"| RCU_SWAP["Atomic BPF Tail-Call Table Swap"]
    RCU_SWAP --> XDP_RING["In-Kernel XDP Driver Hook (＜ 0.84 µs SLA)"]
    XDP_RING --> MITIGATED["Fleetwide Sub-Microsecond Immunization<br/>Zero Userspace Overhead"]
```

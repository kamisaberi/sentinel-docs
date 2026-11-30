# Playbook 01: Master 10-Minute Investor & Board Pitch Demonstration

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Executive & Venture Capital Demo • 10-Minute Live Walkthrough</span>

**Target Audience:** Venture Capital Partners, Institutional Investors, Strategic M&A Boards, and Sovereign Defense Directors.  
**Core Thesis Proven:** Blackbox Sentinel delivers **sub-microsecond in-kernel eBPF/XDP drops (`< 0.84 µs`)**, **sub-30 ns physical Control Barrier Function (CBF) safety gates (`11.90–25.02 ns`)**, **cryptographic Tier-0 SSFS content-addressable storage**, and **`$0.00` cloud egress** anchored in physical **TPM 2.0** silicon.
</div>

---

## 1. Demonstration Architecture Flow

```mermaid
flowchart LR
    subgraph STAGE1["Stage 1: Silicon & Tier-0 SSFS Audit (2 Min)"]
        TPM["TPM 2.0 PCR 0/2/10 Quote<br/>(sentinel-ctl hardware status)"] --> SSFS["Tier-0 SSFS SHA-256 CAS<br/>(sfs status & audit-verify)"]
    end

    subgraph STAGE2["Stage 2: 5-Cartridge Nanosecond Gate Proof (4 Min)"]
        SSFS --> BENCH["RDTSCP Cycle-Accurate Bench<br/>(11.90 ns – 25.02 ns Mean)"]
        BENCH --> TWIN["Live Digital Twin Launch<br/>(01_substation_busbar_trip)"]
    end

    subgraph STAGE3["Stage 3: Zero-Egress C2 & Statutory Proof (4 Min)"]
        TWIN --> XDP["eBPF/XDP Wire-Speed Drop<br/>(＜ 0.84 µs • 0 B Cloud Egress)"]
        XDP --> CERT["Automated NIS2 / CMMC / Actuarial Cert<br/>(nexus-ctl report)"]
    end
```

---

## 2. Step-by-Step Live Execution Script

### Act I: Verify the 15-Component Ecosystem & Silicon Root of Trust (Minutes 0–2)
Run the master ecosystem health and hardware attestation check to prove that the appliance is 100% air-gapped and sealed to physical TPM 2.0 silicon:

```bash
aryo stack env
sentinel-ctl hardware status
sfs status
```

**Expected Verified Output:**
```text
================================================================================
                  ARYORITHM MASTER STACK ENVIRONMENT (v2.5.0)
================================================================================
Host Kernel         : 7.0.0-44-generic (eBPF CO-RE & AF_XDP ZEROCOPY Ready)
Tier-0 SSFS Root    : /home/kami/.sentinel (libsentinelfs.so Linked Across 15 Components)
TPM 2.0 Silicon Root: Infineon OPTIGA / vTPM 2.0 Sealed (PCRs 0, 2, 10 Verified)
Cloud Egress Cost   : $0.00 (100% Air-Gapped On-Premises Execution)
Status              : [OPERATIONAL - ALL 5 DOMAIN CARTRIDGES ARMED]
================================================================================
```

### Act II: Execute Live Nanosecond Benchmarks Across All 5 Domain Cartridges (Minutes 2–5)
Demonstrate that every domain cartridge executes deterministic protocol dissection and physical ODE/CBF invariance checks in **11 to 25 nanoseconds** with **0 bytes of runtime heap allocation**:

```bash
aryo ics bench
aryo aerospace bench
aryo net bench
aryo motion bench
aryo vision bench
```

**Key Investor Talking Point:**
> *"Legacy cloud SIEMs and OT firewalls operate in 15 to 250 milliseconds—roughly 1,000,000 times slower than a physical actuator trip coil. Here, across 100,000 live frames per cartridge, our mean verification latency is 11.90 ns (`net-guard`) to 25.02 ns (`ccsds-guard`), measured directly via hardware `RDTSCP` registers."*

### Act III: Boot a Live Multi-Container Digital Twin & Intercept an Attack (Minutes 5–8)
Launch the High-Voltage Substation Digital Twin (`01_substation_busbar_trip`) and fire a hostile IEC-104 / GOOSE breaker trip exploit:

```bash
aryo scenario up 01_substation_busbar_trip
aryo ics verify-iec104
aryo ics verify-cbf
```

### Act IV: Generate Instant Board-Ready Compliance & Actuarial Evidence (Minutes 8–10)
```bash
nexus-ctl report cmmc
sentinel-ctl sbom attest
aryo scenario down 01_substation_busbar_trip
```

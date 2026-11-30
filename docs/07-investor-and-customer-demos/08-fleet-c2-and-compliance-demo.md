# Playbook 08: Sovereign Fleet C2, W^X Drift Kill-Switch & Statutory Audits (`sentinel-nexus`)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Fleet Command, Runtime Attestation & Regulatory Audit Demo • Tier-4 C2</span>

**Target Audience:** Enterprise CISOs, EU NIS2 / US CMMC / NERC CIP Compliance Officers, and Cyber-Insurance Actuarial Underwriters (Lloyd's of London / Munich Re).  
**Core Capability Proven:** Real-time multi-site fleet orchestration via `sentinel-nexus` (`:50051` gRPC / `:9443` REST / `:9444` SSE), sub-microsecond **eBPF LSM W^X runtime binary drift termination (`SIGKILL < 1.0 µs`)**, and automated cryptographic compliance certification.
</div>

---

## 1. Sovereign Fleet C2 & Live SBOM Attestation Topology

```mermaid
flowchart LR
    subgraph EDGE["Protected Edge Appliance (blackbox-sentinel)"]
        LSM["eBPF LSM W^X Runtime Sentry<br/>(live_sbom.o • SHA-256 Page Verification)"]
        TPM["TPM 2.0 PCR 0/2/10 Quote Engine<br/>(sentinel-ctl sbom attest)"]
    end

    subgraph NEXUS["Sovereign Fleet C2 (sentinel-nexus)"]
        GRPC["gRPC Mutual-TLS Telemetry (:50051)"]
        REST["REST Control & Audit Plane (:9443)"]
        SSE["Real-Time Threat Stream (:9444)"]
    end

    subgraph AUDIT["Statutory & Actuarial Frameworks"]
        CMMC["DoD CMMC 2.0 Level 2"]
        NIS2["EU NIS2 Article 21"]
        SCADA["NERC CIP & IEC 62443 SL-4"]
    end

    LSM -->|"Unauthorized mprotect/execve -> SIGKILL ＜ 1.0 µs"| TPM
    TPM --> GRPC --> REST
    REST --> CMMC & NIS2 & SCADA
```

---

## 2. Step-by-Step Live Demonstration Script

### Step 1: Verify Live Runtime SBOM Integrity & Trigger the W^X Drift Kill-Switch
Demonstrate what happens if an attacker manages to inject shellcode or modify an executable page in memory:

```bash
# 1. Inspect the active runtime Software Bill of Materials (SBOM) & TPM PCR state
sentinel-ctl sbom status
sentinel-ctl sbom attest

# 2. Fire a controlled in-memory binary drift simulation and watch eBPF LSM terminate it
sentinel-ctl sbom test-drift
```

**Expected Verified Output:**
```text
[LIVE-SBOM] Spawning Isolated Child Process for W^X Drift Simulation...
[LIVE-SBOM] Child Attempting Unauthorized Executable Page Mutation (mprotect PROT_WRITE|PROT_EXEC)...
[eBPF-LSM]  VIOLATION INTERCEPTED in < 1.0 µs -> Kernel Issued Immediate SIGKILL (Signal 9)
[VERDICT]   [PASS] Runtime W^X Memory Integrity Enforced by Kernel eBPF Hook
```

### Step 2: Query the Fleet C2 Mesh & Generate Statutory Compliance Reports
```bash
# 1. Boot a live multi-node scenario to populate the Nexus Fleet C2 plane
aryo scenario up 01_substation_busbar_trip

# 2. Inspect connected fleet nodes & generate statutory CMMC 2.0 and SCADA reports
nexus-ctl status
nexus-ctl report cmmc
nexus-ctl report scada

# 3. Synthesize a site-specific hardware deployment blueprint directly from the twin
sentinel-ctl blueprint from-scenario 01_substation_busbar_trip   --site Amsterdam-Substation-01 --interface ens160 --af-xdp ZEROCOPY

# 4. Clean teardown
aryo scenario down 01_substation_busbar_trip
```

---

## 3. Stakeholder Value Propositions
* **Continuous Post-Boot Memory Attestation:** Traditional SBOM tools only scan static container images before deployment. Blackbox Sentinel enforces **Live Runtime SBOM** in the Linux kernel via eBPF LSM hooks, killing any process that attempts unsigned code execution in `< 1.0 µs`.
* **Actuarial Cyber-Insurance Premium Reduction:** Produces cryptographically signed JSON/PDF compliance dossiers proving sub-120 ns physical safety enforcement for cyber-insurance underwriters.

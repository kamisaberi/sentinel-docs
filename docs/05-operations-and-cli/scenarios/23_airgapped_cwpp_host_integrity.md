# Scenario 23: `23_airgapped_cwpp_host_integrity` — Linux Kernel Tracepoints & Live-SBOM W^X Protection

## 1. Operational Overview & Threat Model
This digital twin demonstrates an air-gapped **Cloud Workload Protection Platform (CWPP) and host kernel integrity enclave**. It anchors running processes to physical TPM 2.0 PCR registers and attaches eBPF tracepoint probes (`sys_enter_mprotect`, `sys_enter_execve`). The scenario mitigates fileless memory drift, Return-Oriented Programming (ROP) chains, and unauthorized writable-to-executable (`PROT_EXEC`) heap transitions by enforcing **sub-microsecond in-kernel `HARD_SIGKILL`** termination.

* **Domain Cartridge:** `blackbox-essential` (eBPF CO-RE `live_sbom.o`) & `sentinel-ctl sbom`
* **Kernel Probes:** `sys_enter_mprotect`, `sys_enter_execve` (< 1.0 µs reaction SLA)
* **Isolated Twin Subnet:** `10.240.123.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/23_airgapped_cwpp_host_integrity/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated CWPP Host Twin Subnet: 10.240.123.0/24"]
        APP["matrix-apparatus-23_airgapped_cwpp_host_integrity<br/>(Fileless ROP & Shellcode Ingestion Generator :18223)"]
        D1["matrix-device-01<br/>(OT-Historian-Host :15701)"]
        D2["matrix-device-02<br/>(Engineering-Workstation :15702)"]
        D3["matrix-device-03<br/>(OPC-UA-Server :15703)"]

        E1["matrix-edge-01<br/>Host-Integrity-Agent-01 + live_sbom.o"]
        E2["matrix-edge-02<br/>W^X-Kernel-Enforcer-02"]
        E3["matrix-edge-03<br/>TPM-Attestation-Sentry-03"]

        NEX["matrix-nexus (10.240.123.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"PROT_EXEC Fileless Shellcode"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"SIGKILL Event Log :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 23_airgapped_cwpp_host_integrity --up
# Or launch directly:
aryo scenario up 23_airgapped_cwpp_host_integrity
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 23_airgapped_cwpp_host_integrity
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 23_airgapped_cwpp_host_integrity
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Live-SBOM Generation & Memory Drift Testing
```bash
# 1. Generate cryptographic CycloneDX 1.6 Live-SBOM manifest
sentinel-ctl sbom generate

# 2. Enforce in-kernel W^X memory tracking across daemons
sentinel-ctl sbom enforce

# 3. Audit active memory integrity status and page transition counters
sentinel-ctl sbom status

# 4. Execute sandboxed child-process fileless shellcode injection drill
sentinel-ctl sbom test-drift
# Expected: [PASS] Live-SBOM In-Kernel Engine validated W^X enforcement!
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 23_airgapped_cwpp_host_integrity \
  --site Airgapped-Workload-Node23 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/07_sbom_generate.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/08_sbom_enforce.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/09_sbom_status.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/10_sbom_test_drift.sh`

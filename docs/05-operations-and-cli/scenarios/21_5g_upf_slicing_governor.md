# Scenario 21: `21_5g_upf_slicing_governor` — 3GPP 5G UPF (GTP-U :2152) URLLC/eMBB Isolation

## 1. Operational Overview & Threat Model
This digital twin simulates a **3GPP Release 17/18 5G Standalone (SA) User Plane Function (UPF)** terminating N3 interface traffic (`UDP :2152` GTP-U). It implements in-kernel eBPF/XDP network slicing enforcement, partitioning mission-critical Ultra-Reliable Low-Latency Communication (URLLC, S-NSSAI `2:1`, TEID `0x00000100`) from high-bandwidth enhanced Mobile Broadband (eMBB, S-NSSAI `1:1`, TEID `0x00000200`). The scenario neutralizes GTP-U TEID spoofing and slice-hopping attacks where untrusted subscribers attempt to pivot into industrial automation slices.

* **Domain Cartridge:** `net-guard` (`aryo-net`, `11.90 ns` mean GTP-U decapsulation)
* **Ingress Core:** Bus A (`AF_XDP` line-rate UMEM GTP-U filter, `< 0.84 µs` kernel drop)
* **Isolated Twin Subnet:** `10.240.121.0/24` (`matrix_21_5g_upf_slicing_governor_21_5g_upf_slicing_governor-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/21_5g_upf_slicing_governor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated 5G UPF Twin Subnet: 10.240.121.0/24"]
        APP["matrix-apparatus-21_5g_upf_slicing_governor<br/>(GTP-U Traffic Generator & Slice-Hopping Blaster :18221)"]
        GNB["matrix-device-01<br/>(gNodeB-RAN-Emulator :15701->502/2152)"]
        SMF["matrix-device-02<br/>(5G-Core-Control-Plane-SMF :15702)"]
        DN["matrix-device-03<br/>(Data-Network-Server :15703)"]

        E1["matrix-edge-01 (10.240.121.101)<br/>UPF-N3-Governor-01 + eBPF Slicing Map"]
        E2["matrix-edge-02 (10.240.121.102)<br/>URLLC-FastPath-02 + xinfer INT8"]
        E3["matrix-edge-03 (10.240.121.103)<br/>eMBB-Rate-Limiter-03"]

        NEX["matrix-nexus (10.240.121.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Nominal GTP-U + eMBB-to-URLLC Slice Hop"| E1 & E2 & E3
    E1 <--> GNB
    E2 <--> SMF
    E3 <--> DN
    E1 & E2 & E3 -->|"Slice Drop Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 21_5g_upf_slicing_governor --up
# Or launch directly if already provisioned:
aryo scenario up 21_5g_upf_slicing_governor
```

### Inspect Live Status & Telemetry
```bash
# 1. Verify running containers and network bindings
aryo matrix scenario status --name 21_5g_upf_slicing_governor
aryo net telco-status

# 2. Inspect active in-kernel 5G slice telemetry and drop counters
sentinel-ctl 5g status

# 3. Query Nexus C2 fleet node health
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 21_5g_upf_slicing_governor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### 5G Slice-Hopping & eBPF Driver Audits
```bash
# 1. Verify deterministic GTP-U decapsulation benchmark
aryo net bench
# Expected: [aryo-net] Mean Latency (100k GTP-U frames): ~11.9 ns

# 2. Verify eMBB to URLLC slice-hopping enforcement
aryo net verify-gtpu
# Expected: [aryo-net] eMBB Slice-Hopping Result: REJECT_GTPU_SLICE_HOPPING

# 3. Check slice air-gap status and execute lab slice blaster
aryo net airgap-status
aryo lab net-5g-gtpu-slice
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 21_5g_upf_slicing_governor \
  --site Telco-5G-UPF-Edge21 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/01_bench.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/02_verify_gtpu.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/05_5g_status.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/06_5g_enable.sh`

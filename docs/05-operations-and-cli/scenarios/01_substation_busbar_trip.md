# Scenario 01: `01_substation_busbar_trip` — 110–330 kV Busbar Differential Relay & Trip Guard

## 1. Operational Overview & Threat Model
This digital twin models a high-voltage **110–330 kV transmission substation** governed by IEC 60870-5-104 (`TCP :2404`) and Non-IP Layer-2 IEC 61850 GOOSE (`0x88B8`) differential protection relays. It defends against **Industroyer / Industroyer2** automated circuit-breaker de-energization campaigns where compromised HMIs or VLAN-resident attackers issue spurious `COT=6` activation commands or spoofed `stNum` GOOSE trip frames.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, `11.96 ns` mean / `12.87 ns` P99) & `net-guard` (`aryo-net` L2 GOOSE)
* **Ingress Core:** Bus A (`AF_PACKET` Raw L2 `0x88B8` + `AF_XDP` line-rate UMEM)
* **Isolated Twin Subnet:** `10.240.101.0/24` (`matrix_01_substation_busbar_trip_01_substation_busbar_trip-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/01_substation_busbar_trip/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Substation Twin Subnet: 10.240.101.0/24"]
        APP["matrix-apparatus-01_substation_busbar_trip<br/>(Dual-PCAP Traffic & IEC-104/GOOSE Replay :18201)"]
        DEV1["matrix-device-01<br/>(Busbar-Diff-Relay-01 :15701->502)"]
        DEV2["matrix-device-02<br/>(Bay-02 Relay :15702->502)"]
        DEV3["matrix-device-03<br/>(Bay-03 Relay :15703->502)"]

        EDGE1["matrix-edge-01 (10.240.101.101)<br/>HV-Relay-Bay01 + ics_guard_dissector_plugin.so"]
        EDGE2["matrix-edge-02 (10.240.101.102)<br/>MU-02 + OpenVINO INT8 AE"]
        EDGE3["matrix-edge-03 (10.240.101.103)<br/>Bay-03 Guard"]

        NEX["matrix-nexus (10.240.101.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444<br/>pack://ics-guard/web"]
    end

    APP -->|"Benign + Industroyer2 COT=6"| EDGE1 & EDGE2 & EDGE3
    EDGE1 <--> DEV1
    EDGE2 <--> DEV2
    EDGE3 <--> DEV3
    EDGE1 & EDGE2 & EDGE3 -->|"gRPC Heartbeats & Verdicts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision (First-Time Asset Download & CAS Calibration)
```bash
aryo scenario provision 01_substation_busbar_trip --up
```

### Launch Digital Twin (Up)
```bash
aryo scenario up 01_substation_busbar_trip
```

### Inspect Running Containers & Display Live Telemetry Results
```bash
# 1. Verify all 9 containers & exposed ports
aryo matrix scenario status --name 01_substation_busbar_trip
aryo ics grid-status

# 2. Query live Nexus REST fleet state
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .

# 3. Stream real-time Server-Sent Events (SSE) alerts
curl -N http://localhost:9444/api/v1/stream/events
```

### Dismantle Digital Twin (Down)
```bash
aryo scenario down 01_substation_busbar_trip
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Deterministic Cartridge & Scientific Lab Audits
```bash
# 1. Verify sub-120 ns Tier-1 hardware latency benchmark
aryo ics bench

# 2. Verify IEC-104 COT=6 spurious breaker trip interception
aryo ics verify-iec104
# Expected: [aryo-ics] IEC-104 Breaker Trip (COT=6): REJECT_IEC104_SPURIOUS_TRIP

# 3. Verify Non-IP L2 IEC 61850 GOOSE (0x88B8) stNum anti-spoof
aryo net verify-goose
# Expected: [aryo-net] GOOSE Nominal: PASS | Spoofed stNum: REJECT_GOOSE_SPOOFED_STNUM

# 4. Inspect actuator air-gap tripwire latch & run Industroyer2 Lab harness
aryo ics airgap-status
aryo lab ics-iec104-trip
```

### Compliance Reports & Bare-Metal Production Promotion
```bash
# Export CMMC 2.0 / IEC 62443 / EU NIS2 audit reports
nexus-ctl report cmmc
nexus-ctl report scada
aryo report nis2

# Convert validated twin into a bare-metal substation blueprint
sentinel-ctl blueprint from-scenario 01_substation_busbar_trip \
  --site Substation-HV-01 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script References
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/01_bench.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/04_verify_iec104.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/03_verify_goose.sh`

# Scenario 02: `02_synchrophasor_grid_stability` — IEEE C37.118 PMU Frequency & ROCOF Cascade Guard

## 1. Operational Overview & Threat Model
This digital twin models a wide-area **IEEE C37.118 Synchrophasor Measurement Unit (PMU)** grid monitoring corridor. It detects and mitigates GPS-spoofed phase-angle manipulation, harmonic Total Harmonic Distortion (THD) injection, and Rate-of-Change-of-Frequency (ROCOF) false data injection attacks (FDIA) engineered to trigger cascading regional load-shedding blackouts.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, `< 15 ns` deterministic gate)
* **Ingress Core:** Bus A (`AF_PACKET` + PTP `SO_TIMESTAMPING` precision synchronization)
* **Isolated Twin Subnet:** `10.240.102.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/02_synchrophasor_grid_stability/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Synchrophasor Twin Subnet: 10.240.102.0/24"]
        APP["matrix-apparatus-02_synchrophasor_grid_stability<br/>(PMU Stream & ROCOF FDIA Injector :18202)"]
        PMU1["matrix-device-01<br/>(PMU-North-01 :15701)"]
        PMU2["matrix-device-02<br/>(PMU-Central-02 :15702)"]
        PMU3["matrix-device-03<br/>(PMU-South-03 :15703)"]

        E1["matrix-edge-01<br/>PDC-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>PDC-Guard-02 + INT8 AE"]
        E3["matrix-edge-03<br/>PDC-Guard-03"]

        NEX["matrix-nexus (10.240.102.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"IEEE C37.118 + ROCOF/THD Spoof"| E1 & E2 & E3
    E1 <--> PMU1
    E2 <--> PMU2
    E3 <--> PMU3
    E1 & E2 & E3 -->|"Fleet Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 02_synchrophasor_grid_stability --up
# Or launch directly if already provisioned:
aryo scenario up 02_synchrophasor_grid_stability
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 02_synchrophasor_grid_stability
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 02_synchrophasor_grid_stability
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Attack Simulation & Scientific Audits
```bash
# 1. Run IEEE C37.118 frequency, ROCOF & THD harmonic distortion harness
aryo lab ics-pmu-harmonics

# 2. Run power-grid ROCOF cascade collapse audit (#212) & THD (#206)
aryo lab power-grid

# 3. Verify Tier-1 ICS latency and Modbus/IEC-104 interlocks
aryo ics bench
aryo ics verify-iec104
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 02_synchrophasor_grid_stability \
  --site PDC-Corridor-01 --interface ens160 --af-xdp ZEROCOPY
```

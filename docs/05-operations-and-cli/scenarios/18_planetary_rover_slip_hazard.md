# Scenario 18: `18_planetary_rover_slip_hazard` — Planetary Rover Granular Regolith Slip & Rollover

## 1. Operational Overview & Threat Model
This digital twin simulates an **extraterrestrial exploration planetary rover** traversing granular Martian/Lunar regolith terrains. It models wheel hub tachometers, Inertial Measurement Units (IMUs), and rocker-bogie kinematics (`rover_slip_cbf.hpp`). The scenario mitigates adversarial wheel-torque overrides and telemetry desynchronization attacks that drive the rover into critical slope angles or granular sinkage zones, using a **Burckhardt regolith slip friction model paired with Nagumo Control Barrier Functions** to enforce tilt and rollover invariance.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`, Burckhardt Rover Slip & Rollover CBF)
* **Ingress Cores:** Bus B (`AF_CAN` Wheel Motors) & Bus C (`/dev/shm` IMU Kinematics)
* **Isolated Twin Subnet:** `10.240.118.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/18_planetary_rover_slip_hazard/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Planetary Rover Twin Subnet: 10.240.118.0/24"]
        APP["matrix-apparatus-18_planetary_rover_slip_hazard<br/>(Regolith Slip PCAP + Rollover Torque Override :18218)"]
        D1["matrix-device-01<br/>(Rocker-Bogie-Drive :15701)"]
        D2["matrix-device-02<br/>(IMU-Inclinometer :15702)"]
        D3["matrix-device-03<br/>(Hazard-Avoidance-Cam :15703)"]

        E1["matrix-edge-01<br/>Kinematic-Guard-01 + rover_slip_cbf.hpp"]
        E2["matrix-edge-02<br/>Regolith-Slip-Filter-02"]
        E3["matrix-edge-03<br/>Torque-Limiter-03"]

        NEX["matrix-nexus (10.240.118.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Over-Torque & Steep Slope Override"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Rollover Barrier Status :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 18_planetary_rover_slip_hazard --up
# Or launch directly:
aryo scenario up 18_planetary_rover_slip_hazard
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 18_planetary_rover_slip_hazard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 18_planetary_rover_slip_hazard
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Rover Kinematic & CBF Audits
```bash
# 1. Execute planetary rover Burckhardt granular regolith & rollover CBF harness
aryo lab uav-rover-slip

# 2. Inspect geological borehole tiltmeter/inclinometer sensor (#144)
aryo sensor inspect s144_quartz_crystal_borehole_tiltmeter_inclinometer

# 3. Verify aerospace latency SLAs under heavy kinematic load
aryo aerospace bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 18_planetary_rover_slip_hazard \
  --site Rover-Avionics-Bay-18 --interface ens160 --af-xdp ZEROCOPY
```

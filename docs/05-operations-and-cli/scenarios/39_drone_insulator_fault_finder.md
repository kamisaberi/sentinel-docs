# Scenario 39: `39_drone_insulator_fault_finder` — HV Power Line Radiometric LWIR + 4K Insulator Crack

## 1. Operational Overview & Threat Model
This digital twin simulates an **autonomous transmission line inspection drone** carrying dual optical payloads: calibrated radiometric Long-Wave Infrared (LWIR) thermal sensors and 4K RGB zoom cameras. Overflying 500 kV high-voltage corridors, onboard inference detects micro-fractures, corona discharge hotspots, and insulator flashover risks. The scenario neutralizes adversarial GPS spoofing, thermal calibration corruption, and false-positive image injection designed to mislead utility repair dispatches.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `vision-guard` (`aryo-vision`)
* **Ingress Cores:** Bus A (Telemetry Link) & Bus D (V4L2 4K/LWIR Video Ingress)
* **Isolated Twin Subnet:** `10.240.139.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/39_drone_insulator_fault_finder/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Power Line Drone Twin Subnet: 10.240.139.0/24"]
        APP["matrix-apparatus-39_drone_insulator_fault_finder<br/>(Dual LWIR/4K Stream & Thermal Spoof Injector :18239)"]
        D1["matrix-device-01<br/>(Radiometric-LWIR-Cam :15701)"]
        D2["matrix-device-02<br/>(4K-Inspection-Camera :15702)"]
        D3["matrix-device-03<br/>(Drone-Autopilot-Nav :15703)"]

        E1["matrix-edge-01<br/>Thermal-Analyzer-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>Crack-Detector-02 + INT8 Model"]
        E3["matrix-edge-03<br/>Flight-Corridor-Sentry-03"]

        NEX["matrix-nexus (10.240.139.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Corrupted Thermal Calibration & GPS Jitter"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Insulator Defect Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 39_drone_insulator_fault_finder --up
# Or launch directly:
aryo scenario up 39_drone_insulator_fault_finder
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 39_drone_insulator_fault_finder
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 39_drone_insulator_fault_finder
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Optical & Thermal Inspection Audits
```bash
# 1. Run aerospace drone waypoint and kinematic gate validation
aryo aerospace verify-stanag

# 2. Inspect optical tamper and blinding rejection
aryo lab vision-optical-blind

# 3. Query thermal and high-voltage grid sensor profiles
aryo sensor list --category TEMPERATURE --limit 5
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 39_drone_insulator_fault_finder \
  --site Transmission-Drone-GCS39 --interface ens160 --af-xdp ZEROCOPY
```

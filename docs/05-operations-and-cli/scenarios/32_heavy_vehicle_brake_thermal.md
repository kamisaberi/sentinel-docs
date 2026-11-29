# Scenario 32: `32_heavy_vehicle_brake_thermal` — Commercial Fleet Wheel-Hub IR Brake Fade Predictor

## 1. Operational Overview & Threat Model
This digital twin evaluates a **commercial heavy vehicle fleet predictive braking enclave**. Ingesting SAE J1939 CAN-bus telemetry and wheel-hub radiometric Infrared (IR) temperature sensors, it predicts friction brake fade and disc warping under prolonged mountain descents. The scenario defends against adversarial J1939 false retarder status reports and thermal sensor suppression attacks that mask brake drum overheating above critical outgassing thresholds.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, Thermal Brake Fade ODE)
* **Ingress Cores:** Bus B (`AF_CAN` J1939) & Bus A (Wheel-Hub IR Telemetry)
* **Isolated Twin Subnet:** `10.240.132.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/32_heavy_vehicle_brake_thermal/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Fleet Brake Twin Subnet: 10.240.132.0/24"]
        APP["matrix-apparatus-32_heavy_vehicle_brake_thermal<br/>(J1939 Replay & Thermal Masking Injector :18232)"]
        D1["matrix-device-01<br/>(Wheel-Hub-IR-Sensor :15701)"]
        D2["matrix-device-02<br/>(Pneumatic-Retarder :15702)"]
        D3["matrix-device-03<br/>(Fleet-Telematics-Gateway :15703)"]

        E1["matrix-edge-01<br/>J1939-Guard-01 + CAN Dissector"]
        E2["matrix-edge-02<br/>Thermal-Predictor-02 + xinfer AE"]
        E3["matrix-edge-03<br/>Brake-Fade-Interlock-03"]

        NEX["matrix-nexus (10.240.132.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Suppressed IR Readings & False Retarder Status"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Thermal Fade Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 32_heavy_vehicle_brake_thermal --up
# Or launch directly:
aryo scenario up 32_heavy_vehicle_brake_thermal
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 32_heavy_vehicle_brake_thermal
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 32_heavy_vehicle_brake_thermal
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Thermal Mobility & J1939 Audits
```bash
# 1. Run closed-loop HIL thermal co-simulation
aryo lab hil --duration 30

# 2. Inspect thermal sensors in catalog
aryo sensor list --category TEMPERATURE --limit 5

# 3. Verify CAN safety enforcement
aryo motion verify-can
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 32_heavy_vehicle_brake_thermal \
  --site Fleet-Telematics-Hub32 --interface ens160 --af-xdp ZEROCOPY
```

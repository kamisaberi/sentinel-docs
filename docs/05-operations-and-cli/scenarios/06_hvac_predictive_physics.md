# Scenario 06: `06_hvac_predictive_physics` — Commercial HVAC Chiller & Damper Hijack Optimizer

## 1. Operational Overview & Threat Model
This digital twin models a mission-critical **data-center and commercial Building Management System (BMS) HVAC chiller plant** governed by BACnet/IP, HTTP BMS APIs, and Modbus TCP chiller controllers. It defends against **adversarial chiller-shutdown and damper-locking attacks** designed to induce rapid thermal overheating in server halls or cleanrooms by combining Tier-1 protocol gating with predictive RK4 thermal-lag ODE physics.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, `< 15 ns` deterministic gate)
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP / BACnet / HTTP BMS)
* **Isolated Twin Subnet:** `10.240.106.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/06_hvac_predictive_physics/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated HVAC BMS Twin Subnet: 10.240.106.0/24"]
        APP["matrix-apparatus-06_hvac_predictive_physics<br/>(BMS Traffic & Chiller Hijack Replay :18206)"]
        D1["matrix-device-01<br/>(Chiller-Plant-01 :15701->502)"]
        D2["matrix-device-02<br/>(AHU-Damper-02 :15702->502)"]
        D3["matrix-device-03<br/>(Cooling-Tower-03 :15703->502)"]

        E1["matrix-edge-01<br/>HVAC-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Damper-Guard-02 + Thermal CBF"]
        E3["matrix-edge-03<br/>BMS-API-Guard-03"]

        NEX["matrix-nexus (10.240.106.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444<br/>pack://ics-guard/web"]
    end

    APP -->|"Chiller Kill & Damper Override"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Telemetry & Thermal Alerts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 06_hvac_predictive_physics --up
# Or launch directly if already provisioned:
aryo scenario up 06_hvac_predictive_physics
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 06_hvac_predictive_physics
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 06_hvac_predictive_physics
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Attack Simulation & Thermal Physics Audits
```bash
# 1. Verify Modbus write-lock and Nagumo CBF thermal invariance
aryo ics verify-modbus
aryo ics verify-cbf

# 2. Run closed-loop HIL RK4 thermal physics co-simulation
aryo lab hil --duration 30
aryo lab ics-modbus-tamper
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 06_hvac_predictive_physics \
  --site DataCenter-HVAC-01 --interface ens160 --af-xdp ZEROCOPY
```

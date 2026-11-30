# Scenario 03: `03_bess_thermal_runaway` — Battery Energy Storage Cell Runaway Early Warning

## 1. Operational Overview & Threat Model
This digital twin models a utility-scale **Battery Energy Storage System (BESS)** governed by Modbus TCP Battery Management Systems (BMS) and thermal cooling loops. It protects against adversarial overcharge current commands and cooling-chiller disablement attacks using continuous-time **RK4 thermal plant ODEs and Nagumo Control Barrier Functions (CBF)** to guarantee forward invariance below thermal runaway thresholds ($T < T_{\text{crit}}$).

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, Nagumo CBF thermal safety barrier)
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP `:502`)
* **Isolated Twin Subnet:** `10.240.103.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/03_bess_thermal_runaway/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated BESS Twin Subnet: 10.240.103.0/24"]
        APP["matrix-apparatus-03_bess_thermal_runaway<br/>(BMS Modbus Traffic & Thermal Overcharge Attack :18203)"]
        BMS1["matrix-device-01<br/>(Rack-A BMS :15701->502)"]
        BMS2["matrix-device-02<br/>(Rack-B BMS :15702->502)"]
        BMS3["matrix-device-03<br/>(HVAC Chiller PLC :15703->502)"]

        E1["matrix-edge-01<br/>BESS-Guard-01 + Nagumo CBF"]
        E2["matrix-edge-02<br/>BESS-Guard-02 + INT8 AE"]
        E3["matrix-edge-03<br/>Chiller-Guard-03"]

        NEX["matrix-nexus (10.240.103.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Modbus Overcharge & Chiller Kill"| E1 & E2 & E3
    E1 <--> BMS1
    E2 <--> BMS2
    E3 <--> BMS3
    E1 & E2 & E3 -->|"CBF Alerts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 03_bess_thermal_runaway --up
# Or launch directly:
aryo scenario up 03_bess_thermal_runaway
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 03_bess_thermal_runaway
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 03_bess_thermal_runaway
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Thermal CBF & Modbus Audits
```bash
# 1. Verify Nagumo CBF thermal safety invariance gate (85C boundary)
aryo ics verify-cbf
# Expected: [aryo-ics] Nagumo CBF Invariance (85C): PASS

# 2. Verify Modbus write-lock & actuator air-gap latch
aryo ics verify-modbus
aryo ics airgap-status

# 3. Execute full RK4 ODE CBF reachability & HIL co-simulation
aryo lab ics-airgap-tripwire
aryo lab cbf
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 03_bess_thermal_runaway \
  --site BESS-Farm-01 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/05_verify_cbf.sh`

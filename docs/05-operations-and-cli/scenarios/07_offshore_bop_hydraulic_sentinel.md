# Scenario 07: `07_offshore_bop_hydraulic_sentinel` — Subsea BOP Hydraulic Shear-Ram Pressure Sentinel

## 1. Operational Overview & Threat Model
This digital twin models an **offshore deepwater Blowout Preventer (BOP) hydraulic control pod** connected via subsea MUX umbilical and Modbus TCP pressure/accumulator controllers. It defends against **Annular Pressure Buildup (APB) spoofing** and unauthorized blind-shear-ram actuation commands that could compromise wellhead integrity or trigger catastrophic subsea blowouts.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, `< 15 ns` deterministic gate + Fluid-Shock ODE)
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP `:502`)
* **Isolated Twin Subnet:** `10.240.107.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/07_offshore_bop_hydraulic_sentinel/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Subsea BOP Twin Subnet: 10.240.107.0/24"]
        APP["matrix-apparatus-07_offshore_bop_hydraulic_sentinel<br/>(MUX Umbilical Traffic & Shear-Ram Override :18207)"]
        D1["matrix-device-01<br/>(Yellow-Pod-BOP :15701->502)"]
        D2["matrix-device-02<br/>(Blue-Pod-BOP :15702->502)"]
        D3["matrix-device-03<br/>(Accumulator-Bank :15703->502)"]

        E1["matrix-edge-01<br/>BOP-Sentinel-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>APB-Guard-02 + Fluid ODE"]
        E3["matrix-edge-03<br/>ShearRam-Interlock-03"]

        NEX["matrix-nexus (10.240.107.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Unauthorized Shear-Ram & APB Spoof"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Subsea Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 07_offshore_bop_hydraulic_sentinel --up
# Or launch directly:
aryo scenario up 07_offshore_bop_hydraulic_sentinel
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 07_offshore_bop_hydraulic_sentinel
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 07_offshore_bop_hydraulic_sentinel
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Subsea Fluid-Shock & Interlock Audits
```bash
# 1. Verify Modbus write-lock & actuator air-gap latch
aryo ics verify-modbus
aryo ics airgap-status

# 2. Run Subsea APB (#256-#260) & Marine-Subsea scientific audits
aryo lab fluid-shock
aryo lab marine-subsea

# 3. Inspect subsea APB pressure sensor (#054) in 570-sensor catalog
aryo sensor inspect s054
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 07_offshore_bop_hydraulic_sentinel \
  --site Offshore-Rig-BOP-01 --interface ens160 --af-xdp ZEROCOPY
```

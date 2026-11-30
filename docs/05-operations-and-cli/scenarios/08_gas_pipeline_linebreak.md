# Scenario 08: `08_gas_pipeline_linebreak` — Gas Pipeline Compressor Joukowsky Water-Hammer

## 1. Operational Overview & Threat Model
This digital twin models a **high-pressure transcontinental natural gas pipeline compressor station** communicating over DNP3 (`TCP :20000`) and Modbus TCP (`TCP :502`). It detects and blocks rapid valve-slamming and compressor-overspeed attacks engineered to induce destructive **Joukowsky hydraulic water-hammer pressure surges** ($\Delta P = \rho c \Delta v$) capable of rupturing pipeline casings.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, Joukowsky Fluid-Shock ODE + DNP3/Modbus Gate)
* **Ingress Core:** Bus A (`AF_XDP` DNP3 / Modbus TCP)
* **Isolated Twin Subnet:** `10.240.108.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/08_gas_pipeline_linebreak/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Gas Pipeline Twin Subnet: 10.240.108.0/24"]
        APP["matrix-apparatus-08_gas_pipeline_linebreak<br/>(DNP3 Pipeline PCAP + Valve-Slam Attack :18208)"]
        D1["matrix-device-01<br/>(Compressor-Unit-01 :15701->502)"]
        D2["matrix-device-02<br/>(Block-Valve-RTU-02 :15702->502)"]
        D3["matrix-device-03<br/>(Linebreak-Sensor-03 :15703->502)"]

        E1["matrix-edge-01<br/>Compressor-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Valve-Guard-02 + Joukowsky ODE"]
        E3["matrix-edge-03<br/>SCADA-RTU-Guard-03"]

        NEX["matrix-nexus (10.240.108.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"DNP3 Direct-Operate Valve Slam"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Surge Alerts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 08_gas_pipeline_linebreak --up
# Or launch directly:
aryo scenario up 08_gas_pipeline_linebreak
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 08_gas_pipeline_linebreak
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 08_gas_pipeline_linebreak
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Joukowsky Surge & SCADA Audits
```bash
# 1. Audit Water-Hammer (#052) physical fluid shock harness
aryo lab fluid-shock
aryo sensor inspect s052

# 2. Verify deterministic Modbus & CBF gates
aryo ics verify-modbus
aryo ics verify-cbf
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 08_gas_pipeline_linebreak \
  --site Compressor-Station-08 --interface ens160 --af-xdp ZEROCOPY
```

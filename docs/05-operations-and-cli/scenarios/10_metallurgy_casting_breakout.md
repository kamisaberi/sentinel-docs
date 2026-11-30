# Scenario 10: `10_metallurgy_casting_breakout` — Continuous Metallurgy Caster Mold Phase-Plane

## 1. Operational Overview & Threat Model
This digital twin models a **continuous steel/metallurgy slab caster** with high-temperature mold thermocouple matrices and hydraulic strand withdrawal drives (`Modbus TCP :502`). It prevents catastrophic **molten-metal mold breakouts** induced by adversarial strand-speed acceleration or cooling-water spray valve tampering via phase-plane thermal ODE monitoring and Nagumo CBF enforcement.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, Thermal Phase-Plane ODE + Nagumo CBF)
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP `:502`)
* **Isolated Twin Subnet:** `10.240.110.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/10_metallurgy_casting_breakout/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Metallurgy Caster Twin Subnet: 10.240.110.0/24"]
        APP["matrix-apparatus-10_metallurgy_casting_breakout<br/>(Caster Modbus PCAP + Breakout Tamper :18210)"]
        D1["matrix-device-01<br/>(Mold-Thermocouple-PLC :15701->502)"]
        D2["matrix-device-02<br/>(Strand-Drive-PLC :15702->502)"]
        D3["matrix-device-03<br/>(Spray-Cooling-PLC :15703->502)"]

        E1["matrix-edge-01<br/>Mold-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Strand-Guard-02 + Nagumo CBF"]
        E3["matrix-edge-03<br/>Cooling-Guard-03"]

        NEX["matrix-nexus (10.240.110.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Strand Overspeed & Spray Kill"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Breakout Alerts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 10_metallurgy_casting_breakout --up
# Or launch directly:
aryo scenario up 10_metallurgy_casting_breakout
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 10_metallurgy_casting_breakout
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 10_metallurgy_casting_breakout
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Thermal Breakout & Modbus Audits
```bash
# 1. Verify Modbus write-lock and Nagumo CBF thermal safety barrier
aryo ics verify-modbus
aryo ics verify-cbf

# 2. Run HIL thermal phase-plane & mold sensor audits
aryo lab hil --duration 30
aryo sensor list --search mold --limit 5
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 10_metallurgy_casting_breakout \
  --site SteelMill-Caster-10 --interface ens160 --af-xdp ZEROCOPY
```

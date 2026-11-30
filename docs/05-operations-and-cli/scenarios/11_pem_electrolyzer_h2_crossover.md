# Scenario 11: `11_pem_electrolyzer_h2_crossover` — Hydrogen Electrolyzer LEL Membrane Crossover Guard

## 1. Operational Overview & Threat Model
This digital twin simulates an industrial **Proton Exchange Membrane (PEM) water electrolyzer facility** producing pressurized green hydrogen. It models stack current regulation, cathode/anode gas separators, and differential cell membrane pressure. The scenario defends against cyber-physical attacks targeting deoxygenation interlocks, where adversaries manipulate cell voltage or flow valves via Modbus TCP (`TCP :502`) to force hydrogen-in-oxygen permeation beyond the Lower Explosive Limit (LEL $\ge 4\%$ $H_2$ in $O_2$), precipitating catastrophic stack deflagration.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, Chemical Gas ODE + Nernst Equilibrium CBF)
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP `:502`)
* **Isolated Twin Subnet:** `10.240.111.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/11_pem_electrolyzer_h2_crossover/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated PEM Electrolyzer Twin Subnet: 10.240.111.0/24"]
        APP["matrix-apparatus-11_pem_electrolyzer_h2_crossover<br/>(Electrolyzer Modbus PCAP + H2 Crossover Replay :18211)"]
        D1["matrix-device-01<br/>(PEM-Stack-Rectifier :15701->502)"]
        D2["matrix-device-02<br/>(H2-Deox-Separator :15702->502)"]
        D3["matrix-device-03<br/>(LEL-Gas-Analyzer :15703->502)"]

        E1["matrix-edge-01<br/>Stack-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Membrane-Guard-02 + Nernst CBF"]
        E3["matrix-edge-03<br/>LEL-Safety-Interlock-03"]

        NEX["matrix-nexus (10.240.111.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Current Spike & Valve Shutdown"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"LEL Breach Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 11_pem_electrolyzer_h2_crossover --up
# Or launch directly if already provisioned:
aryo scenario up 11_pem_electrolyzer_h2_crossover
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 11_pem_electrolyzer_h2_crossover
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 11_pem_electrolyzer_h2_crossover
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Chemical Safety & Explosion Limit Audits
```bash
# 1. Verify Modbus write-lock and physical barrier invariance
aryo ics verify-modbus
aryo ics verify-cbf

# 2. Execute chemical-gas physical plant audit (H2 membrane crossover #556)
aryo lab chemical-gas

# 3. Query sensor catalog for high-temperature/chemical sensors
aryo sensor list --category CHEMICAL --limit 5
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 11_pem_electrolyzer_h2_crossover \
  --site HydrogenPlant-Stack-11 --interface ens160 --af-xdp ZEROCOPY
```

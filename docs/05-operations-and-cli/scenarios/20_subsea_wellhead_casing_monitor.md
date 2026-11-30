# Scenario 20: `20_subsea_wellhead_casing_monitor` — ROV Acoustic Sonar & Wellhead Annular Casing Guard

## 1. Operational Overview & Threat Model
This digital twin simulates an offshore **deepwater subsea production wellhead cluster monitored by Remotely Operated Vehicle (ROV) acoustic sonar transponders** and downhole pressure transmitters. It models acoustic telemetry streams and Modbus subsea tree controllers. The scenario intercepts spoofed casing-integrity acoustic pings and false annular pressure telemetry designed to conceal subsurface casing shears or trigger unjustified emergency wellhead shut-ins ($10M+ economic loss).

* **Domain Cartridge:** `ics-guard` (`aryo-ics`) & `ccsds-guard` (`aryo-aerospace` Acoustic Sonar)
* **Ingress Core:** Bus A (`AF_XDP` Acoustic Sonar / Modbus TCP)
* **Isolated Twin Subnet:** `10.240.120.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/20_subsea_wellhead_casing_monitor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Subsea Wellhead Twin Subnet: 10.240.120.0/24"]
        APP["matrix-apparatus-20_subsea_wellhead_casing_monitor<br/>(ROV Acoustic PCAP + Casing Shear Spoof :18220)"]
        D1["matrix-device-01<br/>(Subsea-Tree-Modbus :15701->502)"]
        D2["matrix-device-02<br/>(ROV-Acoustic-Transponder :15702)"]
        D3["matrix-device-03<br/>(Annular-Casing-Sensor :15703)"]

        E1["matrix-edge-01<br/>Wellhead-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Acoustic-Sonar-Guard-02"]
        E3["matrix-edge-03<br/>Casing-Integrity-Gate-03"]

        NEX["matrix-nexus (10.240.120.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Spoofed Acoustic Sonar & Annular Pressure"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Subsea Wellhead Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 20_subsea_wellhead_casing_monitor --up
# Or launch directly:
aryo scenario up 20_subsea_wellhead_casing_monitor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 20_subsea_wellhead_casing_monitor
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 20_subsea_wellhead_casing_monitor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Subsea Sonar & Casing Pressure Audits
```bash
# 1. Execute subsea acoustic sonar (#105) and annular casing (#256) audit
aryo lab marine-subsea --attack casing_shear

# 2. Inspect seafloor riser angle inclinometer (#262) in sensor catalog
aryo sensor inspect s262_seafloor_riser_flexible_joint_angle_inclinometer

# 3. Verify deterministic Modbus gate and air-gap latch
aryo ics verify-modbus
aryo ics airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 20_subsea_wellhead_casing_monitor \
  --site Subsea-Wellhead-20 --interface ens160 --af-xdp ZEROCOPY
```

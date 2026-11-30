# Scenario 17: `17_maritime_usv_navigation` — Autonomous USV Radar vs NMEA 2000 AIS Anti-Spoof

## 1. Operational Overview & Threat Model
This digital twin simulates an **Unmanned Surface Vessel (USV)** performing autonomous littoral maritime patrol. It ingests dual navigational inputs: NMEA 2000 CAN-bus Automatic Identification System (AIS) transponder feeds (`can://bus0`) and marine X-band FMCW pulse radar targets (`UDP :60000`). The scenario detects and mitigates "ghost ship" AIS spoofing campaigns where synthetic vessel tracks contradict radar surface returns, preventing maritime collisions and forced mission aborts.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `motion-guard` (`aryo-motion`)
* **Ingress Cores:** Bus B (`AF_CAN` NMEA 2000) & Bus A (Radar UDP Stream)
* **Isolated Twin Subnet:** `10.240.117.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/17_maritime_usv_navigation/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Maritime USV Twin Subnet: 10.240.117.0/24"]
        APP["matrix-apparatus-17_maritime_usv_navigation<br/>(NMEA AIS PCAP + FMCW Ghost-Ship Injector :18217)"]
        D1["matrix-device-01<br/>(NMEA-2000-AIS-Transponder :15701)"]
        D2["matrix-device-02<br/>(X-Band-Radar-Processor :15702)"]
        D3["matrix-device-03<br/>(Autopilot-Helm-Actuator :15703)"]

        E1["matrix-edge-01<br/>Nav-Correlator-01 + NMEA CAN Gate"]
        E2["matrix-edge-02<br/>Radar-Matcher-02 + xinfer AE"]
        E3["matrix-edge-03<br/>Helm-Safety-Barrier-03"]

        NEX["matrix-nexus (10.240.117.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Spoofed NMEA AIS Vessel Tracks"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Nav Correlation Alerts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 17_maritime_usv_navigation --up
# Or launch directly:
aryo scenario up 17_maritime_usv_navigation
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 17_maritime_usv_navigation
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 17_maritime_usv_navigation
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Maritime Navigation & Sensor Audits
```bash
# 1. Execute marine-subsea acoustic/navigational correlation audit
aryo lab marine-subsea

# 2. Inspect maritime compass and gyroscopic sensors in catalog
aryo sensor list --category NAVIGATION --limit 5

# 3. Verify CAN fieldbus protection gates
aryo motion verify-can
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 17_maritime_usv_navigation \
  --site Maritime-USV-Patrol-17 --interface ens160 --af-xdp ZEROCOPY
```

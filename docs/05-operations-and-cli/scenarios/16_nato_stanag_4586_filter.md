# Scenario 16: `16_nato_stanag_4586_filter` — NATO STANAG 4586 UAV Waypoint & Kinematic Gate

## 1. Operational Overview & Threat Model
This digital twin simulates an autonomous tactical **Unmanned Aerial Vehicle (UAV) executing NATO STANAG 4586 Data Link Interface (DLI)** mission operations. It intercepts and filters telecommands between the Ground Control Station (GCS) and vehicle flight computers over RF data links. The scenario neutralizes adversarial GPS spoofing, dead-reckoning teleportation anomalies (commanding coordinate shifts exceeding aerodynamic climb/turn limits), and replay attacks attempting to redirect surveillance assets into hostile airspace.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`, sub-120 ns kinematic verification)
* **Ingress Core:** Bus A (`AF_PACKET` Tactical DLI Frames)
* **Isolated Twin Subnet:** `10.240.116.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/16_nato_stanag_4586_filter/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated STANAG 4586 Twin Subnet: 10.240.116.0/24"]
        APP["matrix-apparatus-16_nato_stanag_4586_filter<br/>(STANAG DLI Traffic & Kinematic Spoof Injector :18216)"]
        D1["matrix-device-01<br/>(Flight-Control-Computer :15701)"]
        D2["matrix-device-02<br/>(Airdata-INS-Nav-Unit :15702)"]
        D3["matrix-device-03<br/>(Payload-Gimbal-Unit :15703)"]

        E1["matrix-edge-01<br/>DLI-Gate-01 + ccsds_guard.so"]
        E2["matrix-edge-02<br/>Kinematic-Filter-02 + 3D Teleport Guard"]
        E3["matrix-edge-03<br/>Flight-Director-03"]

        NEX["matrix-nexus (10.240.116.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Spoofed Waypoints & Teleport Vectors"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Flight Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 16_nato_stanag_4586_filter --up
# Or launch directly if already provisioned:
aryo scenario up 16_nato_stanag_4586_filter
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 16_nato_stanag_4586_filter
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 16_nato_stanag_4586_filter
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Aerospace DLI & Kinematic Audits
```bash
# 1. Verify NATO STANAG 4586 frame parsing and telecommand gating
aryo aerospace verify-stanag
# Expected: [aryo-aerospace] NATO STANAG 4586 Frame Result: PASS

# 2. Inspect aerospace actuator air-gap tripwire latch
aryo aerospace airgap-status

# 3. Execute 5km GPS kinematic dead-reckoning teleportation audit
aryo lab uav-gps-spoof
aryo lab uav-replay-blast
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 16_nato_stanag_4586_filter \
  --site Tactical-UAV-Platform-16 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/02_verify_stanag.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/04_airgap_status.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/06_sim_swarm_status.sh`

# Scenario 14: `14_leo_satcom_downlink_guard` — LEO Satellite Space Packet & AOCS Thruster Guard

## 1. Operational Overview & Threat Model
This digital twin simulates a **Low Earth Orbit (LEO) microsatellite constellation ground-station communications terminal**. It parses CCSDS 133.0-B-2 Space Packet Protocol and Space Data Link Security (SDLS) telecommands. The scenario prevents unauthorized Attitude and Orbit Control System (AOCS) thruster actuation commands, replay-window desynchronization, and telecommand injection attacks capable of despinning satellites or de-orbiting space assets.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`, `< 24 ns` Tier-1 space frame gate)
* **Ingress Core:** Bus A (`AF_PACKET` Space DLI) & Bus C (`/dev/shm` Telemetry Ring)
* **Isolated Twin Subnet:** `10.240.114.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/14_leo_satcom_downlink_guard/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated LEO Satcom Twin Subnet: 10.240.114.0/24"]
        APP["matrix-apparatus-14_leo_satcom_downlink_guard<br/>(CCSDS Replay & Spurious AOCS Injector :18214)"]
        D1["matrix-device-01<br/>(AOCS-Thruster-Controller :15701)"]
        D2["matrix-device-02<br/>(Star-Tracker-Payload :15702)"]
        D3["matrix-device-03<br/>(Transponder-Subsystem :15703)"]

        E1["matrix-edge-01<br/>CCSDS-Guard-01 + ccsds_guard.so"]
        E2["matrix-edge-02<br/>Anti-Replay-Gate-02 + SDLS"]
        E3["matrix-edge-03<br/>Thruster-Interlock-03"]

        NEX["matrix-nexus (10.240.114.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Spoofed CCSDS 133 AOCS Frames"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Orbital APID Status :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 14_leo_satcom_downlink_guard --up
# Or launch directly:
aryo scenario up 14_leo_satcom_downlink_guard
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 14_leo_satcom_downlink_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 14_leo_satcom_downlink_guard
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Spacecraft Security & Telemetry Audits
```bash
# 1. Verify live CCSDS 132/133 space packet frame validation
aryo aerospace verify-ccsds
# Expected: [aryo-aerospace] CCSDS 132/133 Frame Result: PASS

# 2. Inspect orbital APID policy table and mission clock drift
aryo space status

# 3. Execute synthetic LEO telecommand injection simulation
aryo space blast-sim
aryo lab uav-ccsds-sec
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 14_leo_satcom_downlink_guard \
  --site GroundStation-Terminal-14 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/03_verify_ccsds.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/aryo/08_space_status.sh`

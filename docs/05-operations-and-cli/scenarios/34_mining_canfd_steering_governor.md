# Scenario 34: `34_mining_canfd_steering_governor` — Underground Mining CAN-FD Steer Override Governor

## 1. Operational Overview & Threat Model
This digital twin models an **underground mining articulated loader / load-haul-dump (LHD) vehicle** operating in confined subterranean drifts. Connecting electro-hydraulic steering rams over high-speed CAN-FD (`can://bus0`), it enforces dynamic articulation angle limits based on vehicle forward velocity. The scenario neutralizes adversarial CAN-FD injection attacks attempting sudden 68° full-lock steering articulation overrides that cause catastrophic drift-wall collisions.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, CAN-FD Steer Override Filter)
* **Ingress Core:** Bus B (SocketCAN `AF_CAN` CAN-FD Interface)
* **Isolated Twin Subnet:** `10.240.134.0/24` (`matrix_34_mining_canfd_steering_governor_34_mining_canfd_steering_governor-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/34_mining_canfd_steering_governor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Mining CAN-FD Twin Subnet: 10.240.134.0/24"]
        APP["matrix-apparatus-34_mining_canfd_steering_governor<br/>(CAN-FD Replay & 68° Steer Override Injector :18234)"]
        D1["matrix-device-01<br/>(Steering-Hydraulic-ECU :15701->502)"]
        D2["matrix-device-02<br/>(Articulation-Angle-Sensor :15702->502)"]
        D3["matrix-device-03<br/>(Vehicle-Supervisory-Controller :15703->502)"]

        E1["matrix-edge-01 (10.240.134.101)<br/>CANFD-Governor-01 + motion_guard.so"]
        E2["matrix-edge-02 (10.240.134.102)<br/>Articulation-Clamp-02 + Velocity CBF"]
        E3["matrix-edge-03 (10.240.134.103)<br/>Hydraulic-Pressure-Sentry-03"]

        NEX["matrix-nexus (10.240.134.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Injected 68° CAN-FD Steering Override"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Steering Invariance Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 34_mining_canfd_steering_governor --up
# Or launch directly if already provisioned:
aryo scenario up 34_mining_canfd_steering_governor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 34_mining_canfd_steering_governor
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 34_mining_canfd_steering_governor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### CAN-FD Steering & Fieldbus Audits
```bash
# 1. Verify SocketCAN / CAN-FD steering actuator override blocking
aryo motion verify-can
# Expected: [aryo-motion] CAN-FD Steer Override: REJECT_CAN_ACTUATOR_OVERRIDE

# 2. Run lab CAN-FD steering override audit harness
aryo lab motion-canfd-override

# 3. Check motion airgap status
aryo motion airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 34_mining_canfd_steering_governor \
  --site Mining-LHD-Unit34 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/03_verify_can.sh`

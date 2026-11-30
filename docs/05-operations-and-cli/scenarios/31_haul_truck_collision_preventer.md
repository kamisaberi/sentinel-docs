# Scenario 31: `31_haul_truck_collision_preventer` — Mining Haul Truck FMCW Radar + CANopen Air-Brake

## 1. Operational Overview & Threat Model
This digital twin simulates an open-pit **400-ton mining haul truck autonomous collision avoidance system**. It fuses 77 GHz Frequency-Modulated Continuous-Wave (FMCW) radar distance returns with CANopen (`can://bus0`) electro-pneumatic braking actuators. The scenario neutralizes spoofed FMCW radar clear-path returns and malicious CANopen air-brake inhibit frames, guaranteeing deterministic emergency brake clamping before heavy vehicle impact envelopes are breached.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, CANopen & FMCW Braking Gate)
* **Ingress Cores:** Bus B (`AF_CAN` CANopen) & Bus A (FMCW Radar Streams)
* **Isolated Twin Subnet:** `10.240.131.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/31_haul_truck_collision_preventer/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Haul Truck Twin Subnet: 10.240.131.0/24"]
        APP["matrix-apparatus-31_haul_truck_collision_preventer<br/>(CANopen Stream & Brake Inhibit Injector :18231)"]
        D1["matrix-device-01<br/>(FMCW-Radar-Front :15701)"]
        D2["matrix-device-02<br/>(Air-Brake-Actuator :15702)"]
        D3["matrix-device-03<br/>(Haul-Truck-VECU :15703)"]

        E1["matrix-edge-01<br/>Radar-Correlator-01 + FMCW Parser"]
        E2["matrix-edge-02<br/>Brake-Safety-Gate-02 + CANopen Clamp"]
        E3["matrix-edge-03<br/>Traction-Governor-03"]

        NEX["matrix-nexus (10.240.131.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Spoofed Clear Path & Brake Inhibit"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Collision Sentry Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 31_haul_truck_collision_preventer --up
# Or launch directly if already provisioned:
aryo scenario up 31_haul_truck_collision_preventer
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 31_haul_truck_collision_preventer
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 31_haul_truck_collision_preventer
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Heavy Mobility & Braking Audits
```bash
# 1. Verify CAN bus actuator override blocking
aryo motion verify-can

# 2. Inspect excavator dynamic rollover sentry sensor (#354)
aryo sensor inspect s354_excavator_dynamic_rollover_inclinometer_com_sentry

# 3. Check motion air-gap status
aryo motion airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 31_haul_truck_collision_preventer \
  --site Mining-Haul-Truck-31 --interface ens160 --af-xdp ZEROCOPY
```

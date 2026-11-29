# Scenario 15: `15_dismounted_soldier_multisensor` — Tactical Dismounted Soldier Thermal & Acoustic Mesh

## 1. Operational Overview & Threat Model
This digital twin simulates an integrated **tactical dismounted soldier edge compute hub** connecting Long-Wave Infrared (LWIR) helmet sights, acoustic Time-Difference-of-Arrival (TDoA) gunfire localization arrays, and physiological vitals telemetry. Communicating across high-density mesh radio networks, the twin neutralizes spoofed biometric distress alerts, sniper acoustic deception payloads, and covert battery-drain denial-of-service attempts.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `vision-guard` (`aryo-vision`)
* **Ingress Cores:** Bus A (Tactical IP), Bus C (`/dev/shm`), Bus D (V4L2 Video Ingress)
* **Isolated Twin Subnet:** `10.240.115.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/15_dismounted_soldier_multisensor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Tactical Dismounted Mesh Subnet: 10.240.115.0/24"]
        APP["matrix-apparatus-15_dismounted_soldier_multisensor<br/>(Acoustic Gunfire TDoA & Thermal Jammer Replay :18215)"]
        D1["matrix-device-01<br/>(LWIR-Weapon-Sight :15701)"]
        D2["matrix-device-02<br/>(Acoustic-TDoA-Array :15702)"]
        D3["matrix-device-03<br/>(Soldier-PAN-Hub :15703)"]

        E1["matrix-edge-01<br/>Soldier-Compute-Hub-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>Acoustic-Sentry-02 + xinfer"]
        E3["matrix-edge-03<br/>Mesh-ZeroTrust-Gate-03"]

        NEX["matrix-nexus (10.240.115.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Spoofed TDoA Gunfire Vectors"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Battlefield Mesh Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 15_dismounted_soldier_multisensor --up
# Or launch directly:
aryo scenario up 15_dismounted_soldier_multisensor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 15_dismounted_soldier_multisensor
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 15_dismounted_soldier_multisensor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Acoustic TDoA & Sensor Audits
```bash
# 1. Execute acoustic gunshot TDoA localization validation harness
aryo lab acoustic-tdoa

# 2. Inspect optical blinding and thermal camera sensor profiles
aryo vision airgap-status
aryo sensor list --category TEMPERATURE --limit 5

# 3. Verify tactical mesh cohesion under packet perturbation
aryo lab uav-mesh-cohesion
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 15_dismounted_soldier_multisensor \
  --site Soldier-Enclave-15 --interface ens160 --af-xdp ZEROCOPY
```

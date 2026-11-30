# Scenario 29: `29_amr_3d_pallet_obstacle` — AMR ShmRing (MOT1) + 3D LiDAR Obstacle Collision Gate

## 1. Operational Overview & Threat Model
This digital twin simulates an **Automated Guided Vehicle (AGV) / Autonomous Mobile Robot (AMR)** navigating high-density warehouse environments. Interfacing with 3D LiDAR point clouds and wheel motor controllers over the zero-copy shared memory ring buffer (`MOT1`), it continuously computes distance-to-collision curves. The scenario defeats rogue path planning overrides and sensor-spoofing vectors attempting to drive AMRs into warehouse personnel or static pallet racking.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, POSIX `ShmRing` `MOT1`)
* **Ingress Core:** Bus C (POSIX `/dev/shm` Lock-Free Ring Buffer)
* **Isolated Twin Subnet:** `10.240.129.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/29_amr_3d_pallet_obstacle/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated AMR Navigation Twin Subnet: 10.240.129.0/24"]
        APP["matrix-apparatus-29_amr_3d_pallet_obstacle<br/>(3D LiDAR Obstacle Stream & Collision Override :18229)"]
        D1["matrix-device-01<br/>(LiDAR-Sensor-Host :15701)"]
        D2["matrix-device-02<br/>(Wheel-Drive-Actuator :15702)"]
        D3["matrix-device-03<br/>(Fleet-Dispatch-Agent :15703)"]

        E1["matrix-edge-01<br/>ShmRing-Gate-01 + MOT1 Buffer"]
        E2["matrix-edge-02<br/>Collision-Barrier-02 + LiDAR ODE"]
        E3["matrix-edge-03<br/>Brake-Thermal-Sentry-03"]

        NEX["matrix-nexus (10.240.129.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Adversarial Navigation Vectors"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Obstacle Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 29_amr_3d_pallet_obstacle --up
# Or launch directly:
aryo scenario up 29_amr_3d_pallet_obstacle
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 29_amr_3d_pallet_obstacle
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 29_amr_3d_pallet_obstacle
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### ShmRing & Obstacle Collision Audits
```bash
# 1. Verify POSIX ShmRing AMR obstacle collision rejection
aryo motion verify-shm
# Expected: [aryo-motion] ShmRing Obstacle Stop: REJECT_SHM_OBSTACLE_COLLISION

# 2. Run lab AMR shared-memory obstacle harness
aryo lab motion-shm-obstacle

# 3. Audit motion air-gap tripwire latch
aryo motion airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 29_amr_3d_pallet_obstacle \
  --site Logistics-AMR-Fleet29 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/04_verify_shm.sh`

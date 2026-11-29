# Scenario 40: `40_robotic_bin_picking_3d` — Structured-Light 3D Point-Cloud Bin-Picking Gate

## 1. Operational Overview & Threat Model
This digital twin simulates an **automated logistics and foundry bin-picking robotic workcell**. Structured-light 3D scanners compute depth point clouds, feeding 6-DOF robotic arm grasp-planning algorithms over Industrial Ethernet and shared memory. The scenario defeats adversarial point cloud spoofing (e.g., phantom obstacle injection causing collision recovery loops or suppressed geometry causing high-velocity gripper collisions with metal bin walls).

* **Domain Cartridge:** `motion-guard` (`aryo-motion`) & `vision-guard` (`aryo-vision`)
* **Ingress Cores:** Bus C (`/dev/shm` Point Cloud Ring) & Bus A (EtherCAT Robotic Control)
* **Isolated Twin Subnet:** `10.240.140.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/40_robotic_bin_picking_3d/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Bin-Picking Twin Subnet: 10.240.140.0/24"]
        APP["matrix-apparatus-40_robotic_bin_picking_3d<br/>(3D Point Cloud Generator & Phantom Obstacle Injector :18240)"]
        D1["matrix-device-01<br/>(Structured-Light-Scanner :15701)"]
        D2["matrix-device-02<br/>(6DOF-Arm-Controller :15702)"]
        D3["matrix-device-03<br/>(Pneumatic-Gripper :15703)"]

        E1["matrix-edge-01<br/>Point-Cloud-Filter-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>Grasp-Safety-Gate-02 + Nagumo CBF"]
        E3["matrix-edge-03<br/>Gripper-Force-Governor-03"]

        NEX["matrix-nexus (10.240.140.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Phantom Point Cloud & Gripper Over-Torque"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Grasp Stability Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 40_robotic_bin_picking_3d --up
# Or launch directly:
aryo scenario up 40_robotic_bin_picking_3d
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 40_robotic_bin_picking_3d
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 40_robotic_bin_picking_3d
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Kinematic & 3D Spatial Audits
```bash
# 1. Verify EtherCAT joint acceleration surge clamping
aryo motion verify-ethercat

# 2. Verify Nagumo CBF kinematic boundary enforcement
aryo motion verify-cbf

# 3. Audit motion airgap status
aryo motion airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 40_robotic_bin_picking_3d \
  --site Robotic-Cell-BinPicker40 --interface ens160 --af-xdp ZEROCOPY
```

# Scenario 30: `30_surgical_boundary_motion_clamp` — Surgical TSN 802.1Qbv Jitter & Artery Keep-Out-Zone

## 1. Operational Overview & Threat Model
This digital twin simulates an advanced **tele-operated surgical robotic manipulator arm governed by IEEE 802.1Qbv Time-Sensitive Networking (TSN)**. Incorporating 3D patient anatomy telemetry, it mathematically defines critical artery and organ structures as inviolable Keep-Out-Zones (KOZs) using continuous **Nagumo Control Barrier Functions (`surgical_tsn.hpp`)**. The scenario intercepts network jitter spikes (> 500 µs), packet drop desynchronizations, and malicious control commands attempting to force the end-effector across vascular keep-out boundaries.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, 3D Keep-Out-Zone Nagumo CBF)
* **Ingress Core:** Bus A (TSN `802.1Qbv` Deterministic Frames) & Bus C (`/dev/shm` Kinematics)
* **Isolated Twin Subnet:** `10.240.130.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/30_surgical_boundary_motion_clamp/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Surgical Robotics Twin Subnet: 10.240.130.0/24"]
        APP["matrix-apparatus-30_surgical_boundary_motion_clamp<br/>(TSN Jitter Blaster & Vascular Breach Injector :18230)"]
        D1["matrix-device-01<br/>(Surgeon-Master-Console :15701)"]
        D2["matrix-device-02<br/>(Manipulator-Arm-Slave :15702)"]
        D3["matrix-device-03<br/>(Patient-Anatomy-Model :15703)"]

        E1["matrix-edge-01<br/>TSN-Jitter-Filter-01 + 802.1Qbv"]
        E2["matrix-edge-02<br/>Artery-CBF-Clamp-02 + surgical_tsn.hpp"]
        E3["matrix-edge-03<br/>Kinematic-Invariance-Gate-03"]

        NEX["matrix-nexus (10.240.130.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"TSN Jitter & Vascular Breach Commands"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"CBF Clamp Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 30_surgical_boundary_motion_clamp --up
# Or launch directly:
aryo scenario up 30_surgical_boundary_motion_clamp
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 30_surgical_boundary_motion_clamp
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 30_surgical_boundary_motion_clamp
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Surgical Boundary & CBF Audits
```bash
# 1. Verify Nagumo CBF surgical artery boundary clamp
aryo motion verify-cbf
# Expected: [aryo-motion] Nagumo CBF Violation: REJECT_CBF_BOUNDARY_BREACH

# 2. Run lab motion CBF clamp evaluation harness
aryo lab motion-cbf-clamp

# 3. Verify robotic actuator air-gap latch
aryo motion airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 30_surgical_boundary_motion_clamp \
  --site Hospital-Surgical-OR30 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/05_verify_cbf.sh`

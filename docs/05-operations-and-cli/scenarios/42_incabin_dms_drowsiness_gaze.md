# Scenario 42: `42_incabin_dms_drowsiness_gaze` — Automotive NIR DMS PERCLOS Drowsiness (< 5W)

## 1. Operational Overview & Threat Model
This digital twin simulates an **automotive in-cabin Driver Monitoring System (DMS)** executing under an ultra-low power budget (< 5W) on an ASIL-B edge System-on-Chip (SoC). Ingesting near-infrared (NIR) video over Linux V4L2 (`Bus D`, `/dev/video*`) with $O(64)$ strided luma evaluation (`dms_gaze.hpp`), it computes Percentage of Eye Closure (PERCLOS) and head-pose gaze vectors to detect micro-sleeps and cognitive distraction. Communicating alerts over Controller Area Network (CAN-FD, `Bus B`), the scenario neutralizes optical lens occlusions, fake-eye photograph spoofing, and CAN-FD warning suppression attacks.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, `dms_gaze.hpp`) & `motion-guard` (`aryo-motion`)
* **Ingress Cores:** Bus D (V4L2 NIR Ingress) & Bus B (`AF_CAN` Vehicle Bus)
* **Isolated Twin Subnet:** `10.240.142.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/42_incabin_dms_drowsiness_gaze/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Automotive In-Cabin Twin Subnet: 10.240.142.0/24"]
        APP["matrix-apparatus-42_incabin_dms_drowsiness_gaze<br/>(NIR Video Frame Injector & CAN Suppressor :18242)"]
        NIR["matrix-device-01<br/>(NIR-InCabin-Camera :15701)"]
        VECU["matrix-device-02<br/>(Instrument-Cluster-ECU :15702)"]
        HAPTIC["matrix-device-03<br/>(Steering-Haptic-Motor :15703)"]

        E1["matrix-edge-01<br/>NIR-DMS-Processor-01 + dms_gaze.hpp"]
        E2["matrix-edge-02<br/>PERCLOS-Classifier-02 + xinfer INT8"]
        E3["matrix-edge-03<br/>CAN-Warning-Gate-03"]

        NEX["matrix-nexus (10.240.142.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Occluded Frames & Injected Gaze Spoofs"| E1 & E2 & E3
    E1 <--> NIR
    E2 <--> VECU
    E3 <--> HAPTIC
    E1 & E2 & E3 -->|"Driver Alertness Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 42_incabin_dms_drowsiness_gaze --up
# Or launch directly:
aryo scenario up 42_incabin_dms_drowsiness_gaze
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 42_incabin_dms_drowsiness_gaze
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 42_incabin_dms_drowsiness_gaze
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### In-Cabin Vision & Automotive CAN Audits
```bash
# 1. Run lab automotive NIR DMS PERCLOS drowsiness and distraction audit harness
aryo lab vision-dms-gaze

# 2. Verify CAN vehicle bus actuator integrity
aryo motion verify-can

# 3. Benchmark zero-copy vision frame latency (< 120 ns)
aryo vision bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 42_incabin_dms_drowsiness_gaze \
  --site Vehicle-DMS-ECU42 --interface ens160 --af-xdp ZEROCOPY
```

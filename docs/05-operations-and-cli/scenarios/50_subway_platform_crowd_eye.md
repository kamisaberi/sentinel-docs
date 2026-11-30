# Scenario 50: `50_subway_platform_crowd_eye` — Subway Platform Optical Flow Crowd Crush Monitor

## 1. Operational Overview & Threat Model
This digital twin simulates an edge vision monitor deployed across a **metropolitan subway station platform**. Overhead wide-angle optical cameras compute real-time optical flow velocity vectors and spatial crowd density distributions to prevent fatal crowd crush surges and track falls. Operating in volatile RAM (`VIS1`, Bus C) with `$0.00` cloud egress, it hard-interlocks with track Platform Screen Doors (PSDs) and Automatic Train Control (ATC) signaling. The scenario neutralizes adversarial video feed freezing, phantom crowd injection, and malicious track-clearance spoofing designed to conceal passenger intrusions or disrupt rapid transit schedules.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, HIPAA/GDPR Zero-Retention) & `motion-guard` (`aryo-motion`)
* **Ingress Cores:** Bus D (Platform Cameras) & Bus A (Transit Signaling Interlock)
* **Isolated Twin Subnet:** `10.240.150.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/50_subway_platform_crowd_eye/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Subway Platform Twin Subnet: 10.240.150.0/24"]
        APP["matrix-apparatus-50_subway_platform_crowd_eye<br/>(Optical Flow Generator & Video Freeze Spoof Injector :18250)"]
        CAM["matrix-device-01<br/>(Platform-Overhead-Array :15701->8554)"]
        PSD["matrix-device-02<br/>(Platform-Screen-Door-PLC :15702)"]
        ATC["matrix-device-03<br/>(ATC-Train-Signaling-Relay :15703)"]

        E1["matrix-edge-01<br/>Crowd-Flow-Tracker-01 + VIS1 Buffer"]
        E2["matrix-edge-02<br/>Crush-Predictor-02 + xinfer INT8"]
        E3["matrix-edge-03<br/>Track-Safety-Interlock-03"]

        NEX["matrix-nexus (10.240.150.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Frozen Frame Spoof & Malicious Track Clear"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> PSD
    E3 <--> ATC
    E1 & E2 & E3 -->|"Platform Safety Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 50_subway_platform_crowd_eye --up
# Or launch directly if already provisioned:
aryo scenario up 50_subway_platform_crowd_eye
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 50_subway_platform_crowd_eye
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 50_subway_platform_crowd_eye
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Crowd Flow & Optical Interlock Audits
```bash
# 1. Verify zero-retention RAM buffer privacy compliance
aryo vision verify-shm

# 2. Verify RTSP stream tamper and freeze rejection
aryo vision verify-rtsp

# 3. Check vision privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 50_subway_platform_crowd_eye \
  --site Metro-Transit-Platform50 --interface ens160 --af-xdp ZEROCOPY
```

# Scenario 41: `41_construction_ppe_compliance` — 8-Stream RTSP Hardhat, Harness & Hazard Zone Guard

## 1. Operational Overview & Threat Model
This digital twin simulates an **industrial construction site and heavy civil infrastructure worksite safety perimeter**. It ingests eight simultaneous 1080p/4K RTSP video feeds (`rtsp://:8554/stream[1-8]`), analyzing worker Personal Protective Equipment (PPE) compliance—specifically hardhats, high-visibility vests, and tethered fall-arrest harnesses—alongside geofenced dynamic crane exclusion zones. Operating completely on-premise without cloud transmission, the scenario defends against adversarial RTSP stream teardown injection, dropped-frame blinding, and optical camera tampering designed to bypass worksite liability interlocks.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, `$0.00` egress guarantee) & `xinfer-essential`
* **Ingress Cores:** Bus A (Multi-Stream RTSP / ONVIF) & Bus D (Linux V4L2 Video Ingress)
* **Isolated Twin Subnet:** `10.240.141.0/24` (`matrix_41_construction_ppe_compliance_41_construction_ppe_compliance-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/41_construction_ppe_compliance/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated PPE Compliance Twin Subnet: 10.240.141.0/24"]
        APP["matrix-apparatus-41_construction_ppe_compliance<br/>(8-Stream RTSP Generator & Stream Drop Injector :18241)"]
        CAM["matrix-device-01<br/>(8x-RTSP-Camera-Hub :15701->8554)"]
        ALARM["matrix-device-02<br/>(Safety-Horn-Strobe-PLC :15702)"]
        GATE["matrix-device-03<br/>(Turnstile-Access-Controller :15703)"]

        E1["matrix-edge-01 (10.240.141.101)<br/>RTSP-Ingress-Guard-01 + vision_guard.so"]
        E2["matrix-edge-02 (10.240.141.102)<br/>PPE-YOLO-Classifier-02 + INT8 TensorRT"]
        E3["matrix-edge-03 (10.240.141.103)<br/>Hazard-Zone-Interlock-03"]

        NEX["matrix-nexus (10.240.141.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"8-Stream RTSP + Teardown Hijack"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> ALARM
    E3 <--> GATE
    E1 & E2 & E3 -->|"Worksite Safety Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 41_construction_ppe_compliance --up
# Or launch directly if already provisioned:
aryo scenario up 41_construction_ppe_compliance
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 41_construction_ppe_compliance
aryo vision vision-status
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 41_construction_ppe_compliance
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Video Stream Integrity & Privacy Audits
```bash
# 1. Verify RTSP stream hijack and teardown rejection
aryo vision verify-rtsp
# Expected: [aryo-vision] RTSP Hijack Result: REJECT_RTSP_STREAM_HIJACK

# 2. Verify local zero-retention storage invariant
aryo vision verify-shm

# 3. Check vision privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 41_construction_ppe_compliance \
  --site Worksite-Safety-Hub41 --interface ens160 --af-xdp ZEROCOPY
```

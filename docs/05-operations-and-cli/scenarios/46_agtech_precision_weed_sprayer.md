# Scenario 46: `46_agtech_precision_weed_sprayer` — 60 FPS Downward Camera Micro-Spray Solenoid Guard

## 1. Operational Overview & Threat Model
This digital twin simulates an autonomous **precision agricultural field sprayer boom**. Downward-facing 60 FPS cameras analyze ground vegetation in real time, distinguishing invasive weed species from cash crops within a sub-16 ms inference window. Solenoid micro-nozzles actuate via ISOBUS / CANopen (`can://bus0`) to deliver targeted herbicide micro-doses. The scenario defends against adversarial camera obscuration attacks, crop-killing chemical overdose commands, and malicious CAN bus valve-stuck injection designed to cause widespread crop eradication or environmental soil contamination.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`) & `motion-guard` (`aryo-motion` ISOBUS Gate)
* **Ingress Cores:** Bus D (V4L2 Downward Camera) & Bus B (`AF_CAN` ISOBUS Solenoid Bus)
* **Isolated Twin Subnet:** `10.240.146.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/46_agtech_precision_weed_sprayer/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated AgTech Precision Sprayer Twin Subnet: 10.240.146.0/24"]
        APP["matrix-apparatus-46_agtech_precision_weed_sprayer<br/>(Downward Camera Stream & Overdose Injector :18246)"]
        CAM["matrix-device-01<br/>(Downward-RGB-Camera :15701)"]
        VALVE["matrix-device-02<br/>(ISOBUS-Solenoid-Manifold :15702)"]
        VECU["matrix-device-03<br/>(Tractor-Master-ECU :15703)"]

        E1["matrix-edge-01<br/>Weed-Classifier-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>ISOBUS-Flow-Clamp-02 + motion_guard.so"]
        E3["matrix-edge-03<br/>Soil-Chemical-Guard-03"]

        NEX["matrix-nexus (10.240.146.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Adversarial Overdose & ISOBUS Valve Lock"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> VALVE
    E3 <--> VECU
    E1 & E2 & E3 -->|"Precision Spray Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 46_agtech_precision_weed_sprayer --up
# Or launch directly if already provisioned:
aryo scenario up 46_agtech_precision_weed_sprayer
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 46_agtech_precision_weed_sprayer
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 46_agtech_precision_weed_sprayer
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### AgTech Vision & CAN Fieldbus Audits
```bash
# 1. Verify CAN bus actuator override blocking
aryo motion verify-can

# 2. Benchmark zero-copy edge vision processing
aryo vision bench

# 3. Check vision privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 46_agtech_precision_weed_sprayer \
  --site Smart-Tractor-Boom46 --interface ens160 --af-xdp ZEROCOPY
```

# Scenario 47: `47_livestock_fever_thermal_eye` — Livestock LWIR Thermal Ocular Fever & Lameness Eye

## 1. Operational Overview & Threat Model
This digital twin simulates an automated **biosecurity walk-through gateway for commercial livestock feedlots and dairy facilities**. Radiometric Long-Wave Infrared (LWIR) thermal cameras target the ocular inner-canthus region of passing livestock to measure core body temperature ($T > 39.5^\circ\text{C}$ indicates systemic fever), while optical cameras evaluate mobility kinematics for early lameness. The scenario neutralizes adversarial thermal calibration spoofing, temperature-sensor suppression attacks, and gateway bypass commands that threaten to spread contagious pathogens (e.g., Foot-and-Mouth Disease, African Swine Fever).

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, Radiometric LWIR Ocular Core Gate)
* **Ingress Cores:** Bus D (V4L2 Radiometric Thermal Stream) & Bus A (Gateway Interlock)
* **Isolated Twin Subnet:** `10.240.147.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/47_livestock_fever_thermal_eye/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Livestock Biosecurity Twin Subnet: 10.240.147.0/24"]
        APP["matrix-apparatus-47_livestock_fever_thermal_eye<br/>(Radiometric LWIR Stream & Fever Masking Injector :18247)"]
        LWIR["matrix-device-01<br/>(Ocular-Thermal-Camera :15701)"]
        GATE["matrix-device-02<br/>(Quarantine-Sorting-Gate :15702)"]
        RFID["matrix-device-03<br/>(Ear-Tag-RFID-Reader :15703)"]

        E1["matrix-edge-01<br/>Thermal-Core-Analyzer-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>Biosecurity-Classifier-02 + xinfer INT8"]
        E3["matrix-edge-03<br/>Quarantine-Interlock-03"]

        NEX["matrix-nexus (10.240.147.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Thermal Masking & Spurious Quarantine Bypass"| E1 & E2 & E3
    E1 <--> LWIR
    E2 <--> GATE
    E3 <--> RFID
    E1 & E2 & E3 -->|"Biosecurity Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 47_livestock_fever_thermal_eye --up
# Or launch directly:
aryo scenario up 47_livestock_fever_thermal_eye
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 47_livestock_fever_thermal_eye
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 47_livestock_fever_thermal_eye
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Thermal Radiometric & Environmental Audits
```bash
# 1. Inspect thermal sensors in catalog
aryo sensor list --category TEMPERATURE --limit 5

# 2. Verify zero-retention edge vision storage compliance
aryo vision verify-shm

# 3. Check privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 47_livestock_fever_thermal_eye \
  --site Feedlot-Biosecurity-Chute47 --interface ens160 --af-xdp ZEROCOPY
```

# Scenario 37: `37_conveyor_micro_defect_sorter` — 200 FPS GigE Vision GVCP (:3956) Sorter Write-Lock

## 1. Operational Overview & Threat Model
This digital twin models an ultra-high-speed **industrial manufacturing quality-assurance conveyor line**. Operating at 200 frames per second over GigE Vision Control Protocol (GVCP, `UDP :3956`) and GigE Vision Stream Protocol (GVSP), cameras feed automated pneumatic rejection sorters. The scenario defends against adversarial GVCP `WRITEREG` attacks where network intruders attempt to alter camera exposure time, analog gain, or packet payload size registers to blind defect sorters and cause contaminated products to pass inspection.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, GigE Vision GVCP Register Write-Lock)
* **Ingress Core:** Bus A (`AF_XDP` line-rate GigE Vision GVCP/GVSP filter)
* **Isolated Twin Subnet:** `10.240.137.0/24` (`matrix_37_conveyor_micro_defect_sorter_37_conveyor_micro_defect_sorter-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/37_conveyor_micro_defect_sorter/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated GigE Vision Sorter Twin Subnet: 10.240.137.0/24"]
        APP["matrix-apparatus-37_conveyor_micro_defect_sorter<br/>(GVCP Traffic & Exposure Tamper Blaster :18237)"]
        CAM["matrix-device-01<br/>(200FPS-GigE-Camera :15701->3956)"]
        VALVE["matrix-device-02<br/>(Pneumatic-Sorter-Valve :15702)"]
        PLC["matrix-device-03<br/>(Conveyor-Line-PLC :15703)"]

        E1["matrix-edge-01 (10.240.137.101)<br/>GVCP-WriteLock-01 + vision_guard.so"]
        E2["matrix-edge-02 (10.240.137.102)<br/>Defect-Classifier-02 + INT8 OpenVINO"]
        E3["matrix-edge-03 (10.240.137.103)<br/>Sorter-Actuation-Gate-03"]

        NEX["matrix-nexus (10.240.137.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Unauthorized GVCP WRITEREG_CMD"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> VALVE
    E3 <--> PLC
    E1 & E2 & E3 -->|"Optical Sorter Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 37_conveyor_micro_defect_sorter --up
# Or launch directly if already provisioned:
aryo scenario up 37_conveyor_micro_defect_sorter
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 37_conveyor_micro_defect_sorter
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 37_conveyor_micro_defect_sorter
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### GigE Vision & Hardware Register Audits
```bash
# 1. Verify GigE Vision GVCP unauthorized register write rejection
aryo vision verify-gige
# Expected: [aryo-vision] GigE WRITEREG Result: REJECT_GIGE_UNAUTHORIZED_WRITE

# 2. Execute lab GigE Vision defect audit harness
aryo lab vision-gige-defect

# 3. Benchmark optical frame verification latency (< 120 ns)
aryo vision bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 37_conveyor_micro_defect_sorter \
  --site Sorter-Line-Camera37 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/04_verify_gige.sh`

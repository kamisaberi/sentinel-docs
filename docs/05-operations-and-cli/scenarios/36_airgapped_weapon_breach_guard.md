# Scenario 36: `36_airgapped_weapon_breach_guard` — Zero-Cloud 4K RTSP Weapon Detection & Stream Guard

## 1. Operational Overview & Threat Model
This digital twin simulates an **air-gapped physical perimeter security gateway** ingesting multiple 4K H.264/H.265 video streams over Real-Time Streaming Protocol (RTSP, `TCP/UDP :554` / `:8554`) and ONVIF camera control protocols. Operating under a strict `$0.00` cloud egress guarantee, local neural inference detects brandished firearms and tactical breaches. The scenario neutralizes adversarial RTSP `TEARDOWN` stream hijacking, malicious DNS/IP feed redirection, and optical blinding laser pulses designed to create surveillance blindspots.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, `16.36 ns` frame gate) & `xinfer-essential`
* **Ingress Cores:** Bus A (Network RTSP Streams) & Bus D (Linux V4L2 Video Ingress)
* **Isolated Twin Subnet:** `10.240.136.0/24` (`matrix_36_airgapped_weapon_breach_guard_36_airgapped_weapon_breach_guard-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/36_airgapped_weapon_breach_guard/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Air-Gapped Vision Twin Subnet: 10.240.136.0/24"]
        APP["matrix-apparatus-36_airgapped_weapon_breach_guard<br/>(4K RTSP Stream & Stream Hijack Injector :18236)"]
        CAM1["matrix-device-01<br/>(Perimeter-4K-RTSP-Cam :15701->8554)"]
        CAM2["matrix-device-02<br/>(Access-Control-Gate :15702)"]
        CAM3["matrix-device-03<br/>(Physical-Siren-Strobe :15703)"]

        E1["matrix-edge-01 (10.240.136.101)<br/>RTSP-Stream-Guard-01 + vision_guard.so"]
        E2["matrix-edge-02 (10.240.136.102)<br/>Weapon-Detector-02 + INT8 TensorRT"]
        E3["matrix-edge-03 (10.240.136.103)<br/>Perimeter-Interlock-03"]

        NEX["matrix-nexus (10.240.136.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"RTSP TEARDOWN Hijack & Blinding Frame"| E1 & E2 & E3
    E1 <--> CAM1
    E2 <--> CAM2
    E3 <--> CAM3
    E1 & E2 & E3 -->|"Threat Detection Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 36_airgapped_weapon_breach_guard --up
# Or launch directly if already provisioned:
aryo scenario up 36_airgapped_weapon_breach_guard
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 36_airgapped_weapon_breach_guard
aryo vision vision-status
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 36_airgapped_weapon_breach_guard
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### RTSP Security & Optical Blinding Audits
```bash
# 1. Verify RTSP stream hijack blocking
aryo vision verify-rtsp
# Expected: [aryo-vision] RTSP Hijack Result: REJECT_RTSP_STREAM_HIJACK

# 2. Run lab optical laser blinding & weapon confidence evaluation harness
aryo lab vision-optical-blind

# 3. Check vision privacy air-gap latch status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 36_airgapped_weapon_breach_guard \
  --site Physical-Security-Gate36 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/03_verify_rtsp.sh`

# Scenario 12: `12_cuas_drone_interceptor` — Counter-UAS GigE Vision + VITA 49 SDR Interceptor

## 1. Operational Overview & Threat Model
This digital twin simulates an integrated **Counter-Unmanned Aerial System (C-UAS) perimeter defense battery**. It ingests dual-sensor streams: 200 FPS GigE Vision optical tracking (`UDP :3956` GVCP) and VITA 49 Radio Frequency I/Q baseband SDR streams (`UDP :4991`). The scenario models adversarial attempts to disable kinetic or RF jammer tracking through optical blinding lasers, GVCP register tampering, and RF waveform spoofing.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `vision-guard` (`aryo-vision`)
* **Ingress Cores:** Bus A (GigE Vision GVCP) & Bus C (`/dev/shm` zero-copy I/Q ring)
* **Isolated Twin Subnet:** `10.240.112.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/12_cuas_drone_interceptor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated C-UAS Battery Twin Subnet: 10.240.112.0/24"]
        APP["matrix-apparatus-12_cuas_drone_interceptor<br/>(GigE Vision + VITA 49 SDR Blinding Generator :18212)"]
        D1["matrix-device-01<br/>(GigE-Tracker-Camera :15701->502/3956)"]
        D2["matrix-device-02<br/>(RF-SDR-Receiver :15702->502/4991)"]
        D3["matrix-device-03<br/>(Jammer-Turret-Actuator :15703->502)"]

        E1["matrix-edge-01<br/>Optics-Guard-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>RF-Guard-02 + INT8 TensorRT"]
        E3["matrix-edge-03<br/>Turret-Kinematic-Gate-03"]

        NEX["matrix-nexus (10.240.112.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Laser Saturation & GVCP Hijack"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Target Track Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 12_cuas_drone_interceptor --up
# Or launch directly:
aryo scenario up 12_cuas_drone_interceptor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 12_cuas_drone_interceptor
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 12_cuas_drone_interceptor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Optical & RF Defense Audits
```bash
# 1. Verify GigE Vision register write-lock and optical tamper rejection
aryo vision verify-gige
aryo lab vision-optical-blind

# 2. Run RF/GNSS jamming and spoofing audit (#023-#028)
aryo lab rf-sdr --attack gnss_spoof

# 3. Verify aerospace kinetic safety interlocks
aryo aerospace airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 12_cuas_drone_interceptor \
  --site CUAS-Battery-Alpha --interface ens160 --af-xdp ZEROCOPY
```

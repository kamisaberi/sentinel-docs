# Scenario 45: `45_retail_grab_and_go_kiosk` — Ceiling Camera Grid + Shelf Weight Privacy Kiosk

## 1. Operational Overview & Threat Model
This digital twin models an autonomous, cashierless **"Grab-and-Go" retail micro-kiosk**. Multi-camera ceiling grids track spatial shopper trajectories while weight sensors in store shelves confirm item removals. Operating under strict consumer privacy regulations, all shopper tracking operates in volatile RAM buffers (`VIS1`, Bus C) with facial recognition completely disabled and zero persistent image retention. The scenario defends against adversarial shelf-weight spoofing and customer tracking data exfiltration attacks.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, GDPR/HIPAA Zero-Retention Buffer)
* **Ingress Cores:** Bus C (POSIX `/dev/shm` `VIS1` Camera Grid) & Bus A (Shelf Strain-Gauge Bus)
* **Isolated Twin Subnet:** `10.240.145.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/45_retail_grab_and_go_kiosk/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Grab-and-Go Kiosk Twin Subnet: 10.240.145.0/24"]
        APP["matrix-apparatus-45_retail_grab_and_go_kiosk<br/>(Ceiling Grid Stream & Privacy Exfiltration Probe :18245)"]
        GRID["matrix-device-01<br/>(Ceiling-Cam-Cluster :15701)"]
        SHELF["matrix-device-02<br/>(Shelf-Strain-Gauge-Array :15702)"]
        GATE["matrix-device-03<br/>(Exit-Turnstile-Sentry :15703)"]

        E1["matrix-edge-01<br/>Spatial-Tracker-01 + VIS1 ShmRing"]
        E2["matrix-edge-02<br/>Shelf-Weight-Fusion-02 + xinfer"]
        E3["matrix-edge-03<br/>Privacy-Enforcer-03 + 0-Byte Disk Gate"]

        NEX["matrix-nexus (10.240.145.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Unauthorized Image Persistence & Weight Tampering"| E1 & E2 & E3
    E1 <--> GRID
    E2 <--> SHELF
    E3 <--> GATE
    E1 & E2 & E3 -->|"Zero-Retention Session Logs :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 45_retail_grab_and_go_kiosk --up
# Or launch directly:
aryo scenario up 45_retail_grab_and_go_kiosk
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 45_retail_grab_and_go_kiosk
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 45_retail_grab_and_go_kiosk
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Zero-Retention Privacy & Sensor Audits
```bash
# 1. Verify RAM-only zero-retention memory compliance
aryo vision verify-shm

# 2. Check privacy air-gap status
aryo vision airgap-status

# 3. Execute lab shared-memory privacy harness
aryo lab vision-shm-privacy
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 45_retail_grab_and_go_kiosk \
  --site Retail-Kiosk-Node45 --interface ens160 --af-xdp ZEROCOPY
```

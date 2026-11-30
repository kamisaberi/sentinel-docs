# Scenario 27: `27_satcom_cloud_downlink_filter` — Satellite Hyperspectral Cloud-Cover Downlink Filter

## 1. Operational Overview & Threat Model
This digital twin simulates an **Earth-observation orbital imaging satellite downlink payload**. Operating over high-bandwidth Ka-band/optical downlinks, an onboard neural inference model identifies and filters obscured hyperspectral imagery (e.g., heavy cloud/marine layer obstruction) to preserve limited satellite transmission windows. The scenario protects against adversarial telemetry injection and corrupted calibration coefficients designed to cause blind downlink starvation.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `xinfer-essential`
* **Ingress Core:** Bus C (`/dev/shm` Zero-Copy Image Buffer)
* **Isolated Twin Subnet:** `10.240.127.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/27_satcom_cloud_downlink_filter/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Satellite Downlink Twin Subnet: 10.240.127.0/24"]
        APP["matrix-apparatus-27_satcom_cloud_downlink_filter<br/>(Hyperspectral Feed & Obscuration Injector :18227)"]
        D1["matrix-device-01<br/>(Hyperspectral-Camera :15701)"]
        D2["matrix-device-02<br/>(Ka-Band-Transponder :15702)"]
        D3["matrix-device-03<br/>(Downlink-Scheduler :15703)"]

        E1["matrix-edge-01<br/>Payload-Filter-01 + xinfer INT8"]
        E2["matrix-edge-02<br/>Cloud-Coverage-Gate-02 + ShmRing"]
        E3["matrix-edge-03<br/>Uplink-Integrity-Guard-03"]

        NEX["matrix-nexus (10.240.127.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Corrupted Hyperspectral Frames"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Downlink Bandwidth Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 27_satcom_cloud_downlink_filter --up
# Or launch directly:
aryo scenario up 27_satcom_cloud_downlink_filter
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 27_satcom_cloud_downlink_filter
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 27_satcom_cloud_downlink_filter
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Satellite Payload & Telemetry Audits
```bash
# 1. Inspect orbital APID rules and direction status
aryo space status

# 2. Run aerospace hardware cycle benchmark
aryo aerospace bench

# 3. Inspect space avionics sensor profiles in catalog
aryo sensor list --category AVIONICS --limit 5
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 27_satcom_cloud_downlink_filter \
  --site Satcom-Payload-Bay27 --interface ens160 --af-xdp ZEROCOPY
```

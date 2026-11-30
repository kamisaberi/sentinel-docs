# Scenario 38: `38_hipaa_patient_fall_eye` — HIPAA RAM-Only Zero-Retention 3D ToF (0-Byte Disk)

## 1. Operational Overview & Threat Model
This digital twin simulates an **intensive care unit (ICU) and assisted living patient fall-prevention monitoring enclave**. Operating in strict compliance with the HIPAA Security Rule and GDPR, 3D Time-of-Flight (ToF) point clouds and thermal ocular telemetry process exclusively within volatile RAM shared-memory rings (`VIS1`, Bus C) with **0 bytes persisted to disk or cloud egress**. The scenario defeats unauthorized video recording, memory dump exfiltration, and frame-freeze spoofing attempts.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, HIPAA RAM-only zero-retention enforcer)
* **Ingress Core:** Bus C (POSIX `/dev/shm` `ShmRing` `VIS1`, 0-byte disk retention)
* **Isolated Twin Subnet:** `10.240.138.0/24` (`matrix_38_hipaa_patient_fall_eye_38_hipaa_patient_fall_eye-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/38_hipaa_patient_fall_eye/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Healthcare Vision Twin Subnet: 10.240.138.0/24"]
        APP["matrix-apparatus-38_hipaa_patient_fall_eye<br/>(3D ToF Stream & Disk-Dump Breach Generator :18238)"]
        D1["matrix-device-01<br/>(3D-ToF-Patient-Sensor :15701)"]
        D2["matrix-device-02<br/>(Nurse-Call-Station :15702)"]
        D3["matrix-device-03<br/>(Bed-Weight-Sensor :15703)"]

        E1["matrix-edge-01 (10.240.138.101)<br/>HIPAA-RAM-Guard-01 + VIS1 Buffer"]
        E2["matrix-edge-02 (10.240.138.102)<br/>Fall-Predictor-02 + Zero-Retention"]
        E3["matrix-edge-03 (10.240.138.103)<br/>Privacy-Airgap-Sentry-03"]

        NEX["matrix-nexus (10.240.138.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Persistent Disk Write & Video Exfiltration"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Privacy-Attested Alert Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 38_hipaa_patient_fall_eye --up
# Or launch directly if already provisioned:
aryo scenario up 38_hipaa_patient_fall_eye
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 38_hipaa_patient_fall_eye
aryo vision vision-status
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 38_hipaa_patient_fall_eye
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### HIPAA Privacy & Zero-Retention Audits
```bash
# 1. Verify HIPAA RAM-only zero-retention violation rejection
aryo vision verify-shm
# Expected: [aryo-vision] HIPAA RAM-Only Violation: REJECT_VISION_PRIVACY_RETENTION_VIOLATION

# 2. Inspect real-time privacy airgap status
aryo vision airgap-status
# Expected: [aryo-vision] Privacy Air-Gap Tripped: NO

# 3. Execute lab vision shared-memory privacy harness
aryo lab vision-shm-privacy
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 38_hipaa_patient_fall_eye \
  --site Hospital-ICU-Room38 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/01_bench.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/02_verify_shm.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/05_airgap_status.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/06_plugin_desc.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/07_vision_status.sh`

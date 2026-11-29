# Scenario 13: `13_ew_tactical_waveform` — Sub-20µs I/Q Baseband RF Waveform Classifier

## 1. Operational Overview & Threat Model
This digital twin evaluates an **Electronic Warfare (EW) tactical baseband signal processor** operating under low-probability-of-intercept/low-probability-of-detection (LPI/LPD) constraints. The scenario ingests raw I/Q baseband data over high-throughput POSIX shared-memory rings (`/dev/shm`). It identifies and blocks adversarial RF frequency hopping, co-channel jamming, and adversarial perturbation masks targeted at neural waveform classifiers.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `xinfer-essential`
* **Ingress Core:** Bus C (POSIX `/dev/shm` Lock-Free Ring Buffer)
* **Isolated Twin Subnet:** `10.240.113.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/13_ew_tactical_waveform/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Tactical EW Twin Subnet: 10.240.113.0/24"]
        APP["matrix-apparatus-13_ew_tactical_waveform<br/>(Baseband I/Q Signal Generator & Adversarial Jammer :18213)"]
        D1["matrix-device-01<br/>(Wideband-SDR-Tuner :15701)"]
        D2["matrix-device-02<br/>(FHSS-Transceiver :15702)"]
        D3["matrix-device-03<br/>(EW-Processor-Node :15703)"]

        E1["matrix-edge-01<br/>I/Q-Dissector-01 + /dev/shm Ring"]
        E2["matrix-edge-02<br/>Waveform-Classifier-02 + INT8 QDQ"]
        E3["matrix-edge-03<br/>LPI-Spectrum-Guard-03"]

        NEX["matrix-nexus (10.240.113.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Adversarial I/Q Perturbation"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Spectrum Classification :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 13_ew_tactical_waveform --up
# Or launch directly:
aryo scenario up 13_ew_tactical_waveform
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 13_ew_tactical_waveform
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 13_ew_tactical_waveform
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### EW Spectrum & Classifier Audits
```bash
# 1. Execute sub-20µs adversarial evasion mutator against neural classifier
aryo lab evasion --evasion-mode

# 2. Run High-Power Microwave (HPM) and EMP sensor audit (#456-#462)
aryo lab rf-sdr --attack emp_pulse

# 3. Benchmark aerospace telemetry classification path
aryo aerospace bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 13_ew_tactical_waveform \
  --site Tactical-EW-Payload-13 --interface ens160 --af-xdp ZEROCOPY
```

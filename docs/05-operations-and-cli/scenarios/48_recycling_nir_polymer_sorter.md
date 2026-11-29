# Scenario 48: `48_recycling_nir_polymer_sorter` — NIR Spectrometer Polymer Sorter (PET/HDPE/PVC)

## 1. Operational Overview & Threat Model
This digital twin simulates a high-throughput **circular economy plastics recycling optical sorter**. Operating across a high-speed conveyor (3 m/s), Near-Infrared (NIR) hyperspectral spectrometers classify plastic polymer chemical signatures (PET, HDPE, PVC, PP, PS). High-speed pneumatic air-ejection manifolds (`TCP :102` S7Comm / Profinet) divert contaminants into isolated hoppers. The scenario defeats adversarial spectral reflection spoofing and pneumatic timing desynchronization attacks designed to contaminate food-grade PET streams with toxic Polyvinyl Chloride (PVC).

* **Domain Cartridge:** `vision-guard` (`aryo-vision`) & `ics-guard` (`aryo-ics`, S7Comm Interlock)
* **Ingress Cores:** Bus A (`AF_XDP` NIR Spectral Line Parser) & Bus A (S7Comm Air-Ejector Manifold)
* **Isolated Twin Subnet:** `10.240.148.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/48_recycling_nir_polymer_sorter/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated NIR Polymer Sorter Twin Subnet: 10.240.148.0/24"]
        APP["matrix-apparatus-48_recycling_nir_polymer_sorter<br/>(NIR Spectral Stream & PVC Contamination Blaster :18248)"]
        NIR["matrix-device-01<br/>(NIR-Line-Spectrometer :15701)"]
        PNEU["matrix-device-02<br/>(High-Speed-Ejection-Nozzles :15702)"]
        S7["matrix-device-03<br/>(Sorter-PLC-S7-1500 :15703->102)"]

        E1["matrix-edge-01<br/>Spectral-Classifier-01 + xinfer INT8"]
        E2["matrix-edge-02<br/>PVC-Contaminant-Filter-02 + ics_guard.so"]
        E3["matrix-edge-03<br/>Pneumatic-Timing-Governor-03"]

        NEX["matrix-nexus (10.240.148.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Spoofed NIR Spectra & Ejector Inhibit"| E1 & E2 & E3
    E1 <--> NIR
    E2 <--> PNEU
    E3 <--> S7
    E1 & E2 & E3 -->|"Purity & Ejection Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 48_recycling_nir_polymer_sorter --up
# Or launch directly:
aryo scenario up 48_recycling_nir_polymer_sorter
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 48_recycling_nir_polymer_sorter
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 48_recycling_nir_polymer_sorter
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Polymer Spectroscopy & Pneumatic Audits
```bash
# 1. Verify Siemens S7Comm control protection
aryo ics verify-s7

# 2. Run lab NIR polymer spectroscopy audit
aryo sensor list --search polymer --limit 5

# 3. Benchmark deterministic inspection latency (< 120 ns)
aryo vision bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 48_recycling_nir_polymer_sorter \
  --site Recycling-Opto-Sorter48 --interface ens160 --af-xdp ZEROCOPY
```

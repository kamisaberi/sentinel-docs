# Scenario 33: `33_bridge_micro_vibration_box` — Bridge Piezoelectric Modal Resonant Shift Monitor

## 1. Operational Overview & Threat Model
This digital twin simulates a **civil infrastructure suspension bridge structural health monitoring (SHM) network**. Using high-density piezoelectric accelerometers, strain gauges, and tiltmeters, it continuously analyzes bridge modal frequencies ($f_n$) and damping ratios. The scenario intercepts False Data Injection Attacks (FDIA) where adversaries inject synthetic micro-vibrations to mask structural fatigue cracks, or conversely fabricate catastrophic resonant shifts to force unwarranted emergency bridge closures.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, RK4 Modal Vibration ODE) & `net-guard`
* **Ingress Core:** Bus A (`AF_XDP` High-Frequency Piezoelectric Sensor Packets)
* **Isolated Twin Subnet:** `10.240.133.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/33_bridge_micro_vibration_box/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Bridge SHM Twin Subnet: 10.240.133.0/24"]
        APP["matrix-apparatus-33_bridge_micro_vibration_box<br/>(Modal Vibration Replay & Resonant Shift FDIA :18233)"]
        D1["matrix-device-01<br/>(Piezo-Sensor-Node-01 :15701)"]
        D2["matrix-device-02<br/>(Strain-Gauge-Cluster-02 :15702)"]
        D3["matrix-device-03<br/>(SHM-Field-Concentrator :15703)"]

        E1["matrix-edge-01<br/>Modal-Analyzer-01 + RK4 ODE"]
        E2["matrix-edge-02<br/>FDIA-Causality-Gate-02 + xinfer"]
        E3["matrix-edge-03<br/>Resonance-Sentry-03"]

        NEX["matrix-nexus (10.240.133.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Harmonic Vibration FDIA & Strain Spoof"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Modal Stability Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 33_bridge_micro_vibration_box --up
# Or launch directly:
aryo scenario up 33_bridge_micro_vibration_box
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 33_bridge_micro_vibration_box
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 33_bridge_micro_vibration_box
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Modal Resonant & FDIA Audits
```bash
# 1. Execute cross-modal causal deception orchestrator (FDIA harness)
aryo lab fdia

# 2. Inspect high-density strain matrix sensor (#449)
aryo sensor inspect s449_ice_belt_hull_plating_high_density_strain_matrix

# 3. Benchmark real-time sensor processing path
aryo ics bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 33_bridge_micro_vibration_box \
  --site Suspension-Bridge-Pier33 --interface ens160 --af-xdp ZEROCOPY
```

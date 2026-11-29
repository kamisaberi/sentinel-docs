# Scenario 19: `19_defense_aps_radar_sentry` — Active Protection System (APS) MMW Ballistic Sentry

## 1. Operational Overview & Threat Model
This digital twin simulates an **armored combat vehicle Active Protection System (APS)** interceptor radar. Operating at 77 GHz Millimeter-Wave (MMW) radar frequencies, it tracks incoming anti-tank guided missiles (ATGMs) and rocket-propelled grenades (RPGs) within a sub-millisecond reaction envelope. The scenario defends against adversarial electronic attack deception, false-target Doppler spoofing, and bus saturation attempts targeted at triggering premature counter-munition detonations or blinding intercept radars.

* **Domain Cartridge:** `ccsds-guard` (`aryo-aerospace`) & `xinfer-essential` (< 20 µs INT8 inference)
* **Ingress Cores:** Bus A (High-Rate MMW Radar Packets) & Bus C (`/dev/shm` Interceptor Gate)
* **Isolated Twin Subnet:** `10.240.119.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/19_defense_aps_radar_sentry/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Defense APS Twin Subnet: 10.240.119.0/24"]
        APP["matrix-apparatus-19_defense_aps_radar_sentry<br/>(MMW Ballistic PCAP + Doppler False-Target Injector :18219)"]
        D1["matrix-device-01<br/>(77GHz-MMW-Radar :15701)"]
        D2["matrix-device-02<br/>(Ballistic-Computer :15702)"]
        D3["matrix-device-03<br/>(Counter-Munition-Launcher :15703)"]

        E1["matrix-edge-01<br/>Radar-Sentry-01 + MMW Dissector"]
        E2["matrix-edge-02<br/>Ballistic-Gate-02 + xinfer INT8"]
        E3["matrix-edge-03<br/>Interception-Barrier-03"]

        NEX["matrix-nexus (10.240.119.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"Doppler False Targets & Bus Saturation"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Ballistic Intercept Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 19_defense_aps_radar_sentry --up
# Or launch directly:
aryo scenario up 19_defense_aps_radar_sentry
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 19_defense_aps_radar_sentry
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 19_defense_aps_radar_sentry
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Ballistic Radar & Reaction SLA Audits
```bash
# 1. Run wire-speed raw frame blaster simulating saturation attack
aryo lab blast -r 100000

# 2. Inspect aerospace hardware latency envelope (< 120 ns)
aryo aerospace bench

# 3. Audit RF/SDR sensor hooks and ballistic trigger metrics
aryo lab rf-sdr
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 19_defense_aps_radar_sentry \
  --site Vehicle-APS-Turret-19 --interface ens160 --af-xdp ZEROCOPY
```

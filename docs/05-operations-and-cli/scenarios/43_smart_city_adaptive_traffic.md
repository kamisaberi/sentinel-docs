# Scenario 43: `43_smart_city_adaptive_traffic` — Smart City V4L2/RTSP Traffic & NTCIP Signal Conflict

## 1. Operational Overview & Threat Model
This digital twin simulates an intelligent **municipal traffic intersection controller and adaptive signal priority system**. Integrating optical intersection cameras over V4L2/RTSP with National Transportation Communications for ITS Protocol (NTCIP 1202) traffic signal controllers, it dynamically optimizes green splits. The scenario intercepts malicious NTCIP signal-conflict commands (such as attempts to force conflicting green lights across crossing traffic phases) and camera feed manipulation aimed at creating gridlock or facilitating emergency vehicle interception.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`) & `net-guard` (`aryo-net`)
* **Ingress Cores:** Bus D (Intersection Cameras) & Bus A (`AF_XDP` NTCIP UDP Packets)
* **Isolated Twin Subnet:** `10.240.143.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/43_smart_city_adaptive_traffic/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Smart City Intersection Twin Subnet: 10.240.143.0/24"]
        APP["matrix-apparatus-43_smart_city_adaptive_traffic<br/>(Traffic Video Feed & NTCIP Conflict Injector :18243)"]
        CAM["matrix-device-01<br/>(Intersection-Camera-Array :15701->8554)"]
        NTCIP["matrix-device-02<br/>(NTCIP-1202-Signal-Cabinet :15702)"]
        LOOP["matrix-device-03<br/>(Inductive-Vehicle-Loop :15703)"]

        E1["matrix-edge-01<br/>Traffic-Vision-Sentry-01 + vision_guard.so"]
        E2["matrix-edge-02<br/>NTCIP-Conflict-Interlock-02 + net_guard.so"]
        E3["matrix-edge-03<br/>Phase-Invariance-Gate-03"]

        NEX["matrix-nexus (10.240.143.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Conflicting Green Phase & Tampered Optical Feeds"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> NTCIP
    E3 <--> LOOP
    E1 & E2 & E3 -->|"Intersection Phase Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 43_smart_city_adaptive_traffic --up
# Or launch directly:
aryo scenario up 43_smart_city_adaptive_traffic
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 43_smart_city_adaptive_traffic
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 43_smart_city_adaptive_traffic
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Traffic Protocol & Optical Security Audits
```bash
# 1. Verify RTSP stream integrity and anti-hijack gating
aryo vision verify-rtsp

# 2. Inspect intelligent transportation system sensor profiles
aryo sensor list --search traffic --limit 5

# 3. Check vision privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 43_smart_city_adaptive_traffic \
  --site Intersection-Controller-43 --interface ens160 --af-xdp ZEROCOPY
```

# Scenario 09: `09_smart_factory_profinet_guard` — Factory Automation S7-1500 / Profinet Assembly

## 1. Operational Overview & Threat Model
This digital twin models a high-speed **discrete manufacturing assembly line** controlled by **Siemens S7-1500 PLCs (`TCP :102` S7Comm / Profinet)**. It defends against **Stuxnet-class `0x29` CPU STOP commands**, unauthorized OB1/DB logic downloads, and conveyor/centrifuge overspin tampering at sub-120 ns wire speed.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, verified `REJECT_S7_CPU_STOP`)
* **Ingress Core:** Bus A (`AF_XDP` S7Comm `:102` + Profinet)
* **Isolated Twin Subnet:** `10.240.109.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/09_smart_factory_profinet_guard/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Smart Factory Twin Subnet: 10.240.109.0/24"]
        APP["matrix-apparatus-09_smart_factory_profinet_guard<br/>(S7 Factory PCAP + Stuxnet 0x29 Replay :18209)"]
        PLC1["matrix-device-01<br/>(S7-1500-WeldCell-01 :15701->502/102)"]
        PLC2["matrix-device-02<br/>(S7-1500-Conveyor-02 :15702->502/102)"]
        PLC3["matrix-device-03<br/>(Profinet-IO-03 :15703->502/102)"]

        E1["matrix-edge-01<br/>S7-Guard-01 + ics_guard_dissector_plugin.so"]
        E2["matrix-edge-02<br/>Line-Guard-02 + INT8 AE"]
        E3["matrix-edge-03<br/>Cell-Guard-03"]

        NEX["matrix-nexus (10.240.109.10)<br/>gRPC :50051 • REST :9443 • SSE :9444<br/>pack://ics-guard/web"]
    end

    APP -->|"S7Comm 0x29 CPU STOP & Logic Write"| E1 & E2 & E3
    E1 <--> PLC1
    E2 <--> PLC2
    E3 <--> PLC3
    E1 & E2 & E3 -->|"Fleet Verdicts :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 09_smart_factory_profinet_guard --up
# Or launch directly:
aryo scenario up 09_smart_factory_profinet_guard
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 09_smart_factory_profinet_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 09_smart_factory_profinet_guard
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### S7Comm `0x29` & Stuxnet Audits
```bash
# 1. Verify deterministic Siemens S7Comm CPU STOP (0x29) rejection
aryo ics verify-s7
# Expected: [aryo-ics] S7Comm CPU STOP (0x29): REJECT_S7_CPU_STOP

# 2. Execute Stuxnet S7Comm centrifuge runaway Lab harness
aryo lab ics-s7-runaway

# 3. Run Tier-1 latency benchmark & air-gap latch check
aryo ics bench
aryo ics airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 09_smart_factory_profinet_guard \
  --site Factory-Assembly-Line09 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/03_verify_s7.sh`

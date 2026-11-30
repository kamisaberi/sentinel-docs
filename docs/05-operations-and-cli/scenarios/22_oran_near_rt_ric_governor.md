# Scenario 22: `22_oran_near_rt_ric_governor` — O-RAN Near-RT RIC E2AP (:36422) Rogue xApp Sandbox

## 1. Operational Overview & Threat Model
This digital twin evaluates an **Open Radio Access Network (O-RAN) Near-Real-Time RAN Intelligent Controller (Near-RT RIC)** hosting third-party algorithmic microservices (xApps). Communicating over the E2 interface (`SCTP/ASN.1 :36422` E2AP), it models xApp control requests targeting E2 Nodes (O-CU-CP, O-CU-UP, O-DU). The scenario sandboxes rogue or supply-chain-compromised xApps attempting unauthorized radio handover overrides, cell-capacity choking, or spectrum energy manipulation.

* **Domain Cartridge:** `net-guard` (`aryo-net`, O-RAN E2AP Wasm Sandbox)
* **Ingress Core:** Bus A (`AF_PACKET` E2AP ASN.1 Wire Parser)
* **Isolated Twin Subnet:** `10.240.122.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/22_oran_near_rt_ric_governor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated O-RAN Near-RT RIC Twin Subnet: 10.240.122.0/24"]
        APP["matrix-apparatus-22_oran_near_rt_ric_governor<br/>(E2AP Packet Generator & Rogue xApp Replay :18222)"]
        RIC["matrix-device-01<br/>(Near-RT-RIC-Platform :15701)"]
        OCU["matrix-device-02<br/>(O-CU-UP-Node :15702)"]
        ODU["matrix-device-03<br/>(O-DU-Distributed-Unit :15703)"]

        E1["matrix-edge-01<br/>E2AP-Governor-01 + Wasm Sandbox"]
        E2["matrix-edge-02<br/>xApp-Policy-Gate-02 + net_guard.so"]
        E3["matrix-edge-03<br/>RIC-Telemetry-03"]

        NEX["matrix-nexus (10.240.122.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Malicious E2AP RICcontrolRequest"| E1 & E2 & E3
    E1 <--> RIC
    E2 <--> OCU
    E3 <--> ODU
    E1 & E2 & E3 -->|"E2 Security Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 22_oran_near_rt_ric_governor --up
# Or launch directly:
aryo scenario up 22_oran_near_rt_ric_governor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 22_oran_near_rt_ric_governor
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 22_oran_near_rt_ric_governor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### O-RAN E2AP Security Audits
```bash
# 1. Verify O-RAN Near-RT RIC rogue xApp control blocking
aryo net verify-oran
# Expected: [aryo-net] O-RAN Rogue xApp Control: REJECT_ORAN_ROGUE_XAPP_CONTROL

# 2. Execute dynamic lab O-RAN E2AP WebAssembly audit harness
aryo lab net-oran-e2-wasm

# 3. Check airgap status on high-rate telecom interfaces
aryo net airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 22_oran_near_rt_ric_governor \
  --site ORAN-NearRT-RIC-22 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/05_verify_oran.sh`

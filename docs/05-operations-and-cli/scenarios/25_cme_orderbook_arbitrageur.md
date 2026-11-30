# Scenario 25: `25_cme_orderbook_arbitrageur` — CME MDP 3.0 SBE Wire-Speed Order Book Risk Guard

## 1. Operational Overview & Threat Model
This digital twin models a financial market infrastructure node parsing **Chicago Mercantile Exchange (CME) Market Data Protocol (MDP) 3.0 Simple Binary Encoding (SBE)** packet streams. It protects against adversarial microsecond order book manipulation, quote stuffing, and cross-market spoofing. The twin maintains a lock-free reconstructed L2 order book in POSIX shared memory, enforcing strict price collar invariants without adding jitter to matching-engine streams.

* **Domain Cartridge:** `net-guard` (`aryo-net`, CME MDP 3.0 SBE Parser)
* **Ingress Core:** Bus A (`AF_PACKET` raw multicast) & Bus C (`/dev/shm` zero-copy book)
* **Isolated Twin Subnet:** `10.240.125.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/25_cme_orderbook_arbitrageur/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated CME SBE Market Twin Subnet: 10.240.125.0/24"]
        APP["matrix-apparatus-25_cme_orderbook_arbitrageur<br/>(MDP 3.0 SBE Multicast & Quote-Stuffing Generator :18225)"]
        D1["matrix-device-01<br/>(CME-MDP-Multicast-Feed :15701)"]
        D2["matrix-device-02<br/>(Trading-Gateway :15702)"]
        D3["matrix-device-03<br/>(Book-Reconstruction-Node :15703)"]

        E1["matrix-edge-01<br/>MDP-SBE-Dissector-01 + ShmRing"]
        E2["matrix-edge-02<br/>Quote-Stuffing-Barrier-02"]
        E3["matrix-edge-03<br/>L2-Book-Risk-Gate-03"]

        NEX["matrix-nexus (10.240.125.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Adversarial SBE Quote Stuffing"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Book Depth Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 25_cme_orderbook_arbitrageur --up
# Or launch directly:
aryo scenario up 25_cme_orderbook_arbitrageur
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 25_cme_orderbook_arbitrageur
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 25_cme_orderbook_arbitrageur
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Order Book & Multicast Audits
```bash
# 1. Run wire-speed raw socket frame blaster simulating quote stuffing
aryo lab blast -r 100000

# 2. Verify FinTech protocol gate enforcement
aryo net verify-itch

# 3. Check network slice air-gap status
aryo net airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 25_cme_orderbook_arbitrageur \
  --site Market-Gateway-Node25 --interface ens160 --af-xdp ZEROCOPY
```

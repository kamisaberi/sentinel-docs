# Scenario 24: `24_fintech_pretrade_risk_firewall` — NASDAQ ITCH 5.0 Fat-Finger & Price Collar (< 15ns)

## 1. Operational Overview & Threat Model
This digital twin simulates an ultra-low-latency **algorithmic trading co-location gateway parsing NASDAQ TotalView-ITCH 5.0 order feeds**. Operating in sub-15 nanoseconds per packet, it inspects market order messages for fat-finger volume breaches (e.g., rogue buy orders exceeding 500,000 shares), price-collar bands exceeding reference thresholds, and runaway cancel storms that threaten market exchange stability.

* **Domain Cartridge:** `net-guard` (`aryo-net`, `< 15 ns` deterministic FinTech dissector)
* **Ingress Core:** Bus A (`AF_XDP` line-rate packet ring with zero heap allocations)
* **Isolated Twin Subnet:** `10.240.124.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/24_fintech_pretrade_risk_firewall/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated FinTech Co-Location Twin Subnet: 10.240.124.0/24"]
        APP["matrix-apparatus-24_fintech_pretrade_risk_firewall<br/>(ITCH Market Feed & Fat-Finger Order Injector :18224)"]
        HFT["matrix-device-01<br/>(HFT-Algo-Server :15701)"]
        MATCH["matrix-device-02<br/>(Exchange-Matching-Engine :15702)"]
        FEED["matrix-device-03<br/>(Market-Data-Ticker :15703)"]

        E1["matrix-edge-01<br/>ITCH-Collar-Guard-01 + net_guard.so"]
        E2["matrix-edge-02<br/>Fat-Finger-Gate-02 + xinfer fastpath"]
        E3["matrix-edge-03<br/>Cancel-Rate-Governor-03"]

        NEX["matrix-nexus (10.240.124.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"500k-Share Fat-Finger & Price Collar Breach"| E1 & E2 & E3
    E1 <--> HFT
    E2 <--> MATCH
    E3 <--> FEED
    E1 & E2 & E3 -->|"Pre-Trade Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 24_fintech_pretrade_risk_firewall --up
# Or launch directly:
aryo scenario up 24_fintech_pretrade_risk_firewall
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 24_fintech_pretrade_risk_firewall
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 24_fintech_pretrade_risk_firewall
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### FinTech Risk Collar & Latency Audits
```bash
# 1. Verify NASDAQ ITCH 5.0 fat-finger order rejection (< 15 ns)
aryo net verify-itch
# Expected: [aryo-net] ITCH Fat-Finger (500k shares): REJECT_ITCH_FAT_FINGER_QTY

# 2. Run lab pre-trade risk evaluation harness
aryo lab net-itch-pretrade

# 3. Benchmark raw wire decapsulation latency
aryo net bench
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 24_fintech_pretrade_risk_firewall \
  --site HFT-CoLo-Gateway-24 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/04_verify_itch.sh`

# Scenario 44: `44_retail_barcodeless_produce_pos` — Top-Down RGB Scale Produce Recognition (< 50ms)

## 1. Operational Overview & Threat Model
This digital twin simulates an automated **supermarket self-checkout Point of Sale (POS) produce recognition system**. Overhead RGB cameras capture produce imagery as items are placed on an integrated precision scale. An edge neural inference network classifies unbarcoded produce (e.g., distinguishing organic honeycrisp apples from standard gala apples) within a sub-50ms window. The scenario mitigates adversarial optical print-attack fraud ("banana sticker" attacks) and weight-tampering exploits engineered to execute checkout shrinkage.

* **Domain Cartridge:** `vision-guard` (`aryo-vision`, `< 20 ms` INT8 inference)
* **Ingress Cores:** Bus D (V4L2 Top-Down RGB Camera) & Bus A (Scale Serial/TCP)
* **Isolated Twin Subnet:** `10.240.144.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/44_retail_barcodeless_produce_pos/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Barcodeless POS Twin Subnet: 10.240.144.0/24"]
        APP["matrix-apparatus-44_retail_barcodeless_produce_pos<br/>(RGB Camera Stream & Produce Print-Attack Replay :18244)"]
        CAM["matrix-device-01<br/>(Overhead-RGB-Scale-Cam :15701)"]
        SCALE["matrix-device-02<br/>(Precision-Load-Cell :15702)"]
        POS["matrix-device-03<br/>(POS-Checkout-Terminal :15703)"]

        E1["matrix-edge-01<br/>Produce-Vision-Classifier-01 + xinfer INT8"]
        E2["matrix-edge-02<br/>Weight-Visual-CrossValidator-02"]
        E3["matrix-edge-03<br/>Shrinkage-Interlock-Gate-03"]

        NEX["matrix-nexus (10.240.144.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Adversarial Print Attack & Weight Mismatch"| E1 & E2 & E3
    E1 <--> CAM
    E2 <--> SCALE
    E3 <--> POS
    E1 & E2 & E3 -->|"Item Recognition Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 44_retail_barcodeless_produce_pos --up
# Or launch directly:
aryo scenario up 44_retail_barcodeless_produce_pos
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 44_retail_barcodeless_produce_pos
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 44_retail_barcodeless_produce_pos
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Edge Vision & Anti-Fraud Audits
```bash
# 1. Benchmark edge vision frame verification latency
aryo vision bench

# 2. Inspect optical blinding and saturation defenses
aryo lab vision-optical-blind

# 3. Check privacy air-gap status
aryo vision airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 44_retail_barcodeless_produce_pos \
  --site Supermarket-POS-Lane44 --interface ens160 --af-xdp ZEROCOPY
```

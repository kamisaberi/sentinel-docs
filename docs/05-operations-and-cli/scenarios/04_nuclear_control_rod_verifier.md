# Scenario 04: `04_nuclear_control_rod_verifier` — Nuclear Control Rod Hydraulic Stability Verifier

## 1. Operational Overview & Threat Model
This digital twin models a **Nuclear Reactor Control Rod Drive Mechanism (CRDM) & Safety Instrumented System (SIS)** hydraulic stability monitoring enclave. It defends against **Triton / TriStation SIS logic-tampering** and rapid control-rod withdrawal commands by pairing deterministic protocol dissection with physical hydraulic stability verification and hardware-rooted Live-SBOM memory integrity.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`) + Live-SBOM W^X Guard
* **Ingress Core:** Bus A (`AF_XDP` deterministic SIS frame gate)
* **Isolated Twin Subnet:** `10.240.104.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/04_nuclear_control_rod_verifier/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Nuclear SIS Twin Subnet: 10.240.104.0/24"]
        APP["matrix-apparatus-04_nuclear_control_rod_verifier<br/>(Triton SIS Logic Tamper & Hydraulic Spike :18204)"]
        SIS1["matrix-device-01<br/>(CRDM Hydraulic PLC :15701)"]
        SIS2["matrix-device-02<br/>(Primary Coolant Pump :15702)"]
        SIS3["matrix-device-03<br/>(TriStation SIS Node :15703)"]

        E1["matrix-edge-01<br/>SIS-Guard-01 + ics_guard.so"]
        E2["matrix-edge-02<br/>Coolant-Guard-02 + CBF"]
        E3["matrix-edge-03<br/>Reactor-Core-Guard-03"]

        NEX["matrix-nexus (10.240.104.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444"]
    end

    APP -->|"TriStation SIS Override"| E1 & E2 & E3
    E1 <--> SIS1
    E2 <--> SIS2
    E3 <--> SIS3
    E1 & E2 & E3 -->|"Zero-Trust Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 04_nuclear_control_rod_verifier --up
# Or launch directly:
aryo scenario up 04_nuclear_control_rod_verifier
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 04_nuclear_control_rod_verifier
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 04_nuclear_control_rod_verifier
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### SIS Tamper, CBF & Host Integrity Audits
```bash
# 1. Execute Triconex TriStation SIS logic-tamper harness
aryo lab ics-triton-sis

# 2. Verify Nagumo CBF physical invariance & actuator air-gap
aryo ics verify-cbf
aryo ics airgap-status

# 3. Audit Live-SBOM W^X runtime host integrity
aryo sbom status
aryo sbom test-drift
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 04_nuclear_control_rod_verifier \
  --site Reactor-Unit-01 --interface ens160 --af-xdp ZEROCOPY
```

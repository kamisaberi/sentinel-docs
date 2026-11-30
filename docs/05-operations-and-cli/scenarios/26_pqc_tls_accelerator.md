# Scenario 26: `26_pqc_tls_accelerator` — NIST FIPS 203 ML-KEM-768/1024 TLS 1.3 Handshake Gate

## 1. Operational Overview & Threat Model
This digital twin evaluates an ultra-secure inter-site gateway enforcing **NIST FIPS 203 Post-Quantum Cryptography (PQC) Key Encapsulation Mechanisms (`ML-KEM-768` and `ML-KEM-1024`)** across TLS 1.3 handshakes. Powered by native OpenSSL 3.5.5, it protects against "Harvest-Now-Decrypt-Later" quantum adversaries, TLS downgrade attacks, and MTU fragmentation manipulation engineered to degrade quantum-resistant cryptographic negotiations.

* **Domain Cartridge:** `net-guard` (`aryo-net`, OpenSSL 3.5.5 FIPS 203 PQC engine)
* **Ingress Core:** Bus A (`AF_PACKET` Wire Parser & Fragmentation Reassembly)
* **Isolated Twin Subnet:** `10.240.126.0/24` (`matrix_26_pqc_tls_accelerator_26_pqc_tls_accelerator-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/26_pqc_tls_accelerator/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated PQC TLS Accelerator Twin Subnet: 10.240.126.0/24"]
        APP["matrix-apparatus-26_pqc_tls_accelerator<br/>(TLS 1.3 Generator & Classical Downgrade Blaster :18226)"]
        CLIENT["matrix-device-01<br/>(Client-Terminal :15701)"]
        SERVER["matrix-device-02<br/>(Secure-Vault-Server :15702)"]
        PROXY["matrix-device-03<br/>(KEM-Proxy-Node :15703)"]

        E1["matrix-edge-01 (10.240.126.101)<br/>ML-KEM-Gate-01 + pqc_kem_engine.hpp"]
        E2["matrix-edge-02 (10.240.126.102)<br/>Downgrade-Interceptor-02 + OpenSSL 3.5.5"]
        E3["matrix-edge-03 (10.240.126.103)<br/>MTU-Defrag-Governor-03"]

        NEX["matrix-nexus (10.240.126.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"Classical-Only TLS Downgrade Attempt"| E1 & E2 & E3
    E1 <--> CLIENT
    E2 <--> SERVER
    E3 <--> PROXY
    E1 & E2 & E3 -->|"PQC Handshake Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 26_pqc_tls_accelerator --up
# Or launch directly if already provisioned:
aryo scenario up 26_pqc_tls_accelerator
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 26_pqc_tls_accelerator
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 26_pqc_tls_accelerator
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### PQC Downgrade & MTU Profiling Audits
```bash
# 1. Verify TLS classical downgrade rejection
aryo net verify-pqc
# Expected: [aryo-net] TLS Classical Downgrade: REJECT_PQC_CLASSICAL_DOWNGRADE

# 2. Run NIST PQC TLS 1.3 MTU fragmentation profiling harness
aryo lab pqc
aryo lab net-pqc-handshake

# 3. Check network slice air-gap status
aryo net airgap-status
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
sentinel-ctl blueprint from-scenario 26_pqc_tls_accelerator \
  --site PQC-Gateway-Node26 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/06_verify_pqc.sh`

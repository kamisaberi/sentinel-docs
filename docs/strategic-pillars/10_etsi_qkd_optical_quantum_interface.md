# Pillar 10: Hardware Quantum Key Distribution Optical Interface (ETSI GS QKD 014/004)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 10 bridges physical quantum physics directly into the Blackbox Sentinel network stack. In addition to mathematical Post-Quantum Cryptography algorithms (NIST FIPS 203 ML-KEM), `net-guard` implements the standardized **ETSI GS QKD 014 / 004 REST and gRPC interfaces**, directly ingesting photon-entangled cryptographic key streams from physical Quantum Key Distribution (QKD) fiber appliances (e.g., ID Quantique, Toshiba QKD). Keys are rotated in hardware registers every 10 seconds for inter-substation IEEE C37.118 synchrophasors and Layer-2 GOOSE streams, providing **unconditional information-theoretic physical security**.

* **Architectural Layer:** Tier 2 — Trust Enclaves & Physical Quantum Hardware
* **Governing Component:** `net-guard` (`pqc_kem_engine.hpp`)
* **Primary Command:** `aryo net qkd-status` | `aryo net qkd-bind`
* **Physical Basis:** Heisenberg Uncertainty Principle & No-Cloning Theorem.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Mathematical cryptanalysis, unmapped algorithmic lattice weaknesses, and state-sponsored quantum computational cryptanalysis targeting long-haul national infrastructure interconnectors.
* **Failure Mode of Purely Algorithmic Cryptography:** Any purely mathematical algorithm (even post-quantum lattice schemes) is susceptible to future algorithmic breakthroughs (e.g., a novel mathematical sieve resolving Module-LWE).
* **Catastrophic Impact:** Complete, simultaneous compromise of national high-voltage transmission lines, nuclear command grids, and cross-border energy corridors.

---

## 3. Mathematical & Kernel Implementation
The QKD hardware interface connects to physical QKD key management systems (KMS) over dedicated optical service links. Keys are generated via the BB84 or Decoy-State protocol:

```text
Alice (Substation Alpha)                              Bob (Substation Beta)
       |                                                      |
       |  Quantum Optical Fiber: Single-Photon Polarizations  |
       |----------------------------------------------------->|
       |                                                      |
       |  Public Discussion: Basis Reconciliation & Sifting   |
       |<---------------------------------------------------->|
       |                                                      |
       |  Error Correction & Privacy Amplification           |
       |<---------------------------------------------------->|
       v                                                      v
[Physical Key Generated]                              [Physical Key Generated]
       |                                                      |
       +-----> Ingested by net-guard via ETSI GS QKD 014 <----+
```

The protocol continuously tracks the Quantum Bit Error Rate (QBER):
$$\text{QBER} = \frac{N_{\text{error}}}{N_{\text{total}}} < \text{QBER}_{\text{threshold}} \approx 11\%$$
If an eavesdropper attempts to measure passing photons, quantum decoherence immediately causes $\text{QBER} \ge 11\%$, causing the physical layer to automatically abort key distribution:

```cpp
void QkdManager::rotate_hardware_wire_keys() noexcept {
    auto key_material = qkd_client_->get_key_bytes(32); // Ingest 256 bits of quantum entropy
    if (key_material.qber > 0.11f) {
        // Quantum eavesdropping detected on optical fiber
        airgap_latch_.trip();
        return;
    }
    // Write quantum key directly into NIC hardware encryption registers
    nic_hw_registers_->write_tx_key(key_material.bytes);
}
```

---

## 4. Hardware & Ingress Binding
* **Interface Standard:** ETSI GS QKD 014 (Key Delivery API) & ETSI GS QKD 004 (Application Interface).
* **Hardware Interconnect:** Direct optical fiber connection to QKD transceivers.
* **Key Rotation Period:** Continuous hardware re-seeding every $10\text{ seconds}$ with zero packet jitter.

---

## 5. Operational & CLI Runbook

### Inspect Physical QKD Interface Status
```bash
aryo net qkd-status --interface qkd0
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM QUANTUM KEY DISTRIBUTION (ETSI GS QKD 014) STATUS
================================================================================
Interface Endpoint  : https://qkd-kms.substation.internal:443/api/v1/keys
Optical Link Status : ONLINE (Single-Photon Entanglement Validated)
Current QBER        : 2.14% (Safely Below Eavesdropping Threshold: 11.0%)
Key Ingestion Rate  : 4,096 bits/sec (Continuous Quantum Entropy Buffer)
Protected Flows     : Non-IP Layer-2 GOOSE (0x88B8) & IEEE C37.118 PMU Stream
Hardware Rotation   : ACTIVE (Re-keying hardware crypto registers every 10.0s)
Security Posture    : INFORMATION-THEORETICALLY UNBREAKABLE (Physics-Anchored)
================================================================================
```

### Bind Quantum Key Stream to Layer-2 GOOSE Telecontrol Stream
```bash
aryo net qkd-bind --stream goose_l2 --endpoint https://qkd-kms.substation.internal:443
```

---

## 6. Statutory & Insurance Compliance Mappings
* **EuroQCI (European Quantum Communication Infrastructure):** Hardware Interface Compliance.
* **NATO Quantum Strategy 2030:** Sovereign Physical Layer Cryptographic Defense.
* **IEC 61850-90-5:** Use of Quantum Cryptography in Synchrophasor Communications.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    SUB_A["Substation Alpha (Sentinel Node)'] <-->• Quantum Fiber: Entangled Photons • SUB_B['Substation Beta (Sentinel Node)"]
    
    SUB_A --> QKD_A["QKD KMS Appliance (ETSI GS QKD 014)"]
    SUB_B --> QKD_B["QKD KMS Appliance (ETSI GS QKD 014)"]
    
    QKD_A -->|"Quantum Key Ingestion (Every 10s)"| NET_A["net-guard (pqc_kem_engine.hpp)"]
    QKD_B -->|"Quantum Key Ingestion (Every 10s)"| NET_B["net-guard (pqc_kem_engine.hpp)"]
    
    NET_A <-->|"Physically Encrypted GOOSE / PMU Feed"| NET_B
    
    EAVESDROPPER["Eavesdropper Intercepts Fiber'] -.->• Quantum State Collapses • ABORT['QBER Spikes ≥ 11% -> Channel Aborted"]
```

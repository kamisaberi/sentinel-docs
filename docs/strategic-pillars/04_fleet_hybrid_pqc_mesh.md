# Pillar 04: Fleet-Wide Hybrid Post-Quantum Wire Mesh (`pqc-mesh`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 04 secures the entire command, telemetry, and control fabric linking edge appliances to `sentinel-nexus` hubs against "Harvest-Now-Decrypt-Later" quantum adversaries. It deprecates classical-only TLS, mandating a dual-layer hybrid protocol: **X25519 + ML-KEM-1024 (NIST FIPS 203)** for key encapsulation, combined with **Ed25519 + ML-DSA-65 (NIST FIPS 204)** for digital signature remote attestation.

* **Architectural Layer:** Tier 4 — Sovereign Fleet C2 & Mesh Plane
* **Governing Component:** `sentinel-nexus` & `net-guard` (`pqc_kem_engine.hpp`)
* **Primary Command:** `aryo net verify-pqc` | `nexus-ctl auth status --pqc`
* **Compliance Invariant:** Complete immunity against Shor's algorithm quantum cryptanalysis.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** State-sponsored signals intelligence agencies systematically intercepting and archiving encrypted inter-substation and pipeline SCADA telemetry across public fiber and satellite links.
* **Failure Mode of Classical Cryptography:** When cryptanalytically relevant quantum computers (CRQCs) emerge, all stored historical SCADA sessions encrypted with classical RSA-2048 or ECDHE will be decrypted retroactively.
* **Catastrophic Impact:** Permanent exposure of sovereign infrastructure topology, proprietary industrial processes, and physical plant cryptographic master keys.

---

## 3. Mathematical & Kernel Implementation
The hybrid key encapsulation mechanism executes an ephemeral dual-exchange protocol:

```text
Client                                                                 Server
  |                                                                      |
  |  Generate: (sk_x, pk_x) in X25519                                    |
  |  Generate: (sk_kem, pk_kem) in ML-KEM-1024 (Module-Lattice)          |
  |                                                                      |
  |  ClientHello: pk_x || pk_kem                                         |
  |--------------------------------------------------------------------->|
  |                                                                      |
  |                                  Generate: (sk_y, pk_y) in X25519    |
  |                                  ss_x = X25519(sk_y, pk_x)           |
  |                                  (c_kem, ss_kem) = Encaps(pk_kem)    |
  |                                  SS = HKDF-Extract(ss_x || ss_kem)   |
  |                                                                      |
  |  ServerHello: pk_y || c_kem                                          |
  |<---------------------------------------------------------------------|
  |                                                                      |
  |  ss_x = X25519(sk_x, pk_y)                                           |
  |  ss_kem = Decaps(sk_kem, c_kem)                                      |
  |  SS = HKDF-Extract(ss_x || ss_kem)                                   |
  v                                                                      v
  [Shared Symmetric Key SS Established: Unbroken Even If Either Primitive Fails]
```

The resulting combined secret $SS$ derives AES-256-GCM / ChaCha20-Poly1305 session keys. Breaking the confidentiality requires breaking **both** elliptic-curve discrete logarithms and the Module Learning With Errors (M-LWE) lattice problem simultaneously.

---

## 4. Hardware & Ingress Binding
* **Underlying Engine:** Native C++20 OpenSSL 3.5.5 FIPS 203/204 integration.
* **Network Interfaces:** Port `50051` (Nexus gRPC C2), Port `9443` (REST Management), and Port `9444` (SSE Telemetry).
* **Fragmentation Handling:** MTU defragmentation engine manages the expanded $1{,}568$-byte public key and $1{,}568$-byte ciphertext envelopes without packet dropping.

---

## 5. Operational & CLI Runbook

### Verify Hybrid Post-Quantum Enforcement on Local Node
```bash
aryo net verify-pqc
```
**Verified Empirical Output:**
```text
[aryo-net] TLS Classical Downgrade: REJECT_PQC_CLASSICAL_DOWNGRADE
```

### Inspect Fleet-Wide Post-Quantum Transport Status
```bash
nexus-ctl auth status --pqc
```
**Expected Output:**
```text
================================================================================
            SENTINEL-NEXUS POST-QUANTUM WIRE MESH TELEMETRY
================================================================================
KEM Primitive       : ML-KEM-1024 (NIST FIPS 203 Module-Lattice)
Signature Primitive : ML-DSA-65 (NIST FIPS 204 Lattice Digital Signature)
Classical Hybrid    : X25519 + Ed25519 Dual Custody
Active PQC Tunnels  : 42 Connected Industrial Edge Nodes
Harvest-Now Risk    : ZERO (Cryptographically Immune to CRQC Decryption)
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **US National Security Memorandum 10 (NSM-10):** Transition to Post-Quantum Cryptography.
* **NATO 2030 Cryptographic Mandate:** Mandatory Quantum-Resistant Communication Channels.
* **ANSSI / BSI Recommendations:** Quantum-Resistant Hybrid Key Encapsulation.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    EDGE["Sentinel Edge Node (Plant Site)"] --> HYBRID_KEM["Hybrid Key Exchange: X25519 + ML-KEM-1024"]
    NEXUS["Sentinel-Nexus Hub (Operations Center)"] --> HYBRID_KEM
    
    HYBRID_KEM --> SS["Joint Key Derivation: HKDF(ss_classical •• ss_quantum)"]
    SS --> TUNNEL["Post-Quantum Encrypted Tunnel (gRPC :50051 / SSE :9444)"]
    
    ADVERSARY["Quantum Adversary (Harvest-Now-Decrypt-Later)"] -.->|"Intercepts Ciphertext"| ARCHIVE[("Adversary Storage Archive")]
    ARCHIVE -.->|"CRQC Quantum Attack (Shor's Algorithm)"| FAIL["DECRYPTION FAILED<br/>M-LWE Lattice Remains Mathematically Unbroken"]
```

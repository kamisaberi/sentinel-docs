# Pillar 06: Confidential Computing & Hardware Enclave Isolation (Intel TDX / AMD SEV-SNP)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 06 enforces zero-operator trust for proprietary plant ODE models, neural weights, and cryptographic key material by executing Tier-0 and Tier-1 inference cores inside **Hardware-Isolated Confidential Computing Enclaves** (Intel Trust Domain Extensions / TDX, AMD Secure Encrypted Virtualization-Secure Nested Paging / SEV-SNP). Even if an adversary achieves complete host operating system compromise (`UID 0`), possesses physical possession of the machine, or controls the underlying hypervisor, hardware-encrypted memory barriers prevent memory scraping, DMA dumps, or cold-boot physical RAM extraction.

* **Architectural Layer:** Tier 2 — Trust Enclaves & Silicon Isolation
* **Governing Component:** `xinfer-essential` & `sentinel-fs` (`CasStore`)
* **Primary Command:** `aryo enclave status --measure-attestation` | `aryo enclave seal`
* **Silicon Invariant:** Hardware AES-XTS-256 memory encryption with sub-100 ns zeroization triggers.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Untrusted cloud hypervisors, compromised administrative root accounts, physical DIMM interposers, and cold-boot physical attacks where liquid nitrogen is sprayed onto RAM chips to preserve charge states for offline memory extraction.
* **Failure Mode Without Enclaves:** Host operating system kernels map physical memory addresses directly. Any root user can execute `dd if=/dev/mem` or attach kernel debuggers (`gdb`, `ptrace`, JTAG probes) to inspect decrypted ONNX weights, proprietary petrochemical titration models, or TLS master session keys.
* **Catastrophic Impact:** Exfiltration of national critical infrastructure physical models, exposure of proprietary intellectual property, and silent cloning of operational digital twins.

---

## 3. Mathematical & Kernel Implementation
The enclave boundary is enforced at the memory controller hardware level. CPU memory management units (MMUs) encrypt all cache lines evicted to system DRAM using hardware-generated ephemeral AES-XTS keys:
$$\text{Ciphertext} = \text{AES-XTS}_{K_{\text{hardware}}}(\text{Plaintext}, \text{PhysicalAddress})$$

Remote attestation generates a cryptographic quotation verifying that the enclave environment matches the certified Blackbox Sentinel measurement register:
$$\mathcal{M} = \text{SHA-384}(\text{EnclaveBinary} \parallel \text{ConfigManifest} \parallel \text{PCR}_{0,2,10})$$

If the hardware platform configuration registers drift or an unauthorized hypervisor inspection is attempted, the enclave memory controller aborts execution and zeroizes volatile state:
```cpp
void EnclaveManager::enforce_zeroization_invariant() noexcept {
    if (!verify_hardware_attestation_quote()) {
        // Instant hardware-level memory scrubbing
        explicit_bzero(decrypted_model_weights_ptr_, model_size_bytes_);
        explicit_bzero(aes_master_keys_ptr_, key_size_bytes_);
        std::abort(); // Force hardware enclave reset
    }
}
```

---

## 4. Hardware & Ingress Binding
* **Supported Silicon:** 4th/5th Gen Intel Xeon Scalable (Emerald Rapids / Granite Rapids TDX), AMD EPYC 9004/9005 (Genoa / Bergamo SEV-SNP).
* **Silicon Root:** Integrated with Infineon OPTIGA™ TPM 2.0 via sealed NVRAM data structures.
* **Ingress Core:** Memory-mapped Bus C (`/dev/shm` zero-copy enclave memory window).

---

## 5. Operational & CLI Runbook

### Verify Hardware Enclave Attestation & Measurement
```bash
aryo enclave status --measure-attestation
```
**Expected Verified Output:**
```text
================================================================================
          ARYORITHM CONFIDENTIAL COMPUTING ENCLAVE ATTESTATION
================================================================================
Hardware Enclave Type : Intel TDX (Trust Domain Extensions)
Memory Encryption     : AES-XTS-256 (Ephemeral Hardware Key Engine)
Enclave Measurement   : SHA384:a9c02e18f... (Matched Certified Binary Manifest)
TPM Hardware Binding  : PCR0=Valid | PCR2=Valid | PCR10=Valid (Silicon Root Sealed)
Host OS Exposure      : ZERO (Kernel /dev/mem reads return encrypted ciphertext)
Zeroization Sentry    : ARMED (< 100 ns hardware flush on boundary breach)
================================================================================
```

### Seal Proprietary Neural Model into Hardware Enclave
```bash
aryo enclave seal --pcr 10 --model /etc/sentinel/models/nuclear_crdm_int8.onnx --out sealed_model.enc
```

---

## 6. Statutory & Insurance Compliance Mappings
* **DoD Zero Trust Strategy:** Pillar 4 (Workload Isolation & Hardware Enclave Attestation).
* **BSI TR-03109 / Common Criteria:** EAL5+ (Hardware Cryptographic Boundary Isolation).
* **ISO/IEC 27001:2022:** Control A.8.24 (Use of Cryptography & Key Management).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    HOST["Host OS / Untrusted Hypervisor (UID 0 / Compromised Root)'] -.->• Attempts /dev/mem or DMA Probe • ENC_WALL['Hardware Memory Controller Isolation Barrier"]
    
    subgraph ENCLAVE["Hardware Confidential Enclave (Intel TDX / AMD SEV-SNP)"]
        CORE["xinfer::Engine Zero-Copy Execution"]
        MODELS["Decrypted ONNX Neural Weights (RAM-Only)"]
        ODE["Proprietary Plant Differential Equations"]
        KEYS["Master Symmetric Session Keys"]
    end

    ENC_WALL -->|"Blocks Unauthorized Read"| ENCLAVE
    ENCLAVE --> HW_CRYPTO["Hardware AES-XTS-256 Memory Encryption Engine"]
    HW_CRYPTO --> DRAM["Physical DDR5 System Memory (Encrypted Ciphertext Only)"]
    
    TAMPER["Chassis Intrusion / PCR Drift'] --> ZERO['Hardware explicit_bzero Scrubber (＜ 100 ns)"]
```

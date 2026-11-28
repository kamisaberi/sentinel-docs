# Command: `aryo net verify-pqc`

## 1. Description & Architectural Duty
`aryo net verify-pqc` validates **NIST FIPS 203 (`ML-KEM-768` / `ML-KEM-1024`) Post-Quantum TLS 1.3 enforcement** powered by native OpenSSL 3.5.5 inside `net-guard`. It proves that classical-only TLS downgrade attempts (Harvest-Now-Decrypt-Later attacks) are deterministically rejected at wire speed.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`
* **Standards:** NIST FIPS 203 (ML-KEM), RFC 8446 (TLS 1.3)

---

## 2. Command Syntax & Instructions
```bash
aryo net verify-pqc
# Direct binary invocation:
aryo-net verify-pqc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-pqc` | Yes | Tests TLS 1.3 ClientHello inspection against classical downgrade attempts lacking ML-KEM key shares. |

---

## 4. Practical Examples

### Example 1: Standard PQC TLS 1.3 Downgrade Verification
```bash
aryo net verify-pqc
```
**Verified Empirical Output:**
```text
[aryo-net] TLS Classical Downgrade: REJECT_PQC_CLASSICAL_DOWNGRADE
```

### Example 2: Verify Against Live PQC TLS Accelerator Twin
```bash
aryo scenario up 26_pqc_tls_accelerator
aryo net verify-pqc
aryo scenario down 26_pqc_tls_accelerator
```

### Example 3: Pair with Lab PQC Handshake & MTU Profiler
```bash
aryo net verify-pqc && aryo lab net-pqc-handshake
```

---

## 5. Real-World Operational Scenario
**Sovereign Quantum-Resistant Inter-Site Backhaul (`26_pqc_tls_accelerator`):** Enforces CNSA 2.0 / EU NIS2 post-quantum cryptography compliance across WAN uplinks by blocking any TLS 1.3 handshake that attempts to negotiate legacy non-PQC ECDHE-only cipher suites.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/06_verify_pqc.sh`
* **Backed Live Scenario:** `26_pqc_tls_accelerator`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/06_verify_pqc.sh --verbose
```

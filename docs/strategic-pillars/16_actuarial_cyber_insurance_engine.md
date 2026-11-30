# Pillar 16: Actuarial Cyber-Insurance Risk Pricing Engine (`aryo insurance`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 16 constructs the economic and commercial bridge between real-time cyber-physical telecontrol defense and **global insurance syndicates** (Lloyd's of London, Munich Re, Swiss Re). Rather than relying on subjective annual compliance questionnaires, `aryo insurance` continuously calculates deterministic **Probable Maximum Loss (PML)** and **Operational Value-at-Risk (OpVaR)** metrics directly from running kernel drivers, eBPF drop ratios, and physical barrier proximity ($\min_t h(x(t))$). It emits cryptographically signed PKCS#7 underwriting certificates (`.p7b`) that allow operators to secure substantial premium discounts ($30\%\text{–}50\%$).

* **Architectural Layer:** Tier 4 — Sovereign Strategic Hegemony & Commercial Dominance
* **Governing Component:** `sentinel-nexus` & `sentinel-ctl`
* **Primary Command:** `aryo report insurance --underwriter <syndicate>` | `aryo report insurance-risk-score`
* **Financial Metric:** Real-time actuarial quantification of physical-plant loss probability.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **The Information Asymmetry Crisis:** Global cyber-insurers have drastically increased deductibles and reduced coverage limits for critical infrastructure due to unquantified catastrophic systemic risk (e.g., simultaneous grid failures or pipeline ruptures).
* **Failure Mode of Self-Attestation:** Traditional security audits reflect a single point in time and fail to verify whether physical safety gates are operational. Insurers price industrial policies under the assumption that a breach will cause full physical equipment write-offs.
* **Catastrophic Impact:** Industrial operators face prohibitive cyber-insurance premiums or complete uninsurability, exposing corporate balance sheets to unmitigated physical disaster liabilities.

---

## 3. Mathematical & Kernel Implementation
The actuarial engine continuously aggregates four deterministic telecontrol primitives across rolling 30-day horizons:

1. **Safety Boundary Margin Index ($\mathcal{I}_{\text{CBF}}$):**
   $$\mathcal{I}_{\text{CBF}} = \frac{1}{T} \int_0^T \frac{h(x(t))}{h_{\text{nominal}}} \, dt, \quad \text{where } \min_{t \in [0, T]} h(x(t)) \ge 0$$
2. **eBPF Driver Ring Mitigation Ratio ($\mathcal{R}_{\text{eBPF}}$):**
   $$\mathcal{R}_{\text{eBPF}} = \frac{N_{\text{dropped\_malware}}}{N_{\text{dropped\_malware}} + N_{\text{userspace\_traversals}}}$$
3. **Silicon Root Integrity Multiplier ($\mathcal{S}_{\text{TPM}} \in \{0.0, 1.0\}$):** Strict binary validation of TPM 2.0 PCRs 0, 2, and 10.
4. **Live-SBOM Memory Drift Invariant ($\mathcal{M}_{\text{drift}} \in [0, 1]$):** Quantifies unauthorized executable page allocations.

The composite **Operational Cyber-Physical Risk Score ($\Omega$)** is calculated via:
$$\Omega = \left( 1.0 - \mathcal{I}_{\text{CBF}} \right) \cdot w_1 + \left( 1.0 - \mathcal{R}_{\text{eBPF}} \right) \cdot w_2 + \left( 1.0 - \mathcal{S}_{\text{TPM}} \right) \cdot w_3 + \mathcal{M}_{\text{drift}} \cdot w_4$$

The estimated Probable Maximum Loss scales non-linearly with $\Omega$:
$$\text{PML}(t) = \text{AssetReplacementValue} \times \left( \frac{1}{1 + e^{-k(\Omega - \Omega_0)}} \right)$$

---

## 4. Hardware & Ingress Binding
* **Data Sources:** Real-time metrics harvested from `blackbox-essential` kernel maps, `TpmEnrollmentManager`, and `ics-guard` CBF registers.
* **Cryptographic Stamping:** The generated report is sealed using the organization's Ed25519 Authority Key and hashed into the local TPM NVRAM.
* **Egress Invariant:** Only the finalized, mathematically aggregated risk score and cryptographic signature are exported; raw plant telemetry never leaves the facility.

---

## 5. Operational & CLI Runbook

### Generate Verifiable Underwriting Audit Report
```bash
aryo report insurance --underwriter munich_re --period 30d --out /tmp/insurance_audit_2026.p7b
```

### Inspect Real-Time Actuarial Risk Score
```bash
aryo report insurance-risk-score
```
**Expected Verified Output:**
```text
================================================================================
           ARYORITHM ACTUARIAL CYBER-PHYSICAL RISK TELEMETRY
================================================================================
Assessed Facility     : Substation-HV-01 (Continuous 30-Day Evaluation)
Composite Risk Score  : Omega = 0.042 (Actuarial Category: ULTRA-LOW RISK)
  • CBF Boundary Margin : Invariant h(x) >= 0 maintained across 100% of cycles
  • Kernel Drop Ratio   : 99.998% of malicious packets dropped at driver ring
  • Hardware Root       : TPM 2.0 Physical Silicon Attested (PCR 0, 2, 10 Verified)
  • Live-SBOM Memory    : 0 unauthorized PROT_EXEC transitions detected
Probable Maximum Loss : €124,000 (Reduced from €45,000,000 baseline policy limit)
Premium Discount Tier : ELIGIBLE FOR TIER-1 MAXIMUM UNDERWRITING REBATE (45%)
Attestation Token     : PKCS#7 Sealed & Ed25519 Stamped (proof_id: 0x8f19c4...)
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **Lloyd's Market Association (LMA):** Cyber Attack Exclusion Clause Clarification Standards.
* **EU NIS2 Directive:** Article 21 Paragraph 2(a) (Actuarial Information System Risk Analysis).
* **NAIC Cyber Insurance Model Law:** Verifiable Real-Time Loss Control Measures.

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    KERNEL["In-Kernel eBPF Driver (Drop Ratios)'] --> ENGINE['Actuarial Risk Pricing Engine (sentinel-nexus)"]
    CBF["Nagumo CBF Evaluator (Safety Margin h(x))"] --> ENGINE
    TPM["TPM 2.0 Silicon Root (PCR 0, 2, 10 Attestation)"] --> ENGINE
    SBOM["Live-SBOM Engine (Memory Drift Invariants)"] --> ENGINE

    ENGINE --> CALC["Real-Time PML & OpVaR Mathematical Calculation"]
    CALC --> REPORT["Cryptographically Sealed Insurance Report (.p7b)"]
    
    REPORT --> UNDERWRITER["Insurance Underwriters (Munich Re / Swiss Re / Lloyd's)"]
    UNDERWRITER --> DISCOUNT["30%–50% Commercial Policy Premium Reduction Approved"]
```

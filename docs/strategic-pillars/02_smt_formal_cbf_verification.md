# Pillar 02: SMT-Backed Formal CBF Verification (`aryo verify-proof`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 02 transitions cyber-physical defense from empirical heuristic testing into **mathematical certainty** by integrating Satisfiability Modulo Theories (SMT) formal theorem provers (Z3, dReal, Lean 4). Whenever a site blueprint (`.blueprint`) is generated, the pipeline extracts the plant's ordinary differential equations (ODEs) and Control Barrier Functions (CBFs), proving through mathematical induction that forward invariance holds across all reachable states:
$$\forall x \in \mathcal{C}, \quad \sup_{u \in U} \left[ \dot{h}(x, u) + \alpha(h(x)) \right] \ge 0$$
The formal proof certificate is stamped directly into the blueprint's Merkle-signed manifest.

* **Architectural Layer:** Tier 3 — Mathematical Invariance & Scientific Validation
* **Governing Component:** `sentinel-lab` & `sentinel-ctl`
* **Primary Command:** `aryo verify-proof --blueprint <file> --solver z3`
* **Assurance Level:** Actuarial mathematical proof of non-breachability.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Multi-variable false data injection attacks (FDIA), non-linear resonance stimulation, and causal deception attacks designed to exploit edge cases overlooked by empirical unit testing.
* **Failure Mode Without Formal Proofs:** Complex coupled physical systems (e.g., synchronous grid frequency coupled with thermal boiler lag) may possess unmapped invariant boundary holes where a specific combination of setpoints drives the plant outside the safe set ($\mathcal{C}$).
* **Catastrophic Impact:** Physical destruction of multi-million-euro equipment (e.g., turbine blade resonance shearing or transformer core saturation).

---

## 3. Mathematical & Kernel Implementation
The verification engine models the continuous physical plant as an autonomous control system:
$$\dot{x} = f(x) + g(x)u$$
The safe operational envelope is defined by the superlevel set of a continuously differentiable function $h(x): \mathbb{R}^n \to \mathbb{R}$:
$$\mathcal{C} = \{x \in \mathbb{R}^n : h(x) \ge 0\}$$

The SMT translation formulates the negation of the Nagumo invariance theorem as an existential satisfiability query:
$$\exists x \in \mathcal{C}, \forall u \in U : \quad \nabla h(x) \cdot (f(x) + g(x)u) + \alpha(h(x)) < 0$$

If the SMT solver (Z3/dReal) returns **`UNSAT`**, the safety barrier is mathematically proven to be forward-invariant: no control command exists that can force the plant outside $\mathcal{C}$.

---

## 4. Hardware & Ingress Binding
* **Compiler Integration:** Runs during `sentinel-ctl blueprint pack` and `aryo verify-proof`.
* **Output Artifact:** Cryptographically sealed formal proof token (`proof_certificate.smt2.sig`) embedded inside the `.blueprint` container.
* **Silicon Anchor:** The proof hash is included in the TPM 2.0 PCR10 measurement log.

---

## 5. Operational & CLI Runbook

### Generate and Verify Formal SMT Safety Proof for an Industrial Blueprint
```bash
aryo verify-proof --blueprint substation_alpha.blueprint --solver z3 --timeout 60
```

### Inspect Embedded Proof Certificate
```bash
sentinel-ctl blueprint inspect substation_alpha.blueprint --proof
```
**Expected Verified Output:**
```text
================================================================================
            ARYORITHM SMT FORMAL SAFETY BARRIER ATTESTATION
================================================================================
Target Blueprint   : substation_alpha.blueprint
Formal Solver      : Z3 Theorem Prover v4.13.0 (First-Order Non-Linear Reals)
Mathematical Model : IEEE C37.118 PMU Frequency / ROCOF Cascade ODE
Safety Invariant   : h(x) = Delta_f_max - |f(t) - 50.0Hz| >= 0
SMT Query Status   : UNSATISFIABLE (Negation Disproven)
Certificate Status : MATHEMATICALLY CERTIFIED FORWARD-INVARIANT
Proof Digest       : SHA256:8f4c2e19a0... (Anchored to TPM PCR10)
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **Actuarial Standard:** Munich Re / Swiss Re Critical Infrastructure Cyber-Physical Non-Loss Certification.
* **IEC 62443-4-1:** SR-2 (Formal Safety Design Verification).
* **EU NIS2 Directive:** Article 21 Paragraph 2(a) (Risk Analysis and Information System Security Policies).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    BP["Production Blueprint (model_routes.yaml + Plant ODE)"] --> PARSER["CBF & Dynamics Extraction Engine"]
    PARSER --> SMT_GEN["First-Order Logic SMT-LIB2 Generator"]
    SMT_GEN --> Z3["Z3 / dReal Non-Linear SMT Solver"]
    
    Z3 -->|"SAT: Counterexample Found"| REJECT["REJECT BLUEPRINT<br/>Unsafe Parameter Hole Identified"]
    Z3 -->|"UNSAT: No Counterexample Exists"| CERT["Generate Signed Mathematical Proof Certificate"]
    CERT --> SEAL["Embed Proof into .blueprint Manifest (Ed25519 Signed)"]
    SEAL --> TPM["Extend TPM 2.0 PCR10 Attestation Hash"]
```

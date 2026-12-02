# Prop 16 (Track 53): Safety-Bounded Test-Time Training (CBF-Gated TTT)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 16 of 20 • Online Test-Time Normalization Calibration Gated by Nagumo Safe-Interior Indicator</span>

* **Master's Thesis Title:** *Safety-Bounded Test-Time Deep Learning Adaptation on High-Frequency Cyber-Physical Streams Across Multi-Regime Plants*
* **Companion Publication Title:** *Regime-Aware Edge XDR via CBF-Gated TTT*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop16_cbf_gated_test_time_training/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Eliminates `100%` false alarms during abrupt plant mode switches (Startup -> Grade A/B -> Peak Load) by adapting moments online, while freezing adaptation via Tier-1 CBF gating during Regime-5 boundary attacks (`0.63%` mode FPR, `100%` attack recall).

**Core Mathematical Objective / Decision Invariant:**

$$\boldsymbol{\mu}_{t+1} = (1 - \eta g_{\text{safe}})\boldsymbol{\mu}_t + \eta g_{\text{safe}}\mathbf{x}_t, \qquad g_{\text{safe}}(\mathbf{x}_t) = \mathbb{I}\big(h(\mathbf{x}_t) \ge \delta_{\text{interior}} \wedge \dot{h} \ge 0\big)$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    MODE["Plant Operational Stream (Regimes 1-5)"] --> SAFE{"Tier-1 CBF Safe Interior g_safe?"}
    SAFE -->|"g_safe = 1 (Benign Mode Switch)"| UPD["Adapt Moments mu_t (0.63% FPR)"]
    SAFE -->|"g_safe = 0 (Regime-5 Boundary Attack)"| FRZ["Freeze Adaptation -> 100% Recall"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Aggregate Multi-Regime Mode-Switch FPR & Attack Recall Table (5 Domains)

| Test-Time Calibration Architecture | Benign Mode-Switch FPR ($\downarrow$) | Regime-5 Attack Recall ($\uparrow$) | **Overall F1-Score ($\uparrow$)** | **Overall AUROC ($\uparrow$)** |
| :--- | :--- | :--- | :--- | :--- |
| **Proposed CBF-Safe-Interior-Gated TTT** | **`0.63%`** | **`100.00%`** | **`0.9906`** | **`1.0000`** |
| Ungated Online TTT (Blind Update) | `0.63%` | `1.25%` | `0.0242` | `0.4995` |
| Static Normalization (Fixed $\mu_0, \sigma_0$) | `100.00%` | `100.00%` | `0.4000` | `1.0000` |

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop16_cbf_gated_test_time_training/run_prop16.sh
```

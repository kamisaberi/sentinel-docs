# Prop 04 (Track 17): Sub-80 ns Isometric Residual Explainable AI (XAI)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 04 of 20 • Single-Pass Isometric Autoencoder Residual Attribution vs. Post-Hoc KernelSHAP, LIME & IG</span>

* **Master's Thesis Title:** *Sub-100 Nanosecond Explainable Deep Learning (XAI) for Cyber-Physical Security: Per-Sensor Residual Attribution Across 570 Channels*
* **Companion Publication Title:** *80-Nanosecond Explainable AI for OT Security*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop04_sub80ns_explainable_ai_xai/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Replaces multi-hundred-pass perturbation explainers (KernelSHAP, LIME) with single-pass variance-normalized directional residuals inside `libxinfer.so`, achieving 100% Top-1/Top-3 sensor localization in 68.4 ns (6,099x faster than KernelSHAP).

**Core Mathematical Objective / Decision Invariant:**

$$\mathbf{r}_t = \frac{|\mathbf{x}_t - g_\phi(f_\theta(\mathbf{x}_t))|}{\boldsymbol{\sigma}_{\text{res}}}, \qquad \text{Top-}k\text{ Compromised Sensors} = \arg\max_{j}^{(k)} r_{t,j}$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    X["Anomalous Multi-Sensor Frame"] --> AE["Single-Pass Isometric Autoencoder"]
    AE --> RES["Directional Residual |x - x_hat| / sigma (68.4 ns)"]
    RES --> RANK["Top-k Sensor Attribution (100% Top-1 Accuracy)"]
    RANK --> SOC["nexus-ctl Audit & SOC Evidence"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Aggregate XAI Root-Cause Localization & Latency Comparison (600 Localized Attacks)

| XAI Attribution Method | Top-1 Sensor Accuracy | Top-3 Sensor Accuracy | Mean Reciprocal Rank (MRR) | Attribution Latency | Speedup vs. KernelSHAP |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Proposed Isometric Residual XAI** | **`100.00%`** | **`100.00%`** | **`1.0000`** | **`68.4 ns`** | **`6,099x Faster`** |
| Integrated Gradients (40 Steps) | `100.00%` | `100.00%` | `1.0000` | `728.8 us` | `0.6x` |
| LIME (200 Local Perturbations) | `96.17%` | `97.50%` | `0.9718` | `0.36 ms` | `1.2x` |
| KernelSHAP (320 Coalitions) | `100.00%` | `100.00%` | `1.0000` | `0.42 ms` | `1.0x (Baseline)` |

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop04_sub80ns_explainable_ai_xai/run_prop04.sh
```

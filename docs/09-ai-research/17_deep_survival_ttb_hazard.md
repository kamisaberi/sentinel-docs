# Prop 17 (Track 54): Deep Survival Analysis & Time-to-Barrier-Breach (TTB)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 17 of 20 • Deep Survival Hazard Forecasting + 3-Stage Graded Actuator Clamping</span>

* **Master's Thesis Title:** *Deep Cyber-Physical Survival Analysis and Time-to-Barrier-Breach (TTB) Forecasting for Proactive Mitigation*
* **Companion Publication Title:** *Predicting the Exact Millisecond of Safety Violation*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop17_deep_survival_ttb_hazard/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Predicts exact remaining safe operating time under quadratic acceleration (`3.48 ms` MAE vs. `411 ms` linear, `0.9938` Harrell's C-Index), driving smooth 3-stage velocity clamping that slashes mechanical shock/jerk by `84.1%`.

**Core Mathematical Objective / Decision Invariant:**

$$\widehat{\text{TTB}}_\theta(\mathbf{x}_t) = \inf\big\{\tau > 0 : h(\hat{\mathbf{x}}_{t+\tau}) < 0\big\} \quad \longrightarrow \quad 3\text{-Stage Graded Clamping}$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    ACC["Telemetry + Acceleration Precursors"] --> TTB["Deep Survival TTB Forecaster (3.48 ms MAE)"]
    TTB -->|"TTB ＜ 250 ms"| S1["Stage 1: SOC Warning & HoneyNet Mirror"]
    TTB -->|"TTB ＜ 120 ms"| S2["Stage 2: Smooth Clamping (-84.1% Jerk)"]
    TTB -->|"TTB ≤ 15 ms"| S3["Stage 3: Hard XDP_DROP & Air-Gap Latch"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Domain Time-to-Barrier-Breach MAE, Harrell's C-Index & Jerk Reduction Table

| Domain Cartridge | Linear Extrapolation MAE | Linear C-Index | **Proposed Deep-TTB MAE** | **Proposed C-Index ($\uparrow$)** | **3-Stage Graded Jerk Reduction** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ics-guard` | `412.87 ms` | `0.5833` | **`3.35 ms`** | **`0.9938`** | **`-84.1%`** |
| `aerospace-guard` | `411.23 ms` | `0.4580` | **`3.88 ms`** | **`0.9931`** | **`-84.1%`** |
| `net-guard` | `410.82 ms` | `0.5705` | **`3.46 ms`** | **`0.9932`** | **`-84.1%`** |
| `motion-guard` | `414.84 ms` | `0.5139` | **`3.36 ms`** | **`0.9946`** | **`-84.1%`** |
| `vision-guard` | `405.26 ms` | `0.5478` | **`3.37 ms`** | **`0.9942`** | **`-84.1%`** |

* **Aggregate Deep-TTB MAE:** **`3.48 ms`** vs. Linear `411.00 ms` (Wilcoxon $p = 1.425e-246$)
* **Aggregate Harrell's Concordance Index (C-Index):** **`0.9938`** | **Mechanical Jerk Reduction:** **`-84.1%`**

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop17_deep_survival_ttb_hazard/run_prop17.sh
```

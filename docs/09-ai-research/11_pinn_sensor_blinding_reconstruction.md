# Prop 11 (Track 16): Physics-Informed Neural Networks (Stuxnet Replay)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 11 of 20 • Physics-Informed Neural Networks (PINNs) + Coupled State Reconstruction</span>

* **Master's Thesis Title:** *Physics-Informed Deep Residual Forecasting and Runge-Kutta Control Barrier Interlocks Under Covert Sensor-Blinding Attacks*
* **Companion Publication Title:** *Defeating Stuxnet-Class Sensor Replay via PINNs*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop11_pinn_sensor_blinding_reconstruction/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Defeats Stuxnet-class dual attacks (where primary wire sensors replay healthy history while actuators run away) by reconstructing true physical state from coupled auxiliary channels (`17.07 -> 2.52` $L_2$ error, `95.9%` runaway interception).

**Core Mathematical Objective / Decision Invariant:**

$$\mathcal{L}_{\text{PINN}} = \|\mathbf{x}_{\text{true}, t}^{(0..3)} - \hat{\mathbf{x}}_t^{(0..3)}\|_2^2 + \lambda_{\text{ODE}}\|\hat{\mathbf{x}}_t^{(0..3)} - \text{RK4}(\hat{\mathbf{x}}_{t-1}^{(0..3)}, u_t)\|_2^2$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    WIRE["Blinded Wire Sensors (Replaying Healthy History)"] --> COMP{"Discrepancy Check"}
    AUX["Coupled Auxiliary Observables + Command u_t"] --> PINN["PINN State Estimator (RK4 Loss)"]
    PINN -->|"Reconstructed State x_hat"| COMP
    COMP -->|"Substituted into h(x_hat)"| CBF["Nagumo CBF Trips Runaway (95.9%)"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Plant Stuxnet Sensor-Replay Reconstruction & Runaway Interception Table

| Critical Process Plant Twin | Blinded Wire State $L_2$ Error | **PINN Reconstructed $L_2$ Error** | Blinded Wire-CBF Interception | **Proposed PINN+CBF F1 (AUROC)** | **PINN+CBF Runaway Interception** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `03_bess_thermal_runaway` | `14.0250` | **`3.8514`** | `67.3%` | **`0.7473` (`0.9877`)** | **`94.5%`** |
| `04_nuclear_control_rod_verifier` | `17.0698` | **`2.5232`** | `66.6%` | **`0.7623` (`0.9900`)** | **`93.1%`** |
| `11_pem_electrolyzer_h2_crossover` | `18.9861` | **`5.2551`** | `63.4%` | **`0.7542` (`0.9882`)** | **`95.9%`** |

* **Wilcoxon Signed-Rank Significance (PINN+CBF vs. Blinded Wire-CBF):** $p = 2.020e-06$

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop11_pinn_sensor_blinding_reconstruction/run_prop11.sh
```

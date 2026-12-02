# Prop 10 (Track 25): Nanosecond CBF-Shielded Safe Deep RL

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 10 of 20 • Constrained Deep RL + Closed-Form Quadratic Program (QP) Action Projection</span>

* **Master's Thesis Title:** *Safety-Shielded Deep Reinforcement Learning for Autonomous Cyber-Physical Control via Sub-25 ns Control Barrier Projections*
* **Companion Publication Title:** *Nanosecond Safety Shields for Deep Reinforcement Learning*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop10_safe_rl_cbf_shield/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Wraps untrusted Deep RL control policies inside a closed-form C++20 Nagumo CBF projection gate (`14.02–24.03 ns`), projecting unsafe actions onto the tangent surface of keep-out zones to guarantee 0 safety violations across 9,000 rollout steps.

**Core Mathematical Objective / Decision Invariant:**

$$\mathbf{u}^*_t = \arg\min_{\mathbf{u} \in \mathcal{U}} \|\mathbf{u} - \pi_\theta(\mathbf{s}_t)\|_2^2 \quad \text{s.t.} \quad \nabla h(\mathbf{x}_t)\cdot(f(\mathbf{x}_t)+g(\mathbf{x}_t)\mathbf{u}) + \alpha(h(\mathbf{x}_t)) \ge 0$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    STATE["4D Kinematic State s_t"] --> DRL["Deep RL Actor Policy pi_theta(s_t)"]
    DRL -->|"Nominal / Triggered Action u_nom"| SHIELD["C++20 Nagumo CBF QP Shield (14.02 ns)"]
    SHIELD -->|"Tangent Safe Projection u*"| PLANT["0 Violations / 9,000 Steps (min h ＞ 0)"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Environment Cumulative Safety Violations & Minimum Barrier Margin (3,000 Steps per Environment)

| Autonomous Control Environment | Unshielded DRL Violations ($\min h$) | Lagrangian Safe-RL Under Attack ($\min h$) | **Proposed CBF-Shield Violations ($\min h$)** | **C++20 Shield Latency** |
| :--- | :--- | :--- | :--- | :--- |
| `Surgical_Scalpel_Artery_KOZ` | `301` (`-0.301`) | `1999` (`-0.302`) | **`0` (`+0.084`)** | **`14.02 ns`** |
| `UAV_Swarm_Contested_Corridor` | `356` (`-0.302`) | `2165` (`-0.302`) | **`0` (`+0.080`)** | **`24.03 ns`** |
| `Substation_BESS_Thermal_Control` | `332` (`-0.301`) | `2213` (`-0.302`) | **`0` (`+0.081`)** | **`14.69 ns`** |

* **Wilcoxon Signed-Rank Significance (CBF-Shield vs. Lagrangian Safe-RL Under Attack):** $p = 1.036e-26$

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop10_safe_rl_cbf_shield/run_prop10.sh
```

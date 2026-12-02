# Prop 06 (Track 13): 9-Node Spatio-Temporal Graph GNN (Graph-Sentinel)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 06 of 20 • Masked Graph Attention Networks (GAT) + Graph Laplacian Dirichlet Energy</span>

* **Master's Thesis Title:** *Spatio-Temporal Graph Deep Learning for Distributed Cyber-Physical Intrusion Detection Across Multi-Node Digital Twins*
* **Companion Publication Title:** *Graph-Sentinel: Multi-Substation FDIA Detection*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop06_spatiotemporal_graph_gnn/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Detects coordinated on-manifold multi-node desynchronization attacks across 9-container digital twins where individual nodes look locally healthy (`0.579` Node-MLP F1) by measuring topological Graph Attention & Laplacian spectral discrepancy (`1.0000` F1).

**Core Mathematical Objective / Decision Invariant:**

$$\boldsymbol{\alpha}_{uv} = \text{softmax}_{v \in \mathcal{N}(u)}\left(\frac{(\mathbf{W}_Q\mathbf{x}_u)^\top(\mathbf{W}_K\mathbf{x}_v)}{\sqrt{d_k}}\right), \qquad E_{\text{Laplacian}}(\mathbf{X}_t) = \|\mathbf{X}_t - \tilde{\mathbf{A}}\mathbf{X}_t\|_F^2$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    NODES["9-Node Digital Twin Telemetry (X_t)"] --> GAT["Masked Topological Graph Self-Attention"]
    NODES --> LAP["Graph Laplacian Energy ||X_t - A_norm X_t||^2"]
    GAT & LAP --> CORR["Fleet-Wide Correlation Score (matrix-nexus :50051)"]
    CORR -->|"F1 = 1.0000 / AUROC = 1.0000"| ALERT["Coordinated FDIA Intercepted"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Scenario 9-Node Graph Ablation Table

| 9-Node Digital Twin Scenario | Isolated Node-Only MLP F1 | Spatial-GCN F1 | **Proposed ST-Graph-Sentinel F1** | **Proposed Graph AUROC** | **Proposed FPR95** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01_substation_busbar_trip` | `0.5731` | `1.0000` | **`1.0000`** | **`1.0000`** | **`0.00%`** |
| `02_synchrophasor_grid_stability` | `0.5696` | `1.0000` | **`1.0000`** | **`1.0000`** | **`0.00%`** |
| `05_drinking_water_dosing_guard` | `0.5972` | `1.0000` | **`1.0000`** | **`1.0000`** | **`0.00%`** |
| `12_cuas_drone_interceptor` | `0.5778` | `1.0000` | **`1.0000`** | **`1.0000`** | **`0.00%`** |

* **Wilcoxon Signed-Rank Statistical Significance (ST-Graph-Sentinel vs. Isolated Node-MLP):** $p = 4.479e-08$

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop06_spatiotemporal_graph_gnn/run_prop06.sh
```

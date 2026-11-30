# Active Learning: Uncertainty Sampling ($0.40 - 0.60$)

In cyber-physical networks, training on redundant telemetry consumes compute resources without improving model accuracy. The `DatasetCurator` enforces **Uncertainty Sampling** to select the highest-entropy feature vectors.

---

## 1. Information Entropy Gating Formulation

Let $f(x; \theta) \in [0.0, 1.0]$ represent the model's predicted anomaly probability for flow $x$.

The binary classification entropy $\mathcal{H}(x)$ is maximized when the model is most uncertain ($f(x) \approx 0.50$):

$$\mathcal{H}(x) = -f(x)\log_2 f(x) - (1 - f(x))\log_2(1 - f(x))$$

```mermaid
flowchart TD
    S1["Entropy H(x)"]
    S2["1.00 .-."]
    S3["0.97 / \ Threshold H ≥ 0.971"]
    S4["0.50 / \"]
    S5["0.00 Prediction Score f(x)"]
    S6["0.00 0.40 0.50 0.60 1.00"]
    S7["[BENIGN] [UNCERTAIN BOUNDARY] [ATTACK]"]
    S8["Discard CURATE Discard"]
    S9["\ • / \ • \ / \"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
```

---

## 2. Ingestion Filter Rules

| Score Range | Classification Status | Curator Action | Rationale |
| :--- | :--- | :--- | :--- |
| **$[0.00, 0.40)$** | Confident Benign | **Discard** | Redundant normal baseline; adds no informational value. |
| **$[0.40, 0.60]$** | **Uncertain Boundary** | **Curate into Queue** | Model decision boundary is ambiguous; high information gain. |
| **$(0.60, 1.00]$** | Confident Anomaly | **Discard from Training** | Already detected and dropped by in-kernel eBPF filter. |


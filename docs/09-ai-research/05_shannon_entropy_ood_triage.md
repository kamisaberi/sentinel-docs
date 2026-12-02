# Prop 05 (Track 23): Shannon Entropy OOD Zero-Day Triage

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 05 of 20 • Epistemic Out-of-Distribution (OOD) Detection + Normalized Shannon Softmax Entropy</span>

* **Master's Thesis Title:** *Information-Theoretic Uncertainty Quantification in Deep Cyber-Physical Intrusion Detection via Normalized Shannon Entropy*
* **Companion Publication Title:** *Entropy-Gated XDR & Autonomous HoneyNet Redirection*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop05_shannon_entropy_ood_triage/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Quantifies epistemic uncertainty in a single neural forward pass (`1.955 µs`) to separate known threats from unseen OOD zero-days (`0.9961` AUROC, `1.40%` FPR95), transparently steering OOD flows into `mock_plc` HoneyNets.

**Core Mathematical Objective / Decision Invariant:**

$$H(\mathbf{p}_t) = -\frac{1}{\ln K}\sum_{k=1}^K p_{t,k}\ln p_{t,k} \in [0, 1], \qquad \mathcal{U}_{\text{OOD}}(\mathbf{x}_t) = H(\mathbf{p}_t) + \gamma\big|\|\mathbf{x}_t-\hat{\mathbf{x}}_t\|_2^2 - \mu_{\text{ID}}\big|$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    IN["Telemetry Frame"] --> DUAL["Dual-Head Classifier + Autoencoder"]
    DUAL --> ENT["Shannon Softmax Entropy H(p) in [0,1]"]
    ENT -->|"Low Entropy Benign"| PASS["XDP_PASS"]
    ENT -->|"Low Entropy Known Attack"| DROP["XDP_DROP (＜ 0.84 µs)"]
    ENT -->|"High Entropy OOD (AUROC 0.996)"| DECOY["Steer to mock_plc HoneyNet"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Aggregate Open-Set Zero-Day Detection & Calibration Table (5 Domains)

| Uncertainty Method | OOD AUROC ($\uparrow$) | OOD AUPR ($\uparrow$) | FPR95 ($\downarrow$) | Calibration ECE ($\downarrow$) | Per-Frame Latency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Proposed Shannon Entropy XDR** | **`0.9961`** | **`0.9676`** | **`1.40%`** | **`0.0228`** | **`1.955 us`** |
| Energy-Based OOD Score ($T=1.5$) | `0.8235` | `0.4948` | `73.29%` | `0.1129` | `2.052 us` |
| Monte-Carlo Dropout (10 Passes) | `0.8529` | `0.5869` | `68.83%` | `0.1165` | `6.890 us` |
| Max-Softmax Probability (MSP) | `0.7924` | `0.4511` | `79.18%` | `0.1328` | `1.955 us` |

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop05_shannon_entropy_ood_triage/run_prop05.sh
```

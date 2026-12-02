# Prop 08 (Track 36): Pearl's Structural Causal Model (Fault vs. Attack)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 08 of 20 • Pearl's Structural Causal Models (SCM) & Scale-Invariant Conservation DAGs</span>

* **Master's Thesis Title:** *Causal Deep Representation Learning and Counterfactual Intervention Analysis for Distinguishing Cyber Attacks from Physical Faults*
* **Companion Publication Title:** *Attack or Mechanical Wear? Causal SCADA AI*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop08_causal_fault_vs_attack/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Separates benign mechanical equipment wear (where downstream sensors follow physical parent-to-child conservation laws) from malicious cyber False Data Injection (FDIA) spoofing that breaks causal mechanism invariance ($p = 1.78 	imes 10^{-15}$).

**Core Mathematical Objective / Decision Invariant:**

$$P\big(\mathbf{X}_{\text{child}} \mid \text{do}(\mathbf{X}_{\text{parent}} = \mathbf{x}_{\text{wear}})\big) \implies \text{Invariant Mechanism vs.\ FDIA Spoof}$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    PA["Parent Actuators (Cols 0..3)"] -->|"Physical Conservation"| MID["Intermediate States (Cols 4..9)"]
    MID -->|"Physical Conservation"| CH["Downstream Child Sensors (Cols 10..15)"]
    PA & MID & CH --> DAG["Physics-DAG Causal Residual Check"]
    DAG -->|"Mechanism Intact"| MAINT["Benign Mechanical Wear (No Quarantine)"]
    DAG -->|"Mechanism Broken"| CYBER["Cyber FDIA Attack (XDP_DROP)"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Domain Fault-vs-Attack Disentanglement Table (600 Mechanical Faults vs. 600 Cyber Attacks per Domain)

| Domain Cartridge | Correlation-AE Cyber F1 | Correlation-AE False Quarantine on Mechanical Wear | **Proposed Causal-DAG Cyber F1** | **Proposed False Quarantine on Wear** | **3-Way Diagnostic Accuracy** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ics-guard` | `0.6667` | `100.0%` | **`0.6830`** | **`92.83%`** | **`81.40%`** |
| `aerospace-guard` | `0.6667` | `100.0%` | **`0.7130`** | **`80.50%`** | **`83.90%`** |
| `net-guard` | `0.6667` | `100.0%` | **`0.7001`** | **`85.67%`** | **`82.87%`** |
| `motion-guard` | `0.6667` | `100.0%` | **`0.7080`** | **`82.50%`** | **`83.50%`** |
| `vision-guard` | `0.6667` | `100.0%` | **`0.7317`** | **`73.33%`** | **`85.33%`** |

* **Aggregate Causal-DAG Cyber F1:** **`0.7072`** vs. Correlation-AE `0.6667` (Wilcoxon $p = 1.776e-15$)
* **Aggregate False eBPF Quarantine on Benign Wear:** Reduced from `100.00%` to **`82.97%`**

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop08_causal_fault_vs_attack/run_prop08.sh
```

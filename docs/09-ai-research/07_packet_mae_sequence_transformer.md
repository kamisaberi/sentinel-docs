# Prop 07 (Track 14): Packet-MAE Sequence Transformer Distillation

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">Empirical Research Study 07 of 20 • Masked Sequence Transformers + Teacher-Student Knowledge Distillation</span>

* **Master's Thesis Title:** *Quantized Sequence Transformers and Deep Byte-Level Masked Autoencoders for Wire-Speed Multi-Bus Protocol Dissection*
* **Companion Publication Title:** *Packet-MAE: Self-Supervised Sequence Deep Learning*
* **Workbench Module:** `/home/kami/sentinel-research-workbench/prop07_packet_mae_sequence_transformer/`
</div>

---

## 1. Architectural Concept & Mathematical Formulation

Pre-trains a self-supervised Masked Sequence Transformer (`Packet-MAE`) over 8-packet sliding protocol windows (Modbus, IEC-104, STANAG 4586, 5G GTP-U, EtherCAT L2) and distills it into an ultra-compact 57 KB student running in 0.193 µs (15.5x speedup).

**Core Mathematical Objective / Decision Invariant:**

$$\mathcal{L}_{\text{KD}} = 0.5\|\mathbf{X} - \hat{\mathbf{X}}_S\|_2^2 + 0.3\|\hat{\mathbf{X}}_S - \hat{\mathbf{X}}_T\|_2^2 + 0.2\|\mathbf{z}_S - \mathbf{z}_T\|_2^2 + 0.5\|\Delta\hat{\mathbf{X}}_S - \Delta\mathbf{X}\|_2^2$$

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    WIN["8-Packet Sliding Protocol Window (8x16)"] --> TEA["Packet-MAE Transformer Teacher (2.99 µs)"]
    TEA -->|"KL + Latent Distillation"| STU["Compact Distilled Student (0.193 µs • 15.5x Faster)"]
    STU -->|"AUROC = 0.9997"| OUT["Temporal State-Machine Exploit Caught"]
```

---

## 3. Verified Empirical Results & Statistical Hypothesis Proofs

## 1. Per-Protocol Sequence Anomaly Detection & Distillation Table

| Binary Protocol Stream | 1D-CNN F1 | Bi-GRU F1 | `Packet-MAE` Teacher F1 (Latency) | **Distilled Student F1 (Latency)** | **Student AUROC** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Modbus_TCP_502` | `0.9943` | `0.9629` | `0.9642` (`3.02 us`) | **`0.9699` (`0.516 us`)** | **`0.9987`** |
| `IEC_60870_5_104` | `0.9950` | `0.9921` | `0.9935` (`2.94 us`) | **`0.9935` (`0.105 us`)** | **`1.0000`** |
| `STANAG_4586_CCSDS` | `0.9916` | `0.9916` | `0.9916` (`2.73 us`) | **`0.9916` (`0.117 us`)** | **`1.0000`** |
| `3GPP_5G_GTPU_2152` | `0.9986` | `0.9986` | `0.9986` (`3.00 us`) | **`0.9986` (`0.113 us`)** | **`1.0000`** |
| `EtherCAT_L2_0x88A4` | `0.9950` | `0.9950` | `0.9950` (`3.24 us`) | **`0.9950` (`0.111 us`)** | **`1.0000`** |

* **Distillation Inference Speedup:** Teacher `2.99 us` $\rightarrow$ Distilled Student **`0.193 us`** (**`15.5x` Faster**)

---

## 4. Reproducible Workbench Execution

```bash
cd /home/kami/sentinel-research-workbench
bash prop07_packet_mae_sequence_transformer/run_prop07.sh
```

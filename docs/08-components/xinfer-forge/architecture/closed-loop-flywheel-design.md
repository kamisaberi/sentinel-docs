# The Closed-Loop Active Learning Flywheel

`xinfer-forge` operates as the central adaptation engine in an autonomous active learning flywheel. It connects edge inference appliances (`blackbox-sentinel`) and fleet orchestration hubs (`sentinel-nexus`) in a continuous improvement loop.

---

## 1. Flywheel Data Flow

```mermaid
flowchart TD
    S1["[ INDUSTRIAL NETWORK TRAFFIC ]"]
    S2["Ingress Slices (＜ 0.84 µs Mitigation)"]
    S3["Step 1: Edge Inference Execution (Tier 3: blackbox-sentinel) • Model network_threat_v1.onnx scores 32-dim flow vectors • Unambiguous thre..."]
    S4["Step 2: Telemetry Batch Curation (Tier 6: sentinel-nexus) • DatasetCurator.cpp isolates ambiguous flows (Edge Cases) • Emits: /var/lib/se..."]
    S5["Step 3: Continual Self-Supervised Adaptation (Tier 4: xinfer-forge) • 30% Stochastic Feature Masking (Tabular MAE) • InfoNCE Contrastive ..."]
    S6["Step 4: ONNX Opset 17 Compilation & Cryptographic Staging • Compiles candidate weights to network_threat_v2.onnx • Dispatches POST /api/v..."]
    S7["Step 5: Zero-Downtime Hot Reload across Edge Fleet • Edge nodes reload weights via POST /api/v1/control/reload-model • Newly adapted mode..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
```

---

## 2. Active Learning Uncertainty Boundary

Instead of retraining on millions of redundant, obvious flows, the flywheel isolates ambiguous traffic:

$$\text{Uncertainty Filter}(x) = \{ x \mid 0.40 \le f(x; \theta) \le 0.60 \}$$

This focuses training computations on edge cases and emerging environmental variations, reducing compute requirements by up to **$94\%$**.

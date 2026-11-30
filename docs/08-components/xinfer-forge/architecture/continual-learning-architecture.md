# Continual Learning Engine Architecture & Event Loop

`xinfer-forge` operates as a decoupled, background continual learning daemon (`forge-cli auto-cycle`). It monitors curated data streams emitted by edge appliances, fine-tunes deep neural representations in-place, and enforces safety boundaries before deploying candidate weights.

---

## 1. The Autonomous Adaptation Loop

```mermaid
flowchart TD
    S1["STAGE 1: DATASET DISCOVERY & VALIDATION • Watches: /var/lib/sentinel-nexus/forge_datasets/ • Validates CSV integrity and metadata schema ..."]
    S2["STAGE 2: SELF-SUPERVISED TRAINING RUN (MAE + InfoNCE) • Ingests 32-dim continuous flow vectors • Applies 30% stochastic feature masking •..."]
    S3["STAGE 3: IMMUTABLE GOLDEN ATTACKS REGRESSION GATE • Evaluates θ* against configs/safety/golden_attacks.yaml • Enforces zero-tolerance inv..."]
    S4["PURGE CIRCUIT TRIGGERED / STAGE 4: ONNX COMPILATION • • Delete candidate θ* / • PyTorch -＞ ONNX Opset 17 • • Raise critical alert / • Set..."]
    S5["STAGE 5: NEXUS REST STAGING & FLEET CANARY PROMOTION • Dispatches POST /api/v1/ota/stage to sentinel-nexus • Deploys: Shadow Mode -＞ 5% C..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Resource Isolation & Execution Boundaries

Training neural models on multi-purpose edge appliances can compete with real-time packet filtering if not constrained:

1. **Linux cgroup v2 Constraints:** `forge-cli` execution runs inside a dedicated slice (`sentinel-forge.slice`) capped at $50\%$ CPU quota and pinned to lower NUMA nodes.
2. **Scheduling Priority:** Runs under `SCHED_IDLE` or `nice +19`, ensuring in-kernel eBPF packet mitigation ($< 0.84\,\mu\text{s}$) and live inference routines take precedence over retraining loops.
3. **Dedicated Scratchpad RAM:** Training allocations are constrained to a fixed memory budget ($< 4.0\text{ GB}$), avoiding host swapping.


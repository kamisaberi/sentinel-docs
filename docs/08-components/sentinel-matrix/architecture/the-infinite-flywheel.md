# The Infinite Closed-Loop Adaptation Flywheel

`sentinel-matrix` acts as an automated sandbox to validate the closed-loop continual learning flywheel of the Aryorithm ecosystem. The entire lifecycle—from zero-day attack injection to in-kernel drop, uncertainty curation, self-supervised retraining, safety validation, and hot-reload—runs continuously without human intervention.

---

## 1. The 6-Step Flywheel Sequence

```mermaid
flowchart TD
    S1["[ STEP 1: TRAFFIC & EXPLOIT INJECTION ]"]
    S2["sentinel-traffic (.50) & sentinel-adversary (.99) blast ambient flows"]
    S3["interspersed with genuine Triton, Stuxnet, and Industroyer2 attacks."]
    S4["Wire Arrival on eth0 (10.240.0.101)"]
    S5["[ STEP 2: IN-KERNEL ACTIVE MITIGATION ]"]
    S6["sentinel-node-01 evaluates frames. Known threats dropped in ＜ 0.84 µs."]
    S7["Ambiguous/unseen flow patterns produce scores in uncertainty window [0.40 - 0.60]."]
    S8["Telemetry Streamed via gRPC Port 50051"]
    S9["[ STEP 3: NEXUS DATASET CURATION ]"]
    S10["sentinel-nexus (.10) DatasetCurator.cpp gathers 5,000 ambiguous flows."]
    S11["Flushes forge_dataset_＜ uuid＞ .csv to /shared/datasets/."]
    S12["Inotify Trigger (IN_CLOSE_WRITE)"]
    S13["[ STEP 4: FORGE CONTINUAL RETRAINING ]"]
    S14["sentinel-forge (.20) trains TabularMAE across 5 epochs (30% masking + InfoNCE)."]
    S15["Audits candidate weights against configs/safety/golden_attacks.yaml."]
    S16["Safety Verified (100% Pass) -＞ Compiles ONNX Opset 17"]
    S17["[ STEP 5: NEXUS REST STAGING & CANARY ENFORCEMENT ]"]
    S18["Forge stages network_threat_v2.onnx to Nexus REST API (POST /api/v1/ota/stage)."]
    S19["Nexus initiates staged rollout: SHADOW_MODE -＞ CANARY_5_PCT."]
    S20["Broadcast via Collective Defense Bus (＜ 50ms)"]
    S21["[ STEP 6: ZERO-DOWNTIME EDGE HOT-RELOAD ]"]
    S22["sentinel-node-01 through node-03 hot-reload weights via atomic pointer swap."]
    S23["The newly adapted model now flags previously ambiguous flows as clear threats!"]
    S24["TOTAL FLYWHEEL CYCLE DURATION: ~35 to 55 Seconds (Fully Autonomous)"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
    S9 --> S10
    S10 --> S11
    S11 --> S12
    S12 --> S13
    S13 --> S14
    S14 --> S15
    S15 --> S16
    S16 --> S17
    S17 --> S18
    S18 --> S19
    S19 --> S20
    S20 --> S21
    S21 --> S22
    S22 --> S23
    S23 --> S24
```

---

## 2. Invariant Validation

* **No Regression:** During Step 4, if candidate weights miss even a single historical attack, Forge's automated purge circuit deletes the weights, preserving edge fleet stability.
* **Zero Downtime:** Edge nodes never stop inspecting packets; the in-kernel eBPF filter continues evaluating traffic while user-space models hot-reload.


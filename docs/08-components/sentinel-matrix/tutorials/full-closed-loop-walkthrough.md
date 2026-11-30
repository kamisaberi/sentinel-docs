# End-to-End Walkthrough: Attack $\to$ Mitigation $\to$ Retrain $\to$ Hot-Reload

This tutorial demonstrates the complete closed-loop lifecycle of the Aryorithm ecosystem inside `sentinel-matrix`. Within **60 seconds**, an adversary launches a novel exploit, an edge appliance mitigates the attack in kernel space, Nexus curates training data, Forge retrains weights, and the edge fleet hot-reloads the updated model without packet loss.

---

## 1. Test Execution Sequence

```mermaid
flowchart TD
    S1["[ Step 1: Launch Grid & Open Terminal TUI ]"]
    S2["$ make up && make tui"]
    S3["[ Step 2: Trigger Zero-Day Attack from Adversary (.99) ]"]
    S4["$ make attack-modbus"]
    S5["＞ In-Kernel XDP Filter drops attack on Node 01 in 0.81 µs."]
    S6["＞ Threat score lies in uncertainty boundary (0.52)."]
    S7["[ Step 3: Nexus Dataset Curator Packages Batch ]"]
    S8["＞ Ingests boundary flow into forge_dataset_*.csv."]
    S9["＞ Writes to /shared/datasets/."]
    S10["[ Step 4: Forge Executes Continual Adaptation Loop ]"]
    S11["＞ forge_watcher.py detects batch via inotify."]
    S12["＞ Trains TabularMAE across 5 epochs (MAE + InfoNCE)."]
    S13["＞ Passes Golden Attacks Safety Gate (100% Score: 52/52)."]
    S14["＞ Compiles PyTorch -＞ network_threat_v2.onnx."]
    S15["[ Step 5: Nexus Promotes Model to Canary ]"]
    S16["＞ Stages model via POST /api/v1/ota/stage."]
    S17["＞ Node 01 executes in-memory atomic pointer swap (＜ 50ms)."]
    S18["[ Step 6: Parity Confirmation ]"]
    S19["＞ Re-launching the attack yields confidence score ＞ 0.95!"]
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
```

---

## 2. Step-by-Step Command Walkthrough

### Terminal 1: Launch Matrix & Open Dashboard
```bash
cd /opt/sentinel-matrix
make up
make tui
```

### Terminal 2: Trigger the Live Adversary Attack
```bash
make attack-modbus
```

### Observation in Terminal 1 (TUI Dashboard):
1. **Under 1 Millisecond:** `sentinel-node-01` increments its drop counter. The XAI panel renders the root-cause deviation (`MODBUS_REGISTER_SETPOINT_40001` delta: $+7{,}750\,\text{PSI}$).
2. **At 15 Seconds:** The bottom status bar indicates: `DatasetCurator: Packaged 5,000 samples to /shared/datasets/`.
3. **At 35 Seconds:** The TUI logs: `Forge: Candidate weights verified by Safety Gate (52/52). Compiled to ONNX Opset 17.`
4. **At 45 Seconds:** Nexus promotes the model: `OTA Canary: Node 01 hot-reloaded to network_threat_v2.onnx (0.00ms downtime).`


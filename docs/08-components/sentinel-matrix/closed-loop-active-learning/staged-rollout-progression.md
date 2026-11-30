# Validating Staged Model Evolution: Shadow to Fleet-Wide

Inside `sentinel-matrix`, researchers can validate the entire staged rollout progression using live container telemetry.

---

## 1. Rollout Progression Verification

```mermaid
flowchart TD
    S1["1. MODEL STAGED: network_threat_v2.onnx uploaded to Nexus (.10)"]
    S2["Status: STAGE_SHADOW_MODE"]
    S3["＞ All nodes (.101, .102, .103) evaluate v2 in parallel without active drops."]
    S4["＞ Verify: Zero divergence errors observed in TUI."]
    S5["make advance-canary"]
    S6["2. CANARY DEPLOYMENT: 5% Cohort Enforced"]
    S7["Status: STAGE_CANARY_5_PCT"]
    S8["＞ Consistent hash assigns sentinel-node-01 (.101) to active Canary cohort."]
    S9["＞ Node 01 enforces in-kernel drops using v2 weights (＜ 0.84 µs)."]
    S10["＞ Nodes 02 and 03 remain on verified v1 baseline."]
    S11["make promote-fleet"]
    S12["3. FLEET-WIDE PROMOTION: 100% Rollout"]
    S13["Status: STAGE_FLEET_WIDE"]
    S14["＞ Nexus broadcasts model promotion across Collective Defense Bus."]
    S15["＞ Nodes 02 and 03 execute in-memory hot-reload to v2 weights."]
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
```

---

## 2. Shell Command Recipe

Control the rollout using `nexus-ctl` inside the matrix mesh:

```bash
# Check current rollout state
docker exec -it sentinel-nexus nexus-ctl ota status

# Advance to Canary 5% enforcement
docker exec -it sentinel-nexus nexus-ctl ota advance

# Verify Node 01 is enforcing Canary
docker exec -it sentinel-node-01 sentinel --health | grep "Active Model"

# Promote fleet-wide
docker exec -it sentinel-nexus nexus-ctl ota advance --force
```


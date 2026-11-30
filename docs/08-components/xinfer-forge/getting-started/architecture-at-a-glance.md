# Architecture at a Glance

The diagram below maps the interaction between real-time network traffic ingestion, uncertainty-based active learning selection, self-supervised continual learning in `xinfer-forge`, and Canary deployment to the edge fleet.

---

```mermaid
flowchart TD
    S1["[ PHYSICAL NETWORK WIRE ]"]
    S2["Packets (＜ 0.84 µs Mitigation)"]
    S3["Tier 3: Blackbox-Sentinel Edge Appliance (sentinel daemon) • Protocol Dissectors decode Modbus / S7 / DNP3 • Inference Engine (network_th..."]
    S4["Tier 6: Sentinel-Nexus Hub (DatasetCurator.cpp) • Batches 5,000 high-uncertainty flows into: • /var/lib/sentinel-nexus/forge_datasets/for..."]
    S5["Tier 4: xinfer-forge Continual Learning Engine • 1. Self-Supervised Training Loop • • 30% Random Tabular Masking (MAE) • • InfoNCE Contra..."]
    S6["Production Fleet Appliances (Hot Reload via POST /api/v1/control/reload-model)"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
```


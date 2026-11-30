# TUI Split-Panel Screen Layout & Navigation

The terminal dashboard uses a three-panel split design optimized for standard $80 \times 24$ terminal windows while expanding dynamically on high-resolution widescreen consoles.

---

## 1. Screen Real Estate Partitioning

```mermaid
flowchart TD
    S1["Sentinel-Matrix Cyber-Range Grid Real-Time XAI Feature Deviations"]
    S2["Fleet SLA Median: 0.82µs (p99: 0.84)"]
    S3["NODE UUID IP STATUS DROPS Rank 1: MODBUS_REG_40001 (64.2%) • sentinel-node-01 .101 ONLINE 14,209 Observed: 9850 PSI • Base: 2100 • sentin..."]
    S1 --> S2
    S2 --> S3
```

---

## 2. Panel Functions

* **Left Upper (Appliance Registry):** Displays connected edge containers, IP mappings, real-time health badges, and total in-kernel drops.
* **Left Lower (MITRE Threat Feed):** Scrolling log of live attacks, detailing attack timestamp, technique ID, target node, and mitigation action (`XDP_DROP`).
* **Right Upper (XAI Explanations):** Renders the top-3 physical feature deviations for the most recent threat mitigation.
* **Right Lower (Fleet KPIs):** Real-time summary displaying active nodes, cumulative fleet drops, and microsecond SLA compliance.


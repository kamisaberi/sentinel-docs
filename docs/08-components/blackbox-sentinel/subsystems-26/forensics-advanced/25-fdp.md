# Subsystem 25: Financial Transaction Graph Anomaly Analyzer (`25_fdp`)

`25_fdp` inspects high-frequency financial protocol streams (e.g., **ISO 20022 XML, FIX Protocol, and SWIFT MT messages**) over internal banking networks, identifying automated account draining, front-running attacks, and transaction graph anomalies.

---

## 1. Graph Analysis Pipeline

```mermaid
flowchart TD
    S1["[ Ingress Transaction Stream: ISO 20022 / FIX 4.4 ]"]
    S2["Zero-Copy XML/Tag-Value Parser"]
    S3["Entity Transaction Directed Graph • Nodes: Accounts, Routing Numbers, Originating Terminals • Edges: Transaction Amounts, Currencies, Lat..."]
    S4["Heuristic Rules: • • Rapid Multi-Hop Smurfing (＜ 50ms account hops) • • Sudden High-Volume Egress Outside Operational Baselines • Anomaly..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

---

## 2. Performance SLA

* **Parsing Latency:** $< 18\,\mu\text{s}$ per FIX 4.4 transaction frame.
* **Memory Safety:** Operates on pre-allocated graph nodes, discarding completed transaction branches after verification.


```mermaid
flowchart TD
    S1["Incoming Packet / Sensor Telemetry"]
    S2["TIER 1: DETERMINISTIC C++20 REFLEX GATE (＜ 120 ns — Zero AI Overhead) • Executed by: • • `ccsds-guard/src/pipeline/guard_engine.cpp` • • ..."]
    S3["TIER 2: NEURAL ONNX INFERENCE ENGINE (~15 µs to 95 µs — Deep AI Detection) • Executed by: • • `xinfer-essential/src/core/engine.cpp` (Loa..."]
    S1 --> S2
    S2 --> S3
```
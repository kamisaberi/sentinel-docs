# The Unidirectional Processing Pipeline

To maintain high throughput ($> 1{,}250{,}000\text{ EPS}$) and avoid thread synchronization deadlocks, `blackbox-sentinel` processes all network data through a **five-stage unidirectional pipeline**. Packets flow strictly forward from physical ingress to kernel mitigation.

---

## 1. Five-Stage Execution Flow

```mermaid
flowchart TD
    S1["[ PHYSICAL INGRESS: 10GbE Fiber / SPAN Port / TAP ]"]
    S2["STAGE 1: INGRESS HARVESTING"]
    S3["Native AF_XDP Zero-Copy Ingestion or Raw Promiscuous Sniff • Zero copy into pre-allocated UMEM / Circular Ring Chunks • STAGE 2: PROTOCOL..."]
    S4["Protocol Dissector Plugins (Modbus, S7, DNP3, DICOM, etc.) • Extracts APDU fields, registers, and timing deltas • Normalizes metrics into..."]
    S5["xinfer::InferenceEngine (Tier 1 Acceleration) • Heterogeneous Execution (OpenVINO NPU / TensorRT / CPU) • Calculates Reconstruction Loss ..."]
    S6["blackbox::XdpManager::block_ip() (Tier 2 eBPF Fast Path) • If Score ＞ Threshold: Inserts IPv4 into blocked_ip_map • Subsequent frames dro..."]
    S7["Telemetry Dispatch & SIEM Storage • Local In-Memory SIEM Indexer (01_siem_core) • Web Command Center (Port 8443 Real-Time SVG Graphs) • N..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
```

---

## 2. Pipelining Invariants

* **No Backwards Signaling:** A downstream subsystem never blocks an upstream ingestion worker. Telemetry logging and forensic PCAP writes operate asynchronously.
* **Deterministic Forward Hand-off:** Memory pointers are passed across pipeline stages using `std::span` and move-constructed event handles, ensuring zero heap reallocation between ingress and egress.


# High-Throughput Apache Kafka Producer (`libsentinel_plugin_kafka.so`)

The Kafka Producer streams raw telemetry and threat detection events directly into enterprise Apache Kafka, Redpanda, or AWS MSK clusters at rates exceeding **$1{,}000{,}000\text{ events/sec}$**. It uses native C++ producer handles, zero-copy buffer handoffs, and SASL_SSL authentication.

---

## 1. Kafka Producer Pipeline

```mermaid
flowchart TD
    S1["[ In-Memory Ring Buffer Event ]"]
    S2["Zero-Copy JSON / Protobuf Serializer"]
    S3["libsentinel_plugin_kafka.so (Librdkafka C++ Core) • Partition Routing via Source IP Hash • Memory Pinned Message Batching (LINGER_MS: 5ms..."]
    S4["Enterprise Kafka Cluster Topics: • • sentinel.threats.mitigated (High Priority) • • sentinel.telemetry.flows (Volumetric Flow Stream) • •..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

---

## 2. Invariants

* **Non-Blocking Delivery:** The network mitigation fast path writes to a local thread queue; if Kafka brokers become unreachable, local tail-drop prevents thread stalls.
* **Compression Support:** Native LZ4 and Zstandard (`zstd`) compression supported directly within the producer.


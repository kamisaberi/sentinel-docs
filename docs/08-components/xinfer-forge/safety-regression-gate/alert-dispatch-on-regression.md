# Alert Dispatch on Regression: CISO Escalation Protocol

A failure at the safety gate is treated as a suspected **Adversarial Data Poisoning Attack** rather than an ordinary training error. When the purge circuit fires, `xinfer-forge` dispatches high-priority incident notifications to the central fleet hub (`sentinel-nexus`).

---

## 1. Incident Escalation Sequence

```mermaid
flowchart TD
    S1["[ Purge Circuit Fired in xinfer-forge ]"]
    S2["Dispatches HTTP POST /api/v1/alerts/poisoning"]
    S3["Sentinel-Nexus Fleet Command (Port 50051 / 9443)"]
    S4["Web Console / SIEM Forward • Red Banner / (CEF / LEEF)"]
    S5["[ Enterprise Security Operations Center (CISO Escalation) ]"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Poisoning Alert Payload (`PoisoningIncident.json`)

```json
{
  "event_type": "ADVERSARIAL_POISONING_ATTEMPT",
  "appliance_id": "edge-substation-alpha",
  "timestamp_ns": 1791172800184000000,
  "failed_corpus_vectors": [
    {
      "attack_id": "ICS-T0855-INDUSTROYER2",
      "observed_mse": 0.0412,
      "required_threshold": 0.0820,
      "severity": "CRITICAL"
    }
  ],
  "mitigation_action": "CANDIDATE_WEIGHTS_PURGED",
  "batch_origin": "/var/lib/sentinel-nexus/forge_datasets/forge_dataset_8f1c.csv",
  "active_model_retained": "network_threat_v1.onnx"
}
```

The source CSV dataset that produced the poisoned weights is moved to `/var/lib/sentinel-nexus/quarantine/` for forensic review by threat intelligence analysts.


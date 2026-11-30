# Remote CISO Administrative Commands (`GET /api/v1/commands/pending`)

For enterprise CISOs managing hundreds of remote facilities, the cloud portal (`app.aryorithm.com`) allows authorized administrators to issue high-priority operational commands that local Nexus instances retrieve during polling sweeps.

---

## 1. Command Execution Flow

```mermaid
flowchart TD
    S1["Corporate CISO executes Emergency Canary Rollback on Web Dashboard"]
    S2["Queued in Cloud Backend: /commands/pending"]
    S3["Local SaaSConnector polls /commands/pending every 2 seconds • Command Decrypted & Signature Verified"]
    S4["SaaSConnector::execute_remote_command() • • EMERGENCY_MODEL_ROLLBACK: Aborts active Canary fleet-wide • • GLOBAL_IP_PURGE : Clears false-..."]
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

---

## 2. Cryptographic Command Signing

To prevent rogue server takeovers from compromising edge plants:
* All administrative commands dispatched by the cloud portal are **digitally signed with the corporate CISO’s offline administrative key**.
* `sentinel-nexus` validates the command signature against pre-enrolled public keys in `/etc/sentinel-nexus/certs/admin_authority.crt` before executing rollbacks or policy changes.


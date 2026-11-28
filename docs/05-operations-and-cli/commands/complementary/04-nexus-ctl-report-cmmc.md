# Command: `nexus-ctl report cmmc`

## 1. Description & Architectural Duty
`nexus-ctl report cmmc` queries the live `sentinel-nexus` C2 REST plane (`:9443`) to generate a structured **CMMC 2.0 Level 2 / NIST SP 800-171** compliance evidence report in JSON format, auditing `AC.L2-3.1.1` (Node Identity), `IA.L2-3.5.1` (TPM 2.0 Hardware Attestation), `SI.L2-3.14.1` (Sub-Millisecond Mitigation SLA), and `SC.L2-3.13.1` (Active eBPF/XDP Boundary Protection).

* **Architectural Tier:** Tier 4 — Sovereign Fleet C2 (`sentinel-nexus`)
* **Underlying Binary:** `/usr/local/bin/nexus-ctl`
* **Umbrella Equivalent:** `aryo report cmmc`

---

## 2. Command Syntax & Instructions
```bash
nexus-ctl report cmmc
# Via aryo umbrella:
aryo report cmmc
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `report cmmc` | Yes | Requests and prints live CMMC 2.0 / NIST SP 800-171 compliance findings JSON from `sentinel-nexus`. |

---

## 4. Practical Examples

### Example 1: Export Live CMMC 2.0 Compliance Findings
```bash
nexus-ctl report cmmc
```
**Verified Empirical Output (HTTP 200 from live `matrix-nexus`):**
```json
{
  "framework": "CMMC 2.0 Level 2 / NIST SP 800-171",
  "findings": [
    { "control_id": "AC.L2-3.1.1", "passed": false, "evidence": "Unidentified nodes detected without valid hardware UUID." },
    { "control_id": "IA.L2-3.5.1", "passed": true,  "evidence": "0 of 0 nodes hardware-attested with TPM 2.0." },
    { "control_id": "SI.L2-3.14.1", "passed": true, "evidence": "Peak recorded edge mitigation latency: 0.000000 us (Limit: 1000.0 us)." },
    { "control_id": "SC.L2-3.13.1", "passed": true, "evidence": "Active kernel filtering enforced; 0 hostile packets dropped at driver ring." }
  ]
}
```

---

## 5. Real-World Operational Scenario
**Defense Industrial Base (DIB) Regulatory Audit (`05_drinking_water_dosing_guard`):** Generates machine-readable compliance evidence artifacts directly from live fleet C2 telemetry for CMMC 2.0 Level 2 assessors.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/complementary/02_nexus_ctl_report_cmmc.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/complementary/02_nexus_ctl_report_cmmc.sh --verbose
```

# Command: `sentinel-artifact pcap pack`

## 1. Description & Architectural Duty
`sentinel-artifact pcap pack` cryptographically signs and seals a raw network capture (`.pcap`) alongside its JSON metadata manifest into a tamper-evident **`.spcap` container** (magic `0x5043415053504B47` / `"SPKGPAP"`). It computes a 64-byte **Ed25519** signature over `SHA-256(Manifest) || SHA-256(PCAP)` to preserve forensic chain-of-custody for malware and OT captures.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact` (distinct from `sentinel-ctl pcap pack`, which generates companion JSON manifests without binary `.spcap` sealing)

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact pcap pack <priv_key.pem> <manifest.json> <in.pcap> <out.spcap>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<priv_key.pem>` | Yes | Ed25519 private signing key in PEM format. |
| `<manifest.json>` | Yes | JSON metadata file describing protocol, category, and attack classification. |
| `<in.pcap>` | Yes | Raw source PCAP v2.4 capture file. |
| `<out.spcap>` | Yes | Output path for the cryptographically sealed `.spcap` container. |

---

## 4. Practical Examples

### Example 1: Seal a Modbus Attack PCAP into `.spcap`
```bash
sentinel-artifact pcap pack dev_private.pem water_manifest.json water_capture.pcap water_sealed.spcap
```
**Verified Empirical Output:**
```text
[+] Certified and sealed PCAP capture into: water_sealed.spcap
    SHA-256: acc530668c8bc60b...
```

### Example 2: Seal and Publish Certified Capture to Hub
```bash
sentinel-artifact pcap pack ~/.sentinel/pki/certs/developer_private.pem \
  manifest.json industroyer2.pcap industroyer2.spcap && \
  aryo publish industroyer2.spcap
```

---

## 5. Real-World Operational Scenario
**Forensic Evidence Chain-of-Custody (`05_drinking_water_dosing_guard`):** After capturing an OT intrusion trace on a substation span port, incident responders seal the PCAP with an Ed25519 key so investigators and insurers can prove zero packet tampering.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/13_pcap_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/13_pcap_pack.sh --verbose
```

# Command: `sentinel-artifact publish`

## 1. Description & Architectural Duty
`sentinel-artifact publish` is the **Universal 6-Asset Cloud Registry Publisher**. It automatically detects asset type from file extension (`.spkg`, `.onnx`/`.engine`/`.rknn`, `.slab`, `.pcap`/`.spcap`, `.tar.gz`/`.tgz`, `.blueprint`), loads credentials from SSFS `Config/credentials.json` (unless `--token` is passed), ingests companion manifests (`<file>.manifest.json` or `manifest.json`) or synthesizes schema-compliant defaults, signs the artifact bytes with the SSFS developer Ed25519 private key, and uploads via multipart `POST` to `/api/v1/hub/publish` (or `/api/v1/hub/blueprints/publish` for `.blueprint`).

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo publish <file> [--token <KEY>]` or `aryo blueprint publish <file.blueprint>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact publish <file> [--token <API_KEY>] [--hub-url <URL>]
# Via aryo umbrella:
aryo publish <file> [--token <API_KEY>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file>` | Yes | Path to the artifact file to publish. Fails immediately (exit `1`) if file does not exist. |
| `--token <API_KEY>` | Optional | Explicit Bearer API key. Auto-loaded from SSFS `credentials.json` when omitted. |
| `--hub-url <URL>` | Optional | Override Hub backend URL (default: `credentials.json` `hub_url` or `https://backend.aryorithm.com`). |

---

## 4. Practical Examples

### Example 1: Publish a Sealed `.spkg` Package Using Saved Credentials
```bash
aryo publish water_pack_rule/water_pack_rule.spkg
```

### Example 2: Publish an INT8 ONNX Model to a Local Staging Hub
```bash
sentinel-ctl model pack water_ae_int8.onnx --domain SCADA_ICS
sentinel-artifact publish water_ae_int8.onnx --hub-url http://localhost:8000
```

### Example 3: Missing File Safety Guard Verification
```bash
sentinel-artifact publish /tmp/__missing__.spkg --token dummy
```
**Verified Empirical Output (Exit 1):**
```text
[-] Error: Artifact file to publish not found: /tmp/__missing__.spkg
```

---

## 5. Real-World Operational Scenario
**Centralized Enterprise Artifact Distribution:** Security engineering teams publish signed `.spkg` rules, calibrated `.onnx` autoencoders, `.slab` baselines, and `.blueprint` site profiles to a private or public Aryorithm Hub so edge appliances pull them via `aryo <type> pull <slug>`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/15_publish_guard.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/15_publish_guard.sh --verbose
```

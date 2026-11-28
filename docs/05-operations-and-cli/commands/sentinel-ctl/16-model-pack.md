# Command: `sentinel-ctl model pack`

## 1. Description & Architectural Duty
`sentinel-ctl model pack` inspects an ONNX neural model file, automatically detects `INT8` vs. `FP32` quantization from its filename (unless overridden via `--precision`), attaches the enrolled 64-character hex `author_public_key`, and writes Hub-compliant companion manifests (`manifest.json` and `<model.onnx>.manifest.json`) ready for `aryo publish`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo model pack <model.onnx> [--precision INT8|FP32] [--domain <d>]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl model pack <model.onnx> [--precision INT8|FP32] [--domain <domain>]
# Via aryo umbrella:
aryo model pack <model.onnx> [--precision INT8|FP32] [--domain <domain>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<model.onnx>` | Yes | Path to the compiled ONNX neural weights file. |
| `--precision <INT8\|FP32>` | Optional | Quantization format override (auto-detects `INT8` if filename contains `int8`/`INT8`; otherwise defaults to `FP32`). |
| `--domain <name>` | Optional | Target operational domain (defaults to `SCADA_ICS`). |

---

## 4. Practical Examples

### Example 1: Pack an INT8 Autoencoder Model for SCADA ICS
```bash
sentinel-ctl model pack water_ae_int8.onnx --domain SCADA_ICS
```
**Verified Empirical Output:**
```text
Model Path   : water_ae_int8.onnx (31 bytes)
Format       : ONNX
Precision    : INT8
Domain       : SCADA_ICS
Author Key   : d9af7532a37ea3c9...
[+] Successfully generated model companion manifest!
    ├── Primary Manifest: manifest.json
    └── Ready to publish: aryo publish water_ae_int8.onnx
```

### Example 2: Pack and Publish Immediately to Hub
```bash
aryo model pack detector_int8.onnx --precision INT8 --domain POWER_GRID && \
  aryo publish detector_int8.onnx
```

---

## 5. Real-World Operational Scenario
**Post-Quantization Model Vault Preparation:** After `xinfer-forge quantize` produces a sub-20 µs INT8 ONNX model, ML engineers run `sentinel-ctl model pack` to stamp compliance and author identity manifests prior to Hub publication.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/16_model_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/16_model_pack.sh --verbose
```

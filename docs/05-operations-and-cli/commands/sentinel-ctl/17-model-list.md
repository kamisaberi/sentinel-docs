# Command: `sentinel-ctl model list`

## 1. Description & Architectural Duty
`sentinel-ctl model list` enumerates all neural ONNX models cached in the local SSFS downloads store (`<cache_root>/models`) alongside any actively staged `.onnx` models in the runtime `models/` directory, reporting exact byte footprints.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo model list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl model list
# Via aryo umbrella:
aryo model list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `model list` | Yes | Lists all locally cached and staged `.onnx` neural weight files. |

---

## 4. Practical Examples

### Example 1: List Cached & Staged Neural Models
```bash
sentinel-ctl model list
```
**Verified Empirical Output:**
```text
================================================================================
        LOCAL ASSET REPOSITORY: models
================================================================================
Cached in /home/kami/.sentinel/artifacts/downloads/models:
  • resnet18-v1-7.onnx                   (46820737 bytes)
  • densenet-12.onnx                     (32726877 bytes)
  • mobilenetv2-7.onnx                   (14246826 bytes)
  • squeezenet1.1-7.onnx                 (4956208 bytes)
  • tinyyolov2-8.onnx                    (63480982 bytes)
================================================================================
```

---

## 5. Real-World Operational Scenario
**Edge Storage & Model Inventory Audit:** Confirms which calibrated INT8/FP32 ONNX weights are available locally on an air-gapped appliance prior to executing `sentinel-ctl launch`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/17_model_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/17_model_list.sh --verbose
```

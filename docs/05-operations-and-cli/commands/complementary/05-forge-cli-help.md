# Command: `forge-cli --help`

## 1. Description & Architectural Duty
`forge-cli` is the Tier-1 **xInfer Forge Continual Learning & Asymmetric GPU Offloading CLI**. It orchestrates Tabular MAE + InfoNCE adaptation cycles (`run`), Post-Training Quantization to INT8 QDQ ONNX (`quantize`), and SLAB-backed continual fine-tuning (`finetune`) gated by the Golden Attack safety regression verifier.

* **Architectural Tier:** Tier 1 — Continual Learning (`xinfer-forge`)
* **Underlying Binary:** `/usr/local/bin/forge-cli` (`python3 -m forge.cli`)
* **Umbrella Equivalent:** `aryo forge <run|quantize|finetune> [options]`

---

## 2. Command Syntax & Instructions
```bash
forge-cli --help
# Subcommands:
forge-cli run [--remote] [--endpoint <url>]
forge-cli quantize --model <in.onnx> --output <out_int8.onnx>
forge-cli finetune --base-model <m.onnx> --dataset <d.slab> --output <out.onnx> [--remote]
```

---

## 3. Arguments & Options
| Subcommand | Required | Description |
| :--- | :---: | :--- |
| `run` | Optional | Executes a full continual adaptation & Golden Attack regression cycle (local CPU or `--remote` GPU cluster). |
| `quantize` | Optional | Converts an FP32 ONNX model into a sub-20 µs INT8 QDQ ONNX model. |
| `finetune` | Optional | Fine-tunes an existing neural model on newly harvested binary `.slab` telemetry. |

---

## 4. Practical Examples

### Example 1: Inspect `forge-cli` Subcommands
```bash
forge-cli --help
```
**Verified Empirical Output:**
```text
usage: python3 -m forge.cli [-h] {run,quantize,finetune} ...

xInfer Forge CLI - Continual Learning & Remote GPU Offloading

positional arguments:
  {run,quantize,finetune}
    run                 Execute an adaptation and fine-tuning cycle
    quantize            Execute Post-Training Quantization (PTQ) to INT8 ONNX
    finetune            Fine-tune a pre-trained model on newly captured SLAB telemetry
```

---

## 5. Real-World Operational Scenario
**Zero-Catastrophic-Forgetting Edge Adaptation:** Retrains site-specific ONNX autoencoders when seasonal plant loads shift, enforcing INT8 quantization and Golden Attack safety verification before canary OTA rollout.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/complementary/03_forge_cli_help.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/complementary/03_forge_cli_help.sh --verbose
```

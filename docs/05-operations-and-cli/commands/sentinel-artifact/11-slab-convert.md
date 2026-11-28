# Command: `sentinel-artifact slab convert`

## 1. Description & Architectural Duty
`sentinel-artifact slab convert` transforms tabular numeric CSV telemetry into the **Zero-Copy Big-Endian Binary SLAB Protocol (`0x534C4142`)** format consumed by `xinfer-forge`, `sentinel-lab`, and `sentinel-ctl slab stream`. It automatically skips non-numeric CSV header rows, extracts the trailing column (`dim + 1`) as a binary ground-truth label (`0` = Benign, `1` = Attack), encodes 16-byte `SlabRecordHeader` + Big-Endian Float32 features, and auto-generates Hub companion manifests (`manifest.json` and `<out.slab>.manifest.json`).

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo slab convert <in.csv> <out.slab> <dim>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact slab convert <in.csv> <out.slab> <dim>
# Via aryo umbrella:
aryo slab convert <in.csv> <out.slab> <dim>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<in.csv>` | Yes | Input CSV file containing numeric feature columns (optional header row and optional trailing ground-truth column). |
| `<out.slab>` | Yes | Output binary `.slab` file path. |
| `<dim>` | Yes | Expected Float32 tensor dimensionality (e.g., `4`, `32`, `64`). Pads with `0.0f` or truncates to exact `<dim>`. |

---

## 4. Practical Examples

### Example 1: Convert 4-Dimensional Water Telemetry CSV to SLAB
```bash
printf 'flow,pressure,ph,chlorine,label\n1.20,4.50,7.10,0.80,0\n9.90,9.80,12.50,8.40,1\n' > water_telemetry.csv
sentinel-artifact slab convert water_telemetry.csv water_telemetry.slab 4
```
**Verified Empirical Output:**
```text
[*] Converting water_telemetry.csv -> water_telemetry.slab (Dim: 4)...
[SUCCESS] Converted 2 records into SLAB binary dataset: water_telemetry.slab (64 bytes)
[+] Generated dataset manifest: manifest.json
```

### Example 2: Convert 32-Dimensional SCADA Telemetry for Continual Learning (`forge-cli`)
```bash
aryo slab convert substation_32d.csv substation_32d.slab 32
aryo slab verify substation_32d.slab
```

---

## 5. Real-World Operational Scenario
**Zero-Copy Continual Learning Pipeline (`xinfer-forge`):** Prepares raw plant historian CSV exports into aligned binary SLAB datasets so `xinfer-forge` can retrain INT8 autoencoder models at 65,000+ EPS without CSV parsing overhead.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/11_slab_convert.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/11_slab_convert.sh --verbose
```

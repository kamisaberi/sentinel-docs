# Command: `sentinel-artifact slab verify`

## 1. Description & Architectural Duty
`sentinel-artifact slab verify` walks every binary record inside a `.slab` dataset, asserting the Big-Endian `0x534C4142` (`"SLAB"`) magic header on every frame, validating exact tensor byte stride (`tensor_dim * 4`), and reporting total verified record count, feature dimensionality, and total byte size.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo slab verify <file.slab>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact slab verify <file.slab>
# Via aryo umbrella:
aryo slab verify <file.slab>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file.slab>` | Yes | Path to the binary `.slab` dataset to validate. |

---

## 4. Practical Examples

### Example 1: Verify a 4-Dimensional Binary SLAB Dataset
```bash
sentinel-artifact slab verify water_telemetry.slab
```
**Verified Empirical Output:**
```text
[VERIFIED] SLAB binary dataset is VALID!
    ├── Records Count : 2
    ├── Feature Dim   : 4-dimensional
    └── Total Size    : 64 bytes
```

### Example 2: Validate Before Publishing to Hub
```bash
aryo slab verify substation_32d.slab && aryo publish substation_32d.slab
```

---

## 5. Real-World Operational Scenario
**Training Data Integrity Gate:** Ensures that binary SLAB telemetry files transferred from remote substations are uncorrupted and dimensionally consistent prior to ingesting them into `xinfer-forge` continual learning runs.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/12_slab_verify.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/12_slab_verify.sh --verbose
```

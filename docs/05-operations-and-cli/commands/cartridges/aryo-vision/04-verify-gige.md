# Command: `aryo vision verify-gige`

## 1. Description & Architectural Duty
`aryo vision verify-gige` validates **GigE Vision Control Protocol (GVCP, `UDP :3956`) unauthorized `WRITEREG_CMD` blocking** inside `vision-guard`. It proves that adversaries cannot alter exposure, gain, ROI, or trigger registers on high-speed 200 FPS industrial inspection cameras to blind defect-sorting lines.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`
* **Standard:** AIA GigE Vision 2.0 GVCP (`UDP :3956`)

---

## 2. Command Syntax & Instructions
```bash
aryo vision verify-gige
# Direct binary invocation:
aryo-vision verify-gige
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-gige` | Yes | Evaluates an unauthorized GigE Vision GVCP `WRITEREG` packet and confirms deterministic rejection. |

---

## 4. Practical Examples

### Example 1: Standard GigE Vision Write-Lock Verification
```bash
aryo vision verify-gige
```
**Verified Empirical Output:**
```text
[aryo-vision] GigE WRITEREG Result: REJECT_GIGE_UNAUTHORIZED_WRITE
```

### Example 2: Verify Against Live 200 FPS Conveyor Micro-Defect Sorter Twin
```bash
aryo scenario up 37_conveyor_micro_defect_sorter
aryo vision verify-gige
aryo scenario down 37_conveyor_micro_defect_sorter
```

### Example 3: Pair with Lab GigE Defect Harness
```bash
aryo vision verify-gige && aryo lab vision-gige-defect
```

---

## 5. Real-World Operational Scenario
**High-Speed Pharmaceutical / Semiconductor Optical Inspection (`37_conveyor_micro_defect_sorter`):** Enforces hardware register write-locks on 200 FPS GigE Vision line-scan cameras so attackers cannot silently blind optical quality assurance by zeroing camera exposure registers.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/04_verify_gige.sh`
* **Backed Live Scenario:** `37_conveyor_micro_defect_sorter`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/04_verify_gige.sh --verbose
```

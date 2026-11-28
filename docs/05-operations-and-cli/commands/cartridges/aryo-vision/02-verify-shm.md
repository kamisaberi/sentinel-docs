# Command: `aryo vision verify-shm`

## 1. Description & Architectural Duty
`aryo vision verify-shm` validates **HIPAA RAM-Only Zero-Retention (`VIS1`, Bus C `/dev/shm` `ShmRing`) privacy and frame-freeze enforcement** inside `vision-guard`. It proves that any process or rule attempting to flush patient video frames to persistent storage or freeze a stale optical feed is deterministically rejected with **0 bytes written to disk**.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`
* **Compliance Invariant:** HIPAA Privacy Rule / GDPR Zero-Retention (`$0.00` Cloud Egress)

---

## 2. Command Syntax & Instructions
```bash
aryo vision verify-shm
# Direct binary invocation:
aryo-vision verify-shm
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-shm` | Yes | Evaluates a RAM-only privacy retention violation against the `VIS1` ShmRing gate and verifies rejection. |

---

## 4. Practical Examples

### Example 1: Standard HIPAA RAM-Only Verification
```bash
aryo vision verify-shm
```
**Verified Empirical Output:**
```text
[aryo-vision] HIPAA RAM-Only Violation: REJECT_VISION_PRIVACY_RETENTION_VIOLATION
```

### Example 2: Verify Against Live HIPAA Patient Fall Twin
```bash
aryo scenario up 38_hipaa_patient_fall_eye
aryo vision verify-shm
aryo scenario down 38_hipaa_patient_fall_eye
```

### Example 3: Pair with Lab Vision Privacy Harness
```bash
aryo vision verify-shm && aryo lab vision-shm-privacy
```

---

## 5. Real-World Operational Scenario
**Hospital ICU Patient-Fall Detection (`38_hipaa_patient_fall_eye`):** Guarantees that 3D Time-of-Flight (ToF) patient monitoring runs exclusively inside volatile RAM (`VIS1`), blocking any compromised container or operator script from recording raw patient imagery to disk.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/02_verify_shm.sh`
* **Backed Live Scenario:** `38_hipaa_patient_fall_eye`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/02_verify_shm.sh --verbose
```

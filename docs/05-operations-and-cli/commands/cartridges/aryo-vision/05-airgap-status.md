# Command: `aryo vision airgap-status`

## 1. Description & Architectural Duty
`aryo vision airgap-status` inspects the real-time state of the **Vision Privacy Air-Gap Latch** inside `vision-guard`, reporting whether an unauthorized retention, optical laser blinding, or egress violation has latched camera pipeline isolation.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`

---

## 2. Command Syntax & Instructions
```bash
aryo vision airgap-status
# Direct binary invocation:
aryo-vision airgap-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `airgap-status` | Yes | Displays whether the `vision-guard` privacy air-gap latch is tripped (`YES` / `NO`). |

---

## 4. Practical Examples

### Example 1: Inspect Nominal Privacy Air-Gap State
```bash
aryo vision airgap-status
```
**Verified Empirical Output:**
```text
[aryo-vision] Privacy Air-Gap Tripped: NO
```

### Example 2: Automated Privacy Readiness Gate
```bash
aryo vision airgap-status | grep -q "NO" && echo "[OK] Privacy Air-Gap Nominal"
```

---

## 5. Real-World Operational Scenario
**HIPAA Compliance Shift Verification (`38_hipaa_patient_fall_eye`):** Hospital IT security teams confirm that no privacy-retention circuit breakers have tripped across ICU camera appliances.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/05_airgap_status.sh`
* **Backed Live Scenario:** `38_hipaa_patient_fall_eye`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/05_airgap_status.sh --verbose
```

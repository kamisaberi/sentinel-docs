# Command: `aryo vision verify-rtsp`

## 1. Description & Architectural Duty
`aryo vision verify-rtsp` validates **air-gapped 4K RTSP (`TCP/UDP :554` / `:8554`) and ONVIF stream-hijack blocking** inside `vision-guard`. It proves that unauthorized `TEARDOWN`, stream redirection, or PTZ camera hijacking frames targeting physical security cameras are deterministically rejected.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`
* **Protocols:** RFC 2326 (RTSP), ONVIF Profile S/T

---

## 2. Command Syntax & Instructions
```bash
aryo vision verify-rtsp
# Direct binary invocation:
aryo-vision verify-rtsp
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-rtsp` | Yes | Injects a crafted RTSP stream-hijack / teardown frame and verifies deterministic blocking. |

---

## 4. Practical Examples

### Example 1: Standard RTSP Stream Hijack Check
```bash
aryo vision verify-rtsp
```
**Verified Empirical Output:**
```text
[aryo-vision] RTSP Hijack Result: REJECT_RTSP_STREAM_HIJACK
```

### Example 2: Verify Against Live Air-Gapped Weapon Breach Guard Twin
```bash
aryo scenario up 36_airgapped_weapon_breach_guard
aryo vision verify-rtsp
aryo scenario down 36_airgapped_weapon_breach_guard
```

### Example 3: Pair with Lab RTSP Hijack Harness
```bash
aryo vision verify-rtsp && aryo lab vision-rtsp-hijack
```

---

## 5. Real-World Operational Scenario
**Perimeter Security & Concealed Weapon Detection (`36_airgapped_weapon_breach_guard`):** Stops adversaries on a facility camera VLAN from injecting forged RTSP `TEARDOWN` or replay-loop redirection commands to blind 4K perimeter surveillance feeds.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/03_verify_rtsp.sh`
* **Backed Live Scenario:** `36_airgapped_weapon_breach_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/03_verify_rtsp.sh --verbose
```

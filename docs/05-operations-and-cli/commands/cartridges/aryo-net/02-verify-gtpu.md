# Command: `aryo net verify-gtpu`

## 1. Description & Architectural Duty
`aryo net verify-gtpu` validates **3GPP 5G N3 GTP-U (`UDP :2152`) URLLC vs. eMBB network slice isolation** inside `net-guard`. It proves that an adversary on a consumer/corporate eMBB slice attempting to hop into an industrial URLLC slice targeting OT PLC ports is deterministically dropped.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`
* **Standard:** 3GPP TS 29.281 (GTP-U) & TS 23.501 (S-NSSAI Network Slicing)

---

## 2. Command Syntax & Instructions
```bash
aryo net verify-gtpu
# Direct binary invocation:
aryo-net verify-gtpu
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-gtpu` | Yes | Evaluates a synthetic eMBB-to-URLLC GTP-U slice-hopping frame and verifies deterministic rejection. |

---

## 4. Practical Examples

### Example 1: Standard GTP-U Slice-Hopping Verification
```bash
aryo net verify-gtpu
```
**Verified Empirical Output:**
```text
[aryo-net] eMBB Slice-Hopping Result: REJECT_GTPU_SLICE_HOPPING
```

### Example 2: Verify Against Live 5G UPF Slicing Governor Twin
```bash
aryo scenario up 21_5g_upf_slicing_governor
aryo net verify-gtpu
aryo scenario down 21_5g_upf_slicing_governor
```

### Example 3: Pair with Lab 5G GTP-U Slice Harness
```bash
aryo net verify-gtpu && aryo lab net-5g-gtpu-slice
```

---

## 5. Real-World Operational Scenario
**Private 5G Smart Factory Isolation (`21_5g_upf_slicing_governor`):** Guarantees cryptographic/deterministic air-gapping between high-bandwidth camera/tablet eMBB traffic and mission-critical URLLC PLC control loops traversing the same 5G User Plane Function (UPF).

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/02_verify_gtpu.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/02_verify_gtpu.sh --verbose
```

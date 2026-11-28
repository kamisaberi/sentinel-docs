# Command: `aryo net airgap-status`

## 1. Description & Architectural Duty
`aryo net airgap-status` inspects the real-time state of the **5G Slice & Wire Air-Gap Latch** inside `net-guard`, confirming whether severe cross-slice or pre-trade risk violations have triggered hard interface isolation.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`

---

## 2. Command Syntax & Instructions
```bash
aryo net airgap-status
# Direct binary invocation:
aryo-net airgap-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `airgap-status` | Yes | Displays whether the `net-guard` slice air-gap latch is currently tripped (`YES` / `NO`). |

---

## 4. Practical Examples

### Example 1: Inspect Nominal Slice Air-Gap State
```bash
aryo net airgap-status
```
**Verified Empirical Output:**
```text
[aryo-net] Slice Air-Gap Tripped: NO
```

### Example 2: Automated Pre-Market Readiness Check
```bash
aryo net airgap-status | grep -q "NO" && echo "[OK] Network Slice Air-Gap Nominal"
```

---

## 5. Real-World Operational Scenario
**5G UPF & FinTech Operations Health Audit (`21_5g_upf_slicing_governor`):** Confirms that no emergency slice-isolation circuit breakers remain latched before resuming production URLLC or trading sessions.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/07_airgap_status.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/07_airgap_status.sh --verbose
```

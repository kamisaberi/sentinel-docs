# Command: `aryo net verify-itch`

## 1. Description & Architectural Duty
`aryo net verify-itch` validates **NASDAQ ITCH 5.0 ultra-low-latency pre-trade risk collar enforcement** inside `net-guard`. It proves that runaway algorithmic "fat-finger" orders (e.g., 500,000-share bursts exceeding configured notional/quantity limits) are deterministically dropped in sub-20 ns before reaching exchange matching engines.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`
* **Target Protocol:** NASDAQ TotalView-ITCH 5.0 / CME MDP 3.0 SBE

---

## 2. Command Syntax & Instructions
```bash
aryo net verify-itch
# Direct binary invocation:
aryo-net verify-itch
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-itch` | Yes | Injects a 500,000-share fat-finger ITCH order frame and verifies deterministic drop. |

---

## 4. Practical Examples

### Example 1: Standard ITCH Pre-Trade Risk Collar Check
```bash
aryo net verify-itch
```
**Verified Empirical Output:**
```text
[aryo-net] ITCH Fat-Finger (500k shares): REJECT_ITCH_FAT_FINGER_QTY
```

### Example 2: Verify Against Live FinTech Pre-Trade Firewall Twin
```bash
aryo scenario up 24_fintech_pretrade_risk_firewall
aryo net verify-itch
aryo scenario down 24_fintech_pretrade_risk_firewall
```

### Example 3: Pair with Lab ITCH Pre-Trade Harness
```bash
aryo net verify-itch && aryo lab net-itch-pretrade
```

---

## 5. Real-World Operational Scenario
**High-Frequency Trading (HFT) Co-Location Risk Firewall (`24_fintech_pretrade_risk_firewall`):** Protects proprietary trading desks and prime brokers against Knight Capital–class algorithmic order storms while adding negligible wire-speed latency.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/04_verify_itch.sh`
* **Backed Live Scenario:** `24_fintech_pretrade_risk_firewall`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/04_verify_itch.sh --verbose
```

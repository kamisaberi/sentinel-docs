# Command: `aryo net verify-oran`

## 1. Description & Architectural Duty
`aryo net verify-oran` validates **O-RAN Near-RT RIC E2AP (`SCTP :36422`) rogue xApp control blocking** inside `net-guard`. It verifies that unauthorized or compromised third-party xApps attempting to push destructive RAN handover or radio-resource control overrides to E2 Nodes are deterministically blocked.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`
* **Standard:** O-RAN Alliance WG3 E2AP v3.0

---

## 2. Command Syntax & Instructions
```bash
aryo net verify-oran
# Direct binary invocation:
aryo-net verify-oran
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-oran` | Yes | Evaluates a rogue xApp E2AP RICcontrolRequest payload and confirms deterministic rejection. |

---

## 4. Practical Examples

### Example 1: Standard O-RAN E2AP Rogue xApp Check
```bash
aryo net verify-oran
```
**Verified Empirical Output:**
```text
[aryo-net] O-RAN Rogue xApp Control: REJECT_ORAN_ROGUE_XAPP_CONTROL
```

### Example 2: Verify Against Live O-RAN Near-RT RIC Twin
```bash
aryo scenario up 22_oran_near_rt_ric_governor
aryo net verify-oran
aryo scenario down 22_oran_near_rt_ric_governor
```

### Example 3: Pair with Lab O-RAN E2 Harness
```bash
aryo net verify-oran && aryo lab net-oran-e2-wasm
```

---

## 5. Real-World Operational Scenario
**5G Open-RAN Telecom Core Defense (`22_oran_near_rt_ric_governor`):** Sandboxes multi-vendor xApps running inside a Near-RT RIC so a compromised xApp cannot issue unauthorized cell-shutdown or mass-handover E2AP control commands.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/05_verify_oran.sh`
* **Backed Live Scenario:** `22_oran_near_rt_ric_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/05_verify_oran.sh --verbose
```

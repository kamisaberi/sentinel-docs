# Command: `aryo net verify-goose`

## 1. Description & Architectural Duty
`aryo net verify-goose` validates **Non-IP Layer-2 IEC 61850 GOOSE (EtherType `0x88B8`) `stNum` / `sqNum` anti-spoofing** inside `net-guard`. It feeds both a nominal GOOSE status frame and a spoofed state-number (`stNum`) replay/injection frame directly into the Tier-1 L2 dissector to prove deterministic rejection without requiring an IP stack.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`
* **Standard:** IEC 61850-8-1 GOOSE (`EtherType 0x88B8`, Bus A `AF_PACKET`)

---

## 2. Command Syntax & Instructions
```bash
aryo net verify-goose
# Direct binary invocation:
aryo-net verify-goose
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-goose` | Yes | Evaluates nominal vs. spoofed `stNum` IEC 61850 GOOSE Layer-2 frames. |

---

## 4. Practical Examples

### Example 1: Standard Non-IP L2 GOOSE Verification
```bash
aryo net verify-goose
```
**Verified Empirical Output:**
```text
[aryo-net] GOOSE Nominal: PASS | Spoofed stNum: REJECT_GOOSE_SPOOFED_STNUM
```

### Example 2: Verify Against Live Substation Busbar Twin
```bash
aryo scenario up 01_substation_busbar_trip
aryo net verify-goose
aryo scenario down 01_substation_busbar_trip
```

### Example 3: Pair with Lab GOOSE Anti-Spoof Harness
```bash
aryo net verify-goose && aryo lab net-goose-l2-trip
```

---

## 5. Real-World Operational Scenario
**Digital Substation Process-Bus Protection (`01_substation_busbar_trip`):** Stops adversaries on a substation VLAN from injecting forged Layer-2 GOOSE frames with incremented `stNum` counters to falsely trip protection IEDs within the 4 ms IEC 61850 timing envelope.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/03_verify_goose.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/03_verify_goose.sh --verbose
```

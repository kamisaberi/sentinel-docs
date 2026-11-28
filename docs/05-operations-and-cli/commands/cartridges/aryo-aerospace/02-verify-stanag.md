# Command: `aryo aerospace verify-stanag`

## 1. Description & Architectural Duty
`aryo aerospace verify-stanag` validates deterministic **NATO STANAG 4586 Data Link Interface (DLI)** telecommand framing, waypoint bounds, and kinematic anti-spoofing inside `ccsds-guard`. It confirms that valid UAV mission commands pass verification while malformed or spoofed telecommands are rejected in constant time.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`
* **Standard:** NATO STANAG 4586 (Standard Interfaces of UAV Control System)

---

## 2. Command Syntax & Instructions
```bash
aryo aerospace verify-stanag
# Direct binary invocation:
aryo-aerospace verify-stanag
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-stanag` | Yes | Executes deterministic NATO STANAG 4586 DLI telecommand validation and reports latency. |

---

## 4. Practical Examples

### Example 1: Standard STANAG 4586 Verification
```bash
aryo aerospace verify-stanag
```
**Verified Empirical Output:**
```text
[aryo-aerospace] NATO STANAG 4586 Frame Result: PASS
[aryo-aerospace] Latency: 4942.89 ns
```

### Example 2: Verify Against Live NATO STANAG 4586 Twin
```bash
aryo scenario up 16_nato_stanag_4586_filter
aryo aerospace verify-stanag
aryo scenario down 16_nato_stanag_4586_filter
```

### Example 3: Pair with Lab Anti-Replay Harness
```bash
aryo aerospace verify-stanag && aryo lab uav-replay-blast
```

---

## 5. Real-World Operational Scenario
**Tactical UAV Waypoint & Kinematic Gate (`16_nato_stanag_4586_filter`):** Protects autonomous unmanned aerial vehicles from RF command-injection and GPS waypoint hijacking by verifying every STANAG 4586 DLI telecommand frame before it reaches the flight controller.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/02_verify_stanag.sh`
* **Backed Live Scenario:** `16_nato_stanag_4586_filter`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/02_verify_stanag.sh --verbose
```

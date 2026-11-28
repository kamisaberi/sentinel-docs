# Command: `aryo motion verify-can`

## 1. Description & Architectural Duty
`aryo motion verify-can` validates **SocketCAN / CAN-FD (`AF_CAN` Bus B) steering-angle and torque override blocking** inside `motion-guard`. It proves that unauthorized bus-injected steering or air-brake override frames targeting heavy autonomous vehicles are deterministically dropped.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`
* **Standards:** ISO 11898-1 (CAN-FD), SAE J1939 / CANopen

---

## 2. Command Syntax & Instructions
```bash
aryo motion verify-can
# Direct binary invocation:
aryo-motion verify-can
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-can` | Yes | Feeds a spoofed CAN-FD steering actuator override frame into the Tier-1 gate and confirms rejection. |

---

## 4. Practical Examples

### Example 1: Standard CAN-FD Steering Override Check
```bash
aryo motion verify-can
```
**Verified Empirical Output:**
```text
[aryo-motion] CAN-FD Steer Override: REJECT_CAN_ACTUATOR_OVERRIDE
```

### Example 2: Verify Against Live Underground Mining CAN-FD Twin
```bash
aryo scenario up 34_mining_canfd_steering_governor
aryo motion verify-can
aryo scenario down 34_mining_canfd_steering_governor
```

### Example 3: Pair with Lab CAN-FD Override Harness
```bash
aryo motion verify-can && aryo lab motion-canfd-override
```

---

## 5. Real-World Operational Scenario
**Autonomous Underground Mining Haul Truck (`34_mining_canfd_steering_governor`):** Blocks compromised telemetry dongles from injecting abrupt 68° steering-wheel override frames onto the CAN-FD vehicle bus at haulage speed.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/03_verify_can.sh`
* **Backed Live Scenario:** `34_mining_canfd_steering_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/03_verify_can.sh --verbose
```

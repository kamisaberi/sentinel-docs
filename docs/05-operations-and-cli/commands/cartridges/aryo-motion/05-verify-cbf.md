# Command: `aryo motion verify-cbf`

## 1. Description & Architectural Duty
`aryo motion verify-cbf` validates the **Nagumo Control Barrier Function (CBF) kinematic & 3D Keep-Out-Zone forward-invariance gate** inside `motion-guard` (`surgical_tsn.hpp`). It proves that robotic trajectories attempting to breach mathematical safety boundaries (such as a 3D artery keep-out zone or joint-limit envelope) are deterministically clamped or rejected.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`
* **Mathematical Foundation:** Nagumo / Ames Control Barrier Functions (`h(x) >= 0`)

---

## 2. Command Syntax & Instructions
```bash
aryo motion verify-cbf
# Direct binary invocation:
aryo-motion verify-cbf
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-cbf` | Yes | Evaluates a boundary-violating kinematic state against the Nagumo CBF barrier and confirms rejection. |

---

## 4. Practical Examples

### Example 1: Standard Nagumo CBF Boundary Verification
```bash
aryo motion verify-cbf
```
**Verified Empirical Output:**
```text
[aryo-motion] Nagumo CBF Violation: REJECT_CBF_BOUNDARY_BREACH
```

### Example 2: Verify Against Live Surgical Robotics TSN Twin
```bash
aryo scenario up 30_surgical_boundary_motion_clamp
aryo motion verify-cbf
aryo scenario down 30_surgical_boundary_motion_clamp
```

### Example 3: Pair with Lab Motion CBF Clamp Harness
```bash
aryo motion verify-cbf && aryo lab motion-cbf-clamp
```

---

## 5. Real-World Operational Scenario
**Tele-Operated Surgical Robotics Keep-Out-Zone Enforcement (`30_surgical_boundary_motion_clamp`):** Guarantees that network jitter (`IEEE 802.1Qbv` TSN) or spoofed kinematics cannot drive a surgical end-effector across a pre-registered 3D anatomical artery keep-out boundary.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/05_verify_cbf.sh`
* **Backed Live Scenario:** `30_surgical_boundary_motion_clamp`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/05_verify_cbf.sh --verbose
```

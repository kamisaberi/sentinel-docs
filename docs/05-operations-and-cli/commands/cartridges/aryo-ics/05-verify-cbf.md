# Command: `aryo ics verify-cbf`

## 1. Description & Architectural Duty
`aryo ics verify-cbf` evaluates the **Nagumo Control Barrier Function (CBF) physical thermal safety invariance gate** built into `ics-guard`. Using a continuous-time plant ODE model, it verifies that actuation trajectories remain inside the forward-invariant safe thermal set ($h(x) \ge 0$), preventing physical equipment destruction even if network credentials are compromised.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`
* **Mathematical Foundation:** Nagumo / Ames Control Barrier Functions + RK4 Plant ODE

---

## 2. Command Syntax & Instructions
```bash
aryo ics verify-cbf
# Direct binary invocation:
aryo-ics verify-cbf
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-cbf` | Yes | Evaluates the Nagumo CBF thermal safety invariance check against nominal and boundary states. |

---

## 4. Practical Examples

### Example 1: Standard Nagumo CBF Thermal Invariance Check
```bash
aryo ics verify-cbf
```
**Verified Empirical Output:**
```text
[aryo-ics] Nagumo CBF Invariance (85C): PASS
```

### Example 2: Verify Against Live Battery Energy Storage Thermal Runaway Twin
```bash
aryo scenario up 03_bess_thermal_runaway
aryo ics verify-cbf
aryo scenario down 03_bess_thermal_runaway
```

### Example 3: Combine with Full Scientific Lab CBF Verification
```bash
aryo ics verify-cbf && aryo lab cbf
```

---

## 5. Real-World Operational Scenario
**Grid-Scale BESS Thermal Runaway Prevention (`03_bess_thermal_runaway`):** Validates that cooling-pump shutdown or overcharge commands attempting to drive lithium-ion battery racks beyond their safe thermal envelope are mathematically intercepted by the Nagumo CBF safety barrier.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/05_verify_cbf.sh`
* **Backed Live Scenario:** `03_bess_thermal_runaway`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/05_verify_cbf.sh --verbose
```

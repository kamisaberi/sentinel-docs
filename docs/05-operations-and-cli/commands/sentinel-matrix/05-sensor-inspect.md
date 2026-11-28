# Command: `sensor_ctl.py inspect`

## 1. Description & Architectural Duty
`sensor_ctl.py inspect` loads a specific industrial sensor profile YAML from `/home/kami/sentinel-matrix/catalogs/sensors/` (supporting exact IDs or partial substring matching) and prints its vendor, category, wire protocol, default port, physics ODE engine, baseline value, noise sigma, Modbus holding register map, and available live chaos/fault injection hook actions.

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/sensor_ctl.py`
* **Umbrella Equivalent:** `aryo sensor inspect <sensor_id>`

---

## 2. Command Syntax & Instructions
```bash
python3 /home/kami/sentinel-matrix/tools/sensor_ctl.py inspect <sensor_id>
# Via aryo umbrella:
aryo sensor inspect <sensor_id>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<sensor_id>` | Yes | Exact sensor slug or partial substring (e.g., `s052`, `s150_brake_pedal_simulator_stroke_sensor`). |

---

## 4. Practical Examples

### Example 1: Inspect an Automotive Kinematic Sensor Profile
```bash
aryo sensor inspect s150_brake_pedal_simulator_stroke_sensor
```
**Verified Empirical Output:**
```text
================================================================================
        SENSOR INSPECTION: s150_brake_pedal_simulator_stroke_sensor (Profile)
================================================================================
Vendor          : None (Category: AUTOMOTIVE)
Wire Protocol   : MODBUS_TCP (Default Port: :15150)
Physics Engine  : kinematic_encoder
Baseline Value  : 0.0 (Noise Sigma: 0.02)

[Modbus Holding Registers]:
  • Register 40451  -> s150_brake_pedal_simulator_stroke_sensor_pv (float32, Unit: deg)
  • Register 40453  -> s150_brake_pedal_simulator_stroke_sensor_status (uint16, Unit: bitmask)

[Available Chaos/Fault Injection Hooks]:
  • Trigger: s150_brake_pedal_simulator_stroke_sensor_fault Action: step_increase
================================================================================
```

### Example 2: Inspect Water-Hammer Pressure Sensor (`s052`)
```bash
aryo sensor inspect s052
```

---

## 5. Real-World Operational Scenario
**Fault Injection & Register Mapping Preparation:** Reveals the exact Modbus holding register addresses (`40451`, `40453`) and valid fault action names (`step_increase`) required before invoking `aryo sensor fault <sensor_id> <action> <value>`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/05_sensor_inspect.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/05_sensor_inspect.sh --verbose
```

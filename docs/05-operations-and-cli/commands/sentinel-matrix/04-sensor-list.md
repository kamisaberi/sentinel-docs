# Command: `sensor_ctl.py list`

## 1. Description & Architectural Duty
`sensor_ctl.py list` parses the industrial telemetry YAML catalog (`/home/kami/sentinel-matrix/catalogs/sensors/`), sorts all cataloged industrial sensor profiles numerically (`#001`–`#570`), applies optional category, domain, search, and limit filters, and renders a 120-column table displaying each sensor's ID, name, category, default Modbus port, hardware interface, and physics ODE engine.

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/sensor_ctl.py`
* **Umbrella Equivalent:** `aryo sensor list [--category <C>] [--search <Q>] [--domain <ID>] [--limit <N>]`

---

## 2. Command Syntax & Instructions
```bash
python3 /home/kami/sentinel-matrix/tools/sensor_ctl.py list [--category <C>] [--search <Q>] [--domain <ID>] [--limit <N>]
# Via aryo umbrella:
aryo sensor list [--category <C>] [--search <Q>] [--limit <N>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--category <C>` | Optional | Case-insensitive category filter (e.g., `PRESSURE`, `KINEMATIC`, `AVIONICS`, `CHEMICAL`, `MICROARCH`). |
| `--search <Q>` | Optional | Substring match across sensor name, slug, and interface fields. |
| `--domain <ID>` | Optional | Numeric domain identifier filter. |
| `--limit <N>` | Optional | Caps the number of rendered rows. |

---

## 4. Practical Examples

### Example 1: Search for Pressure Sensors (Top 10)
```bash
aryo sensor list --search pressure --limit 10
```
**Verified Empirical Output:**
```text
========================================================================================================================
                       ARYORITHM MASTER SENSOR CATALOG (570 INDUSTRIAL TELEMETRY ARCHETYPES)
========================================================================================================================
ID     SENSOR NAME                                  CATEGORY       PORT     INTERFACE                  PHYSICS ENGINE
------------------------------------------------------------------------------------------------------------------------
#052   High-Frequency Piezoresistive Pressure Sen   PRESSURE       :15052   4-20mA / Modbus (10 kHz)   fluid_pressure_ode
#054   Subsea Annular Pressure Buildup (APB) Sens   PRESSURE       :15054   Subsea MUX Umbilical Pro   fluid_pressure_ode
[+] Displaying 10 of 537 cataloged sensors | Filters: aryo sensor list [--category <c>] [--search <q>]
```

### Example 2: List Microarchitectural Silicon PMU Sensors
```bash
aryo sensor list --category MICROARCH --limit 5
```

---

## 5. Real-World Operational Scenario
**Chaos Engineering Target Discovery (`05_drinking_water_dosing_guard`):** Before injecting physical water-hammer or thermal faults into a running digital twin, engineers search the sensor catalog to locate the exact sensor ID, Modbus port, and physics engine.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/04_sensor_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/04_sensor_list.sh --verbose
```

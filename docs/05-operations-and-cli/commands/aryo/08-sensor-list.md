# Command: `aryo sensor list`

## 1. Description & Architectural Duty
`aryo sensor list` delegates directly to `/home/kami/sentinel-matrix/tools/sensor_ctl.py list`, rendering the numerically sorted 120-column catalog of **537+ industrial physical sensor profiles** with their Modbus ports, hardware interfaces, and ODE physics kernels.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 3 (`sentinel-matrix/tools/sensor_ctl.py`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo sensor list [--category <C>] [--search <Q>] [--domain <ID>] [--limit <N>]
```

---

## 3. Arguments & Options
| Flag | Required | Description |
| :--- | :---: | :--- |
| `--category <C>` | Optional | Filters by sensor category (e.g., `MICROARCH`, `PRESSURE`, `AVIONICS`, `CHEMICAL`). |
| `--search <Q>` | Optional | Substring search across sensor name, slug, and interface. |
| `--domain <ID>` | Optional | Numeric domain ID filter. |
| `--limit <N>` | Optional | Limits output rows. |

---

## 4. Practical Examples

### Example 1: Display Top 5 Industrial & Microarchitectural Sensors
```bash
aryo sensor list --limit 5
```
**Verified Empirical Output:**
```text
ID     SENSOR NAME                                  CATEGORY       PORT     INTERFACE                  PHYSICS ENGINE
------------------------------------------------------------------------------------------------------------------------
#001   Instructions Per Cycle (IPC) Monitor         MICROARCH      :15001   Linux PMU (`perf_event_o   pmu_microarch
#002   Last-Level Cache (LLC) Miss Rate Sensor      MICROARCH      :15002   Hardware PMU Counter       pmu_microarch
#003   Branch Misprediction Rate Sensor             MICROARCH      :15003   Hardware PMU Counter       pmu_microarch
#004   DRAM Bank Activation / Rowhammer Sensor      MICROARCH      :15004   Memory Controller PMU /    pmu_microarch
#005   Bus Lock / Split-Lock Cycle Counter          MICROARCH      :15005   MSR (`IA32_BUS_LOCK_DETE   pmu_microarch
[+] Displaying 5 of 537 cataloged sensors
```

---

## 5. Real-World Operational Scenario
**Physical-Layer Fault Planning:** Enables research engineers to rapidly locate microarchitectural PMU, fluid-pressure, or avionics sensor profiles from the unified `aryo` interface.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/06_sensor_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/06_sensor_list.sh --verbose
```

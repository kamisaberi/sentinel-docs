# Command: `aryo lab --help`

## 1. Description & Architectural Duty
`aryo lab --help` displays the complete **14-Dimensional Scientific Research Testbed (`sentinel-lab`)** catalog, enumerating the C++20 `sentinel_lab` daemon, all **23 built-in scientific harnesses** (RK4 ODE HIL co-simulation, Lyapunov/CBF verification, FDIA causality deception, PQC MTU profiling, SCADA differential fuzzing, sensor/RF/fluid/grid/chemical audits), and **28 dynamically discovered cartridge research harnesses** scanned via `discover_lab_harnesses()`.

* **Architectural Tier:** Tier 4 (`aryo`) -> Tier 3 (`sentinel-lab` & Cartridge Harnesses)
* **Underlying Binary:** `/usr/local/bin/aryo` (`print_help_lab()` + `discover_lab_harnesses()`)

---

## 2. Command Syntax & Instructions
```bash
aryo lab --help
# Short alias:
aryo lab
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `lab --help` | Yes | Lists all core C++20/Python research harnesses and dynamically discovered cartridge harnesses. |

---

## 4. Practical Examples

### Example 1: Enumerate All Scientific Research & Cartridge Harnesses
```bash
aryo lab --help
```
**Verified Empirical Output (Excerpt — 28 Dynamic Harnesses Discovered):**
```text
DYNAMICALLY DISCOVERED SYSTEM HARNESSES:
  • ics-iec104-trip         Autonomous dynamic research harness (ics_iec104_trip.py)
  • uav-gps-spoof           Autonomous dynamic research harness (uav-gps-spoof.py)
  • net-5g-gtpu-slice       Autonomous dynamic research harness (net-5g-gtpu-slice.py)
  • motion-ethercat-surge   Autonomous dynamic research harness (motion_ethercat_surge.py)
  • vision-shm-privacy      Autonomous dynamic research harness (vision-shm-privacy.py)
```

### Example 2: Execute a Discovered Cartridge Harness
```bash
aryo lab ics-iec104-trip
aryo lab net-pqc-handshake
```

---

## 5. Real-World Operational Scenario
**Academic & Scientific Benchmark Discovery (`Sentinel-Bench v2`):** Provides researchers with a single authoritative index of every reproducible CERN/Zenodo evaluation harness installed across the local ecosystem.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/07_lab_help.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/07_lab_help.sh --verbose
```

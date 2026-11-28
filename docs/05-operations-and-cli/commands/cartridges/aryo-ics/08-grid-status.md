# Command: `aryo ics grid-status`

## 1. Description & Architectural Duty
`aryo ics grid-status` inspects the live Docker container status, health checks, exposed OT/C2 ports, and attached bridge networks of the active ICS digital twin mesh (`production_master_grid` or any running `matrix-*` ICS scenario).

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ics-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`

---

## 2. Command Syntax & Instructions
```bash
aryo ics grid-status
# Direct binary invocation:
aryo-ics grid-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `grid-status` | Yes | Queries Docker for active `matrix-*` containers and formats `NAMES`, `STATUS`, `PORTS`, and `NETWORKS`. |

---

## 4. Practical Examples

### Example 1: Inspect Active Substation Containers
```bash
aryo ics grid-status
```
**Verified Empirical Output (while `01_substation_busbar_trip` is live):**
```text
NAMES                                        STATUS                    PORTS
matrix-edge-01-01_substation_busbar_trip     Up 10 seconds
matrix-nexus                                 Up 15 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
matrix-device-01-01_substation_busbar_trip   Up 15 seconds             0.0.0.0:15701->502/tcp
```

### Example 2: Verify `matrix-nexus` Health Before Running Attack Replays
```bash
aryo ics grid-status | grep -q "(healthy)" && echo "[OK] Nexus Ready"
```

---

## 5. Real-World Operational Scenario
**Live Cyber-Range Operations Check:** Before launching Modbus/IEC-104 attack traffic or demonstrating live telemetry to customers on `:9443`, operators run `aryo ics grid-status` to confirm all PLC decoys, edge Sentinel nodes, and `matrix-nexus` are healthy.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/08_grid_status.sh`
* **Backed Live Scenario:** `01_substation_busbar_trip`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/08_grid_status.sh --verbose
```

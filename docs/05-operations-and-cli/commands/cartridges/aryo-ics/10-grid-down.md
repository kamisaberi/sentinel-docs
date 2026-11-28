# Command: `aryo ics grid-down`

## 1. Description & Architectural Duty
`aryo ics grid-down` cleanly dismantles the running **Production Master Grid (`production_master_grid`)** Docker Compose project, stops and removes all 16 containers (`--remove-orphans`), deletes the isolated bridge network (`matrix_production_master_grid_sentinel-grid-net`), and purges its temporary SSFS workspace directory.

* **Architectural Tier:** Tier 2 (`ics-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`

---

## 2. Command Syntax & Instructions
```bash
aryo ics grid-down
# Direct binary invocation:
aryo-ics grid-down
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `grid-down` | Yes | Dismantles `matrix_production_master_grid`, releasing ports `:50051`, `:9443`, `:9444`, and `:15501+`. |

---

## 4. Practical Examples

### Example 1: Teardown Active Production Master Grid
```bash
aryo ics grid-down
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_production_master_grid...
[+] Scenario 'production_master_grid' dismantled successfully.
[aryo-ics] Tearing down Production Master Grid Simulation Mesh...
```

### Example 2: Confirm Zero Residual Containers After Teardown
```bash
aryo ics grid-down && aryo ics grid-status
```

---

## 5. Real-World Operational Scenario
**Clean Environment Reset Between Scenarios:** Because every digital twin binds `matrix-nexus` to host ports `9443`, `9444`, and `50051`, operators run `aryo ics grid-down` after finishing an ICS demonstration to free all ports before launching an aerospace, 5G, robotics, or vision scenario.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/10_grid_down.sh`
* **Backed Live Scenario:** `production_master_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/10_grid_down.sh --verbose
```

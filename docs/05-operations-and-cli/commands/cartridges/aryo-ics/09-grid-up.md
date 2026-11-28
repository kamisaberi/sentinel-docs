# Command: `aryo ics grid-up`

## 1. Description & Architectural Duty
`aryo ics grid-up` compiles and launches the full **16-container Production Master Grid digital twin** (`production_master_grid` on `10.240.0.0/24`) via `sentinel-matrix`'s SSFS-connected `scenario_engine.py`. The mesh includes `matrix-nexus`, `matrix-mock-plc`, three edge Sentinel nodes (`substation-01`, `hospital-02`, `refinery-03`), four physical sensor containers, three apparatus simulators, `matrix-forge`, `matrix-traffic-gen`, `matrix-monitor`, and `matrix-adversary`.

* **Architectural Tier:** Tier 2 (`ics-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-ics`

---

## 2. Command Syntax & Instructions
```bash
aryo ics grid-up
# Direct binary invocation:
aryo-ics grid-up
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `grid-up` | Yes | Launches the complete `production_master_grid` Docker Compose topology in detached mode (`-d`). |

---

## 4. Practical Examples

### Example 1: Launch Production Master Grid & Verify Health
```bash
aryo ics grid-up
aryo ics grid-status
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: production_master_grid
================================================================================
[*] Resolved Topology : /home/kami/.sentinel/scenarios/catalog/production_master_grid/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/production_master_grid/docker-compose.production_master_grid.yml

[+] Scenario 'production_master_grid' is LIVE across custom networks & volumes!
```

### Example 2: Full Lifecycle Drill (Boot -> Benchmark -> Verify -> Teardown)
```bash
aryo ics grid-up && aryo ics bench && aryo ics verify-iec104 && aryo ics grid-down
```

---

## 5. Real-World Operational Scenario
**Enterprise Customer Demo & Multi-Sector Red-Team Range:** Spins up an entire multi-sector critical infrastructure range (Substation + Hospital + Refinery) in ~6 seconds for live SOC training, C2 telemetry demonstration, and closed-loop attack mitigation validation.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/09_grid_up.sh`
* **Backed Live Scenario:** `production_master_grid` (16-container live launch + automatic teardown)
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/09_grid_up.sh --verbose
```

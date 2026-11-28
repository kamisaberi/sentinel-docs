# Command: `aryo vision vision-up`

## 1. Description & Architectural Duty
`aryo vision vision-up` compiles and launches the **8-container `vision_edge_grid` digital twin** (`10.240.80.0/24`) via `scenario_engine.py`, booting `matrix-nexus`, three edge Sentinel guards (`edge-breach-01`, `edge-conveyor-02`, `edge-hipaa-03`), three vision apparatus generators (`apparatus-breach`, `apparatus-conveyor`, `apparatus-hipaa`), and `matrix-vision-wire-gen`.

* **Architectural Tier:** Tier 2 (`vision-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`

---

## 2. Command Syntax & Instructions
```bash
aryo vision vision-up
# Direct binary invocation:
aryo-vision vision-up
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `vision-up` | Yes | Launches the `vision_edge_grid` multi-container simulation mesh in detached mode. |

---

## 4. Practical Examples

### Example 1: Deploy Edge Vision Digital Twin
```bash
aryo vision vision-up
aryo vision vision-status
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: vision_edge_grid
================================================================================
[*] Resolved Topology : /home/kami/vision-guard/scenarios/vision_edge_grid/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/vision_edge_grid/docker-compose.vision_edge_grid.yml

[+] Scenario 'vision_edge_grid' is LIVE across custom networks & volumes!
```

### Example 2: Full Vision Verification Drill
```bash
aryo vision vision-up && aryo vision bench && aryo vision verify-shm && aryo vision verify-rtsp && aryo vision vision-down
```

---

## 5. Real-World Operational Scenario
**Healthcare & Physical Security Demonstration:** Spins up an air-gapped 4K RTSP, 200 FPS GigE Vision, and HIPAA RAM-only ToF simulation range in seconds to prove `$0.00` cloud egress and zero disk retention.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/08_vision_up.sh`
* **Backed Live Scenario:** `vision_edge_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/08_vision_up.sh --verbose
```

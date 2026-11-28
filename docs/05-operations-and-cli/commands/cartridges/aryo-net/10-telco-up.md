# Command: `aryo net telco-up`

## 1. Description & Architectural Duty
`aryo net telco-up` compiles and launches the **11-container `telco_5g_fintech_grid` digital twin** (`10.240.60.0/24`) via `scenario_engine.py`, booting `matrix-nexus`, `matrix-ran-gnb-01`, `matrix-goose-ied-02`, `matrix-itch-matching-03`, three dedicated edge Sentinel guards (`edge-upf-01`, `edge-goose-l2-02`, `edge-fintech-03`), three apparatus generators, and `matrix-telco-wire-gen`.

* **Architectural Tier:** Tier 2 (`net-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`

---

## 2. Command Syntax & Instructions
```bash
aryo net telco-up
# Direct binary invocation:
aryo-net telco-up
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `telco-up` | Yes | Launches the complete `telco_5g_fintech_grid` Docker Compose mesh in detached mode. |

---

## 4. Practical Examples

### Example 1: Launch `telco_5g_fintech_grid` Twin
```bash
aryo net telco-up
aryo net telco-status
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: telco_5g_fintech_grid
================================================================================
[*] Resolved Topology : /home/kami/net-guard/scenarios/telco_5g_fintech_grid/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/telco_5g_fintech_grid/docker-compose.telco_5g_fintech_grid.yml

[+] Scenario 'telco_5g_fintech_grid' is LIVE across custom networks & volumes!
```

### Example 2: Full Telco/FinTech Verification Drill
```bash
aryo net telco-up && aryo net bench && aryo net verify-gtpu && aryo net verify-itch && aryo net telco-down
```

---

## 5. Real-World Operational Scenario
**Carrier & Exchange Live Proof-of-Concept:** Demonstrates simultaneous 5G UPF slice isolation, Non-IP Layer-2 GOOSE protection, and NASDAQ ITCH pre-trade risk enforcement in a single unified range.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/10_telco_up.sh`
* **Backed Live Scenario:** `telco_5g_fintech_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/10_telco_up.sh --verbose
```

# Command: `scenario_engine.py load`

## 1. Description & Architectural Duty
`scenario_engine.py load` is the **Tier-3 Universal Digital Twin Compiler & Launcher**. Linked against Tier-0 `sentinel_fs` (`SentinelPathResolver`), it resolves any scenario target (SSFS catalog slug, `.tar.gz`/`.tgz` archive, directory, or `.yaml` file), translates symbolic `pack://` volume mounts via `resolve_pack_uri()`, compiles a standalone `docker-compose.<name>.yml` inside an isolated SSFS workspace (`~/.sentinel/scenarios/workspaces/<name>/` with zero repository pollution), and launches all containers in detached mode (`docker compose -p matrix_<name> up -d`).

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/scenario_engine.py`
* **Umbrella Equivalent:** `aryo scenario up <slug>` or `aryo matrix scenario load <target>`

---

## 2. Command Syntax & Instructions
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py load <target>
# Via aryo umbrella:
aryo scenario up <slug>
aryo matrix scenario load <path_or_slug>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<target>` | Yes | SSFS catalog slug (e.g., `05_drinking_water_dosing_guard`), scenario folder path, `.yaml` file, or `.tar.gz` archive. |

---

## 4. Practical Examples

### Example 1: Launch a Cataloged Scenario by Slug
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py load 05_drinking_water_dosing_guard
```
**Verified Empirical Output:**
```text
================================================================================
        LAUNCHING SOVEREIGN SCENARIO: 05_drinking_water_dosing_guard
================================================================================
[*] Resolved Topology : /home/kami/.sentinel/scenarios/catalog/05_drinking_water_dosing_guard/scenario.yaml
[*] SSFS Manifest     : /home/kami/.sentinel/scenarios/workspaces/05_drinking_water_dosing_guard/docker-compose.05_drinking_water_dosing_guard.yml

[+] Scenario '05_drinking_water_dosing_guard' is LIVE across custom networks & volumes!
```

### Example 2: Launch Directly from a `.tar.gz` Scenario Archive
```bash
python3 /home/kami/sentinel-matrix/tools/scenario_engine.py load ~/.sentinel/artifacts/downloads/scenarios/scenario_water.tar.gz
```

---

## 5. Real-World Operational Scenario
**Deterministic Multi-Container Cyber-Range Boot:** Spins up `matrix-nexus`, three Sentinel edge nodes, three industrial device decoys, and a dual-PCAP traffic apparatus on an isolated bridge subnet in ~6 seconds without modifying any repository files.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/01_scenario_engine_load.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/01_scenario_engine_load.sh --verbose
```

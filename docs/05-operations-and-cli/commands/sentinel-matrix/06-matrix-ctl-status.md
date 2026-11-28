# Command: `matrix_ctl.sh status`

## 1. Description & Architectural Duty
`matrix_ctl.sh status` is the legacy cyber-range status helper inside `sentinel-matrix/tools/matrix_ctl.sh` designed to display running simulation containers attached to the `matrix-net` Docker bridge network (`10.240.0.0/24`).

* **Architectural Tier:** Tier 3 — Simulation Mesh (`sentinel-matrix`)
* **Underlying Script:** `/home/kami/sentinel-matrix/tools/matrix_ctl.sh`

---

## 2. Command Syntax & Instructions
```bash
bash /home/kami/sentinel-matrix/tools/matrix_ctl.sh status
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `status` | Yes | Executes `docker ps --filter "network=matrix-net"` to display active range containers. |

---

## 4. Practical Examples

### Example 1: Run Cyber-Range Status Helper
```bash
bash /home/kami/sentinel-matrix/tools/matrix_ctl.sh status
```
**Observed Output (Note: Anomaly `#4` Logged in Master Audit):**
```text
============================================================
   SENTINEL-MATRIX DIGITAL TWIN MESH (10.240.0.0/24)
============================================================
NAMES     STATUS    PORTS
```
> **Audit Note (Defect `#4` Logged):** Because SSFS scenarios now create isolated per-scenario bridge networks (`matrix_<slug>_<slug>-net`) rather than a shared `matrix-net`, `matrix_ctl.sh status` currently returns zero rows for SSFS scenarios. Use `aryo matrix scenario status` (`scenario_engine.py status`) for full SSFS scenario visibility.

---

## 5. Real-World Operational Scenario
**Legacy Range Diagnostics:** Used for quick checks on legacy `matrix-net` deployments; superseded by `scenario_engine.py status` for isolated SSFS scenarios.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/06_matrix_ctl_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-matrix/06_matrix_ctl_status.sh --verbose
```

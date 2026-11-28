# Command: `aryo service status`

## 1. Description & Architectural Duty
`aryo service status` wraps `systemctl status` for the core production systemd daemons (`blackbox-sentinel.service` and `sentinel-nexus.service`), enabling unified service inspection alongside `start`, `stop`, `restart`, and `logs [-f]` (`journalctl`).

* **Architectural Tier:** Tier 4 — Master Umbrella Dispatcher (`sentinel-stack`)
* **Underlying Binary:** `/usr/local/bin/aryo` -> `systemctl`

---

## 2. Command Syntax & Instructions
```bash
aryo service status [sentinel|nexus|all]
# Related lifecycle actions:
aryo service start|stop|restart [sentinel|nexus|all]
aryo service logs [sentinel|nexus] [-f]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `[sentinel\|nexus\|all]` | Optional | Target systemd unit (`sentinel` = `blackbox-sentinel`, `nexus` = `sentinel-nexus`, default = `all`). |

---

## 4. Practical Examples

### Example 1: Inspect `blackbox-sentinel` Systemd Service Unit
```bash
aryo service status sentinel
```
**Verified Empirical Output:**
```text
○ blackbox-sentinel.service - Blackbox Sentinel - Autonomous Edge XDR Engine (Tier 3)
     Loaded: loaded (/etc/systemd/system/blackbox-sentinel.service; disabled; preset: enabled)
     Active: inactive (dead)
```

### Example 2: Stream Real-Time Daemon Logs
```bash
aryo service logs sentinel -f
```

---

## 5. Real-World Operational Scenario
**Production Edge Appliance Service Operations:** Confirms whether the bare-metal `blackbox-sentinel` systemd unit is running or intentionally stopped prior to launching containerized `sentinel-matrix` scenarios on shared host ports.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/09_service_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/09_service_status.sh --verbose
```

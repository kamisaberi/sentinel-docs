# Command: `aryo stack env`

## 1. Description & Architectural Duty
`aryo stack env` performs a fast host environment readiness check, inspecting the active Linux kernel release (`uname -r`), presence of the PEP 668–compliant Python virtual environment (`/opt/sentinel-stack/venv`), and availability of the central asset cache (`/var/cache/sentinel`).

* **Architectural Tier:** Tier 4 — Master Umbrella Dispatcher (`sentinel-stack`)
* **Underlying Binary:** `/usr/local/bin/aryo` (`domain_router.hpp`)

---

## 2. Command Syntax & Instructions
```bash
aryo stack env
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `stack env` | Yes | Audits host kernel release, Python virtualenv, and central cache directory. |

---

## 4. Practical Examples

### Example 1: Audit Host Environment Readiness
```bash
aryo stack env
```
**Observed Output (Note: Anomaly `#5` Logged in Master Audit):**
```text
7.0.0-44-generic
[*] Auditing Sentinel-Stack Environment:
  • Kernel Version   : 0
  • Python Virtualenv: INSTALLED
  • Central Cache    : ONLINE
```
> **Audit Note (Defect `#5` Logged):** `domain_router.hpp` currently prints `run_shell("uname -r")`, which emits the kernel release string (`7.0.0-44-generic`) above the header and streams the integer exit code (`0`) after `Kernel Version :`.

---

## 5. Real-World Operational Scenario
**Pre-Build & Post-Install Host Verification:** Confirms that the host Linux kernel and `/opt/sentinel-stack/venv` are intact before running `aryo lab` harnesses or `aryo stack verify`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/03_stack_env.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/03_stack_env.sh --verbose
```

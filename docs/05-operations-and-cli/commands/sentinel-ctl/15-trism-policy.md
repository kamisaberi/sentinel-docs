# Command: `sentinel-ctl trism policy`

## 1. Description & Architectural Duty
`sentinel-ctl trism policy` inspects (`show`), pulls (`pull` from `GET /api/v1/ai/trism/policy` into SSFS `Config/trism_policy.yaml`), or pushes (`push` via `PUT /api/v1/ai/trism/policy`) the active industrial **AI TRiSM tool-calling governance policy** governing dual-custody human approvals and blocked physical actuation functions.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo trism policy [show|pull|push] [path]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl trism policy show [policy.yaml]
sentinel-ctl trism policy pull
sentinel-ctl trism policy push [policy.yaml]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `show` \| `pull` \| `push` | Optional | Defaults to `show`. `pull` syncs fleet policy into SSFS `Config/`; `push` updates fleet policy on Hub backend. |
| `[policy.yaml]` | Optional | Explicit path to policy YAML (defaults to `configs/trism_policy.yaml`, falling back to SSFS `Config/` and `/etc/sentinel/configs/`). |

---

## 4. Practical Examples

### Example 1: Display an Active Governance Policy File
```bash
sentinel-ctl trism policy show /tmp/trism_policy.yaml
```
**Verified Empirical Output:**
```yaml
require_human_approval: true
blocked_tools:
  - write_single_coil
```

### Example 2: Sync Latest Fleet Policy from Hub Backend
```bash
aryo trism policy pull && aryo trism policy show
```

---

## 5. Real-World Operational Scenario
**Fleet-Wide Copilot Policy Synchronization:** Enables central OT security teams to lock down newly added SCADA copilot tools across all edge appliances with a single policy push/pull cycle.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/15_trism_policy_show.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/15_trism_policy_show.sh --verbose
```

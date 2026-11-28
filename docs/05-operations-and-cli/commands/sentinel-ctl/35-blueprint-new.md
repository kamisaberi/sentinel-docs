# Command: `sentinel-ctl blueprint new`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint new` scaffolds a **Production Edge Hardware Blueprint** directory (`./<name>/`) engineered for bare-metal industrial IPCs and substation servers. It generates `manifest.json`, `blueprint.yaml` (physical NIC binding, AF_XDP mode, RSS queues, CPU affinity cores, TPM 2.0 requirement, SLA guarantees), `model_routes.yaml` (4-Stage ModelRouter DAG), `configs/`, `packages/`, `models/`, and an executable 1-click `deploy.sh`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint new <name> [--site <s>]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint new <name> [--site <site_identifier>]
# Via aryo umbrella:
aryo blueprint new <name> [--site <site_identifier>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<name>` | Yes | Blueprint directory name and slug created in the current working directory. |
| `--site <id>` | Optional | Physical facility identifier stamped into `blueprint.yaml` and `manifest.json` (defaults to `Site-<name>`). |

---

## 4. Practical Examples

### Example 1: Scaffold a Substation Production Blueprint
```bash
sentinel-ctl blueprint new sub_water_01 --site WaterPlant-North-01
```
**Verified Empirical Output:**
```text
[+] Successfully scaffolded production blueprint: .../sub_water_01
    ├── manifest.json       (Attestation & dependency metadata)
    ├── blueprint.yaml      (Physical NIC & hardware binding)
    ├── model_routes.yaml   (4-Stage ModelRouter DAG)
    ├── configs/            (Subsystem policy manifests)
    └── deploy.sh           (1-Click deployment hook)
```

---

## 5. Real-World Operational Scenario
**Greenfield Bare-Metal Appliance Provisioning:** Creates a version-controlled, auditable site deployment blueprint specifying exact physical NICs (`ens160`), isolated CPU cores, and 4-stage inspection routes.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/35_blueprint_new.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/35_blueprint_new.sh --verbose
```

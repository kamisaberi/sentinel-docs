# Command: `sfs resolve`

## 1. Description & Architectural Duty
`sfs resolve` translates symbolic **`pack://<cartridge>/<subpath>` URIs** into canonical physical host paths under `/opt/sentinel/packs/<cartridge>/<subpath>` (or user-space SSFS equivalents), powering portable volume mounts inside `scenario.yaml` topologies compiled by `sentinel-matrix`.

* **Architectural Tier:** Tier 0 — Foundational Core (`sentinel-fs`)
* **Underlying Binary:** `/usr/local/bin/sfs`

---

## 2. Command Syntax & Instructions
```bash
sfs resolve <pack://cartridge/subpath>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<pack://uri>` | Yes | Symbolic SSFS cartridge pack URI (e.g., `pack://ics-guard/web`, `pack://net-guard/configs`). |

---

## 4. Practical Examples

### Example 1: Resolve `ics-guard` Web Plugin Pack URI
```bash
sfs resolve pack://ics-guard/web
```
**Verified Empirical Output:**
```text
/opt/sentinel/packs/ics-guard/web
```

### Example 2: Resolve All Five Cartridge Pack Roots
```bash
for p in ics-guard ccsds-guard net-guard motion-guard vision-guard; do
    echo "$p -> $(sfs resolve pack://$p/web)"
done
```

---

## 5. Real-World Operational Scenario
**Scenario Volume Mount Debugging:** Quickly validates that symbolic `pack://` mounts declared in any of the 50 `scenario.yaml` files resolve to valid installed cartridge pack directories on the host.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh --verbose
```

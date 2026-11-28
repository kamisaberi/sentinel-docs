# Command: `aryo-aerospace --plugin-desc`

## 1. Description & Architectural Duty
`aryo-aerospace --plugin-desc` prints the canonical single-line extension metadata string consumed by `aryo`'s dynamic plugin discovery engine (`discover_aryo_plugins()`).

* **Architectural Tier:** Tier 2 — Domain Cartridge (`ccsds-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-aerospace`

---

## 2. Command Syntax & Instructions
```bash
aryo-aerospace --plugin-desc
# Also reachable via aryo umbrella:
aryo aerospace --plugin-desc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--plugin-desc` | Yes | Outputs single-line summary metadata displayed inside `aryo --help`. |

---

## 4. Practical Examples

### Example 1: Query Aerospace Plugin Metadata
```bash
aryo-aerospace --plugin-desc
```
**Verified Empirical Output:**
```text
[ext. aerospace]        aryo aerospace (bench, verify-stanag, verify-ccsds, sim-swarm) [UAV Swarm & Satcom Guard]
```

### Example 2: Confirm Discovery Inside `aryo --help`
```bash
aryo --help | grep "ext. aerospace"
```

---

## 5. Real-World Operational Scenario
**Post-Build Cartridge Registration Check:** Confirms `aryo-aerospace` is installed in `/usr/local/bin/`, cleanly linked against `libsentinelfs.so`, and visible to operators through `aryo`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/05_plugin_desc.sh`
* **Backed Live Scenario:** `14_leo_satcom_downlink_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-aerospace/05_plugin_desc.sh --verbose
```

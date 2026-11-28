# Command: `aryo-vision --plugin-desc`

## 1. Description & Architectural Duty
`aryo-vision --plugin-desc` outputs the single-line canonical plugin metadata string consumed by `aryo`'s dynamic extension discovery engine (`discover_aryo_plugins()`).

* **Architectural Tier:** Tier 2 — Domain Cartridge (`vision-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`

---

## 2. Command Syntax & Instructions
```bash
aryo-vision --plugin-desc
# Also reachable via aryo umbrella:
aryo vision --plugin-desc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--plugin-desc` | Yes | Prints the single-line summary descriptor displayed inside `aryo --help`. |

---

## 4. Practical Examples

### Example 1: Query `aryo-vision` Plugin Metadata
```bash
aryo-vision --plugin-desc
```
**Verified Empirical Output:**
```text
[ext. vision]           aryo vision (bench, verify-shm, verify-rtsp, verify-gige, vision-up) [Air-Gapped Edge Vision Guard]
```

### Example 2: Confirm Discovery Inside `aryo --help`
```bash
aryo --help | grep "ext. vision"
```

---

## 5. Real-World Operational Scenario
**Post-Install Cartridge Registration Check:** Verifies `/usr/local/bin/aryo-vision` is executable, cleanly linked to `libsentinelfs.so`, and automatically exposed through `aryo`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/06_plugin_desc.sh`
* **Backed Live Scenario:** `38_hipaa_patient_fall_eye`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/06_plugin_desc.sh --verbose
```

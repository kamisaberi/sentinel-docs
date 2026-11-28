# Command: `aryo-motion --plugin-desc`

## 1. Description & Architectural Duty
`aryo-motion --plugin-desc` emits the single-line canonical plugin metadata descriptor consumed by `aryo`'s dynamic extension discovery engine (`discover_aryo_plugins()`).

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`

---

## 2. Command Syntax & Instructions
```bash
aryo-motion --plugin-desc
# Also reachable via aryo umbrella:
aryo motion --plugin-desc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--plugin-desc` | Yes | Outputs single-line summary metadata displayed inside `aryo --help`. |

---

## 4. Practical Examples

### Example 1: Query `aryo-motion` Plugin Metadata
```bash
aryo-motion --plugin-desc
```
**Verified Empirical Output:**
```text
[ext. motion]           aryo motion (bench, verify-ethercat, verify-can, verify-shm, cobot-up) [Robotics & CAN-FD Guard]
```

### Example 2: Confirm Discovery Inside `aryo --help`
```bash
aryo --help | grep "ext. motion"
```

---

## 5. Real-World Operational Scenario
**Post-Install Cartridge Registration Check:** Verifies `/usr/local/bin/aryo-motion` is properly installed, dynamically linked to `libsentinelfs.so`, and discoverable by `aryo`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/07_plugin_desc.sh`
* **Backed Live Scenario:** `28_cobot_iso13849_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/07_plugin_desc.sh --verbose
```

# Command: `aryo-net --plugin-desc`

## 1. Description & Architectural Duty
`aryo-net --plugin-desc` prints the single-line canonical plugin metadata string consumed by `aryo`'s dynamic extension discovery engine (`discover_aryo_plugins()`).

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`

---

## 2. Command Syntax & Instructions
```bash
aryo-net --plugin-desc
# Also reachable via aryo umbrella:
aryo net --plugin-desc
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--plugin-desc` | Yes | Prints the one-line summary descriptor shown in `aryo --help`. |

---

## 4. Practical Examples

### Example 1: Query `aryo-net` Plugin Metadata
```bash
aryo-net --plugin-desc
```
**Verified Empirical Output:**
```text
[ext. net]              aryo net (bench, verify-gtpu, verify-goose, verify-itch, telco-up) [5G UPF, Raw L2 & FinTech Guard]
```

### Example 2: Verify Registration in `aryo --help`
```bash
aryo --help | grep "ext. net"
```

---

## 5. Real-World Operational Scenario
**Post-Install Cartridge Verification:** Confirms `/usr/local/bin/aryo-net` is properly installed, linked against `libsentinelfs.so` and OpenSSL 3.5.5, and discovered by `aryo`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/08_plugin_desc.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/08_plugin_desc.sh --verbose
```

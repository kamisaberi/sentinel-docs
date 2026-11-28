# Command: `aryo --help`

## 1. Description & Architectural Duty
`aryo --help` renders the master ecosystem command catalog—enumerating all **18 core operational domains**, all **5 platform cartridges**, all **4 supported multi-bus ingress cores** (Bus A Ethernet/AF_XDP, Bus B SocketCAN, Bus C `/dev/shm` ShmRing, Bus D V4L2), quick-start scenario commands, and dynamically discovered `aryo-*` plugins queried via `--plugin-desc`.

* **Architectural Tier:** Tier 4 — Master Umbrella Dispatcher (`sentinel-stack`)
* **Underlying Binary:** `/usr/local/bin/aryo`

---

## 2. Command Syntax & Instructions
```bash
aryo --help
# Accepted aliases:
aryo -h
aryo help
aryo
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--help` \| `-h` \| `help` | Optional | Displays the global master CLI catalog and dynamically discovered cartridge plugins. |

---

## 4. Practical Examples

### Example 1: Display Global Command Catalog & Discovered Plugins
```bash
aryo --help
```
**Verified Empirical Output (Dynamic Plugin Footer):**
```text
INSTALLED DOMAIN PLUGINS & EXTENSIONS:
  • [ext. aerospace]        aryo aerospace (bench, verify-stanag, verify-ccsds, sim-swarm) [UAV Swarm & Satcom Guard]
  • [ext. vision]           aryo vision (bench, verify-shm, verify-rtsp, verify-gige, vision-up) [Air-Gapped Edge Vision Guard]
  • [ext. motion]           aryo motion (bench, verify-ethercat, verify-can, verify-shm, cobot-up) [Robotics & CAN-FD Guard]
  • [ext. net]              aryo net (bench, verify-gtpu, verify-goose, verify-itch, telco-up) [5G UPF, Raw L2 & FinTech Guard]
  • [ext. ics]              aryo ics (bench, verify-modbus, verify-s7, verify-iec104, grid-up) [Industrial SCADA & OT Guard]
```

### Example 2: Inspect Detailed Manual for Any Individual Domain
```bash
aryo scenario --help
aryo lab --help
aryo blueprint --help
```

---

## 5. Real-World Operational Scenario
**Operator Discovery & Plugin Audit:** Serves as the single entry point for operators refreshing their memory on available domains while simultaneously proving all 5 Tier-2 cartridge binaries are properly installed in `/usr/local/bin/`.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/aryo/01_version_help.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/aryo/01_version_help.sh --verbose
```

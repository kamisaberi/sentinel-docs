# Command: `sentinel-ctl pcap pack`

## 1. Description & Architectural Duty
`sentinel-ctl pcap pack` stamps a raw `.pcap` capture with Hub-compliant companion JSON manifests (`manifest.json` and `<file.pcap>.manifest.json`), embedding sector category, OT/IT protocol, attack classification, and enrolled author public key so the raw PCAP can be published directly via `aryo publish`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl` (for binary `.spcap` cryptographic sealing, use `sentinel-artifact pcap pack`)
* **Umbrella Equivalent:** `aryo pcap pack <file.pcap> [--category <c>] [--protocol <p>] [--attack <a>]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl pcap pack <file.pcap> [--category <cat>] [--protocol <proto>] [--attack <type>]
# Via aryo umbrella:
aryo pcap pack <file.pcap> [--category <cat>] [--protocol <proto>] [--attack <type>]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file.pcap>` | Yes | Path to the raw PCAP capture file. |
| `--category <cat>` | Optional | Sector enum (`SCADA_ICS`, `POWER_GRID`, `ENTERPRISE`, `DEFENSE`, `TELCO_5G`; default `SCADA_ICS`). |
| `--protocol <proto>` | Optional | Protocol tag (`MODBUS_TCP`, `S7COMM`, `IEC_104`, `DNP3`, `GTP_U`, `GOOSE_L2`; default `MODBUS_TCP`). |
| `--attack <type>` | Optional | Attack tag (`RECON`, `EXPLOIT`, `DOS`, `MAN_IN_THE_MIDDLE`, `SLICE_HOP`; default `RECON`). |

---

## 4. Practical Examples

### Example 1: Generate Hub Companion Manifest for a Modbus Exploit PCAP
```bash
sentinel-ctl pcap pack water_modbus_attack.pcap \
  --category SCADA_ICS --protocol MODBUS_TCP --attack EXPLOIT
```
**Verified Empirical Output:**
```text
PCAP File    : water_modbus_attack.pcap (8 bytes)
Category     : SCADA_ICS
Protocol     : MODBUS_TCP
Attack Type  : EXPLOIT
Author Key   : d9af7532a37ea3c9...
[+] Successfully generated PCAP companion manifest!
    ├── Primary Manifest: manifest.json
    └── Ready to publish: aryo publish water_modbus_attack.pcap
```

---

## 5. Real-World Operational Scenario
**Threat-Intelligence Capture Cataloging:** Prepares captured red-team or honeynet PCAPs with standardized OT taxonomy tags prior to uploading them to the central Aryorithm Hub.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/18_pcap_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/18_pcap_pack.sh --verbose
```

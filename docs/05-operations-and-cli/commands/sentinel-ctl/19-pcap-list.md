# Command: `sentinel-ctl pcap list`

## 1. Description & Architectural Duty
`sentinel-ctl pcap list` enumerates all certified malware and industrial PCAP captures stored inside the local SSFS downloads cache (`<cache_root>/pcaps`) as well as actively staged `.pcap` files inside `/etc/sentinel/pcaps`.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo pcap list`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl pcap list
# Via aryo umbrella:
aryo pcap list
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `pcap list` | Yes | Lists all cached and staged `.pcap` captures and their byte sizes. |

---

## 4. Practical Examples

### Example 1: List All Local Malware & OT PCAP Captures
```bash
sentinel-ctl pcap list
```
**Verified Empirical Output (Excerpt):**
```text
================================================================================
        LOCAL ASSET REPOSITORY: pcaps
================================================================================
Cached in /home/kami/.sentinel/artifacts/downloads/pcaps:
  • industroyer2_substation.pcap         (43024 bytes)
  • triton_sis.pcap                      (174052 bytes)
  • stuxnet_s7comm_injected.pcap         (35224 bytes)
  • modbus_water.pcap                    (9297319 bytes)
  • free5gc_gtpu.pcap                    (1464 bytes)
================================================================================
```

---

## 5. Real-World Operational Scenario
**Cyber-Range Replay Inventory:** Lets red-team engineers confirm that real-world industrial attack traces (`industroyer2_substation.pcap`, `triton_sis.pcap`, `free5gc_gtpu.pcap`) are staged locally before launching `sentinel-matrix` drills.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/19_pcap_list.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/19_pcap_list.sh --verbose
```

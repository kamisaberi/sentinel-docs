# Command: `sentinel-ctl blueprint inspect`

## 1. Description & Architectural Duty
`sentinel-ctl blueprint inspect` displays the hardware NIC bindings (`primary_interface`, `af_xdp_mode`, `rss_queues`, `cpu_affinity_cores`, `require_physical_tpm`), SLA guarantees, and `manifest.json` compliance/dependency declarations of a blueprint directory—or lists the archive file inventory (`tar -tf`) of a packed `.blueprint` file.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo blueprint inspect <file|dir>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl blueprint inspect <blueprint_dir_or_file>
# Via aryo umbrella:
aryo blueprint inspect <blueprint_dir_or_file>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file\|dir>` | Yes | Path to an unpacked blueprint directory or a packed `.blueprint` archive. |

---

## 4. Practical Examples

### Example 1: Inspect Hardware Bindings & Manifest of a Blueprint Folder
```bash
sentinel-ctl blueprint inspect sub_inspect_01
```
**Verified Empirical Output (Excerpt):**
```text
[Hardware & Interface Binding]:
hardware_binding:
  primary_interface: "ens160"
  af_xdp_mode: "SKB"
  rss_queues: [0, 1, 2, 3]
  cpu_affinity_cores: [2, 3, 4, 5]
  require_physical_tpm: true
sla_guarantees:
  max_pipeline_latency_us: 100.0
  critical_clearing_time_ms: 38.4
```

---

## 5. Real-World Operational Scenario
**Pre-Deployment Change-Control Review:** Lets site engineers verify NIC interface names and AF_XDP zero-copy settings before executing `sudo aryo blueprint deploy` on a live substation gateway.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/38_blueprint_inspect.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/38_blueprint_inspect.sh --verbose
```

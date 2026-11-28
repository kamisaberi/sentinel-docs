# Command: `sentinel-ctl status`

## 1. Description & Architectural Duty
`sentinel-ctl status` executes a comprehensive **5-pillar health audit** of the local Blackbox Sentinel edge appliance: (1) commercial license & TPM 2.0 / DMI hardware root status, (2) pinned in-kernel eBPF/XDP maps (`/sys/fs/bpf/blackbox_blocked_ips`), (3) central SSFS asset cache & Hub registry URL, (4) active Tier A/B/C edge extension counts (`.so`, `.wasm`, `.lua`), and (5) active 4-stage `model_routes.yaml` routing DAG profile.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl` (linked to `libsentinelfs.so`)
* **Umbrella Equivalent:** `aryo status`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl status
# Via aryo umbrella:
aryo status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `status` | Yes | Audits all five local appliance health pillars and prints a structured telemetry report. |

---

## 4. Practical Examples

### Example 1: Standard Appliance Health Check
```bash
sentinel-ctl status
```
**Verified Empirical Output:**
```text
================================================================================
                 BLACKBOX SENTINEL APPLIANCE STATUS & HEALTH
================================================================================
  [1] Cryptographic Identity & Licensing:
      Status          : ACTIVE LICENSE LOADED (/etc/sentinel/license.lic)
      Hardware Root   : DMI UUID FALLBACK (Virtualization detected)

  [2] In-Kernel eBPF/XDP Mitigation Subsystem:
      eBPF Map Status : IN-PROCESS RUNTIME (Local testing mode / run with sudo for pinned maps)

  [3] Central Asset Cache Engine:
      Cache Location  : /home/kami/.sentinel/artifacts/downloads
      Registry URL    : http://localhost:8000/api/v1

  [4] Active Edge Extensions Runtime:
      Tier A: Native C++20 Dissectors : 2 active (< 120 ns SLA)
      Tier C: LuaJIT Dynamic Rules    : 24 active (< 450 ns SLA)
      Tier B: Rust Wasm3 Sandboxes    : 0 active (< 1.5 µs SLA)

  [5] Routing DAG Profile:
      Profile         : /etc/sentinel/model_routes.yaml (4-Stage Pipeline)
================================================================================
```

### Example 2: Verify After Blueprint Deployment
```bash
sudo aryo blueprint deploy substation_alpha && sentinel-ctl status
```

---

## 5. Real-World Operational Scenario
**Daily SOC Shift-Start Appliance Inspection:** Edge operators execute `sentinel-ctl status` (or `aryo status`) to confirm licensing, eBPF ring attachment, active Tier A/B/C dissector counts, and `model_routes.yaml` readiness in a single command.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/01_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/01_status.sh --verbose
```

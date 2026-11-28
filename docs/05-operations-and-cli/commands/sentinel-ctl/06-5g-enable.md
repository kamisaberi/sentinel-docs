# Command: `sentinel-ctl 5g enable`

## 1. Description & Architectural Duty
`sentinel-ctl 5g enable` provisions **3GPP 5G/6G S-NSSAI network slice isolation policies** (URLLC TEID `0x00000100` and eMBB TEID `0x00000200`) into the in-kernel eBPF/XDP driver ring on a specified network interface, enforcing `< 0.84 µs` cross-slice drop guarantees.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo 5g enable <iface> [config.yaml]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl 5g enable [iface] [config.yaml]
# Via aryo umbrella:
aryo 5g enable <iface> [config.yaml]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `[iface]` | Optional | Target Linux network interface (defaults to `ens33`; use `lo` for local testing). |
| `[config.yaml]` | Optional | Path to 5G slice policy YAML (defaults to `configs/5g_slices.yaml`). |

---

## 4. Practical Examples

### Example 1: Provision 5G Slicing Guard on Loopback (`lo`)
```bash
sentinel-ctl 5g enable lo
```
**Verified Empirical Output:**
```text
[+] Enrolling 5G Slices: URLLC (SST 2) & eMBB (SST 1)...
Target Interface: lo
Policy File     : configs/5g_slices.yaml

  [PASS] Slice 1: URLLC (TEID: 0x00000100) -> Allowed Ports: [502, 102, 2404]
  [PASS] Slice 2: eMBB  (TEID: 0x00000200) -> Allowed Ports: [80, 443, 8554]

[+] 5G Slicing Guard active in kernel on lo (< 0.84 µs SLA enforced)
```

### Example 2: Provision Production UPF Interface with Custom Slice Policy
```bash
sudo aryo 5g enable ens160 /etc/sentinel/configs/5g_slices.yaml
```

---

## 5. Real-World Operational Scenario
**Private 5G Edge UPF Commissioning (`21_5g_upf_slicing_governor`):** Activates hardware-speed GTP-U slice enforcement on an industrial UPF NIC before onboarding factory AGVs and wireless PLCs.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/06_5g_enable.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/06_5g_enable.sh --verbose
```

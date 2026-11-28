# Command: `sentinel-ctl hardware status`

## 1. Description & Architectural Duty
`sentinel-ctl hardware status` queries `TpmEnrollmentManager` to inspect the host's physical architecture profile, TPM 2.0 character device (`/dev/tpmrm0` / `/dev/tpm0`), DMI System UUID fallback, derived silicon-bound hardware token hash, and whether `/etc/sentinel/hardware_identity.token` has been enrolled.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo hardware status`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl hardware status
# For full DMI UUID readability on bare-metal/VM:
sudo sentinel-ctl hardware status
# Via aryo umbrella:
aryo hardware status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `hardware status` | Yes | Displays hardware profile, TPM 2.0 attestation state, DMI UUID, and silicon binding status. |

---

## 4. Practical Examples

### Example 1: Inspect Hardware Root on Virtualized Host
```bash
sentinel-ctl hardware status
```
**Verified Empirical Output:**
```text
================================================================================
            PHYSICAL HARDWARE PROVISIONING & TPM 2.0 STATUS
================================================================================
Hardware Profile : x86_64_generic (x86_64)
TPM Device Path  : None (Fallback DMI UUID)
TPM 2.0 Attested : NO (Virtualization)
DMI System UUID  :
Hardware Token   : HWTOKEN-TPM2-c02b9ae854b0077354da83c85f9734bd
Binding Status   : [UNENROLLED] Run 'sentinel-ctl hardware enroll'
================================================================================
```

### Example 2: Enroll Silicon Root Then Re-Verify
```bash
sudo sentinel-ctl hardware enroll && sudo sentinel-ctl hardware status
```

---

## 5. Real-World Operational Scenario
**Bare-Metal Appliance Commissioning & Anti-Cloning Attestation:** Confirms physical TPM 2.0 silicon root binding (PCRs 0, 2, 10) prior to applying commercial enterprise licenses or joining a zero-trust `sentinel-nexus` fleet.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/02_hardware_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/02_hardware_status.sh --verbose
```

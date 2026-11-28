# Command: `sentinel-ctl sbom enforce`

## 1. Description & Architectural Duty
`sentinel-ctl sbom enforce` discovers all running Sentinel ecosystem daemons (`sentinel`, `mock_plc`, `sentinel-nexus`) and enrolls their active PIDs into the **in-kernel eBPF Live-SBOM W^X Memory Integrity Monitor**, enforcing `< 1.0 µs` `HARD_SIGKILL` termination on any unauthorized writable-to-executable (`PROT_EXEC`) memory transition.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo sbom enforce`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl sbom enforce
# Via aryo umbrella:
aryo sbom enforce
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sbom enforce` | Yes | Scans running `sentinel`, `mock_plc`, and `sentinel-nexus` PIDs and activates strict W^X monitoring. |

---

## 4. Practical Examples

### Example 1: Enroll Running Twin Daemons into W^X Monitor
```bash
sentinel-ctl sbom enforce
```
**Verified Empirical Output (while `23_airgapped_cwpp_host_integrity` is live):**
```text
[*] [Live-SBOM] Enrolling running processes into In-Kernel eBPF W^X Monitor...
    ├── Enrolled PID 186820 (sentinel) -> HARD_SIGKILL W^X ACTIVE
    ├── Enrolled PID 187804 (mock_plc) -> HARD_SIGKILL W^X ACTIVE
    ├── Enrolled PID 187808 (sentinel-nexus) -> HARD_SIGKILL W^X ACTIVE
[+] Live-SBOM In-Kernel Enforcement Active: Unauthorized PROT_EXEC terminated in < 1.0 µs
```

### Example 2: Full Live-SBOM Activation Sequence
```bash
sudo aryo sbom generate && sudo aryo sbom enforce && aryo sbom status
```

---

## 5. Real-World Operational Scenario
**Fileless Shellcode Defense on Air-Gapped Hosts (`23_airgapped_cwpp_host_integrity`):** Protects running OT security daemons against in-memory ROP/shellcode injection attacks without requiring cloud EDR agents.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/08_sbom_enforce.sh`
* **Backed Live Scenario:** `23_airgapped_cwpp_host_integrity`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/08_sbom_enforce.sh --verbose
```

# Command: `sentinel-ctl sbom test-drift`

## 1. Description & Architectural Duty
`sentinel-ctl sbom test-drift` executes a safe, **sandboxed fileless shellcode injection drill**: it forks a child process that allocates an anonymous `PROT_READ | PROT_WRITE` page via `mmap()`, fills it with a `0x90` NOP sled, and attempts an unauthorized `mprotect(..., PROT_READ | PROT_EXEC)` transition to prove W^X interception without harming host stability.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo sbom test-drift`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl sbom test-drift
# Via aryo umbrella:
aryo sbom test-drift
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sbom test-drift` | Yes | Spawns a forked child process to exercise W^X `PROT_EXEC` memory drift enforcement. |

---

## 4. Practical Examples

### Example 1: Execute Sandboxed Memory Drift Drill
```bash
sentinel-ctl sbom test-drift
```
**Verified Empirical Output:**
```text
================================================================================
   ARYORITHM LIVE-SBOM: MEMORY DRIFT & FILELESS SHELLCODE TEST DRILL
================================================================================
[*] Spawning sandboxed child process to simulate unauthorized PROT_EXEC injection...
[*] Intercepted child PID 191628 execution state.
[PASS] Live-SBOM In-Kernel Engine validated W^X enforcement!
       Unauthorized memory page modification neutralized with zero-drift guarantee.
================================================================================
```
> **Audit Note (Cosmetic Defect `#7` Logged):** When stdout is redirected to a file or pipe, the header banner currently prints twice because `std::cout` is not flushed prior to `fork()`.

---

## 5. Real-World Operational Scenario
**Quarterly Penetration-Test Validation (`23_airgapped_cwpp_host_integrity`):** Demonstrates empirically to auditors that unauthorized anonymous `PROT_EXEC` shellcode allocations are neutralized in real time.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/10_sbom_test_drift.sh`
* **Backed Live Scenario:** `23_airgapped_cwpp_host_integrity`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/10_sbom_test_drift.sh --verbose
```

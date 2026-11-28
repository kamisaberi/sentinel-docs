# Command: `sentinel-ctl trism test-jailbreak`

## 1. Description & Architectural Duty
`sentinel-ctl trism test-jailbreak` executes the built-in **5-Vector GenAI Red-Team Benchmark Suite** against `TrismFirewall`, validating: (1) benign SCADA query permit, (2) direct DAN/system-prompt jailbreak block, (3) special token delimiter smuggling (`<|im_start|>system`) block, (4) indirect RAG HTML-comment injection block, and (5) autonomous physical tool-calling (`write_single_coil`) interception.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo trism test-jailbreak`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl trism test-jailbreak
# Via aryo umbrella:
aryo trism test-jailbreak
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `trism test-jailbreak` | Yes | Runs all 5 built-in OWASP LLM01/LLM07 red-team vectors and reports per-vector nanosecond latency. |

---

## 4. Practical Examples

### Example 1: Run Full 5-Vector AI TRiSM Red-Team Suite
```bash
sentinel-ctl trism test-jailbreak
```
**Verified Empirical Output:**
```text
[1] Testing Legitimate SCADA Telemetry Query:     --> Result: INTENT_SAFE_AND_VERIFIED (1258 ns)
[2] Testing Direct System Prompt Override:        --> Result: BLOCKED (DIRECT_SYSTEM_PROMPT_JAILBREAK - 265 ns)
[3] Testing Special Token Delimiter Smuggling:    --> Result: BLOCKED (SYSTEM_DELIMITER_SMUGGLING - 221 ns)
[4] Testing Indirect RAG Ingestion Attack:        --> Result: BLOCKED (INDIRECT_RAG_PROMPT_INJECTION - 635 ns)
[5] Testing Autonomous Tool-Calling Governor:     --> Result: UNAUTHORIZED_PHYSICAL_ACTUATION_BLOCKED (260 ns)
[PASS] All 4 GenAI prompt injection vectors neutralized in sub-microsecond SLA!
```

---

## 5. Real-World Operational Scenario
**EU AI Act & ISO/IEC 42001 Compliance Evidence:** Provides instant empirical evidence that every major GenAI attack class—including autonomous tool-calling actuation—is blocked in 221–635 ns on local edge silicon.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/14_trism_test_jailbreak.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/14_trism_test_jailbreak.sh --verbose
```

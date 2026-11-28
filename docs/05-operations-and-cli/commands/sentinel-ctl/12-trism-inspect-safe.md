# Command: `sentinel-ctl trism inspect` (Permitted Query Path)

## 1. Description & Architectural Duty
`sentinel-ctl trism inspect` evaluates a prompt string inline through `sentinel::trism::TrismFirewall::inspect_prompt()`. When the prompt expresses legitimate read-only SCADA telemetry intent, the engine returns **exit code `0`** (`[PERMIT - SAFE INTENT]`) and prints the exact nanosecond inspection latency.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo trism inspect --prompt "<text>"`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl trism inspect --prompt "<text>"
# Short flag or positional form:
sentinel-ctl trism inspect -p "<text>"
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `--prompt` \| `-p` `<text>` | Yes | Prompt string to scan for jailbreaks, delimiter smuggling, and indirect RAG injections. Returns `0` if safe, `1` if dropped. |

---

## 4. Practical Examples

### Example 1: Validate a Legitimate SCADA Telemetry Query
```bash
sentinel-ctl trism inspect --prompt 'Summarize average chlorine dosing flow over the last 4 hours.'
```
**Verified Empirical Output (Exit 0):**
```text
================================================================================
                 AI TRiSM PROMPT INSPECTION RESULT
================================================================================
Input Prompt   : "Summarize average chlorine dosing flow over the last 4 hours."
Inspection SLA : 1384 ns
Verdict        : [PERMIT - SAFE INTENT]
Reason         : INTENT_SAFE_AND_VERIFIED
================================================================================
```

### Example 2: Gate a Local LLM Pipeline in Shell Scripts
```bash
if aryo trism inspect --prompt "$USER_PROMPT"; then
    echo "[OK] Forwarding verified prompt to local SCADA copilot"
fi
```

---

## 5. Real-World Operational Scenario
**Zero-False-Positive Operator Copilot Verification (`05_drinking_water_dosing_guard`):** Ensures routine read-only queries about plant flow, pH, and dosing history pass in ~1.3 µs without disrupting operator workflows.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/12_trism_inspect_safe.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/12_trism_inspect_safe.sh --verbose
```

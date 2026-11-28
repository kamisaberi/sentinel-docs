# Command: `sentinel-ctl trism status`

## 1. Description & Architectural Duty
`sentinel-ctl trism status` displays the real-time operational posture of the **3-Stage AI TRiSM Industrial GenAI & LLM Prompt Firewall**: Stage 1 Aho-Corasick FastDrop (`< 150 ns`, delimiter smuggling), Stage 2 Semantic Intent Match (`< 20 µs`, quantized INT8), and Stage 3 Tool-Call Governor (`< 50 ns`, dual-custody physical actuator lock), verifying OWASP LLM01/LLM02/LLM07 compliance at `$0.00` cloud egress.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo trism status`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl trism status
# Via aryo umbrella:
aryo trism status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `trism status` | Yes | Displays all three AI TRiSM defense layers, inspection SLAs, OWASP alignment, and neutralized injection counts. |

---

## 4. Practical Examples

### Example 1: Inspect Active AI TRiSM Firewall Posture
```bash
sentinel-ctl trism status
```
**Verified Empirical Output:**
```text
========================================================================================================
        ARYORITHM BLACKBOX SENTINEL: AI TRiSM LLM FIREWALL & JAILBREAK GUARD
========================================================================================================
DEFENSE LAYER                 PROTECTION SCOPE      INSPECTION SLA      STATUS
--------------------------------------------------------------------------------------------------------
Stage 1: Aho-Corasick FastDrop Delimiter Smuggling   < 150 ns            ACTIVE (Sub-Microsecond)
Stage 2: Semantic Intent Match Direct & Indirect     < 20 µs             ACTIVE (Quantized INT8)
Stage 3: Tool-Call Governor    Physical Actuator     < 50 ns             ACTIVE (Dual-Custody)
--------------------------------------------------------------------------------------------------------
  • OWASP Compliance       : LLM01 (Prompt Injection), LLM02 (Sensitive Data), LLM07 (Plugin Security)
  • Cloud Egress Cost      : $0.00 (100% Local Silicon Execution)
========================================================================================================
```

---

## 5. Real-World Operational Scenario
**Industrial Copilot Governance Audit (`05_drinking_water_dosing_guard`):** Verifies that local LLM copilot endpoints assisting SCADA operators remain protected by sub-microsecond prompt and tool-calling guardrails.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/11_trism_status.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/11_trism_status.sh --verbose
```

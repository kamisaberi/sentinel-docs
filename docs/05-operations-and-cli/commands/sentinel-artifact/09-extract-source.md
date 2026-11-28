# Command: `sentinel-artifact extract-source`

## 1. Description & Architectural Duty
`sentinel-artifact extract-source` extracts the cryptographically sealed **human-readable source code** (C++20 `plugin.cpp`, Rust `lib.rs`, or LuaJIT `.lua`) embedded inside the `.spkg` container's `source` section so compliance officers and security engineers can audit the exact logic backing a binary package.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact extract-source <file.spkg> <out_src>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact extract-source <file.spkg> <out_source_file>
# Via aryo umbrella:
aryo artifact extract-source <file.spkg> <out_source_file>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file.spkg>` | Yes | Path to the sealed `.spkg` package containing an embedded source section (`source_len > 0`). |
| `<out_source_file>` | Yes | Destination file path where the extracted source code will be written. |

---

## 4. Practical Examples

### Example 1: Extract LuaJIT Source Code for Security Audit
```bash
sentinel-artifact extract-source audit_rule/audit_rule.spkg /tmp/extracted_audit.lua
cat /tmp/extracted_audit.lua
```
**Verified Empirical Output:**
```text
[+] Extracted auditable source code to: /tmp/extracted_audit.lua
```

### Example 2: Verify Signature Then Audit Source
```bash
aryo artifact verify dev_public.pem rule.spkg && \
  aryo artifact extract-source rule.spkg /tmp/review.rs
```

---

## 5. Real-World Operational Scenario
**IEC 62443 / EU NIS2 Third-Party Code Inspection:** Regulators or enterprise CISO teams auditing a vendor-supplied `.spkg` verify its Merkle signature and extract its sealed source code to confirm zero backdoors or covert network calls exist.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/09_extract_source.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/09_extract_source.sh --verbose
```

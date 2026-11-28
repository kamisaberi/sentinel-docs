# Command: `sentinel-artifact inspect`

## 1. Description & Architectural Duty
`sentinel-artifact inspect` parses the 108-byte binary `SpkgHeader` (`ARYOSPKG`) of any `.spkg` container without executing its payload, displaying the execution tier (`Tier A`, `Tier B`, or `Tier C`), exact section byte sizes (payload, auditable source, pre-flight frame), and the full embedded `manifest.json` metadata.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact inspect <file.spkg>` or `aryo package inspect <file.spkg>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact inspect <file.spkg>
# Via aryo umbrella:
aryo artifact inspect <file.spkg>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<file.spkg>` | Yes | Path to the `.spkg` container to inspect. |

---

## 4. Practical Examples

### Example 1: Inspect a Sealed LuaJIT `.spkg` Container
```bash
sentinel-artifact inspect inspect_rule/inspect_rule.spkg
```
**Verified Empirical Output:**
```text
================================================================================
                 SENTINEL ARTIFACT INSPECTION
================================================================================
File Path       : inspect_rule/inspect_rule.spkg
Execution Tier  : Tier C (LuaJIT FFI)
Payload Binary  : 395 bytes
Auditable Source: 395 bytes
Pre-flight Frame: 8 bytes
--------------------------------------------------------------------------------
MANIFEST METADATA:
{
  "id": "org.aryorithm.package.inspect_rule",
  "name": "inspect_rule",
  "tier": "lua",
  "default_port": 502,
  "latency_sla_ns": 450,
  "compliance": ["IEC-62443-4-2", "CMMC-SI.L2-3.14.1"]
}
================================================================================
```

### Example 2: Inspect All `.spkg` Packages in Local Cache
```bash
for pkg in ~/.sentinel/artifacts/downloads/packages/*.spkg; do
    aryo artifact inspect "$pkg"
done
```

---

## 5. Real-World Operational Scenario
**Pre-Deployment Change-Control Review:** Before authorizing a new `.spkg` rule onto production substation IPCs, security auditors inspect the container's declared execution tier, target port, latency SLA, and compliance tags without loading untrusted code into memory.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/07_inspect.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/07_inspect.sh --verbose
```

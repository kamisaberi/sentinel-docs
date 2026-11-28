# Command: `sentinel-artifact pack-raw`

## 1. Description & Architectural Duty
`sentinel-artifact pack-raw` is the low-level deterministic `.spkg` sealing primitive invoked internally by `pack` and available directly for custom CI/CD build pipelines. It accepts explicit file paths for all four Merkle-tree sections plus the numeric execution tier (`0`, `1`, or `2`) and emits a raw 108-byte `SpkgHeader` + Ed25519-signed `.spkg` binary without mutating `manifest.json`.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact` (direct binary invocation only)

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact pack-raw <priv_key.pem> <tier> <manifest.json> <payload_bin> <source_file> <test_pkt_bin> <out.spkg>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<priv_key.pem>` | Yes | Path to Ed25519 private signing key in PEM format. |
| `<tier>` | Yes | Numeric execution tier: `0` = Native C++20 (`.so`), `1` = Rust Wasm3 (`.wasm`), `2` = LuaJIT FFI (`.lua`). |
| `<manifest.json>` | Yes | JSON metadata manifest file. |
| `<payload_bin>` | Yes | Compiled binary or Lua script payload. |
| `<source_file>` | Yes | Human-readable auditable source file embedded inside the container. |
| `<test_pkt_bin>` | Yes | Raw binary pre-flight threat vector packet (`preflight_frame.bin`). |
| `<out.spkg>` | Yes | Output path for the sealed `.spkg` container. |

---

## 4. Practical Examples

### Example 1: Manually Seal a Tier 2 (LuaJIT) `.spkg`
```bash
sentinel-artifact pack-raw \
  dev_private.pem 2 \
  raw_rule/manifest.json \
  raw_rule/raw_rule.lua \
  raw_rule/raw_rule.lua \
  raw_rule/tests/preflight_frame.bin \
  raw_sealed.spkg
```
**Verified Empirical Output:**
```text
[+] Successfully packed unified Sentinel Artifact: raw_sealed.spkg
    ├── Header Size      : 108 bytes
    ├── Executable Binary: 391 bytes
    ├── Auditable Source : 391 bytes
    └── Pre-flight Packet: 8 bytes
```

### Example 2: Seal a Tier 0 Native C++20 Shared Object in a Build Pipeline
```bash
sentinel-artifact pack-raw /etc/sentinel/keys/release_private.pem 0 \
  manifest.json build/modbus_guard.so src/plugin.cpp tests/fc05.bin dist/modbus_guard.spkg
```

---

## 5. Real-World Operational Scenario
**Reproducible Air-Gapped Build Pipelines:** Used in deterministic CMake/Make release pipelines where exact artifact inputs and signing keys are explicitly pinned without relying on directory auto-discovery.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/06_pack_raw.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/06_pack_raw.sh --verbose
```

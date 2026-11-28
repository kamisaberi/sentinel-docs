# Command: `sentinel-artifact new <name> rust`

## 1. Description & Architectural Duty
`sentinel-artifact new <name> rust` scaffolds a memory-safe **Tier B Rust Wasm3 (`< 1.5 µs` SLA)** `#![no_std]` WebAssembly sandbox project. It generates `Cargo.toml` (linking dynamically to `sentinel-sdk-rs` with `opt-level = 3`, `lto = true`, `strip = true`), `src/lib.rs` exporting `sentinel_dissect`, `manifest.json`, and `tests/preflight_frame.bin`.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact new <name> rust` (default language when omitted)

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact new <name> [rust|wasm]
# Via aryo umbrella:
aryo artifact new <name> rust
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<name>` | Yes | Crate name, directory name, and package slug. |
| `rust` \| `wasm` | Optional | Defaults to `rust` if omitted (`latency_sla_ns: 1500`). |

---

## 4. Practical Examples

### Example 1: Scaffold a Tier B Rust Wasm3 Sandbox Project
```bash
sentinel-artifact new water_dosing_rust rust
ls -la water_dosing_rust/ water_dosing_rust/src/
```
**Verified Empirical Output:**
```text
[+] Successfully scaffolded artifact project in ./water_dosing_rust/
```

### Example 2: Compile to `wasm32-unknown-unknown` and Pack
```bash
cd water_dosing_rust
cargo build --target wasm32-unknown-unknown --release
cd ..
sentinel-artifact pack water_dosing_rust
```

---

## 5. Real-World Operational Scenario
**Memory-Safe Third-Party Protocol Parsers:** Ideal for parsing complex, untrusted binary protocols (such as ASN.1, O-RAN E2AP, or DICOM) where Wasm3 linear-memory isolation guarantees zero buffer-overflow risk against the host Sentinel daemon.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/04_new_rust.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/04_new_rust.sh --verbose
```

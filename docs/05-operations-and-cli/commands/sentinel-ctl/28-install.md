# Command: `sentinel-ctl install`

## 1. Description & Architectural Duty
`sentinel-ctl install` performs **2-tier cryptographic attestation and runtime deployment** of a sealed `.spkg` container: (1) recomputes the 4-way SHA-256 Merkle digest across Manifest, Payload, Source, and Pre-Flight Vector; (2) verifies the Ed25519 signature against the Official Authority Root CA (`authority_key_public.pem`) or the embedded `author_public_key` inside `manifest.json`; and (3) extracts the payload into `plugins.d/*.so` (Tier 0), `wasm.d/*.wasm` (Tier 1), or `rules.d/*.lua` (Tier 2) under `/etc/sentinel/` (root) or SSFS `SpkgInstalled` (non-root).

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo appliance install <file.spkg>` (also accepts `sentinel-ctl appliance install <file.spkg>`)

---

## 2. Command Syntax & Instructions
```bash
# Production system-wide deployment:
sudo sentinel-ctl install <file.spkg>
# Non-root / sandboxed SSFS deployment:
sentinel-ctl install <file.spkg>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file.spkg>` | Yes | Path to the Ed25519 Merkle-sealed `.spkg` package to verify and deploy. |

---

## 4. Practical Examples

### Example 1: Install a Verified `.spkg` Rule into Active Runtime
```bash
sudo sentinel-ctl install modbus_safety_filter.spkg
```
**Expected Verified Output (when signed with enrolled/Authority key):**
```text
[+] Ed25519 Merkle Signature VERIFIED AUTHENTIC [CERTIFIED_DEVELOPER (d9af7532a37ea3c9...)].
[+] Successfully deployed modbus_safety_filter.spkg -> /etc/sentinel/rules.d/modbus_safety_filter.lua
```
> **Audit Note (Defect `#1` Logged — Hard Failure on `28_install_spkg.sh`):** When a `.spkg` is packed using an ephemeral key that differs from `credentials.json`'s `author_public_key`, `sentinel-artifact pack` currently embeds `credentials.json`'s public key into `manifest.json`, causing `sentinel-ctl install` to reject it with `CRITICAL ERROR: Cryptographic signature verification failed! Package is TAMPERED.`

---

## 5. Real-World Operational Scenario
**Zero-Trust Edge Extension Deployment:** Guarantees that no tampered or unsigned `.so`, `.wasm`, or `.lua` extension can ever be loaded into a production Blackbox Sentinel daemon.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/28_install_spkg.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/28_install_spkg.sh --verbose
```
